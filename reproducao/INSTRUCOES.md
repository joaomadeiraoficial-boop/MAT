# Reprodução — instruções

Esta pasta guarda os dois conjuntos de dados usados para reproduzir o índice e
os experimentos. Os arquivos são **somente leitura**: não substituem o MySQL e
não alteram a curadoria.

## 1. Arquivos

| Arquivo | Conteúdo | Tamanho | SHA-256 |
| --- | --- | --- | --- |
| [`base_A.json`](base_A.json) | Snapshot de **07/11/2026**: 800 candidatos, 8.800 critérios | 1,32 MiB | `47fa301738ae5d43569286e6da7af7eaee1bbe34f8c22144dcffb8d87690843b` |
| [`catalogo_ampliado.json`](catalogo_ampliado.json) | Catálogo de trabalho exportado do MySQL: 1.538 candidatos, 16.918 critérios, 2.924 fontes, 166 rodadas | 9,74 MiB | `bdf022c32a0b439f103363bbec6cec50345a0dd08ebdf847cb3fb2125f9fe992` |

### Base A

É o snapshot histórico distribuído com o site em
`MAT_Refinado_0_1/instalacao/temporis_final_snapshot.json` (cópia idêntica,
mesmo SHA-256). Contém 800 candidatos, dos quais **667 são elegíveis** para o
cálculo. É a base usada por `tests/test_previsoes_50_anos_snapshot.php` e pelos
números de 07/11/2026 (5,92% · 6,08% · 0,19%; WAPE 31,13%).

Campos: `_meta`, `candidatos` e `criterios`. As notas são **preliminares e não
homologadas**, como declara o próprio `_meta`.

### Catálogo ampliado

Retrato do banco `mat_temporis_curadoria` na data de exportação. Contém os
campos necessários ao cálculo — datas, estados de revisão, as 11 notas e suas
justificativas — e a identificação das fontes. Textos operacionais longos
(`analise_historica_json`, `pendencias_json`, `duplicatas_json`,
`observacao_metodologica`, `evidencias_json`, `fontes_ids_json`, `o_que_falta`)
foram **omitidos** para reduzir o tamanho; a auditoria completa exige o banco.

Contagens no momento da exportação:

- candidatos: **1.538**;
- elegíveis: **1.292**;
- aprovados: **1.140**;
- provisórios: **556**;
- com evidência insuficiente: **265**;
- homologados: **0**;
- critérios: **16.918**;
- fontes: **2.924**;
- rodadas: **166**.

> `APROVADO` é status administrativo da curadoria e **não** significa
> homologação. No momento da exportação, nenhum candidato estava homologado.

### Correção de 13/12/2026

A exportação pública original perdeu o indicador de provisoriedade
(`notas_provisorias = 0`). A revisão recuperou `provisorio` e
`evidencia_insuficiente` **por identificador** de uma exportação histórica
privada de 12/12/2026, sem inferi-los das notas nem incluir textos livres. O
JSON preserva o esquema histórico e o campo `homologado`. A revisão acrescentou os booleanos
`provisorio`, `evidencia_insuficiente`, `aprovado` e `elegivel`,
além dos metadados da correção.

O estado anterior está documentado em
[`../experimentos/revisao_complementar/resultados/json_publico.csv`](../experimentos/revisao_complementar/resultados/json_publico.csv);
a validação, em
[`../experimentos/revisao_complementar/resultados/validacao_exportacao.csv`](../experimentos/revisao_complementar/resultados/validacao_exportacao.csv).
O esquema completo dos campos está em
[`ESQUEMA_DADOS.md`](ESQUEMA_DADOS.md). A correção não altera `K(t)` calculado
com todos os elegíveis, pois o peso vigente não depende desses booleanos.

A visão geral, a estrutura, os scripts e os comandos de execução do pacote
público estão em
[`../experimentos/revisao_complementar/README.md`](../experimentos/revisao_complementar/README.md).

## 2. Executar com as entradas públicas

Parta de um clone limpo do repositório na revisão citada. Registre `git rev-parse HEAD` e execute os comandos na raiz. Use Python 3.12 ou superior com NumPy e PHP CLI 8.2. Para repetir o ambiente conferido, use Python 3.12.16 e NumPy 2.3.5. A instalação pode usar a rede. Depois de instalar as dependências, as rotinas funcionam localmente.

```sh
python -m pip install -r experimentos/revisao_complementar/requirements.txt
python experimentos/revisao_complementar/scripts/manifesto.py --publicacao
python experimentos/revisao_complementar/executar.py
python experimentos/revisao_complementar/scripts/conferencia_final.py
php MAT_Refinado_0_1/tests/test_previsoes_50_anos_snapshot.php
```

O primeiro teste lê os manifestos sem os recriar. A rotina principal confere os pesos, estados, séries, previsões, blocos, cobertura e os sete episódios. A conferência final executa o motor PHP com os dois JSON e compara os indicadores de cada elegível com a versão reduzida. Em seguida, verifica o WAPE e K(2026) com e sem os provisórios. O teste PHP isolado confere o snapshot de A.

As saídas locais ficam em `experimentos/revisao_complementar/reexecucao/`. Consulte `validacao_exportacao.csv`, `ponderacoes.csv`, `modelos.csv` e `verificacao_resumo.csv`. Os novos `indicadores_A.csv` e `indicadores_B.csv` preservam as marcas por ID para todos os candidatos. Filtre `elegivel=True` antes de contar os grupos de curadoria. Os arquivos de referência em `resultados/` permanecem intactos.

## 3. Preservar os indicadores

O motor lê os booleanos `provisorio` e `evidencia_insuficiente` presentes na exportação. Quando não existem, usa as situações dos critérios, a marca `nota_minima_operacional` da análise histórica e o alerta `SEM_EVIDENCIA` na justificativa. A exportação de A continua idêntica ao snapshot histórico. Em B os booleanos foram conferidos por identificador. Uma nova exportação de curadoria deve transportar os indicadores antes de suprimir textos privados. Não inferir a condição da nota 1.

As cópias públicas omitem transcrições e nomes operacionais. Preservam ano, onze notas, aprovação, elegibilidade e homologação. A restauração dos bancos é opcional e segue o [guia de instalação isolada](../MAT_Refinado_0_1/instalacao/banco/LEIA-ME.md). O [esquema](ESQUEMA_DADOS.md) descreve as colunas e a [proveniência](../experimentos/revisao_complementar/dados/PROVENIENCIA.json) registra as fontes.

Os [utilitários de triagem](../metodologia/experimentos/scripts/README.md) também leem o dump compactado de B sem banco ativo. A fila auxiliar resultante abrange 1.538 candidatos. A triagem de 750 foi preservada como registro histórico.

## 4. Escopo

O [relatório da reprodução](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md) separa as reexecuções dos resultados arquivados. Consulte as [etapas do mesmo catálogo](VERSOES_DO_CATALOGO.md), o [histórico de versões](VERSOES.md) e a [síntese científica](../documentacao/REVISAO_CIENTIFICA.md). A consulta de acervos e os juízos de seleção e pontuação não são repetidos pelo programa.

## 5. Aplicação a um catálogo próprio

Os comandos da seção 2 reproduzem as versões publicadas de A e B. Para investigar outro catálogo, mantenha entradas e saídas em uma área separada, identifique a versão, as fontes e o ano de corte e preserve os arquivos e manifestos oficiais.

1. **Preparar o JSON.** Siga o [esquema de dados](ESQUEMA_DADOS.md). Em `candidatos`, informe `id_extracao` único, `titulo_proposto`, `categoria`, `ano_original`, `ano_validado`, `estado_revisao_humana` e `homologado` (0 ou 1). Use `null` para anos desconhecidos. Preserve os indicadores `provisorio` e `evidencia_insuficiente` quando apurados. Registre a aprovação separadamente da homologação.
2. **Vincular as avaliações.** Em `criterios`, use `id_extracao`, `codigo`, `nota`, `situacao` e `justificativa`. Registre uma linha por candidato e por [rubrica](../metodologia/RUBRICAS.md). Use notas inteiras de 1 a 3 ou `null` com motivo quando faltar fundamento. Antes do cálculo, confira se cada ID remete a um único candidato, se os onze códigos são distintos por candidato e se os indicadores correspondem às decisões de curadoria.
3. **Conferir datas e elegibilidade.** Use anos negativos para a.C. e exclua o ano zero. O [módulo de datação](../MAT_Refinado_0_1/app/CuradoriaDatacao.php) prioriza o ano validado, depois o intervalo documentado em `analise_historica_json` (`datacao_intervalar`) e, por fim, o ano original. A [coorte ampla](../metodologia/CRITERIOS_DE_ACEITACAO.md) exclui, nessa ordem, rejeitados, fichas sem as onze notas válidas, fichas sem ano calculável e eventos posteriores ao corte. Registre as exclusões por motivo.
4. **Calcular e conferir.** Use [`recalcular.php`](../experimentos/revisao_complementar/scripts/recalcular.php) como referência para agrupar os critérios por ID e código e passar candidatos, critérios e ano de corte a `TemporisFinal::processar`. Para os elegíveis, use os pesos da série `quadratica` e acumule-os por ano conforme as [fórmulas vigentes](../metodologia/FORMULAS.md). Confira as contagens, alguns pesos individuais e o acumulado final contra a soma dos pesos.
5. **Adaptar as rotinas em cópia separada.** `recalcular.php` e [`conferencia_final.py`](../experimentos/revisao_complementar/scripts/conferencia_final.py) leem nomes fixos de A e B. [`comum.py`](../experimentos/revisao_complementar/scripts/comum.py) espera JSONs reduzidos e contagens específicas. Para usar essas rotinas, ajuste caminhos, identificadores, cortes e valores de controle à nova versão. Gere os dados reduzidos correspondentes e defina verificações próprias. Os resultados de A e B só servem de referência para as respectivas entradas.

O cálculo dispensa IA. Para usá-la na curadoria, siga o [guia de configuração](../MAT_Refinado_0_1/README.md) com suas próprias contas e chaves, mantidas fora do Git. Cada pesquisador assume os custos de uso e deve preservar as entradas privadas.
