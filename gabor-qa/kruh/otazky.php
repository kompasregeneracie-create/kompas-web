<?php
/*
 * Anonymné otázky po potvrdení Kruhu. Neprijíma kód, meno ani e-mail a neukladá IP adresu,
 * len odpovede a dátum. Ukladá sa mimo verejného dosahu (odpovede/ chráni .htaccess).
 *
 * Prehľad pre Sergeja a facilitátorov: otazky.php?prehlad=HESLO  (heslo 'heslo_prehladu' v ../se-config.php)
 */
declare(strict_types=1);
require __DIR__ . '/../kod.php';

const SUBOR = __DIR__ . '/odpovede/anonymne.jsonl';
const MOZNOSTI = [
    'adhd' => 'Mám diagnostikované ADHD alebo sa v jeho prejavoch spoznávam',
    'rodic' => 'Som rodič dieťaťa s ADHD alebo jeho prejavmi',
    'blizky' => 'Som partner/ka alebo iná blízka osoba',
    'odbornik' => 'S témou ADHD sa stretávam v odbornej práci',
    'ine' => 'Iné',
];

if (isset($_GET['prehlad'])) {
    $s = nastavenia();
    $heslo = is_array($s) ? (string)($s['heslo_prehladu'] ?? '') : '';
    header('Content-Type: text/html; charset=utf-8');
    header('X-Robots-Tag: noindex');
    if (strlen($heslo) < 8 || !hash_equals($heslo, (string)$_GET['prehlad'])) { http_response_code(403); exit('Nesprávne heslo.'); }
    $riadky = is_file(SUBOR) ? file(SUBOR, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) : [];
    $pocty = array_fill_keys(array_keys(MOZNOSTI), 0); $texty = [];
    foreach ($riadky as $r) {
        $d = json_decode($r, true); if (!is_array($d)) continue;
        foreach ((array)($d['dovody'] ?? []) as $x) if (isset($pocty[$x])) $pocty[$x]++;
        if (!empty($d['text'])) $texty[] = $d['text'];
    }
    echo '<!doctype html><meta charset="utf-8"><title>Kruhy – anonymné odpovede</title><body style="font-family:sans-serif;max-width:760px;margin:40px auto;line-height:1.5">';
    echo '<h1>Kruhy – anonymné odpovede</h1><p>Spolu odpovedí: ' . count($riadky) . '</p><h2>Ako sa vás téma ADHD týka?</h2><ul>';
    foreach (MOZNOSTI as $k => $t) echo '<li>' . htmlspecialchars($t) . ': <b>' . $pocty[$k] . '</b></li>';
    echo '</ul><h2>Čo je pre vás dôležité, aby ste sa v Kruhu cítili dobre?</h2>';
    foreach ($texty as $t) echo '<p style="border-left:3px solid #8eaa93;padding-left:12px">' . nl2br(htmlspecialchars($t)) . '</p>';
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') json_koniec(['ok' => false], 405);
if (!limit_ok('otazky', 6)) json_koniec(['ok' => false, 'kod' => 'limit'], 429);

$dovody = array_values(array_intersect(array_keys(MOZNOSTI), array_map('strval', (array)($_POST['dovody'] ?? []))));
$text = trim(mb_substr((string)($_POST['text'] ?? ''), 0, 1500));
if (!$dovody && $text === '') json_koniec(['ok' => true]);

if (!is_dir(dirname(SUBOR))) @mkdir(dirname(SUBOR), 0755, true);
$ok = @file_put_contents(SUBOR, json_encode(['datum' => date('Y-m-d'), 'dovody' => $dovody, 'text' => $text], JSON_UNESCAPED_UNICODE) . "\n", FILE_APPEND | LOCK_EX) !== false;
json_koniec(['ok' => $ok]);
