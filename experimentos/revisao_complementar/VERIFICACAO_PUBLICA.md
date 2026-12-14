# Verificação pública do Índice Têmporis

**13 de dezembro de 2026 · código e dados de reprodução**

A versão de referência para esta correção é [cc68059](https://github.com/joaomadeiraoficial-boop/MAT/commit/cc68059c1b6a998f29a16a88313c53971f9945e8). A rotina daquela versão já produzia os resultados corretos em Python. O PHP ainda lia zero provisórios em B ao processar diretamente o JSON. A presente revisão corrige a leitura no motor e testa os identificadores nas duas implementações. Para identificar exatamente a distribuição testada, confira os manifestos abaixo e registre o hash de `git rev-parse HEAD` do clone utilizado.

## Como repetir

Windows 11, Python 3.12.16, NumPy 2.3.5 e PHP CLI 8.2.12. O [roteiro de reprodução](../../reproducao/INSTRUCOES.md) indica a instalação. A partir da raiz do clone, use os comandos abaixo sem banco ativo, fontes privadas ou chamadas de IA.

```sh
python -X utf8 -B experimentos/revisao_complementar/scripts/manifesto.py --publicacao
python -X utf8 -B experimentos/revisao_complementar/executar.py
python -X utf8 -B experimentos/revisao_complementar/scripts/conferencia_final.py
php MAT_Refinado_0_1/tests/test_previsoes_50_anos_snapshot.php
```

Os comandos concluíram com código 0. A suíte completa obtém **178 controles e zero falhas** no clone com os quatro dumps. A conferência dos hashes dos bancos é adicional à leitura dos JSON. Os testes numéricos não importam os bancos. Os arquivos de execução ficam em `reexecucao/`. Nenhum desses comandos altera os manifestos ou as tabelas de referência.

O [manifesto da distribuição](../../MANIFESTO_PUBLICACAO_SHA256.txt) cobre os caminhos científicos e de instalação indicados. O [manifesto interno](MANIFESTO_SHA256.txt) cobre esta pasta, excluindo a si mesmo e as saídas temporárias. As [adições documentais](../../MANIFESTO_ADICOES_SHA256.txt) têm lista própria. Os hashes de execuções antigas em [verificação anterior](VERIFICACAO_PUBLICA_ANTERIOR.md) são históricos.

## Entradas e SHA-256

| Caminho | SHA-256 |
|---|---|
| reproducao/base_A.json | 47fa301738ae5d43569286e6da7af7eaee1bbe34f8c22144dcffb8d87690843b |
| reproducao/catalogo_ampliado.json | bdf022c32a0b439f103363bbec6cec50345a0dd08ebdf847cb3fb2125f9fe992 |
| MAT_Refinado_0_1/app/TemporisFinal.php | 2425b6793d8753cf6b5ee8e266bcc1a566aeaf6d49df822d93681bdd078ab369 |
| MAT_Refinado_0_1/app/CuradoriaDatacao.php | 83547fff873a0167a08053189a779506590bd60178994e9414f05d59c08a289d |
| MAT_Refinado_0_1/app/CuradoriaRodadas.php | 3ceecb11fe5db9ec737cfb10db2f352581efa5acebbb7c80a682fd6cdab0a921 |
| experimentos/revisao_complementar/dados/base_a.json | 75b96a9bb34477cc23ab46ed45a40aa1580bdb139639035e532349a7cb0172a9 |
| experimentos/revisao_complementar/dados/base_b.json | fd01c085dff04b7330eba49493599c709d77d086d66e4a5f465050f7c3d0f02f |
| experimentos/revisao_complementar/dados/PROVENIENCIA.json | 4e7603ebd0b4178447193918a51600ebf9b2c5e3c8b88be6aaac59d8f75dfd4b |
| experimentos/revisao_complementar/resultados/ponderacoes.csv | 8329908f1e5b0746a126b7d53bea2c3d6a04c3ab821439ba995ba912779e83cc |

## Resultados

A e B são etapas do mesmo catálogo. A conserva os ensaios iniciais. B é a análise principal. As taxas usam intervalos abertos à esquerda e fechados à direita. O WAPE abaixo agrega os erros absolutos dos incrementos em 12 cortes do exponencial com janela e horizonte de 50 anos.

| Medida | A · 07/11/2026 | B · 12/12/2026 |
|---|---:|---:|
| Candidatos | 800 | 1.538 |
| Elegíveis | 667 | 1.292 |
| Aprovados entre elegíveis | 543 | 1.140 |
| Provisórios entre elegíveis | 556 | 556 |
| Alertas de insuficiência, todos provisórios | 265 | 265 |
| Homologados | 0 | 0 |
| K(2026) | 155,48620659722224 | 459,46280381944445 |
| WAPE integral (%) | 31,127126462777607 | 29,157179340728188 |
| Elegíveis sem provisórios | 111 | 736 |
| K(2026) sem provisórios | 101,54917824074073 | 405,525775462963 |
| WAPE sem provisórios (%) | 45,421119819868245 | 32,77597077047715 |
| Sem registros com alerta | 402 | 1.027 |

**Indicadores.** A leitura em PHP usa os booleanos da exportação quando presentes. Nos registros sem campo explícito, o motor conserva a interpretação da situação do critério e da análise histórica. Não usa o valor da nota como substituto do indicador. A comparação por ID abrange as duas versões e o teste confere K e WAPE nos dois recortes. As saídas `indicadores_A.csv` e `indicadores_B.csv` incluem os candidatos com seus estados, permitindo filtrar os elegíveis.

**Bancos.** As quatro [cópias sanitizadas](../../MAT_Refinado_0_1/instalacao/banco/LEIA-ME.md) foram carregadas em áreas descartáveis no MariaDB 10.4.32 sem rede. Houve 44 tabelas, duas visões consultadas e zero divergências de notas, datas ou dos dois indicadores entre os elegíveis das cópias de curadoria e as entradas reduzidas.

**Ampliação e ponderações.** Os 800 identificadores comuns conservam datas, notas, pesos e elegibilidade. Sete aprovações mudaram. Das 738 inclusões, 625 são elegíveis. As 136 de 1901–1950 somam 68,61544560185185 e as 326 de 1951–2000 somam 153,86602719907407. Os pesos médios são 0,5045253353 e 0,4719816785. No contraste entre as taxas, a parcela de quantidade foi +1,8553633 e a de peso médio −0,1503517 ponto por ano. A soma explica a mudança observada de +1,7050116. A explicação é aritmética e condicional à cobertura.

- O confronto com [ponderações](resultados/ponderacoes.csv) abrange 22 ponderações e dois filtros por versão. A tabela consolida n, acumulados, taxas e WAPE 50/50 das saídas anteriores, reavaliados com as mesmas regras. Fixar a persistência em 2 ou removê-la com reescala em B levou K(2026) a 445,25 e 431,11.
- Os 11 modelos, duas séries, quatro horizontes e duas versões geraram 176 agregados. Houve 2.109 previsões válidas de 2.112 combinações. O ímpeto excedeu o limite de integração em B no horizonte de 100 anos nos cortes de 1850 e 1875 da série ponderada e de 1900 da contagem. São ausências, não zeros. Conferiram-se 104 ajustes de saturação.
- A rotina adicional executou o motor PHP e comparou seus incrementos aos do Python e ao registro do PHP. Maior diferença absoluta nas previsões de 6,481 × 10⁻¹² ou menos. A tolerância absoluta foi 10⁻⁸ para previsões e agregados, 10⁻¹² para pesos e testes sintéticos. Usaram-se os números antes do arredondamento.
- Foram reexecutados 34 testes públicos. As 69 verificações arquivadas incluem estes 34, outras 34 do motor local e uma da ponte APE. No histórico sintético com dois pesos unitários em 1650 e 1700, corte 1700 e horizonte 50, o linear de 50 anos prevê nível 3 no motor público. O local recusa a previsão por histórico parcial. A concordância nos cortes examinados não implica equivalência para todas as entradas.
- Em 1.053 cortes comuns e 88 agregados, a previsão de contagem foi convertida pelo peso médio até cada corte. No exponencial 50/50, o WAPE convertido foi 36,80% e 46,80%, respectivamente.
- Reproduziram-se as 30.000 linhas de blocos circulares, 5.000 por versão e comprimento, com sorteios pareados entre versões. Para comprimentos 2, 5 e 10, as sementes foram 20261215, 20261218 e 20261223. Com cinco anos, os percentis de 2,5% e 97,5% do contraste foram [−0,36, 0,18] e [1,14, 2,14]. São faixas condicionais.

## O que depende de entradas adicionais

- A [cobertura](../../documentacao/COBERTURA.md) usa contagens por página e 58 totais anuais do USPTO já arquivados. A [triangulação](../../documentacao/TRIANGULACAO.md) recalcula o cenário de quatro omissões dirigido pelos registros públicos. Consultar novamente as fontes e julgar a concordância documental são etapas distintas.
- A retirada hipotética de 16 registros em B fica disponível em agregado, com 1.276 elegíveis, K(2026) de 455,16 e WAPE de 30,13%. A seleção exata exige uma lista privada. Nenhum registro foi eliminado do catálogo.
- As 2.000 reamostragens individuais e as 200 perturbações por versão são registros de análises anteriores. A rotina atual reproduz os blocos temporais. Não há reconstrução da curadoria por IA, geração automática de todas as figuras ou homologação por especialistas.
- O script `scripts/reproduzir_commit.php` é um controle histórico exclusivo de [a49e483](https://github.com/joaomadeiraoficial-boop/MAT/commit/a49e48321cb3eae9feee4cbc3e8b4c5112f9192b). Ele exige os bytes daquela revisão e deve recusar os arquivos desta distribuição. A verificação atual usa `scripts/conferencia_final.py`.
