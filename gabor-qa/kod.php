<?php
/*
 * Spoločné funkcie pre stránky po registrácii (uvítacia stránka, potvrdenie Kruhu).
 *
 * OSOBNÝ KÓD (?k=…): zašifrovaný e-mail človeka. Stránka tak vie, ku komu uložiť odpoveď,
 * a e-mail sa nikdy neobjaví v adrese. Šifruje sa kľúčom 'tajny_kluc' zo se-config.php
 * (AES-256-GCM). Kódy pre už prihlásených vyrába tools/kody_gabor.py tým istým kľúčom.
 *
 * ID zoznamov a poľa v SmartEmailingu sú nižšie. 0 = ešte nie je založené, nič sa nepridá.
 */
declare(strict_types=1);

const SE_POLE_KOD      = 9;   // kontaktné pole „kod_webu“ (text) – osobný kód do odkazov v mailoch
const SE_POLE_DOVODY   = 12;   // kontaktné pole „adhd_vztah“ (text) – odpoveď na „Ako sa vás téma ADHD týka?“
const SE_DOVODY = [            // čo sa zapíše do poľa (viac odpovedí oddelených bodkočiarkou)
    'adhd'     => 'mám ADHD / spoznávam sa',
    'rodic'    => 'rodič',
    'blizky'   => 'partner / blízka osoba',
    'odbornik' => 'odborná práca',
    'ine'      => 'iné',
];
const SE_NOVINKY        = 147; // súhlas s novinkami Kompasu
const SE_KRUH_POTVRDENE = 156;   // Kruh – potvrdil účasť
const SE_KRUH_UVOLNENE  = 159;   // Kruh – uvoľnil miesto
const SE_CAKACKA        = 153;   // čakacia listina na Kruh (do 120 presúva Michal ručne)
const SE_LEN_ODKAZ      = 162;   // „Gabor – len odkaz“: chce už len odkaz na pripojenie a pripomienku v deň večera

function nastavenia(): ?array {
    $s = is_file(__DIR__ . '/se-config.php') ? require __DIR__ . '/se-config.php' : null;
    return is_array($s) ? $s : null;
}

function b64u(string $s): string { return rtrim(strtr(base64_encode($s), '+/', '-_'), '='); }
function b64u_dec(string $s) { return base64_decode(strtr($s, '-_', '+/') . str_repeat('=', (4 - strlen($s) % 4) % 4), true); }

function kluc(): ?string {
    $s = nastavenia();
    $k = is_array($s) ? trim((string)($s['tajny_kluc'] ?? '')) : '';
    return strlen($k) >= 16 ? hash('sha256', $k, true) : null;
}

// e-mail → kód (iv 12 B | tag 16 B | šifra), base64url
function vyrob_kod(string $email): string {
    $k = kluc();
    if ($k === null || !function_exists('openssl_encrypt')) return '';
    $iv = random_bytes(12); $tag = '';
    $c = openssl_encrypt(mb_strtolower(trim($email)), 'aes-256-gcm', $k, OPENSSL_RAW_DATA, $iv, $tag);
    return $c === false ? '' : b64u($iv . $tag . $c);
}

// kód → e-mail, alebo null, ak kód nesedí
function precitaj_kod(string $kod): ?string {
    $k = kluc();
    if ($k === null || !function_exists('openssl_decrypt') || strlen($kod) > 400) return null;
    $b = b64u_dec($kod);
    if ($b === false || strlen($b) < 30) return null;
    $e = openssl_decrypt(substr($b, 28), 'aes-256-gcm', $k, OPENSSL_RAW_DATA, substr($b, 0, 12), substr($b, 12, 16));
    return ($e !== false && filter_var($e, FILTER_VALIDATE_EMAIL)) ? $e : null;
}

// pridá kontakt do zoznamov a zapíše kontaktné polia v SmartEmailingu (existujúce členstvá ostanú)
function se_pridaj(string $email, array $zoznamy, array $polia = []): bool {
    $zoznamy = array_values(array_filter(array_unique($zoznamy), fn($z) => $z > 0));
    $polia = array_filter($polia, fn($id) => $id > 0, ARRAY_FILTER_USE_KEY);
    if (!$zoznamy && !$polia) return false;
    $s = nastavenia();
    if (!$s || empty($s['email']) || empty($s['api_kluc'])) return false;
    $kontakt = ['emailaddress' => $email];
    if ($zoznamy) $kontakt['contactlists'] = array_map(fn($z) => ['id' => $z, 'status' => 'confirmed'], $zoznamy);
    if ($polia) $kontakt['customfields'] = array_map(fn($id, $v) => ['id' => $id, 'value' => $v], array_keys($polia), array_values($polia));
    $telo = json_encode(['settings' => ['update' => true], 'data' => [$kontakt]]);
    $ch = curl_init($s['api_url'] ?? 'https://app.smartemailing.cz/api/v3/import');
    curl_setopt_array($ch, [
        CURLOPT_POST => true, CURLOPT_POSTFIELDS => $telo,
        CURLOPT_HTTPHEADER => ['Content-Type: application/json', 'Accept: application/json'],
        CURLOPT_USERPWD => trim((string)$s['email']) . ':' . trim((string)$s['api_kluc']),
        CURLOPT_RETURNTRANSFER => true, CURLOPT_CONNECTTIMEOUT => 5, CURLOPT_TIMEOUT => 15,
    ]);
    curl_exec($ch);
    $stav = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    if ($stav !== 200 && $stav !== 201) error_log('[kompas] SmartEmailing pridanie do zoznamu: ' . $stav);
    return $stav === 200 || $stav === 201;
}

// jednoduchý limit pokusov z jednej IP adresy
function limit_ok(string $co, int $max = 20, int $okno = 600): bool {
    $f = sys_get_temp_dir() . '/kompas-' . $co . '-' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . $co);
    $t = time();
    $p = is_file($f) ? array_filter(array_map('intval', explode(',', (string)@file_get_contents($f))), fn($x) => $x > $t - $okno) : [];
    if (count($p) >= $max) return false;
    $p[] = $t;
    @file_put_contents($f, implode(',', $p), LOCK_EX);
    return true;
}

function json_koniec(array $d, int $http = 200): void {
    http_response_code($http);
    header('Content-Type: application/json; charset=utf-8');
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    echo json_encode($d, JSON_UNESCAPED_UNICODE);
    exit;
}
