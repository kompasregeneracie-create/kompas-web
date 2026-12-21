<?php
/* „Už som sa registroval/a“: overí e-mail voči registráciám a pustí človeka na záznam (cookie). */
declare(strict_types=1);
require __DIR__ . '/brana.php';

header('Cache-Control: no-store');
$kam = (string)($_POST['kam'] ?? '/gabor-qa/nazivo/');
// len naše adresy záznamu, inak sa nikam nepresmeruje
if (!preg_match('~^/(cz/)?gabor-qa/nazivo/(en/)?$~', $kam)) $kam = '/gabor-qa/nazivo/';
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Location: ' . $kam, true, 303); exit; }
if (trim((string)($_POST['web'] ?? '')) !== '') { header('Location: ' . $kam, true, 303); exit; }   // pasca na roboty
if (!limit_ok('overenie', 12, 600)) { header('Location: ' . $kam . 'index.php?limit=1', true, 303); exit; }

$email = trim((string)($_POST['email'] ?? ''));
if (filter_var($email, FILTER_VALIDATE_EMAIL) && strlen($email) <= 200 && brana_email_je_registrovany($email)) {
    brana_nastav_cookie();
    header('Location: ' . $kam, true, 303);
    exit;
}
header('Location: ' . $kam . 'index.php?nenaslo=1', true, 303);
