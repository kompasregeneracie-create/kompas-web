<?php
/*
 * ČLÁNOK 2027 · jeden box na konci článku → SmartEmailing
 * Človek si zaškrtne, čo ho láka (co[]), a každá voľba ide do vlastného zoznamu (ZOZNAMY).
 * Zoznam zapísaný názvom sa hľadá podľa názvu a pri prvom prihlásení sa založí, ak ešte neexistuje
 * (odosielateľa prevezme zo zoznamu 207). Názvy zoznamov v SmartEmailingu preto nemeniť.
 * Prístup k API: gabor-qa/se-config.php (leží len na hostingu).
 */
declare(strict_types=1);
const ZOZNAMY = ['stretnutie' => 'Spoločné stretnutie – záujem 2027', 'ekodedina' => 203, 'renegades' => 'Renegades – záujem 2027', 'novinky' => 147];
const CLANOK = '/clanky/ako-sa-zorientovat-v-2027/';
const ZOZNAM_VZOR = 207;
const API_URL = 'https://app.smartemailing.cz/api/v3/import';
const LIMIT_POCET = 60;   // ľudia na mobilných dátach často zdieľajú jednu adresu
const LIMIT_OKNO = 600;
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');
$co = array_values(array_intersect(array_keys(ZOZNAMY), array_filter((array)($_POST['co'] ?? []), 'is_string')));
if (!$co && !isset($_POST['box'])) $co = ['stretnutie'];   // staršia stránka z pamäte prehliadača
$chceJs = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;
function koniec(bool $ok, string $kod, int $http = 200): void {
    global $chceJs;
    if ($chceJs) {
        http_response_code($http);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'kod' => $kod]);
    } else {
        header('Location: ' . CLANOK . '?stretnutie=' . ($ok ? 'ok' : $kod) . '#stretnutie', true, 303);
    }
    exit;
}
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Location: ' . CLANOK, true, 303); exit; }
if (trim((string)($_POST['web'] ?? '')) !== '') koniec(true, 'ok');   // pasca na roboty
$meno = trim(preg_replace('/\s+/u', ' ', (string)($_POST['meno'] ?? '')) ?? '');
$priezvisko = trim(preg_replace('/\s+/u', ' ', (string)($_POST['priezvisko'] ?? '')) ?? '');
$email = trim((string)($_POST['email'] ?? ''));
if (mb_strlen($meno) > 120 || mb_strlen($priezvisko) > 120 || (isset($_POST['box']) && ($meno === '' || $priezvisko === ''))) koniec(false, 'meno', 422);
if (!$co) koniec(false, 'vyber', 422);
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 200) koniec(false, 'email', 422);

$subor = sys_get_temp_dir() . '/kompas-stretnutie-' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'kompas');
$teraz = time();
$pokusy = is_file($subor) ? array_filter(array_map('intval', explode(',', (string)@file_get_contents($subor))), fn($t) => $t > $teraz - LIMIT_OKNO) : [];
if (count($pokusy) >= LIMIT_POCET) koniec(false, 'limit', 429);
$pokusy[] = $teraz;
@file_put_contents($subor, implode(',', $pokusy), LOCK_EX);

$cfg = __DIR__ . '/../gabor-qa/se-config.php';
$n = is_file($cfg) ? require $cfg : null;
if (!is_array($n) || empty($n['email']) || empty($n['api_kluc'])) { error_log('[kompas stretnutie] chýba se-config.php'); koniec(false, 'server', 500); }
$zaklad = preg_replace('~/import$~', '', $n['api_url'] ?? API_URL);

function api(string $metoda, string $cesta, ?array $telo = null): array {
    global $n, $zaklad;
    $ch = curl_init($zaklad . $cesta);
    $v = [CURLOPT_CUSTOMREQUEST => $metoda, CURLOPT_USERPWD => trim((string)$n['email']) . ':' . trim((string)$n['api_kluc']),
        CURLOPT_HTTPHEADER => ['Content-Type: application/json', 'Accept: application/json'],
        CURLOPT_RETURNTRANSFER => true, CURLOPT_CONNECTTIMEOUT => 5, CURLOPT_TIMEOUT => 15];
    if ($telo !== null) $v[CURLOPT_POSTFIELDS] = json_encode($telo, JSON_UNESCAPED_UNICODE);
    curl_setopt_array($ch, $v);
    $odp = curl_exec($ch); $stav = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); $chyba = curl_error($ch); curl_close($ch);
    $j = is_string($odp) ? json_decode($odp, true) : null;
    if ($stav < 200 || $stav > 299) error_log('[kompas stretnutie] SmartEmailing ' . $metoda . ' ' . strtok($cesta, '?') . ' ' . $stav . ' ' . $chyba . ' ' . (is_array($j) ? (string)($j['message'] ?? '') : ''));
    return [$stav, is_array($j) ? $j : []];
}
/** Kde to zlyhalo (krok a stav API, žiadne osobné údaje); vráti sa vo `kod`, aby sa chyba dala nájsť aj bez logu. */
function krok(?string $k = null, int $stav = 0): string { static $s = ''; if ($k !== null) $s = '-' . $k . '-' . $stav; return $s; }
function najdi(string $nazov): int {
    // API nemá filter podľa názvu, preto načítame celý zoznam a názov porovnáme sami
    [$stav, $j] = api('GET', '/contactlists?select=id,name&limit=500');
    if ($stav !== 200) { krok('hladanie', $stav); return -1; }
    foreach ((array)($j['data'] ?? []) as $z) if (is_array($z) && ($z['name'] ?? '') === $nazov) return (int)$z['id'];
    return 0;
}
/** ID zoznamu podľa názvu; raz zistené sa pamätá v dočasnom súbore, zámok bráni založeniu dvakrát. */
function zoznam(string $nazov, string $pamat): int {
    $f = @fopen($pamat, 'c+');
    if (!$f) return max(0, najdi($nazov));
    flock($f, LOCK_EX);
    $m = json_decode((string)stream_get_contents($f), true);
    $m = is_array($m) ? $m : [];
    $id = (int)($m[$nazov] ?? 0);
    if ($id < 1) {
        $id = najdi($nazov);
        if ($id === 0) {
            [, $vz] = api('GET', '/contactlists/' . ZOZNAM_VZOR);
            $vz = (array)($vz['data'] ?? []);
            [$stav, $j] = api('POST', '/contactlists', ['name' => $nazov, 'sendername' => $vz['sendername'] ?? 'Kompas Regenerácie',
                'senderemail' => $vz['senderemail'] ?? 'michal@kompasregeneracie.sk', 'replyto' => $vz['replyto'] ?? 'michal@kompasregeneracie.sk']);
            // neoverený odosielateľ API odmietne; vtedy stačí názov a použije sa predvolený odosielateľ účtu
            if ($stav === 422) [$stav, $j] = api('POST', '/contactlists', ['name' => $nazov]);
            $id = ($stav === 200 || $stav === 201) ? (int)($j['data']['id'] ?? 0) : 0;
            if ($id < 1) krok('zalozenie', $stav);
        }
        if ($id > 0) { $m[$nazov] = $id; ftruncate($f, 0); rewind($f); fwrite($f, (string)json_encode($m, JSON_UNESCAPED_UNICODE)); fflush($f); }
    }
    flock($f, LOCK_UN); fclose($f);
    return max(0, $id);
}
$pamat = sys_get_temp_dir() . '/kompas-stretnutie-zoznamy-' . substr(hash('sha256', __DIR__ . $zaklad), 0, 12) . '.json';
$zoznamy = [];
foreach ($co as $k) {
    $id = is_int(ZOZNAMY[$k]) ? ZOZNAMY[$k] : zoznam(ZOZNAMY[$k], $pamat);
    if ($id < 1) koniec(false, 'server' . krok(), 502);
    $zoznamy[] = ['id' => $id, 'status' => 'confirmed'];
}
[$stav] = api('POST', '/import', ['settings' => ['update' => true, 'skip_invalid_emails' => false],
    'data' => [['emailaddress' => $email] + ($meno !== '' ? ['name' => $meno] : []) + ($priezvisko !== '' ? ['surname' => $priezvisko] : []) + ['language' => 'sk_SK', 'contactlists' => $zoznamy]]]);
if ($stav === 200 || $stav === 201) koniec(true, 'ok');
@unlink($pamat);   // keby niekto zoznam zmazal, nabudúce sa vyhľadá znova
koniec(false, $stav === 422 ? 'email' : 'server-zapis-' . $stav, 502);
