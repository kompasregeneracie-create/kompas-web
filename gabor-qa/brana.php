<?php
/*
 * BRÁNA ku stránkam so záznamom (gabor-qa/nazivo, /en, cz/…).
 *
 * Stránku uvidí len ten, kto:
 *   1) sa práve zaregistroval (registracia.php mu nastaví cookie),
 *   2) prišiel cez osobný odkaz z e-mailu (?k=…), alebo
 *   3) napísal e-mail, ktorý je zaregistrovaný (overenie.php: najprv odtlačky z webu, potom zoznam 117 v SmartEmailingu).
 * Ostatní vidia výzvu na registráciu. Obsah stránok leží v gabor-qa/zaznam/*.php (priamo cez adresu dá 403, ukáže ho len táto brána).
 *
 * Cookie je podpísané tajným kľúčom zo se-config.php, platí 180 dní a nenesie e-mail.
 * Ak tajný kľúč na hostingu chýba, brána sa nezatvorí (stránka sa ukáže), aby registrovaných nezamkla.
 */
declare(strict_types=1);
require_once __DIR__ . '/kod.php';

const BRANA_COOKIE = 'kompas_zaznam';
const BRANA_DNI    = 180;
const BRANA_ODTLACKY = __DIR__ . '/odtlacky.dat';   // sha256 e-mailov z registracia.php
const ZOZNAM_REGISTROVANI = 117;                    // SmartEmailing: všetci registrovaní na večer s Gaborom

function brana_podpis(string $exp): string {
    $k = kluc();
    return $k === null ? '' : b64u(hash_hmac('sha256', 'zaznam|' . $exp, $k, true));
}

function brana_nastav_cookie(): void {
    if (kluc() === null || headers_sent()) return;
    $exp = (string)(time() + BRANA_DNI * 86400);
    setcookie(BRANA_COOKIE, $exp . '.' . brana_podpis($exp), [
        'expires' => (int)$exp, 'path' => '/', 'secure' => !empty($_SERVER['HTTPS']) || ($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https',
        'httponly' => true, 'samesite' => 'Lax',
    ]);
}

function brana_ma_cookie(): bool {
    $c = (string)($_COOKIE[BRANA_COOKIE] ?? '');
    if (strpos($c, '.') === false) return false;
    [$exp, $pod] = explode('.', $c, 2);
    if (!ctype_digit($exp) || (int)$exp < time()) return false;
    $ocak = brana_podpis($exp);
    return $ocak !== '' && hash_equals($ocak, $pod);
}

function brana_email_je_registrovany(string $email): bool {
    $email = mb_strtolower(trim($email));
    // 1) rýchla cesta: odtlačky e-mailov zo skutočných registrácií cez web
    $odtlacok = hash('sha256', 'kompas-gabor|' . $email);
    if (is_file(BRANA_ODTLACKY) && strpos((string)@file_get_contents(BRANA_ODTLACKY), $odtlacok) !== false) return true;
    // 2) poistka: zoznam registrovaných v SmartEmailingu (GET /contacts?emailaddress=…, člen zoznamu 117 so stavom confirmed).
    //    Pri chybe spojenia alebo nečakanej odpovedi sa nepustí nikto (brána sa neotvorí).
    $s = nastavenia();
    if (!$s || empty($s['email']) || empty($s['api_kluc']) || !function_exists('curl_init')) return false;
    $url = (string)($s['api_kontakty'] ?? 'https://app.smartemailing.cz/api/v3/contacts');
    $ch = curl_init($url . '?limit=1&emailaddress=' . rawurlencode($email));
    curl_setopt_array($ch, [
        CURLOPT_HTTPHEADER => ['Accept: application/json'],
        CURLOPT_USERPWD => trim((string)$s['email']) . ':' . trim((string)$s['api_kluc']),
        CURLOPT_RETURNTRANSFER => true, CURLOPT_CONNECTTIMEOUT => 4, CURLOPT_TIMEOUT => 8,
    ]);
    $odp = curl_exec($ch);
    $stav = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    if ($stav !== 200 || !is_string($odp)) { error_log('[kompas brana] SmartEmailing overenie: ' . $stav); return false; }
    $j = json_decode($odp, true);
    $kontakty = is_array($j['data'] ?? null) ? $j['data'] : [];
    if ($kontakty && isset($kontakty['emailaddress'])) $kontakty = [$kontakty];   // jeden kontakt bez poľa
    foreach ($kontakty as $k) {
        if (mb_strtolower((string)($k['emailaddress'] ?? '')) !== $email) continue;
        foreach ((array)($k['contactlists'] ?? []) as $z) {
            if ((int)($z['contactlist_id'] ?? 0) === ZOZNAM_REGISTROVANI && ($z['status'] ?? '') === 'confirmed') return true;
        }
    }
    return false;
}

function brana_texty(string $jazyk): array {
    if ($jazyk === 'cs') return [
        'lang' => 'cs', 'titul' => 'Záznam večera s Gaborem Matém', 'nadpis' => 'Záznam je pro registrované',
        'uvod' => 'Zaregistrujte se zdarma a hned se dostanete k záznamu a ke slabikáři. Registrace trvá minutu.',
        'tl' => 'Zaregistrovat se a získat záznam', 'reg' => '/cz/gabor-qa/#registracia',
        'uz' => 'Už jsem se registroval/a', 'uz_p' => 'Napište e-mail, kterým jste se registrovali.', 'email' => 'Váš e-mail', 'ok' => 'Pustit mě dál',
        'nenaslo' => 'Tento e-mail u nás nevidíme. Zkuste jiný, nebo se zaregistrujte tlačítkem výše.', 'limit' => 'Příliš mnoho pokusů. Zkuste to prosím za pár minut.',
        'pomoc' => 'Pokud něco nefunguje, napište na', 'zpet' => '/cz/gabor-qa/',
    ];
    return [
        'lang' => 'sk', 'titul' => 'Záznam večera s Gaborom Matém', 'nadpis' => 'Záznam je pre registrovaných',
        'uvod' => 'Zaregistrujte sa zadarmo a hneď sa dostanete k záznamu aj k šlabikáru. Registrácia trvá minútu.',
        'tl' => 'Zaregistrovať sa a získať záznam', 'reg' => '/gabor-qa/#registracia',
        'uz' => 'Už som sa registroval/a', 'uz_p' => 'Napíšte e-mail, ktorým ste sa registrovali.', 'email' => 'Váš e-mail', 'ok' => 'Pustiť ma ďalej',
        'nenaslo' => 'Tento e-mail u nás nevidíme. Skúste iný, alebo sa zaregistrujte tlačidlom vyššie.', 'limit' => 'Príliš veľa pokusov. Skúste to prosím o pár minút.',
        'pomoc' => 'Ak niečo nefunguje, napíšte na', 'zpet' => '/gabor-qa/',
    ];
}

/** Hlavná funkcia: $jazyk 'sk'|'cs', $id súbor v zaznam/ (sk, sk-en, cs, cs-en). */
function brana(string $jazyk, string $id): void {
    header('Cache-Control: private, no-store, max-age=0');
    header('X-LiteSpeed-Cache-Control: no-cache');
    header('X-Robots-Tag: noindex, nofollow');
    header('X-Content-Type-Options: nosniff');
    $subor = __DIR__ . '/zaznam/' . $id . '.php';
    if (!is_file($subor)) { http_response_code(404); echo 'Stránka sa nenašla.'; exit; }

    // osobný odkaz z e-mailu: ?k=… → cookie a čistá adresa (kód sa nezdieľa spolu s adresou)
    $kod = (string)($_GET['k'] ?? '');
    if ($kod !== '' && precitaj_kod($kod) !== null) {
        brana_nastav_cookie();
        $cesta = preg_replace('~index\.php$~', '', (string)strtok((string)($_SERVER['REQUEST_URI'] ?? '/'), '?'));
        header('Location: ' . $cesta, true, 303);
        exit;
    }

    if (kluc() === null) { error_log('[kompas brana] chýba tajny_kluc, brána je otvorená'); define('BRANA_OK', 1); include $subor; exit; }
    if (brana_ma_cookie()) { define('BRANA_OK', 1); include $subor; exit; }

    // zatvorené: výzva na registráciu
    $t = brana_texty($jazyk);
    $obsah = (string)file_get_contents($subor);
    preg_match('~/assets/kompas\.css\?v=\w+~', $obsah, $c);
    $css = $c[0] ?? '/assets/kompas.css';
    $hlaska = '';
    if (isset($_GET['nenaslo'])) $hlaska = $t['nenaslo'];
    if (isset($_GET['limit'])) $hlaska = $t['limit'];
    $e = fn(string $s): string => htmlspecialchars($s, ENT_QUOTES, 'UTF-8');
    $nasa = $_SERVER['REQUEST_URI'] ?? '/';
    $kam = preg_replace('~index\.php$~', '', (string)strtok($nasa, '?'));
    http_response_code(200);
    header('Content-Type: text/html; charset=utf-8');
    ?><!DOCTYPE html>
<html lang="<?= $e($t['lang']) ?>">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title><?= $e($t['titul']) ?> · Kompas Regenerácie</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#183533">
<meta property="og:title" content="<?= $e($t['titul']) ?>">
<meta property="og:description" content="<?= $e($t['uvod']) ?>">
<meta property="og:image" content="https://kompasregeneracie.sk/gabor-qa/plagat-nazivo-960.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400..700&family=Sora:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="<?= $e($css) ?>">
<style>
.brana{max-width:560px;margin:0 auto;padding:clamp(40px,8vw,88px) 20px 72px;text-align:left}
.brana h1{font-size:clamp(2rem,5.5vw,3rem);margin:0 0 12px}
.brana__plagat{width:100%;border-radius:22px;display:block;margin:0 0 26px}
.brana p{line-height:1.6;margin:0 0 18px}
.brana__uz{margin-top:36px;background:var(--salvia-jemna);border-radius:22px;padding:clamp(20px,4vw,28px)}
.brana__uz h2{font-size:1.25rem;margin:0 0 8px}
.brana__uz input[type=email]{width:100%;box-sizing:border-box;font:inherit;padding:13px 16px;border:1.5px solid #cfdcd2;border-radius:14px;background:#fff;margin:6px 0 12px}
.brana__sprava{background:var(--piesok);border-radius:14px;padding:14px 16px;font-size:.95rem;margin:0 0 18px}
.brana__skryte{position:absolute;left:-9999px}
</style>
</head>
<body class="stranka-podujatia">
<main id="obsah" class="brana">
  <img class="brana__plagat" src="/gabor-qa/plagat-nazivo-960.jpg" alt="" width="960">
  <h1><?= $e($t['nadpis']) ?></h1>
  <p><?= $e($t['uvod']) ?></p>
  <p><a class="tl tl--hlavne" href="<?= $e($t['reg']) ?>"><?= $e($t['tl']) ?></a></p>
  <?php if ($hlaska !== ''): ?><p class="brana__sprava" role="status"><?= $e($hlaska) ?></p><?php endif; ?>
  <form class="brana__uz" method="post" action="/gabor-qa/overenie.php">
    <h2><?= $e($t['uz']) ?></h2>
    <p><?= $e($t['uz_p']) ?></p>
    <label class="brana__skryte" aria-hidden="true">web <input type="text" name="web" tabindex="-1" autocomplete="off"></label>
    <input type="hidden" name="kam" value="<?= $e($kam) ?>">
    <input type="hidden" name="jazyk" value="<?= $e($t['lang']) ?>">
    <input type="email" name="email" placeholder="<?= $e($t['email']) ?>" autocomplete="email" required>
    <button class="tl tl--druhe" type="submit"><?= $e($t['ok']) ?></button>
  </form>
  <p style="margin-top:28px;font-size:.92rem"><?= $e($t['pomoc']) ?> <a href="mailto:michal@kompasregeneracie.sk">michal@kompasregeneracie.sk</a></p>
</main>
</body>
</html>
<?php
    exit;
}
