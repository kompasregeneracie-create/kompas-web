<?php
/*
 * „Stačí mi odkaz“ → SmartEmailing. POST k=osobný kód
 * Pridá kontakt do zoznamu „Gabor – len odkaz“ (ID v ../kod.php). Pri posielaní M2–M5 tento zoznam vylúč.
 */
declare(strict_types=1);
require __DIR__ . '/../kod.php';

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') json_koniec(['ok' => false], 405);
if (!limit_ok('len-odkaz', 20)) json_koniec(['ok' => false, 'kod' => 'limit'], 429);

$email = precitaj_kod((string)($_POST['k'] ?? ''));
if ($email === null) json_koniec(['ok' => false, 'kod' => 'kod'], 400);

json_koniec(['ok' => se_pridaj($email, [SE_LEN_ODKAZ])]);
