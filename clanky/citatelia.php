<?php
/*
 * ČLÁNKY · počítadlo čitateľov („čítalo už 128 ľudí“)
 *   GET  ?clanok=<priečinok>  → {"pocet": n}
 *   POST  clanok=<priečinok>  → pripočíta jedného a vráti nový počet
 * Kedy sa niekto ráta, rozhoduje assets/clanky.js: 30 sekúnd na otvorenej stránke a aspoň jedno posunutie,
 * z jedného prehliadača raz. Ukladá sa len číslo, žiadne údaje o ľuďoch.
 * Dáta sú v clanky/data/ (len na hostingu, do ZIP-u nejdú, nahratie webu ich neprepíše).
 */
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-LiteSpeed-Cache-Control: no-cache');
header('X-Content-Type-Options: nosniff');
const LIMIT_POCET = 200;   // jedna IP za hodinu; mobilní operátori majú za jednou IP veľa ľudí
const LIMIT_OKNO = 3600;
function von(array $d, int $http = 200): void { http_response_code($http); echo json_encode($d); exit; }

$zapis = ($_SERVER['REQUEST_METHOD'] ?? '') === 'POST';
$clanok = (string)(($zapis ? $_POST : $_GET)['clanok'] ?? '');
if (!preg_match('/^[a-z0-9-]{3,80}$/', $clanok) || !is_file(__DIR__ . "/$clanok/index.html")) von(['chyba' => 'clanok'], 404);
$dir = __DIR__ . '/data';
$subor = "$dir/citatelia-$clanok.txt";
if (!$zapis) von(['pocet' => is_file($subor) ? (int)@file_get_contents($subor) : 0]);

if (!is_dir($dir)) @mkdir($dir, 0750);
if (!is_file("$dir/.htaccess")) @file_put_contents("$dir/.htaccess", "Require all denied\n");
$f = @fopen($subor, 'c+');
if (!$f || !flock($f, LOCK_EX)) von(['chyba' => 'server'], 500);
$pocet = (int)stream_get_contents($f);

$lim = sys_get_temp_dir() . '/kompas-citatelia-' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'kompas' . intdiv(time(), LIMIT_OKNO));
$n = (int)@file_get_contents($lim);
if ($n < LIMIT_POCET) {
    @file_put_contents($lim, (string)($n + 1), LOCK_EX);
    $pocet++;
    ftruncate($f, 0); rewind($f); fwrite($f, (string)$pocet); fflush($f);
}
flock($f, LOCK_UN); fclose($f);
von(['pocet' => $pocet]);
