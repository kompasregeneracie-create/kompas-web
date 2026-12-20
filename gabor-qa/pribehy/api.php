<?php
/**
 * Príbehy zo šlabikára (Gabor Maté: Porozumieť ADHD) – „Čo vo vás ostalo?“
 * Ľudia píšu pri kapitolách šlabikára na /gabor-qa/nazivo/ (SK aj CZ).
 * Od 20. 12. 2026 (rozhodnutie Michala) sa príbehy zverejňujú hneď, bez schvaľovania, ak človek súhlasil so zverejnením.
 * Výnimka: príbeh s krízovými slovami čaká, kým ho niekto prečíta (a príde o ňom mail). Nevhodný príbeh sa dá skryť na /gabor-qa/pribehy/schvalit/.
 * Stopy: anonymné počty „Mám prejdené“ pri kapitolách (akcia stopa), bez mien a e-mailov.
 * Dáta sú v data/ (zvonka neprístupné), verejný výber v verejne.json.
 * Kľúč na schvaľovanie je ten istý ako pri otázkach pre Gabora.
 */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
const KLUC_HASH = '453ac9c5f574a235b43d0521e742448a0bdc5e64dfff66eab9cda24eaa1707f8';
const MAX_ZNAKOV = 900;
const LIMIT_POCET = 5;     // max. príbehov z jednej IP adresy…
const LIMIT_OKNO = 600;    // …za 10 minút
const UPOZORNIT = 'michal@kompasregeneracie.sk';  // sem príde mail, ak príbeh vyzerá krízovo
const KRIZA = ['samovra', 'sebevra', 'zabiť sa', 'zabit se', 'zabiju se', 'zabijem sa', 'nechcem žiť', 'nechci žít', 'nechcem uz zit', 'ublížiť si', 'ublížit si', 'sebapoško', 'sebepoško', 'režem sa', 'řežu se', 'skončiť so životom', 'skončit se životem', 'suicid', 'predávkovať', 'předávkovat'];

function von(array $d, int $kod = 200): void { http_response_code($kod); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') von(['chyba' => 'metoda'], 405);

$dir = __DIR__ . '/data';
if (!is_dir($dir)) @mkdir($dir, 0750);
if (!file_exists("$dir/.htaccess")) @file_put_contents("$dir/.htaccess", "Require all denied\n");
$lock = fopen("$dir/pribehy.lock", 'c');
if (!$lock || !flock($lock, LOCK_EX)) von(['chyba' => 'server'], 500);
$subor = "$dir/pribehy.json";
$s = is_file($subor) ? json_decode((string)file_get_contents($subor), true) : null;
if (!is_array($s)) $s = ['dalsie' => 1, 'pribehy' => [], 'ip' => []];

function zapis(string $cesta, string $obsah): void {
  $t = $cesta . '.tmp';
  if (file_put_contents($t, $obsah) === false || !rename($t, $cesta)) von(['chyba' => 'server'], 500);
}
function verejny(array $p): bool {
  if ($p['suhlas'] === 'tim' || $p['stav'] === 'skryty') return false;
  return $p['stav'] === 'ok' || empty($p['kriza']);   // krízový čaká na prečítanie
}
function verejne(): void {
  global $s;
  $v = []; $pocet = 0; $kap = [];
  foreach ($s['pribehy'] as $p) {
    if ($p['stav'] !== 'skryty') { $pocet++; $kap[$p['kap']] = ($kap[$p['kap']] ?? 0) + 1; }
    if (verejny($p))
      $v[] = ['id' => $p['id'], 'kap' => $p['kap'], 'text' => $p['text'], 'meno' => $p['suhlas'] === 'meno' ? $p['meno'] : '', 'jazyk' => $p['jazyk']];
  }
  zapis(__DIR__ . '/verejne.json', json_encode(['pocet' => $pocet, 'kapitoly' => $kap, 'pribehy' => array_reverse($v), 'stopy' => (object)($s['stopy'] ?? [])], JSON_UNESCAPED_UNICODE));
}
function uloz(): void { global $s, $subor; zapis($subor, json_encode($s, JSON_UNESCAPED_UNICODE)); verejne(); }
if (!is_file(__DIR__ . '/verejne.json')) verejne();

$akcia = $_POST['akcia'] ?? '';

if ($akcia === 'admin') {
  if (!hash_equals(KLUC_HASH, hash('sha256', (string)($_POST['k'] ?? '')))) von(['chyba' => 'kluc'], 403);
  $co = $_POST['co'] ?? 'zoznam';
  $id = (int)($_POST['id'] ?? 0);
  if (in_array($co, ['ok', 'skryty', 'caka'], true)) {
    foreach ($s['pribehy'] as &$p) if ($p['id'] === $id) { $p['stav'] = $co; $p['kto'] = substr(preg_replace('/[^\p{L} ]/u', '', (string)($_POST['kto'] ?? '')), 0, 30); }
    unset($p); uloz();
  }
  von(['pribehy' => array_values($s['pribehy'])]);
}

if ($akcia === 'stopa') {
  // „Mám prejdené“: jedna stopa za kapitolu z jednej IP adresy za deň, bez mien
  $kap = (int)($_POST['kap'] ?? 0);
  if ($kap < 1 || $kap > 6) von(['chyba' => 'kap'], 400);
  $kto = in_array($_POST['kto'] ?? '', ['adhd', 'rodic', 'partner', 'zistujem'], true) ? $_POST['kto'] : 'iny';
  $den = date('Ymd');
  $kluc = substr(hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . "kompas-stopy-$den-$kap"), 0, 16);
  $s['stopy_ip'] = array_filter($s['stopy_ip'] ?? [], function ($d) use ($den) { return $d === $den; });
  if (!isset($s['stopy_ip'][$kluc])) {
    $s['stopy_ip'][$kluc] = $den;
    $st = $s['stopy'][$kap] ?? ['spolu' => 0, 'skupiny' => []];
    $st['spolu']++;
    $st['skupiny'][$kto] = ($st['skupiny'][$kto] ?? 0) + 1;
    $s['stopy'][$kap] = $st;
    uloz();
  }
  von(['ok' => true]);
}

if ($akcia !== 'pribeh') von(['chyba' => 'akcia'], 400);
if (trim((string)($_POST['web'] ?? '')) !== '') von(['ok' => true]);   // pasca na roboty

$ip = hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'kompas-pribehy');
$teraz = time();
$s['ip'] = array_filter($s['ip'] ?? [], function ($c) use ($teraz) { return $c > $teraz - LIMIT_OKNO; });
$moje = array_filter($s['ip'], function ($v, $k) use ($ip) { return strpos($k, $ip) === 0; }, ARRAY_FILTER_USE_BOTH);
if (count($moje) >= LIMIT_POCET) von(['chyba' => 'limit'], 429);

$text = trim(preg_replace('/[ \t]+/u', ' ', str_replace("\r", '', strip_tags((string)($_POST['text'] ?? '')))));
$text = preg_replace('/\n{3,}/', "\n\n", $text);
if (mb_strlen($text) < 10) von(['chyba' => 'kratky'], 400);
if (mb_strlen($text) > MAX_ZNAKOV) von(['chyba' => 'dlhy'], 400);
$meno = mb_substr(trim(preg_replace('/\s+/u', ' ', strip_tags((string)($_POST['meno'] ?? '')))), 0, 40);
$kap = max(0, min(6, (int)($_POST['kap'] ?? 0)));
$suhlas = in_array($_POST['suhlas'] ?? '', ['tim', 'web', 'meno'], true) ? $_POST['suhlas'] : 'tim';
if ($suhlas === 'meno' && $meno === '') $suhlas = 'web';
$socky = ($_POST['socky'] ?? '') === 'ano' && $suhlas !== 'tim';
$jazyk = ($_POST['jazyk'] ?? '') === 'cs' ? 'cs' : 'sk';
$maly = mb_strtolower($text);
$kriza = false;
foreach (KRIZA as $w) if (mb_strpos($maly, $w) !== false) { $kriza = true; break; }
if (count($s['pribehy']) >= 5000) von(['chyba' => 'plno'], 429);

$id = $s['dalsie']++;
$s['pribehy'][] = ['id' => $id, 'kap' => $kap, 'text' => $text, 'meno' => $meno, 'suhlas' => $suhlas, 'socky' => $socky,
  'jazyk' => $jazyk, 'cas' => date('c'), 'stav' => 'caka', 'kriza' => $kriza];
$s['ip']["$ip-$id"] = $teraz;
uloz();
if ($kriza) {
  @mail(UPOZORNIT, '=?UTF-8?B?' . base64_encode('Príbeh zo šlabikára môže byť krízový') . '?=',
    "Na stránke so záznamom niekto napísal príbeh, v ktorom sú slová, ktoré môžu znamenať krízu.\n\nPríbeh č. $id, kapitola $kap.\n\nPrečítaj si ho na https://kompasregeneracie.sk/gabor-qa/pribehy/schvalit/ (odkaz s kľúčom máš uložený).\n\nAk je pri príbehu meno alebo kontakt, zváž osobnú odpoveď s kontaktom na IPčko.",
    "Content-Type: text/plain; charset=UTF-8\r\nFrom: Kompas Regeneracie <info@kompasregeneracie.sk>");
}
von(['ok' => true]);
