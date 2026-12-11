<?php
/*
 * Posledný šaman je vypredaný → záujem o ďalšie premietanie → SmartEmailing.
 *
 *   všetci záujemcovia               → zoznam 164 „Posledný šaman – záujem o ďalšie premietanie“
 *   vybrané mestá                    → vlastné pole 14 „saman_zaujem_mesta“ (text, napr. „Bratislava, Žilina, iné: Trnava“)
 *   súhlas s novinkami Kompasu       → navyše zoznam 147
 *
 * Kto chce pozvať ľudí z jedného mesta: v SmartEmailingu segment
 * „zoznam 164 a pole saman_zaujem_mesta obsahuje Žilina“.
 *
 * API kľúč NIE JE v repozitári. Skript berie ten istý súbor ako registrácia na Gabora:
 * gabor-qa/se-config.php na hostingu.
 */
declare(strict_types=1);

const ZOZNAM_ZAUJEM  = 164;
const ZOZNAM_NOVINKY = 147;
const POLE_MESTA     = 14;
const MESTA          = ['Bratislava', 'Banská Bystrica', 'Žilina', 'Košice'];
const API_URL        = 'https://app.smartemailing.cz/api/v3/import';
const LIMIT_POCET    = 8;
const LIMIT_OKNO     = 600;

header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

$chceJs = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;

function koniec(bool $ok, string $kod, int $http = 200): void {
    global $chceJs;
    if ($chceJs) {
        http_response_code($http);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'kod' => $kod]);
    } else {
        header('Location: /saman/?registracia=' . ($ok ? 'ok' : $kod) . '#zaujem', true, 303);
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: /saman/', true, 303);
    exit;
}

// pasca na roboty
if (trim((string)($_POST['web'] ?? '')) !== '') koniec(true, 'ok');

$meno  = trim((string)($_POST['meno'] ?? ''));
$email = trim((string)($_POST['email'] ?? ''));
if ($meno === '' || mb_strlen($meno) > 120)                        koniec(false, 'meno', 422);
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 200) koniec(false, 'email', 422);

$vybrane = [];
foreach ((array)($_POST['mesta'] ?? []) as $m) {
    $m = (string)$m;
    if (in_array($m, MESTA, true) && !in_array($m, $vybrane, true)) $vybrane[] = $m;
}
$ine = trim(preg_replace('/\s+/u', ' ', (string)($_POST['ine_mesto'] ?? '')));
if (mb_strlen($ine) > 80) $ine = mb_substr($ine, 0, 80);
if ($ine !== '') $vybrane[] = 'iné: ' . $ine;
$novinky = ($_POST['novinky'] ?? '') === 'ano';

// obmedzenie počtu odoslaní z jednej IP
$subor = sys_get_temp_dir() . '/kompas-saman-' . hash('sha256', (string)($_SERVER['REMOTE_ADDR'] ?? '')) . '.txt';
$teraz = time();
$pokusy = [];
if (is_file($subor)) {
    $pokusy = array_filter(array_map('intval', explode(',', (string)@file_get_contents($subor))), fn($t) => $t > $teraz - LIMIT_OKNO);
}
if (count($pokusy) >= LIMIT_POCET) koniec(false, 'limit', 429);
$pokusy[] = $teraz;
@file_put_contents($subor, implode(',', $pokusy), LOCK_EX);

$cesta = __DIR__ . '/../gabor-qa/se-config.php';
$nastavenia = is_file($cesta) ? require $cesta : null;
if (!is_array($nastavenia) || empty($nastavenia['email']) || empty($nastavenia['api_kluc'])) {
    error_log('[kompas saman] chyba: chýba gabor-qa/se-config.php alebo údaje v ňom');
    koniec(false, 'server', 500);
}

$zoznamy = [['id' => ZOZNAM_ZAUJEM, 'status' => 'confirmed']];
if ($novinky) $zoznamy[] = ['id' => ZOZNAM_NOVINKY, 'status' => 'confirmed'];

$kontakt = [
    'emailaddress' => $email,
    'name'         => $meno,
    'language'     => 'sk_SK',
    'contactlists' => $zoznamy,
];
if ($vybrane) $kontakt['customfields'] = [['id' => POLE_MESTA, 'value' => implode(', ', $vybrane)]];

function posli(array $n, array $kontakt): array {
    $telo = json_encode(['settings' => ['update' => true, 'skip_invalid_emails' => false], 'data' => [$kontakt]], JSON_UNESCAPED_UNICODE);
    $ch = curl_init(API_URL);
    curl_setopt_array($ch, [
        CURLOPT_USERPWD        => trim((string)$n['email']) . ':' . trim((string)$n['api_kluc']),
        CURLOPT_POST           => true,
        CURLOPT_POSTFIELDS     => $telo,
        CURLOPT_HTTPHEADER     => ['Content-Type: application/json', 'Accept: application/json'],
        CURLOPT_CONNECTTIMEOUT => 5,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT        => 15,
    ]);
    $odpoved = curl_exec($ch);
    $stav = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $chyba = curl_error($ch);
    curl_close($ch);
    return [$stav, $odpoved, $chyba];
}

[$stav, $odpoved, $chyba] = posli($nastavenia, $kontakt);
// ak SmartEmailing odmietne pole s mestami, záujemcu nestratíme
if ($stav === 422 && isset($kontakt['customfields'])) {
    error_log('[kompas saman] SmartEmailing odmietol pole s mestami (' . implode(', ', $vybrane) . '), posielam bez neho');
    unset($kontakt['customfields']);
    [$stav, $odpoved, $chyba] = posli($nastavenia, $kontakt);
}

if ($stav === 200 || $stav === 201) koniec(true, 'ok');

$sprava = '';
if (is_string($odpoved)) {
    $j = json_decode($odpoved, true);
    $sprava = is_array($j) ? (string)($j['message'] ?? '') : substr($odpoved, 0, 200);
}
error_log('[kompas saman] SmartEmailing ' . $stav . ' ' . $chyba . ' ' . $sprava);
koniec(false, $stav === 422 ? 'email' : 'server', 502);
