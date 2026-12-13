<?php
/*
 * Uvítacia stránka → SmartEmailing.
 * POST k=osobný kód, dovody[]=adhd|rodic|blizky|odbornik|ine, novinky=ano
 * Odpoveď zapíše do kontaktného poľa adhd_vztah, súhlas pridá do zoznamu noviniek (ID v ../kod.php).
 */
declare(strict_types=1);
require __DIR__ . '/../kod.php';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') json_koniec(['ok' => false], 405);
if (!limit_ok('vitajte', 30)) json_koniec(['ok' => false, 'kod' => 'limit'], 429);

$email = precitaj_kod((string)($_POST['k'] ?? ''));
if ($email === null) json_koniec(['ok' => false, 'kod' => 'kod'], 400);

// údaje o zdraví ukladáme len s výslovným súhlasom (čl. 9 ods. 2 písm. a GDPR)
$suhlasZdravie = ($_POST['suhlas_zdravie'] ?? '') === 'ano';
if (!empty($_POST['dovody']) && !$suhlasZdravie) json_koniec(['ok' => false, 'kod' => 'suhlas'], 422);

$texty = [];
foreach ((array)($_POST['dovody'] ?? []) as $d) {
    $d = (string)$d;
    if (isset(SE_DOVODY[$d])) $texty[] = SE_DOVODY[$d];
}
$polia = $texty ? [SE_POLE_DOVODY => implode('; ', array_unique($texty)) . ' [súhlas ' . date('Y-m-d') . ', v1]'] : [];
$zoznamy = (($_POST['novinky'] ?? '') === 'ano') ? [SE_NOVINKY] : [];

json_koniec(['ok' => se_pridaj($email, $zoznamy, $polia)]);
