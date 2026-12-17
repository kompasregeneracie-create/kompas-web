<?php
/**
 * Otázky pre Gabora: jeden spoločný zoznam pre SK aj CZ stránku.
 * Miestnosti: test (skúšanie) a vecer (ostrá). Dáta sú v data/ (zvonka neprístupné),
 * schválené otázky sa vypisujú do statického verejne-<miestnost>.json, ktorý číta stránka.
 */
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
const KLUC_HASH = '453ac9c5f574a235b43d0521e742448a0bdc5e64dfff66eab9cda24eaa1707f8';
const MAX_OTAZOK = 1;
const MAX_HLASOV = 5;
const MAX_ZNAKOV = 200;

function von(array $d, int $kod = 200): void { http_response_code($kod); echo json_encode($d, JSON_UNESCAPED_UNICODE); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') von(['chyba' => 'metoda'], 405);

$r = ($_POST['r'] ?? '') === 'vecer' ? 'vecer' : 'test';
$akcia = $_POST['akcia'] ?? '';
$dir = __DIR__ . '/data';
if (!is_dir($dir)) @mkdir($dir, 0750);
if (!file_exists("$dir/.htaccess")) @file_put_contents("$dir/.htaccess", "Require all denied\n");

$lock = fopen("$dir/$r.lock", 'c');
if (!$lock || !flock($lock, LOCK_EX)) von(['chyba' => 'server'], 500);
$subor = "$dir/$r.json";
$s = is_file($subor) ? json_decode((string)file_get_contents($subor), true) : null;
if (!is_array($s)) $s = ['otvorene' => true, 'dalsie' => 1, 'otazky' => [], 'ludia' => []];

function zapis(string $cesta, string $obsah): void {
  $t = $cesta . '.tmp';
  if (file_put_contents($t, $obsah) === false || !rename($t, $cesta)) von(['chyba' => 'server'], 500);
}
function uloz(): void {
  global $s, $subor, $r;
  zapis($subor, json_encode($s, JSON_UNESCAPED_UNICODE));
  verejne();
}
function verejne(): void {
  global $s, $r;
  $v = [];
  foreach ($s['otazky'] as $o) if ($o['stav'] === 'ok') $v[] = ['id' => $o['id'], 'text' => $o['text'], 'hlasy' => $o['hlasy']];
  zapis(__DIR__ . "/verejne-$r.json", json_encode(['otvorene' => $s['otvorene'], 'otazky' => $v], JSON_UNESCAPED_UNICODE));
}
if (!is_file(__DIR__ . "/verejne-$r.json")) verejne();

if ($akcia === 'admin') {
  if (!hash_equals(KLUC_HASH, hash('sha256', (string)($_POST['k'] ?? '')))) von(['chyba' => 'kluc'], 403);
  $co = $_POST['co'] ?? 'zoznam';
  $id = (int)($_POST['id'] ?? 0);
  if (in_array($co, ['ok', 'skryta', 'caka', 'zodpovedana'], true)) {
    foreach ($s['otazky'] as &$o) if ($o['id'] === $id) $o['stav'] = $co;
    unset($o); uloz();
  } elseif ($co === 'otvorit' || $co === 'zatvorit') {
    $s['otvorene'] = $co === 'otvorit'; uloz();
  } elseif ($co === 'vycistit' && $r === 'test') {
    $s = ['otvorene' => true, 'dalsie' => $s['dalsie'], 'otazky' => [], 'ludia' => []]; uloz();
  }
  von(['otvorene' => $s['otvorene'], 'otazky' => array_values($s['otazky'])]);
}

$kto = (string)($_POST['kto'] ?? '');
if (!preg_match('/^[a-z0-9]{16,40}$/', $kto)) von(['chyba' => 'kto'], 400);
$c = $s['ludia'][$kto] ?? ['otazky' => [], 'hlasy' => []];

if ($akcia === 'otazka') {
  if (!$s['otvorene']) von(['chyba' => 'zatvorene'], 409);
  $text = trim(preg_replace('/\s+/u', ' ', strip_tags((string)($_POST['text'] ?? ''))));
  if (mb_strlen($text) < 8) von(['chyba' => 'kratka'], 400);
  if (mb_strlen($text) > MAX_ZNAKOV) von(['chyba' => 'dlha'], 400);
  if (count($c['otazky']) >= MAX_OTAZOK) von(['chyba' => 'limit'], 429);
  if (count($s['otazky']) >= 3000) von(['chyba' => 'plno'], 429);
  $id = $s['dalsie']++;
  $s['otazky'][] = ['id' => $id, 'text' => $text, 'hlasy' => 0, 'stav' => 'caka'];
  $c['otazky'][] = $id;
} elseif ($akcia === 'hlas') {
  if (!$s['otvorene']) von(['chyba' => 'zatvorene'], 409);
  $id = (int)($_POST['id'] ?? 0);
  $mal = in_array($id, $c['hlasy'], true);
  $chce = ($_POST['on'] ?? '1') === '1';
  if ($chce !== $mal) {
    if ($chce && count($c['hlasy']) >= MAX_HLASOV) von(['chyba' => 'hlasy'], 429);
    $nasiel = false;
    foreach ($s['otazky'] as &$o) if ($o['id'] === $id && $o['stav'] === 'ok') { $o['hlasy'] = max(0, $o['hlasy'] + ($chce ? 1 : -1)); $nasiel = true; }
    unset($o);
    if (!$nasiel) von(['chyba' => 'niet'], 404);
    $c['hlasy'] = $chce ? array_merge($c['hlasy'], [$id]) : array_values(array_diff($c['hlasy'], [$id]));
  }
} else von(['chyba' => 'akcia'], 400);

$s['ludia'][$kto] = $c;
uloz();
von(['ok' => true, 'otazky' => $c['otazky'], 'hlasy' => $c['hlasy']]);
