<?php
declare(strict_types=1);
require_once __DIR__.'/TemporisFinal.php';

/** Consulta local. Os arquivos são fixos e as regras de elegibilidade pertencem ao motor. */
final class CatalogoPublico
{
    public const VERSOES = [
        'B' => 'Catálogo ampliado · 12/12/2026',
        'A' => 'Base A · 07/11/2026',
    ];

    public static function abrir(string $versao): array
    {
        $arquivo = match ($versao) {
            'A' => 'base_A.json',
            'B' => 'catalogo_ampliado.json',
            default => throw new InvalidArgumentException('Versão desconhecida.'),
        };
        $caminho = dirname(__DIR__, 2).'/reproducao/'.$arquivo;
        if (!is_readable($caminho)) {
            throw new RuntimeException('Mantenha a pasta reproducao ao lado de MAT_Refinado_0_1.');
        }
        $base = json_decode(file_get_contents($caminho), true, 512, JSON_THROW_ON_ERROR);
        if (!is_array($base['candidatos'] ?? null) || !is_array($base['criterios'] ?? null)) {
            throw new RuntimeException('Exportação incompleta.');
        }
        $criterios = [];
        foreach ($base['criterios'] as $nota) {
            $criterios[$nota['id_extracao']][$nota['codigo']] = $nota;
        }
        $dados = TemporisFinal::processar($base['candidatos'], $criterios, 2026);
        $linha = TemporisFinal::linha($dados['pontos'], 'quadratica');
        return [
            'candidatos' => $base['candidatos'],
            'criterios' => $criterios,
            'pontos' => array_column($dados['pontos'], null, 'id'),
            'indice' => TemporisFinal::k($linha, 2026),
        ];
    }
}
