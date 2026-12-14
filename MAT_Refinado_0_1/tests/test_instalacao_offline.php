<?php
declare(strict_types=1);
/** Verificação local da instalação. Sem bootstrap, login, serviços de IA ou banco persistente. */
if (PHP_SAPI !== 'cli') { http_response_code(403); exit; }
$root=dirname(__DIR__);
foreach (['MAT_DB_USER','MAT_DB_PASS','MAT_GEMINI_API_KEY','MAT_OPENAI_API_KEY','MAT_OLLAMA_MODEL'] as $nome) {
    putenv($nome);
}
$exigir=static function(bool $ok, string $msg): void {
    if (!$ok) throw new RuntimeException($msg);
};
$config=require $root.'/config.example.php';
$exigir($config['db_user']==='' && $config['db_pass']==='', 'Credenciais no exemplo.');
require_once $root.'/app/CatalogoPublico.php';
require_once $root.'/app/AssistenteCientifico.php';
require_once $root.'/app/TriagemLoteReal.php';
foreach (['A'=>[800,667,155.49], 'B'=>[1538,1292,459.46]] as $versao=>[$total,$n,$indice]) {
    $catalogo=CatalogoPublico::abrir($versao);
    $exigir(count($catalogo['candidatos'])===$total && count($catalogo['pontos'])===$n, 'Contagem inesperada.');
    $exigir(round($catalogo['indice'],2)===$indice, 'Índice inesperado.');
    $exigir(count(array_filter($catalogo['pontos'],static fn($p)=>$p['provisorio']))===556, 'Provisoriedade divergente.');
    $exigir(count(array_filter($catalogo['pontos'],static fn($p)=>$p['sem_evidencia']))===265, 'Alertas divergentes.');
    echo "[OK] $versao · $total candidatos, $n elegíveis. Leitura e índice conferidos.\n";
    unset($catalogo);
}
try {
    CatalogoPublico::abrir('outra');
    throw new RuntimeException('O catálogo aceitou uma versão não publicada.');
} catch (InvalidArgumentException $e) {}
putenv('MAT_OLLAMA_MODEL=modelo-de-teste');
$exigir(AssistenteCientifico::ollamaPayload('','')['model']==='modelo-de-teste','Modelo privado ignorado.');
echo "[OK] Modelo lido do ambiente, sem enviar pedido.\n";

if (extension_loaded('pdo_sqlite')) {
    // Dados de infraestrutura efêmeros, sem notas ou marcos científicos.
    $db=new PDO('sqlite::memory:');
    $db->exec('CREATE TABLE import_lotes(id INTEGER, arquivo_nome TEXT)');
    $db->exec('CREATE TABLE import_itens(id INTEGER, lote_id INTEGER, numero_linha INTEGER,
        titulo TEXT, ano INTEGER, categoria TEXT, descricao TEXT, fonte TEXT, bruto_json TEXT, status TEXT)');
    $db->prepare('INSERT INTO import_lotes VALUES (1, ?), (2, ?)')->execute([TriagemLoteReal::SOURCE_FILE,'local.csv']);
    $db->exec('INSERT INTO import_itens(id,lote_id,numero_linha) VALUES (10,1,1),(20,2,1)');
    $exigir(array_column(TriagemLoteReal::fetch300($db),'id')==[10], 'Seleção histórica alterada.');
    $exigir(array_column(TriagemLoteReal::buscarLote($db,2),'id')==[20], 'Lote privado incorreto.');
    $exigir(TriagemLoteReal::buscarLote($db,3)===[], 'Um lote ausente recebeu os dados de outro.');
    echo "[OK] Lotes independentes em memória.\n";
} else {
    echo "[INFO] Verificação opcional dos lotes omitida sem pdo_sqlite.\n";
}
