# Cobertura editorial e contraste com uma série externa

A edição de 2006 distribui o espaço entre capítulos temáticos, regiões e períodos parcialmente sobrepostos. Foram feitas três leituras separadas. A primeira mede a extensão física de cada parte e a densidade dos registros a ela vinculados. A segunda confronta os dois intervalos centrais com menções de anos no texto. A terceira usa dados anuais de concessões de patentes nos Estados Unidos. São análises exploratórias da revisão. Todas mantêm inalteradas as notas, a elegibilidade e a fórmula oficial.

As bases são A, exportação congelada de 07/11 com 667 elegíveis, e B, arquivo ampliado disponível de 12/12 com 1.292 elegíveis. A comparação das exportações registrada em [VERSOES_DO_CATALOGO.md](../reproducao/VERSOES_DO_CATALOGO.md) confirma igualdade nas tabelas de candidatos, critérios, fontes e histórico entre 26/11 e 12/12. O arquivo de 30/11 citado no artigo original não foi identificado isoladamente.

## 1. Onde o catálogo se concentra

O sumário nas pp. v e vi da segunda edição de McClellan III e Dorn determina as faixas de páginas. Contam-se todas as folhas paginadas de cada parte, incluindo aberturas, mapas e páginas em branco. A introdução, pp. 1–2, e a conclusão, pp. 437–440, não receberam referências entre os elegíveis. As quatro partes cobrem 434 páginas. A página impressa 1 corresponde à página 14 do PDF local. O deslocamento de 13 páginas coincide com todos os pares informados no CSV de elegíveis. O prefácio, p. viii, documenta uma ampliação da atenção à história recente na parte IV desta edição.

| Parte e tema predominante | Páginas | Extensão | Registros A / B | Páginas distintas citadas A / B | Registros por página da parte A / B |
|---|---|---:|---:|---:|---:|
| I · Das primeiras ferramentas à Antiguidade | 3–96 | 94 | 58 / 68 | 37 / 37 | 0,62 / 0,72 |
| II · Tradições regionais | 97–174 | 78 | 74 / 84 | 37 / 37 | 0,95 / 1,08 |
| III · Europa e astronomia | 175–274 | 100 | 129 / 179 | 65 / 67 | 1,29 / 1,79 |
| IV · Ciência e civilização industrial | 275–436 | 162 | 356 / 841 | 123 / 127 | 2,20 / 5,19 |

A parte IV reúne 37,3% das páginas dessas partes e 57,7% das referências de A, contra 71,8% em B. De 617 registros com página em A e 1.172 em B, a diferença é de 555. A parte IV responde por 485 desse saldo, embora o número de páginas citadas nessa parte tenha passado de 123 para 127. A densidade por página cresce mesmo com a extensão editorial constante. O indicador responde à maneira de desdobrar o conteúdo, à associação temática de eventos externos e a possíveis repetições.

Há 50 elegíveis em A e 120 em B sem página da obra indicada. Em B, há ainda 37 acontecimentos datados após 2006 com indicação de página, 34 deles na parte IV. Nesses casos a obra pode contextualizar um assunto, mas a comprovação do acontecimento depende de outra fonte. O [relatório de triangulação](TRIANGULACAO.md) examina o caso LIGO. Indicar uma página é diferente de comprovar uma data ou autenticar uma nota.

### Ampliação das fontes

Em futuras versões, o levantamento poderá incorporar outras obras historiográficas e fontes independentes. As lacunas por região, período e tema orientarão a escolha das obras. Para distinguir maior diversidade de simples repetição, convém registrar a origem de cada contribuição e separar acontecimentos novos de confirmações de episódios já catalogados.

### Densidade nas eras do MAT

O [Atlas do MAT](../MAT_Refinado_0_1/app/AtlasReais.php) organiza os acontecimentos em sete eras para facilitar sua localização, identificação e consulta. A divisão também permite descrever onde o catálogo concentra registros. Atribuir uma era a uma ficha não determina sua elegibilidade, suas onze notas, seu peso ou sua contribuição ao acumulado K(t). Nas [equações do índice](../metodologia/FORMULAS.md), é o ano utilizado no cálculo que posiciona o evento no tempo. Mudar apenas os limites de navegação redistribui as contagens por era e mantém a série anual se datas, notas e critérios permanecerem iguais.

Os cortes servem à navegação do sistema. Não constituem uma periodização historiográfica universal. Transformações semelhantes ocorreram em épocas diferentes conforme a região e a atividade. Uma fronteira pode separar fases de um mesmo processo e acontecimentos de data incerta podem mudar de faixa. Como as durações e a disponibilidade de fontes variam, totais brutos não permitem comparar diretamente a intensidade de inovação das eras.

As sete faixas de `app/AtlasReais.php` foram preservadas para comparabilidade interna. A tabela abaixo conta apenas elegíveis pela data usada no índice. O painel Atlas também admite candidatos com ano que ainda não são elegíveis. Para a Antiguidade contam-se 3.975 anos sem ano zero. A Pré-história não tem início fixado e o corte final da última faixa é 2026. Uma página pode ser citada por marcos de eras distintas.

| Faixa adotada pelo sistema | Elegíveis A / B | Por ano A / B | Com página A / B | Páginas distintas A / B |
|---|---:|---:|---:|---:|
| Antes de 3500 a.C. | 8 / 8 | — | 8 / 8 | 6 / 6 |
| 3500 a.C.–475 | 63 / 63 | 0,016 / 0,016 | 63 / 63 | 44 / 44 |
| 476–1452 | 79 / 79 | 0,081 / 0,081 | 79 / 79 | 45 / 45 |
| 1453–1788 | 165 / 167 | 0,491 / 0,497 | 165 / 167 | 83 / 84 |
| 1789–1944 | 208 / 418 | 1,333 / 2,679 | 208 / 391 | 86 / 114 |
| 1945–1999 | 83 / 421 | 1,509 / 7,655 | 83 / 388 | 44 / 68 |
| 2000–2026 | 61 / 136 | 2,259 / 5,037 | 11 / 76 | 9 / 32 |

As datas de transição do MAT são convenções de navegação. A obra combina geografia e tema, de modo que equiparar diretamente suas quatro partes às sete eras atribuiria cronologias que o sumário não estabelece. As páginas citadas por era medem a dispersão das referências efetivamente selecionadas. Para estimar a presença de cada intervalo com um denominador que não dependa da seleção do catálogo, foi feita outra contagem a seguir.

A documentação disponível não estabelece uma justificativa historiográfica para cada ano de transição. Uma revisão futura poderá confrontar as sete faixas de consulta com periodizações próprias de diferentes regiões e atividades. Qualquer mudança deverá explicitar as fontes e os critérios dos novos cortes e preservar a correspondência com as faixas atuais.

## 2. Extensão aproximada dos dois intervalos centrais

Foram examinadas as páginas impressas 1–440, sem bibliografia e índice remissivo. O programa extraiu o texto com pypdf 6.21.4 e contou sequências de quatro algarismos de 1901 a 2000, evitando números maiores, notações decimais reconhecíveis, décadas marcadas com “s” e datas seguidas de indicação a.C. em inglês. Foram encontrados 12 avisos de páginas em branco. Sete páginas sem camada textual extraível foram inspecionadas visualmente e contêm mapas ou uma reprodução de anúncio, nas páginas 34, 58, 100, 104, 150, 330 e 350. Elas não geraram menções. O procedimento considera apenas os algarismos extraíveis. Não interpreta imagens, intervalos abreviados, anos por extenso ou datas de forma contextual.

Há **58 páginas** com alguma menção ao intervalo 1901–1950 e **60** para 1951–2000. As faixas compartilham 26 páginas. Contando cada menção inclusive as repetições, são 188 e 126. A unidade escolhida afeta a comparação.

| Base | Anos | Elegíveis | ΔK | ΔK / página com menção | ΔK / ocorrência | ΔK só dos registros com página / página com menção |
|---|---|---:|---:|---:|---:|---:|
| A | 1901–1950 | 87 | 26,106 | 0,450 | 0,139 | 0,450 |
| A | 1951–2000 | 75 | 22,280 | 0,371 | 0,177 | 0,371 |
| B | 1901–1950 | 223 | 94,721 | 1,633 | 0,504 | 1,510 |
| B | 1951–2000 | 401 | 176,146 | 2,936 | 1,398 | 2,696 |

O sinal das diferenças entre as janelas permanece oposto nas duas versões quando o denominador é o número de páginas com menção. Se forem contadas ocorrências, a Base A também passa a apresentar aumento. A medida é sensível ao modo de aproximar a exposição documental. Uma ocorrência pode referir-se a um nascimento, uma descoberta arqueológica ou uma legenda, sem representar uma inovação. Mesmo em B, apenas 135 dos 211 registros com página no primeiro intervalo e 197 dos 371 no segundo remetem a uma página que contém pelo menos um ano extraível do respectivo intervalo. Não se verificou automaticamente a correspondência entre esse ano e o acontecimento. Essas razões não substituem a leitura historiográfica nem são correções do índice.

## 3. Patentes dos Estados Unidos

A série externa reúne 58 totais anuais de *utility patents* concedidas nos Estados Unidos, somando todas as origens, no intervalo publicado de 1963–2020. O ano é o da concessão. As linhas foram conferidas nas [páginas 1 e 2 da tabela do USPTO, atualização de maio de 2021](https://ptacts.uspto.gov/ptacts/public-informations/petitions/1557691/download-documents?artifactId=a--CQutSRC7LJrkF_dh12MecskvRCwydkGpWmP8Hi-fT_QLzsBhLBd0) e em [outra cópia da mesma tabela](https://ptacts.uspto.gov/ptacts/public-informations/petitions/1557690/download-documents?artifactId=h6ZwWAMbUVKScjf6AgzG1o5q4ZsYB7ezzpYi0b8-RiBL7B3mX5aZk-A), consultadas em 12/12/2026. A coluna *Utility Patent Grants, All Origin Total* coincide nas 58 linhas. O total é 7.758.382 e a segunda página identifica o banco TAF como origem desses dados. Em 2014 a soma das duas colunas por origem excede o total publicado em uma unidade. Conservou-se a coluna de total, consistente com a soma por tipo de patente nas 58 linhas. As duas cópias verificam a transcrição, sem constituir duas séries independentes.

Foram pareados por ano os fluxos P de concessões e X de novos marcos ou de novos pesos, com zero quando o catálogo não registra um evento naquele ano. A Base A tem 92 eventos nesse período, com 16 anos vazios, e B tem 410, sem ano vazio. Calculou-se Pearson entre P e X e, depois, entre P(t) − P(t−1) e X(t) − X(t−1). Para X igual ao incremento de K, a segunda comparação usa a segunda diferença de K. As séries não foram acumuladas antes da correlação. Não foram escolhidas defasagens pela qualidade de ajuste.

| Período | Pares de fluxos | Base | P × ΔK | P × contagem anual | Diferenças de P e ΔK | Diferenças de P e contagem |
|---|---:|---|---:|---:|---:|---:|
| 1963–2020 | 58 | A | −0,112 | 0,274 | 0,012 | −0,064 |
| 1963–2020 | 58 | B | −0,554 | −0,384 | 0,130 | 0,022 |
| 1963–2006 | 44 | A | −0,026 | 0,114 | 0,031 | −0,074 |
| 1963–2006 | 44 | B | −0,350 | −0,197 | 0,216 | 0,078 |
| 1963–2000 | 38 | A | −0,123 | 0,040 | 0,034 | 0,017 |
| 1963–2000 | 38 | B | −0,138 | 0,089 | 0,249 | 0,206 |

As diferenças anuais têm um par a menos. Os recortes adicionais terminam no ano da edição e no fim da segunda janela central. O sinal negativo em B perde magnitude ao restringir a comparação a 2000 e muda com o tratamento temporal. Não emerge correspondência estável que permita validar o Têmporis por esse critério. A série administrativa refere-se a um país, incorpora defasagens do processo de concessão e cobre apenas atividade patenteada. O catálogo reúne acontecimentos de alcance mundial com graus distintos de agregação. Não há ajuste populacional ou equivalência com o indicador de Huebner, tampouco teste de causalidade ou inferência a partir de anos independentes.

## Reprodução

Na raiz, execute `python experimentos/revisao_complementar/scripts/cobertura.py`. O [script](../experimentos/revisao_complementar/scripts/cobertura.py) usa os [vínculos de página](../experimentos/revisao_complementar/dados/paginas_catalogo.csv), as [contagens por página](../experimentos/revisao_complementar/dados/mencoes_paginas.csv) e os [totais anuais preservados do USPTO](../experimentos/revisao_complementar/dados/uspto_1963_2020.csv). As saídas vão para `reexecucao/`. A suíte confere os resultados contra [partes da obra](../experimentos/revisao_complementar/resultados/obra_partes.csv), [eras](../experimentos/revisao_complementar/resultados/obra_eras.csv), [janelas](../experimentos/revisao_complementar/resultados/obra_janelas.csv) e [correlações](../experimentos/revisao_complementar/resultados/patentes_correlacoes.csv). A extração de menções e a consulta ao USPTO são anteriores à execução.
