<?php
declare(strict_types=1);
defined('MAT_ROOT') || exit;
require_once MAT_ROOT.'/app/CatalogoPublico.php';
$versao = $_GET['versao'] ?? 'B';
if (!is_string($versao) || !isset(CatalogoPublico::VERSOES[$versao])) {
    echo '<p role="alert">Selecione a versão A ou B.</p>';
    return;
}
try {
    $catalogo = CatalogoPublico::abrir($versao);
} catch (Throwable $erro) {
    echo '<p role="alert">Não foi possível ler a exportação. Confira os manifestos e mantenha a pasta reproducao ao lado de MAT_Refinado_0_1.</p>';
    return;
}
$busca = is_string($_GET['q'] ?? null) ? trim($_GET['q']) : '';
$elegiveis = ($_GET['elegiveis'] ?? '') === '1';
$pagina = max(1, (int)filter_var($_GET['p'] ?? 1, FILTER_VALIDATE_INT));
$itens = [];
foreach ($catalogo['candidatos'] as $item) {
    $id = $item['id_extracao'];
    $ponto = $catalogo['pontos'][$id] ?? null;
    if ($elegiveis && $ponto === null) continue;
    $texto = $id.' '.$item['titulo_proposto'].' '.($ponto['year'] ?? '');
    if ($busca !== '' && !(function_exists('mb_stripos')
        ? mb_stripos($texto, $busca, 0, 'UTF-8') !== false
        : stripos($texto, $busca) !== false)) continue;
    $itens[] = $item;
}
$paginas = max(1, (int)ceil(count($itens) / 25));
$pagina = min($pagina, $paginas);
$urlPagina = static fn(int $n): string => mat_url('catalogo', [
    'versao'=>$versao,'q'=>$busca,'elegiveis'=>(int)$elegiveis,'p'=>$n
]);
?>
<section class="cat-publico">
  <div class="section-overline">ÍNDICE TÊMPORIS · SOMENTE LEITURA</div>
  <h1><?=h(CatalogoPublico::VERSOES[$versao])?></h1>
  <p>Esta consulta usa os arquivos públicos locais. Os filtros mudam a lista e mantêm os totais da versão.</p>
  <dl class="cat-resumo">
    <div><dt>Candidatos</dt><dd><?=count($catalogo['candidatos'])?></dd></div>
    <div><dt>Elegíveis</dt><dd><?=count($catalogo['pontos'])?></dd></div>
    <div><dt>K(2026) · impacto quadrático</dt><dd><?=number_format($catalogo['indice'], 2, ',', '.')?></dd></div>
  </dl>
  <form method="get">
    <input type="hidden" name="page" value="catalogo">
    <label>Versão<select name="versao">
    <?php foreach (CatalogoPublico::VERSOES as $chave=>$rotulo): ?>
      <option value="<?=$chave?>" <?=$chave===$versao?'selected':''?>><?=h($rotulo)?></option>
    <?php endforeach; ?>
    </select></label>
    <label>Título, ID ou ano do índice<input type="search" name="q" value="<?=h($busca)?>"></label>
    <label><input type="checkbox" name="elegiveis" value="1" <?=$elegiveis?'checked':''?>> Só elegíveis</label>
    <button type="submit" class="btn btn-dark">Consultar</button>
  </form>
  <p><?=count($itens)?> <?=count($itens)===1?'registro':'registros'?> na seleção
    <?php if ($itens): ?> · Abra um título para consultar as onze notas.<?php else: ?> · Experimente outro termo.<?php endif; ?></p>
  <?php foreach (array_slice($itens, ($pagina-1)*25, 25) as $item):
      $id = $item['id_extracao'];
      $ponto = $catalogo['pontos'][$id] ?? null; ?>
    <details>
      <summary><small><?=h($id)?> · <?=$ponto===null?'Fora do cálculo':h((string)$ponto['year']).' · Elegível'?></small>
        <?=h((string)$item['titulo_proposto'])?></summary>
      <?php if ($ponto!==null): ?>
        <p>Peso quadrático <?=number_format($ponto['pesos']['quadratica'], 6, ',', '.')?>
          · Notas provisórias <?=$ponto['provisorio']?'sim':'não'?>
          · Alerta de evidência insuficiente <?=$ponto['sem_evidencia']?'sim':'não'?></p>
      <?php endif; ?>
      <dl class="cat-notas">
      <?php foreach (CuradoriaRodadas::CRITERIOS as $codigo=>$nome): ?>
        <div><dt><?=h($nome)?></dt><dd><?=h((string)($catalogo['criterios'][$id][$codigo]['nota'] ?? 'Sem nota'))?></dd></div>
      <?php endforeach; ?>
      </dl>
    </details>
  <?php endforeach; ?>
  <nav aria-label="Páginas do catálogo">
    <?php if ($pagina>1): ?><a href="<?=h($urlPagina($pagina-1))?>">← Anterior</a><?php endif; ?>
    <span>Página <?=$pagina?> de <?=$paginas?></span>
    <?php if ($pagina<$paginas): ?><a href="<?=h($urlPagina($pagina+1))?>">Próxima →</a><?php endif; ?>
  </nav>
</section>
