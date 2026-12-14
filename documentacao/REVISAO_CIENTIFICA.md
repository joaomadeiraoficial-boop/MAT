# Índice Têmporis · revisão científica

O índice acumula contribuições de acontecimentos catalogados. O MAT organiza a curadoria e executa os cálculos. Os recortes de 07/11 e 12/12/2026 são fases do mesmo levantamento. A seleção exploratória de 54 acontecimentos antecedeu a formulação do índice.

## O que os estudos medem e por que divergem

[Theodore Modis (2002)](https://doi.org/10.1016/S0040-1625%2801%2900172-X) usou marcos históricos para estudar a evolução da complexidade. Ao comparar ajustes exponenciais e logísticos, considerou a possibilidade de desaceleração. [Ray Kurzweil (2001)](https://www.writingsbyraykurzweil.com/the-law-of-accelerating-returns) propôs, em seu ensaio sobre retornos acelerados, que o acúmulo de capacidades tecnológicas favorece trajetórias exponenciais.

[Jonathan Huebner (2005)](https://doi.org/10.1016/j.techfore.2005.01.003) investigou uma possível queda da taxa de inovação a partir de acontecimentos científicos e tecnológicos e de patentes dos Estados Unidos. [John Smart (2005)](https://doi.org/10.1016/j.techfore.2005.07.001) questionou a seleção dos acontecimentos, os indicadores de patentes e a conclusão de declínio. Para o MAT, essa divergência torna especialmente relevante examinar como a cobertura do catálogo afeta as taxas.

Gordon Moore (1965) acompanhou o número de componentes em circuitos integrados. [Nagy e colaboradores (2013)](https://doi.org/10.1371/journal.pone.0052669) compararam modelos de evolução dos custos de diferentes tecnologias. [Farmer e Lafond (2016)](https://doi.org/10.1016/j.respol.2015.11.001) investigaram a previsibilidade dessas trajetórias e a incerteza em diferentes horizontes. Um setor pode apresentar ganhos rápidos de desempenho mesmo quando cai a frequência de marcos em um levantamento histórico. As diferenças de objeto, indicador e período limitam a comparação direta e impedem deduzir uma curva universal para o Índice Têmporis.

## Hipótese metodológica e avaliação futura

A hipótese principal é que uma referência historiográfica comum pode reduzir a dependência das convicções individuais ao selecionar acontecimentos. O [protocolo para o TCC II](validacao/PROTOCOLO.md) compara seleções com e sem a obra inicial. Prevê ganhos conjuntos de Jaccard e sustentação documental, com controle de perdas históricas. Uma maior coincidência também pode refletir omissões compartilhadas. A hipótese de aceleração trata da evolução das taxas do índice e requer outra análise.

O [planejamento da validação](VALIDACAO_FUTURA.md) separa essa comparação do painel fixo de 40 acontecimentos. Dois avaliadores humanos independentes usariam cópias do [formulário sem respostas](validacao/FORMULARIO_AVALIADORES.csv) e o [manual de onze rubricas](../metodologia/MANUAL_OPERACIONAL_RUBRICAS.md). A meta de alfa ordinal de Krippendorff ≥ 0,80 por rubrica é prospectiva. Para persistência, um tempo curto de observação não comprova abandono. O piloto depende da anuência do orientador. Não houve avaliação independente.

## Origem, avaliação e curadoria

- [Origem das rubricas](../metodologia/ORIGEM_DAS_RUBRICAS.md) e [descritores da avaliação](../metodologia/RUBRICAS.md). McClellan III e Dorn inspiraram a leitura qualitativa. A composição das onze rubricas, a divisão em três dimensões, a escala de 1 a 3 e as [equações](../metodologia/FORMULAS.md) são escolhas autorais.
- [Assistência por IA](../prompts/RASTREABILIDADE_IA.md) e [critérios de aceitação](../metodologia/CRITERIOS_DE_ACEITACAO.md). Segundo o relato do pesquisador, Gemini 2.5 Flash auxiliou a extração, a triagem e a preparação para importação. ChatGPT pesquisou fontes e propôs notas e justificativas em rodadas de dez. O autor revisou e tomou as decisões. O pesquisador relatou que a verificação humana exigida por alguns sites dificultou consultas pelo ChatGPT. Uma sugestão bibliográfica, por si só, não sustenta um acontecimento. O Codex auxiliou a revisão científica e computacional de dezembro de 2026. Não se atribuem versões históricas sem evidência técnica. Não se demonstrou redução de subjetividade.
- [Método de identificação de duplicidades](../experimentos/revisao_complementar/METODO_DUPLICIDADES.md). A fila continha 328 pares, 34 classificados como prováveis. Em 20 deles, ambos os membros eram elegíveis. Não se inferem 34 duplicações confirmadas nem 34 exclusões.
- [Triangulação](TRIANGULACAO.md) e [cenários de duplicações](../experimentos/revisao_complementar/resultados/sensibilidade_duplicacoes.csv). A busca nasceu para detectar repetições da extração pelo Gemini. A verificação considera agente, ato, fonte e data, distinguindo invenção, melhoria e difusão. Omitir hipoteticamente 16 registros em B reduz K(2026) a 455,16 e eleva o WAPE a 30,13%. Nenhum registro foi eliminado. A lista ampliada permanece privada. O cenário dirigido de quatro omissões é [reproduzível](../experimentos/revisao_complementar/scripts/triangulacao.py).

## Divergências por rubrica

Em 290 marcos elegíveis do catálogo ampliado, foi possível comparar a proposta numérica preservada e a nota registrada para o mesmo marco e rubrica. Dos 1.440 pares da etapa R2, todos coincidiam. Nos 1.044 pares com registro do refinamento de R3 para R4, houve 43 diferenças em 29 marcos. Em 42 casos a nota caiu um ponto e em um caso subiu um ponto.

| Rubrica | Pares comparáveis | Divergências | Percentual de divergências |
|---|---:|---:|---:|
| Difusão | 284 | 6 | 2,11% |
| Magnitude | 290 | 15 | 5,17% |
| Alcance | 274 | 0 | 0,00% |
| Persistência | 286 | 3 | 1,05% |
| Rastreabilidade | 0 | — | — |
| Independência | 285 | 17 | 5,96% |
| Datação | 10 | 0 | 0,00% |
| Consistência | 280 | 0 | 0,00% |
| Aplicabilidade | 290 | 2 | 0,69% |
| Aprimoramento | 206 | 0 | 0,00% |
| Complementaridade | 279 | 0 | 0,00% |
| **Total** | **2.484** | **43** | **1,73%** |

Cada percentual usa os pares disponíveis na respectiva linha. Em Rastreabilidade, a ausência de pares impede estimar o percentual. O total de **1,73%** descreve divergências entre campos históricos. Não mede a proporção de alterações humanas.

A [cronologia da curadoria](../prompts/RASTREABILIDADE_IA.md#cronologia-das-propostas-e-aprovações) mostra que as 43 diferenças já existiam em 12/11/2026, antes das 290 aprovações de fichas em 15/11. Os registros não permitem identificar uma nota original da IA e uma decisão posterior do pesquisador para cada par. Por isso, o kappa ponderado entre IA e pesquisador permanece inviável com os dados disponíveis.

## Comparação entre as versões

| Medida | A · ensaios iniciais | B · catálogo ampliado |
|---|---:|---:|
| Candidatos e elegíveis | 800 e 667 | 1.538 e 1.292 |
| Provisórios, alertas e homologações entre elegíveis | 556, 265 e 0 | 556, 265 e 0 |
| K(2026) e WAPE exponencial 50/50 | 155,49 e 31,13% | 459,46 e 29,16% |
| Sem provisórios, n e K(2026) | 111 e 101,55 | 736 e 405,53 |
| WAPE sem provisórios | 45,42% | 32,78% |

Os alertas estão contidos no grupo provisório. [Estados cruzados](../experimentos/revisao_complementar/TABELA_CRUZADA_CURADORIA.csv) e [ponderações e filtros](../experimentos/revisao_complementar/resultados/ponderacoes.csv) permitem conferir os valores. A aprovação administrativa não constitui homologação.

Os 800 identificadores comuns conservaram as datas, notas, pesos e elegibilidade. Das 738 inclusões, 625 são elegíveis. Em 1901–1950 e 1951–2000 entraram 136 e 326 registros com pesos médios de 0,5045 e 0,4720. A [decomposição da ampliação](../experimentos/revisao_complementar/resultados/decomposicao_ampliacao.csv) atribui +1,85536 ponto por ano ao efeito de quantidade e −0,15035 ao de peso médio no contraste das taxas. A [exportação de 30/11 recuperada](../reproducao/VERSOES_DO_CATALOGO.md) coincide com as de 26/11 e 12/12 nas quatro tabelas examinadas. Os resultados publicados permanecem inalterados.

## Sensibilidade, previsão e limites

- [Persistência](../experimentos/revisao_complementar/SENSIBILIDADE_PERSISTENCIA.csv), [contagem convertida ao mesmo alvo](../experimentos/revisao_complementar/COMPARACAO_CONTAGEM.csv) e [intervalos por reamostragem](../experimentos/revisao_complementar/resultados/intervalos.csv) delimitam a sensibilidade às escolhas do índice. As janelas sobrepostas não são observações independentes.
- [Onze modelos](../metodologia/MODELOS_DE_PREVISAO.md), [resultados por horizonte](../experimentos/revisao_complementar/resultados/modelos.csv) e [conferência computacional](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md). O WAPE agrega erros absolutos de incrementos e exige denominador positivo. As previsões usam notas retrospectivas. O desempenho histórico não demonstra capacidade de prever a inovação mundial.
- [Cobertura editorial e patentes](COBERTURA.md). As sete eras organizam a consulta. Suas fronteiras não determinam os pesos ou K(t). A periodização é convencional e maior volume documental não garante representatividade histórica. O [roteiro de reprodução](../reproducao/INSTRUCOES.md) distingue os cálculos repetíveis dos julgamentos documentais.

## Reprodução e arquivamento

A [distribuição científica sanitizada](https://github.com/joaomadeiraoficial-boop/MAT/tree/8b46427ec2484c1e7e93169f08e1b82bce9268fe) reúne os arquivos usados no [roteiro de reprodução](../reproducao/INSTRUCOES.md). Os 178 controles sem falha pertencem à [execução anterior à consolidação](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md). Na publicação, conferiu-se a integridade dos arquivos sem repetir os experimentos. Para citar, consulte os [metadados](../CITATION.cff) e o [registro de versões](../reproducao/VERSOES.md) e informe o commit efetivamente utilizado. Confira o [manifesto de publicação](../MANIFESTO_PUBLICACAO_SHA256.txt) da mesma versão. O DOI permanece pendente de depósito autorizado.
