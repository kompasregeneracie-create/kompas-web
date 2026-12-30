<?php
/*
 * Prihlásenie na novinky (pás Newsletter na úvodnej stránke SK/CZ/EN a pri článkoch) → SmartEmailing.
 *   každý prihlásený → zoznam 147 „Kompas - Súhlas s novinkami“
 * Prístup k API: gabor-qa/se-config.php (leží len na hostingu).
 */
declare(strict_types=1);
const ZOZNAM = 147;
const API_URL = 'https://app.smartemailing.cz/api/v3/import';
const LIMIT_POCET = 6;
const LIMIT_OKNO = 600;
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');
$chceJs = stripos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false;
function navrat(): string {   // späť na stránku, z ktorej formulár prišiel, len v rámci webu
    $c = parse_url((string)($_SERVER['HTTP_REFERER'] ?? ''), PHP_URL_PATH);
    return is_string($c) && preg_match('~^/(cz/|en/|clanky/([a-z0-9-]+/)?)?$~', $c) ? $c : '/';
}
function koniec(bool $ok, string $kod, int $http = 200): void {
    global $chceJs;
    if ($chceJs) {
        http_response_code($http);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'kod' => $kod]);
    } else {
        header('Location: ' . navrat() . '?novinky=' . ($ok ? 'ok' : $kod) . '#newsletter', true, 303);
    }
    exit;
}
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { header('Location: /#newsletter', true, 303); exit; }
if (trim((string)($_POST['web'] ?? '')) !== '') koniec(true, 'ok');   // pasca na roboty
$email = trim((string)($_POST['email'] ?? ''));
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || strlen($email) > 200) koniec(false, 'email', 422);
$subor = sys_get_temp_dir() . '/kompas-nov-' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . 'kompas');
$teraz = time();
$pokusy = is_file($subor) ? array_filter(array_map('intval', explode(',', (string)@file_get_contents($subor))), fn($t) => $t > $teraz - LIMIT_OKNO) : [];
if (count($pokusy) >= LIMIT_POCET) koniec(false, 'limit', 429);
$pokusy[] = $teraz;
@file_put_contents($subor, implode(',', $pokusy), LOCK_EX);
$cfg = __DIR__ . '/../gabor-qa/se-config.php';
$n = is_file($cfg) ? require $cfg : null;
if (!is_array($n) || empty($n['email']) || empty($n['api_kluc'])) { error_log('[kompas novinky] chýba se-config.php'); koniec(false, 'server', 500); }
$zoznamy = [['id' => ZOZNAM, 'status' => 'confirmed']];
$telo = json_encode(['settings' => ['update' => true, 'skip_invalid_emails' => false],
    'data' => [['emailaddress' => $email, 'contactlists' => $zoznamy]]], JSON_UNESCAPED_UNICODE);
$ch = curl_init($n['api_url'] ?? API_URL);
curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => $telo, CURLOPT_USERPWD => $n['email'] . ':' . trim((string)$n['api_kluc']),
    CURLOPT_HTTPHEADER => ['Content-Type: application/json'], CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 20]);
$odp = curl_exec($ch); $stav = (int)curl_getinfo($ch, CURLINFO_HTTP_CODE); $chyba = curl_error($ch); curl_close($ch);
if ($stav === 200 || $stav === 201) koniec(true, 'ok');
$j = is_string($odp) ? json_decode($odp, true) : null;
error_log('[kompas novinky] SmartEmailing ' . $stav . ' ' . $chyba . ' ' . (is_array($j) ? (string)($j['message'] ?? '') : ''));
koniec(false, $stav === 422 ? 'email' : 'server', 502);
