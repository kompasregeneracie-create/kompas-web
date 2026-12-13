<?php
/*
 * Čakacia listina na Kruh → SmartEmailing. POST k=osobný kód
 * Pridá už prihláseného človeka do zoznamu 153 (ID v ../../kod.php). Uvoľnené miesta ponúka Michal ručne podľa poradia.
 */
declare(strict_types=1);
require __DIR__ . '/../../kod.php';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') json_koniec(['ok' => false], 405);
if (!limit_ok('kruh-cakacka', 20)) json_koniec(['ok' => false, 'kod' => 'limit'], 429);

$email = precitaj_kod((string)($_POST['k'] ?? ''));
if ($email === null) json_koniec(['ok' => false, 'kod' => 'kod'], 400);

json_koniec(['ok' => se_pridaj($email, [SE_CAKACKA])]);
