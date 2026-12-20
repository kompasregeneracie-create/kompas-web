<?php
/*
 * Záujem o januárové Kruhy a spoločné pozeranie záznamu (Gabor Maté: Porozumieť ADHD) → SmartEmailing.
 * Formulár je na stránke so záznamom /gabor-qa/nazivo/ (aj CZ), sekcia #januar. Termín posielame e-mailom.
 *   každý prihlásený → zoznam 206 „Gabor ADHD – Kruhy január 2027“
 * Prístup k API: se-config.php v tomto priečinku (leží len na hostingu).
 */
declare(strict_types=1);
const ZOZNAM = 206;
const API_URL = 'https://app.smartemailing.cz/api/v3/import';
const LIMIT_POCET = 6;
const LIMIT_OKNO = 600;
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
        header('Location: ' . (($_POST['jazyk'] ?? '') === 'cs' ? '/cz' : '') . '/gabor-qa/nazivo/?kruhy=' . ($ok ? 'ok' : $kod) . '#januar', true, 303);
    }
    exit;
}
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Location: /gabor-qa/nazivo/#januar', true, 303); exit; }
if (trim((string)($_POST['web'] ?? '')) !== '') koniec(true, 'ok');   // pasca na roboty
$meno = trim(preg_replace('/\s+/u', ' ', (string)($_POST['meno'] ?? '')) ?? '');
$email = trim((string)($_POST['email'] ?? ''));
$jazyk = ($_POST['jazyk'] ?? '') === 'cs' ? 'cs_CZ' : 'sk_SK';
if ($meno === '' || mb_strlen($meno) > 120) koniec(false, 'meno', 422);
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 200) koniec(false, 'email', 422);
$subor = sys_get_temp_dir() . '/kompas-eko-' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'kompas');
$teraz = time();
$pokusy = is_file($subor) ? array_filter(array_map('intval', explode(',', (string)@file_get_contents($subor))), fn($t) => $t > $teraz - LIMIT_OKNO) : [];
if (count($pokusy) >= LIMIT_POCET) koniec(false, 'limit', 429);
$pokusy[] = $teraz;
@file_put_contents($subor, implode(',', $pokusy), LOCK_EX);
$cfg = __DIR__ . '/se-config.php';
$n = is_file($cfg) ? require $cfg : null;
if (!is_array($n) || empty($n['email']) || empty($n['api_kluc'])) { error_log('[kompas kruhy januar] chýba se-config.php'); koniec(false, 'server', 500); }
$zoznamy = [['id' => ZOZNAM, 'status' => 'confirmed']];
$telo = json_encode(['settings' => ['update' => true, 'skip_invalid_emails' => false],
    'data' => [['emailaddress' => $email, 'name' => $meno, 'language' => $jazyk, 'contactlists' => $zoznamy]]], JSON_UNESCAPED_UNICODE);
$ch = curl_init($n['api_url'] ?? API_URL);
curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => $telo, CURLOPT_USERPWD => $n['email'] . ':' . trim((string)$n['api_kluc']),
    CURLOPT_HTTPHEADER => ['Content-Type: application/json'], CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 20]);
$odp = curl_exec($ch); $stav = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); $chyba = curl_error($ch); curl_close($ch);
if ($stav === 200 || $stav === 201) koniec(true, 'ok');
$j = is_string($odp) ? json_decode($odp, true) : null;
error_log('[kompas kruhy januar] SmartEmailing ' . $stav . ' ' . $chyba . ' ' . (is_array($j) ? (string)($j['message'] ?? '') : ''));
koniec(false, $stav === 422 ? 'email' : 'server', 502);
