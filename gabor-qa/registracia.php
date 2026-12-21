<?php
/*
 * Registrácia na online večer s Gaborom Matém (17. 12. 2026) → SmartEmailing.
 *
 * Formulár na stránke ostáva v dizajne Kompasu; tento skript prijme údaje
 * a uloží kontakt do SmartEmailingu cez API (POST /import).
 *
 *   všetci registrovaní              → zoznam 117 (odkaz, záznam a pozvánky na podobné podujatia rok od večera)
 *   čakacia listina na kruh          → navyše zoznam 153 (kruhy sú plné; do 120 presúva Michal ručne)
 *   súhlas s novinkami Kompasu       → navyše zoznam 147 (marketing so súhlasom)
 *   nechce pozvánky na podobné akcie → navyše zoznam 150 (vylúčiť z každej pozvánky)
 *   partner (?ref=bmu) so súhlasom   → navyše zoznam 126 (odovzdávajú sa partnerovi)
 *
 * Povinný súhlas so spracovaním nie je: registráciu spracúvame na základe dohody
 * o účasti (čl. 6 ods. 1 písm. b GDPR), súhlasy sú len pre marketing a sú nepovinné.
 *
 * Prihlasovacie údaje k API NIE SÚ v repozitári (je verejný). Ležia len na hostingu
 * v súbore se-config.php vedľa tohto skriptu, podľa vzoru se-config.example.php.
 */
declare(strict_types=1);
require __DIR__ . '/brana.php';   // osobný kód pre uvítaciu stránku a maily + brána k záznamu (kod.php sa načíta cez ňu)

const ZOZNAM_VSETCI = 117;
const ZOZNAM_KRUH   = 120;   // potvrdené miesta v kruhoch (ručne)
const ZOZNAM_CAKACKA = 153;  // čakacia listina na kruh
const ZOZNAM_NOVINKY = 147;  // súhlas s novinkami Kompasu
const ZOZNAM_BEZ_POZVANOK = 150; // nechce pozvánky na podobné podujatia
// Partneri s vlastným odkazom ?ref=…: zoznam = kto prišiel cez partnera, novinky = kto chce novinky od partnera.
// ID zoznamov zo SmartEmailingu; 0 = zoznam ešte nie je, nič sa nepridá.
const PARTNERI = [
    'bmu' => ['zoznam' => 123, 'novinky' => 126],
];
const KRUH_MAX      = 85;                              // miest v kruhoch spolu
const POCITADLO     = __DIR__ . '/registracie.json';   // svetielka na stránke: {"pocet":N,"cz":c,"sk":s}
const ODTLACKY      = __DIR__ . '/odtlacky.dat';       // odtlačky e-mailov (sha256), aby sa nikto nerátal dvakrát
const API_URL       = 'https://app.smartemailing.cz/api/v3/import';
const LIMIT_POCET   = 8;     // max. registrácií z jednej IP adresy…
const LIMIT_OKNO    = 600;   // …za 10 minút

header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

$jazyk  = (($_POST['jazyk'] ?? '') === 'cz') ? 'cz' : 'sk';
$spat   = $jazyk === 'cz' ? '/cz/gabor-qa/' : '/gabor-qa/';
$chceJs = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;

function koniec(bool $ok, string $kod, int $http = 200, array $navyse = []): void {
    global $chceJs, $spat;
    if ($chceJs) {
        http_response_code($http);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'kod' => $kod] + $navyse);
    } else {
        // bez JavaScriptu: späť na stránku, výsledok ukáže stránka podľa ?registracia=
        header('Location: ' . $spat . '?registracia=' . ($ok ? 'ok' : $kod) . '#registracia', true, 303);
    }
    exit;
}

// KONTROLA: kompasregeneracie.sk/gabor-qa/registracia.php?kontrola=1
// povie, či je kľúč na mieste a či ho SmartEmailing prijíma (bez prezradenia kľúča)
if (isset($_GET['kontrola'])) {
    header('Content-Type: text/plain; charset=utf-8');
    $c = is_file(__DIR__ . '/se-config.php') ? require __DIR__ . '/se-config.php' : null;
    echo 'se-config.php nájdený: ' . (is_file(__DIR__ . '/se-config.php') ? 'áno' : 'NIE') . "\n";
    $okC = is_array($c) && !empty($c['email']) && !empty($c['api_kluc']) && $c['api_kluc'] !== 'SEM-VLOZ-API-KLUC';
    echo 'e-mail a kľúč vyplnené: ' . ($okC ? 'áno' : 'NIE') . "\n";
    if (is_array($c) && isset($c['api_kluc'])) echo 'dĺžka kľúča: ' . strlen((string)$c['api_kluc']) . ' znakov, medzery na kraji: ' . (trim((string)$c['api_kluc']) !== (string)$c['api_kluc'] ? 'ÁNO' : 'nie') . "\n";
    echo 'curl na serveri: ' . (function_exists('curl_init') ? 'áno' : 'NIE') . "\n";
    if ($okC && function_exists('curl_init')) {
        $ch = curl_init('https://app.smartemailing.cz/api/v3/check-credentials');
        curl_setopt_array($ch, [CURLOPT_USERPWD => $c['email'] . ':' . trim((string)$c['api_kluc']), CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 15]);
        $o = curl_exec($ch); $k = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); $e = curl_error($ch); curl_close($ch);
        echo 'SmartEmailing odpoveď: ' . $k . ($k === 200 ? ' (prihlásenie OK)' : ($k === 401 ? ' (zlý e-mail alebo kľúč)' : '')) . ($e ? ' chyba spojenia: ' . $e : '') . "\n";
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: /gabor-qa/', true, 303);
    exit;
}

// pasca na roboty: pole „web“ je pre ľudí skryté
if (trim((string)($_POST['web'] ?? '')) !== '') koniec(true, 'ok');

$meno   = trim(preg_replace('/\s+/u', ' ', (string)($_POST['meno'] ?? '')) ?? '');
$email  = trim((string)($_POST['email'] ?? ''));
$kruh   = ($_POST['kruh'] ?? '') === 'ano';
$mesto  = mb_substr(trim(preg_replace('/\s+/u', ' ', (string)($_POST['mesto'] ?? '')) ?? ''), 0, 80);
$krajina = ($_POST['krajina'] ?? '') === 'cz' ? 'cz' : (($_POST['krajina'] ?? '') === 'sk' ? 'sk' : '');
$novinky = ($_POST['novinky'] ?? '') === 'ano';
$bezPozvanok = ($_POST['bez_pozvanok'] ?? '') === 'ano';

if ($meno === '' || mb_strlen($meno) > 120)                        koniec(false, 'meno', 422);
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 200) koniec(false, 'email', 422);

// jednoduché obmedzenie počtu pokusov z jednej adresy
$subor = sys_get_temp_dir() . '/kompas-reg-' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'kompas');
$teraz = time();
$pokusy = [];
if (is_file($subor)) {
    $pokusy = array_filter(
        array_map('intval', explode(',', (string)@file_get_contents($subor))),
        fn($t) => $t > $teraz - LIMIT_OKNO
    );
}
if (count($pokusy) >= LIMIT_POCET) koniec(false, 'limit', 429);
$pokusy[] = $teraz;
@file_put_contents($subor, implode(',', $pokusy), LOCK_EX);

$nastavenia = is_file(__DIR__ . '/se-config.php') ? require __DIR__ . '/se-config.php' : null;
if (!is_array($nastavenia) || empty($nastavenia['email']) || empty($nastavenia['api_kluc'])) {
    error_log('[kompas registracia] chyba: chýba se-config.php alebo údaje v ňom');
    koniec(false, 'server', 500);
}

$zoznamy = [['id' => ZOZNAM_VSETCI, 'status' => 'confirmed']];
$telefon = upravTelefon((string)($_POST['telefon'] ?? ''), $krajina);
if ($kruh)        $zoznamy[] = ['id' => ZOZNAM_CAKACKA, 'status' => 'confirmed'];
if ($novinky)     $zoznamy[] = ['id' => ZOZNAM_NOVINKY, 'status' => 'confirmed'];
if ($bezPozvanok) $zoznamy[] = ['id' => ZOZNAM_BEZ_POZVANOK, 'status' => 'confirmed'];
$ref = strtolower(trim((string)($_POST['ref'] ?? '')));
if (isset(PARTNERI[$ref])) {
    if (PARTNERI[$ref]['zoznam'] > 0) $zoznamy[] = ['id' => PARTNERI[$ref]['zoznam'], 'status' => 'confirmed'];
    if (($_POST['partner_novinky'] ?? '') === 'ano' && PARTNERI[$ref]['novinky'] > 0)
        $zoznamy[] = ['id' => PARTNERI[$ref]['novinky'], 'status' => 'confirmed'];
}

$kontakt = [
    'emailaddress' => $email,
    'name'         => $meno,
    'language'     => $jazyk === 'cz' ? 'cs_CZ' : 'sk_SK',
    'contactlists' => $zoznamy,
];
// osobný kód: uvítacia stránka a odkazy v mailoch vedia, ku komu uložiť odpoveď (e-mail v adrese nie je)
$osobnyKod = vyrob_kod($email);
$navyse = [];
if ($osobnyKod !== '' && SE_POLE_KOD > 0) $navyse['customfields'] = [['id' => SE_POLE_KOD, 'value' => $osobnyKod]];
if ($mesto !== '')   $navyse['town'] = $mesto;
if ($telefon !== '') $navyse['cellphone'] = $telefon;

[$stav, $odpoved, $chyba] = posli($nastavenia, $kontakt + $navyse);
// ak SmartEmailing odmietne mesto, telefón alebo kód, registráciu nestratíme: pošleme bez nich
if ($stav === 422 && $navyse) {
    error_log('[kompas registracia] SmartEmailing odmietol mesto/telefón, posielam bez nich');
    [$stav, $odpoved, $chyba] = posli($nastavenia, $kontakt);
}

if ($stav === 200 || $stav === 201) {
    pripocitaj($email, $krajina, false); // čakacia listina nezaberá miesto v kruhu
    $pocet = 0;
    $d = is_file(POCITADLO) ? json_decode((string)@file_get_contents(POCITADLO), true) : null;
    if (is_array($d)) $pocet = (int)($d['pocet'] ?? 0);
    brana_nastav_cookie();   // po registrácii hneď pustí na záznam
    koniec(true, 'ok', 200, ['k' => $osobnyKod, 'pocet' => $pocet]);
}

// do logu hostingu len stav a správu od SmartEmailingu, bez osobných údajov
$sprava = '';
if (is_string($odpoved)) {
    $j = json_decode($odpoved, true);
    $sprava = is_array($j) ? (string)($j['message'] ?? '') : substr($odpoved, 0, 200);
}
error_log('[kompas registracia] SmartEmailing ' . $stav . ' ' . $chyba . ' ' . $sprava);
koniec(false, $stav === 422 ? 'email' : 'server', 502);

// Pripočíta jedno svetielko (každý e-mail len raz). Chyba tu nesmie pokaziť registráciu.
function pripocitaj(string $email, string $krajina, bool $kruh): void {
    try {
        $odtlacok = hash('sha256', 'kompas-gabor|' . mb_strtolower(trim($email)));
        $f = fopen(POCITADLO, 'c+');
        if (!$f) return;
        flock($f, LOCK_EX);
        $videne = is_file(ODTLACKY) ? (string)file_get_contents(ODTLACKY) : '';
        if (strpos($videne, $odtlacok) === false) {
            $d = json_decode((string)stream_get_contents($f), true);
            if (!is_array($d)) $d = ['pocet' => 0];
            $d['pocet'] = (int)($d['pocet'] ?? 0) + 1;
            $d['cz'] = (int)($d['cz'] ?? 0) + ($krajina === 'cz' ? 1 : 0);
            $d['sk'] = (int)($d['sk'] ?? 0) + ($krajina === 'sk' ? 1 : 0);
            $d['kruh'] = (int)($d['kruh'] ?? 0) + ($kruh ? 1 : 0);
            ftruncate($f, 0); rewind($f);
            fwrite($f, json_encode($d));
            fflush($f);
            file_put_contents(ODTLACKY, $odtlacok . "\n", FILE_APPEND);
        }
        flock($f, LOCK_UN);
        fclose($f);
    } catch (\Throwable $e) {
        error_log('[kompas registracia] pocitadlo: ' . $e->getMessage());
    }
}

function posli(array $nastavenia, array $kontakt): array {
    $telo = json_encode([
        'settings' => ['update' => true, 'skip_invalid_emails' => false],
        'data'     => [$kontakt],
    ], JSON_UNESCAPED_UNICODE);
    $ch = curl_init($nastavenia['api_url'] ?? API_URL);
    curl_setopt_array($ch, [
        CURLOPT_POST           => true,
        CURLOPT_POSTFIELDS     => $telo,
        CURLOPT_HTTPHEADER     => ['Content-Type: application/json', 'Accept: application/json'],
        CURLOPT_USERPWD        => trim((string)$nastavenia['email']) . ':' . trim((string)$nastavenia['api_kluc']),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_TIMEOUT        => 15,
    ]);
    $odpoved = curl_exec($ch);
    $stav    = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $chyba   = curl_error($ch);
    curl_close($ch);
    return [$stav, $odpoved, $chyba];
}

// Telefón do tvaru +421… / +420…; ak sa nedá rozumne upraviť, nepošle sa.
function upravTelefon(string $t, string $krajina): string {
    $t = preg_replace('/[^\d+]/', '', $t) ?? '';
    if ($t === '') return '';
    if (strpos($t, '00') === 0) $t = '+' . substr($t, 2);
    if ($t[0] === '0') $t = ($krajina === 'cz' ? '+420' : '+421') . substr($t, 1);
    elseif ($t[0] !== '+' && strlen($t) === 9) $t = ($krajina === 'cz' ? '+420' : '+421') . $t;
    return preg_match('/^\+\d{9,14}$/', $t) ? $t : '';
}
