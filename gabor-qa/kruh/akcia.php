<?php
/*
 * Kruh → SmartEmailing. POST k=osobný kód, akcia=potvrdit|uvolnit
 *   potvrdit → zoznam „Kruh – potvrdené“ (len so súhlasom s účasťou a s dohodami)
 *   uvolnit  → zoznam „Kruh – uvoľnené“ (miesto ponúkne Michal čakajúcim)
 * Presun medzi zoznamami 120 / 153 robí Michal ručne, ako doteraz.
 */
declare(strict_types=1);
require __DIR__ . '/../kod.php';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') json_koniec(['ok' => false], 405);
if (!limit_ok('kruh', 20)) json_koniec(['ok' => false, 'kod' => 'limit'], 429);

$email = precitaj_kod((string)($_POST['k'] ?? ''));
if ($email === null) json_koniec(['ok' => false, 'kod' => 'kod'], 400);

$akcia = (string)($_POST['akcia'] ?? '');
if ($akcia === 'potvrdit') {
    if (($_POST['ucast'] ?? '') !== 'ano' || ($_POST['dohody'] ?? '') !== 'ano') json_koniec(['ok' => false, 'kod' => 'suhlas'], 422);
    json_koniec(['ok' => se_pridaj($email, [SE_KRUH_POTVRDENE])]);
}
if ($akcia === 'uvolnit') json_koniec(['ok' => se_pridaj($email, [SE_KRUH_UVOLNENE])]);
json_koniec(['ok' => false], 400);
