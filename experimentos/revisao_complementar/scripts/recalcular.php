<?php
declare(strict_types=1);
// Cálculo em memória. Confere o próprio motor nas exportações e no recorte sem provisórios.
if (PHP_SAPI !== 'cli') exit(2);
$root = dirname(__DIR__, 3);
require_once $root.'/MAT_Refinado_0_1/app/TemporisFinal.php';
$out = [];
foreach (['A' => 'base_A', 'B' => 'catalogo_ampliado'] as $b => $file) {
    $x = json_decode(file_get_contents("$root/reproducao/$file.json"), true, 512, JSON_THROW_ON_ERROR);
    $crit = [];
    foreach ($x['criterios'] as $r) $crit[$r['id_extracao']][$r['codigo']] = $r;
    $res = TemporisFinal::processar($x['candidatos'], $crit, 2026);
    $out[$b]['provisorios_motor'] = $res['audit']['notas_provisorias'];
    $out[$b]['n'] = count($res['pontos']);
    $out[$b]['alertas'] = $res['audit']['sem_evidencia'];
    $out[$b]['homologados'] = count(array_filter(array_column($res['pontos'], 'homologado')));
    foreach ($res['pontos'] as $p) {
        $out[$b]['indicadores'][$p['id']] = [$p['provisorio'], $p['sem_evidencia']];
    }
    $sem = TemporisFinal::filtrar($res['pontos'], 'sem_provisorias');
    foreach (['quadratica' => $res['pontos'], 'sem_provisorias' => $sem] as $nome => $pontos) {
        $linha = TemporisFinal::linha($pontos, 'quadratica');
        $teste = TemporisFinal::validar($linha, 'exponencial50', 50);
        $out[$b]['recortes'][$nome] = [
            'n' => count($pontos), 'K2026' => TemporisFinal::k($linha, 2026), 'WAPE' => $teste['wape']
        ];
    }
    foreach (['quadratica','contagem'] as $serie) {
        $pts = $res['pontos'];
        if ($serie === 'contagem') foreach ($pts as $i => $p) $pts[$i]['pesos']['quadratica'] = 1.0;
        $l = TemporisFinal::linha($pts, 'quadratica');
        foreach (array_keys(TemporisFinal::MODELOS) as $modelo) {
            foreach ([10,25,50,100] as $h) {
                $out[$b]['series'][$serie][$modelo][$h] = TemporisFinal::validar($l, $modelo, $h);
            }
        }
    }
}
echo json_encode($out, JSON_THROW_ON_ERROR);
