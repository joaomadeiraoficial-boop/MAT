<?php
declare(strict_types=1);
/**
 * Casos sintéticos do motor público do Índice Têmporis.
 *
 * Uso: php scripts/testes.php
 *
 * O motor é lido de MAT_ROOT/MAT_Refinado_0_1/app/TemporisFinal.php ou do
 * caminho indicado em TEMPORIS_ENGINE. Nenhum banco é acessado.
 */
if (PHP_SAPI !== 'cli') {
    exit(1);
}

$root = getenv('MAT_ROOT');
if ($root === false || $root === '') {
    $root = dirname(__DIR__, 3); // raiz do repositório
}
$engine = getenv('TEMPORIS_ENGINE');
if ($engine === false || $engine === '') {
    $engine = rtrim($root, '/\\') . '/MAT_Refinado_0_1/app/TemporisFinal.php';
}
if (!is_file($engine)) {
    fwrite(STDERR, "Motor PHP não encontrado: {$engine}\n");
    fwrite(STDERR, "Defina MAT_ROOT (raiz do repositório) ou TEMPORIS_ENGINE (arquivo).\n");
    exit(2);
}
require_once $engine;

$cod = explode(' ', 'impacto_difusao impacto_magnitude impacto_alcance impacto_persistencia '
    . 'conf_rastreabilidade conf_independencia conf_datacao conf_consistencia '
    . 'fund_pervasividade fund_aprimoramento fund_complementaridade');

$c = [];
$r = [];
foreach ([
    array_fill(0, 11, 1),
    array_fill(0, 11, 2),
    array_fill(0, 11, 3),
    [2, 2, 2, 2, 2, 2, 2, 3, 2, 2, 2],
    array_fill(0, 11, 2),
    array_fill(0, 11, 2),
    array_fill(0, 11, 2),
    array_fill(0, 11, 2),
] as $i => $ns) {
    $id = 'T' . $i;
    $c[] = [
        'id_extracao' => $id,
        'titulo_proposto' => 'sintético',
        'ano_original' => $i === 4 ? null : ($i === 7 ? 2027 : 1700),
        'ano_validado' => null,
        'estado_revisao_humana' => $i === 5 ? 'REJEITADO' : 'NAO_REVISADO',
        'categoria' => 'teste',
        'homologado' => 0,
        'analise_historica_json' => '{}',
    ];
    foreach ($ns as $j => $v) {
        if ($j !== 0 || $i !== 6) {
            $r[$id][$cod[$j]] = ['nota' => $v, 'situacao' => 'AVALIADO'];
        }
    }
}

$a = TemporisFinal::processar($c, $r, 2026);
$z = ['audit' => $a['audit']];
foreach ($a['pontos'] as $ponto) {
    $z[$ponto['id']] = [$ponto['I'], $ponto['C'], $ponto['F'], $ponto['pesos']['quadratica']];
}

function serie(array $valores): array
{
    $pontos = [];
    foreach ($valores as [$ano, $peso]) {
        $pontos[] = ['year' => $ano, 'pesos' => ['quadratica' => $peso]];
    }
    return TemporisFinal::linha($pontos, 'quadratica');
}

$w = [[1700, 0.4], [1700, 0.7], [1750, 0.2], [1800, 0.9]];
$linha = serie($w);
foreach ([1699, 1700, 1749, 1750, 1800] as $ano) {
    $z['k' . $ano] = TemporisFinal::k($linha, $ano);
}
$z['invertida'] = TemporisFinal::k(serie(array_reverse($w)), 1800);
$z['precisao'] = TemporisFinal::k(serie(array_fill(0, 10000, [1900, 0.0001])), 1900);
$z['sem_hist'] = TemporisFinal::projetar($linha, 1600, 50, 'exponencial50');
$z['parcial'] = TemporisFinal::projetar(serie([[1650, 1], [1700, 1]]), 1700, 50, 'linear50');
$z['plano'] = TemporisFinal::validar(serie([[1500, 1]]), 'sem_avanco', 50);
$z['misto'] = TemporisFinal::validar(serie([[1500, 1], [1699, 1], [1760, 1]]), 'linear50', 50, 1775);
$z['vazio'] = TemporisFinal::validar(serie([]), 'linear50', 50);

foreach (['logistico', 'gompertz', 'impeto'] as $modelo) {
    $z['curta_' . $modelo] = TemporisFinal::projetar(serie([[1500, 1]]), 1700, 50, $modelo);
}
foreach ([0, 201] as $h) {
    try {
        TemporisFinal::projetar($linha, 1800, $h, 'linear50');
        $z['h' . $h] = false;
    } catch (InvalidArgumentException $e) {
        $z['h' . $h] = true;
    }
}

echo json_encode($z, JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE);
