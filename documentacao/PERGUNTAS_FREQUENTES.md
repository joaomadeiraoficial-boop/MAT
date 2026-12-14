# Perguntas frequentes — Índice Têmporis e MAT

> **Pesquisa exploratória de mensuração da evolução tecnológica**\
> Material de orientação científica e técnica para estudantes, docentes e pesquisadores.

Este documento reúne respostas introdutórias sobre o Índice Têmporis e o sistema MAT (Modelagem da Aceleração Tecnológica). As respostas sintetizam a metodologia, os resultados e as limitações do TCC I, com referências aos documentos técnicos que aprofundam cada assunto.

A referência científica é a [distribuição sanitizada com documentação complementada, de dezembro de 2026](https://github.com/joaomadeiraoficial-boop/MAT/tree/997a717630ad062c5d9592e401869798919a1aff). Este FAQ não substitui o artigo, os protocolos ou os registros dos experimentos, nem apresenta resultados novos.

## Sumário

- [1. A proposta científica](#1-a-proposta-científica)
- [2. Seleção histórica e curadoria](#2-seleção-histórica-e-curadoria)
- [3. Rubricas e formulação matemática](#3-rubricas-e-formulação-matemática)
- [4. Inteligência artificial e validação](#4-inteligência-artificial-e-validação)
- [5. Experimentos e interpretação](#5-experimentos-e-interpretação)
- [6. Reprodução e utilização do MAT](#6-reprodução-e-utilização-do-mat)
- [7. Continuidade da pesquisa](#7-continuidade-da-pesquisa)

---

## 1. A proposta científica

### 1.1. O que é o Índice Têmporis?

O Têmporis é uma hipótese de mensuração da evolução tecnológica por meio de um escore acumulativo exploratório de acontecimentos históricos documentados. Cada marco elegível recebe um peso, calculado segundo critérios explícitos de impacto, confiabilidade e relevância fundacional.

O índice representa as contribuições registradas no catálogo, não um inventário de todas as tecnologias existentes nem uma medida historicamente validada da capacidade tecnológica da humanidade.

**Leia também:** [Fórmulas](../metodologia/FORMULAS.md) · [Revisão científica](REVISAO_CIENTIFICA.md).

### 1.2. Qual é a diferença entre o Têmporis e o MAT?

O Têmporis é o objeto central da investigação. O MAT é o sistema computacional desenvolvido para organizar o catálogo, apoiar a curadoria, executar as equações e realizar os ensaios retrospectivos.

Em síntese: o banco preserva os registros; as equações definem o índice; o MAT realiza os cálculos.

**Leia também:** [Arquitetura do MAT](ARQUITETURA.md).

### 1.3. O índice comprova que a evolução tecnológica está acelerando?

Não. A série acumulada cresce ou permanece constante por construção, pois soma pesos positivos dos marcos elegíveis. Crescimento do acumulado não equivale a aceleração: esta exige comparar as velocidades em intervalos sucessivos.

A hipótese de aceleração tecnológica não integra o escopo confirmatório desta etapa. A validade histórica da medida também permanece em investigação.

**Leia também:** [Fórmulas](../metodologia/FORMULAS.md) · [Revisão científica](REVISAO_CIENTIFICA.md).

### 1.4. Qual é a hipótese principal da pesquisa?

A hipótese principal (H_T) é que uma referência historiográfica estabelecida, combinada com fontes, justificativas e critérios explícitos, pode reduzir a dependência das convicções individuais e favorecer uma série suficientemente estável para comparar épocas.

O protocolo prospectivo prevê comparar seleções com e sem referência historiográfica, considerando concordância dos conjuntos, sustentação documental e cobertura, além de examinar a concordância das notas e a estabilidade das séries. A hipótese ainda não foi validada.

**Leia também:** [Protocolo de validação](validacao/PROTOCOLO.md).

---

## 2. Seleção histórica e curadoria

### 2.1. Por que utilizar uma obra historiográfica como referência?

A seleção inicial de 54 acontecimentos, baseada nos conhecimentos e no julgamento do pesquisador, evidenciou a dependência do catálogo em relação às convicções individuais. A adoção de *Science and Technology in World History: An Introduction*, de McClellan III e Dorn (2ª edição, 2006), ofereceu um fio condutor explícito para o levantamento por capítulos.

Essa escolha procura mitigar a arbitrariedade, sem eliminar a subjetividade nem garantir representatividade histórica. A incorporação sistemática de outras obras e fontes independentes é uma perspectiva futura; acontecimentos posteriores à publicação exigem fontes complementares.

**Leia também:** [Cobertura historiográfica](COBERTURA.md) · [Protocolo de validação](validacao/PROTOCOLO.md).

### 2.2. O que diferencia um candidato, um registro elegível, um aprovado e um homologado?

| Estado | Significado |
|---|---|
| Candidato | Registro proposto para exame. |
| Elegível | Registro que satisfaz os filtros computacionais necessários ao cálculo. |
| Aprovado | Estado de revisão interna registrado no sistema. |
| Homologado | Estado adicional de confirmação independente, não alcançado pelos registros das bases estudadas. |

Essas classificações não representam necessariamente grupos mutuamente exclusivos. Um registro elegível ou aprovado pode ainda possuir notas provisórias ou alertas de insuficiência documental.

**Leia também:** [Esquema dos dados](../reproducao/ESQUEMA_DADOS.md) · [Versões do catálogo](../reproducao/VERSOES_DO_CATALOGO.md).

### 2.3. Como são tratadas duplicações e acontecimentos relacionados?

Invenção, aperfeiçoamento e difusão podem representar acontecimentos distintos. A triagem usa semelhança textual, proximidade de datas e referências comuns para apontar possíveis repetições. Cabe ao pesquisador conferir o ato, os agentes, a data e as fontes. Se confirmar que duas fichas descrevem o mesmo episódio, a curadoria deve indicar qual delas o representa e registrar separadamente a decisão de excluir a outra do cálculo, preservando ambas as fichas e suas fontes.

Na etapa ampliada do catálogo, a auditoria examinou 1.181.953 pares. Dos 328 pares que compuseram a fila de revisão, 34 foram classificados como prováveis duplicações. Essa classificação não comprova duplicidade nem altera automaticamente a elegibilidade. As retiradas simuladas nos testes de sensibilidade preservaram os registros das duas versões do catálogo.

**Leia também:** [Método de identificação de duplicidades](../experimentos/revisao_complementar/METODO_DUPLICIDADES.md) · [Triangulação histórica](TRIANGULACAO.md) · [Revisão científica](REVISAO_CIENTIFICA.md).

### 2.4. As sete eras históricas representam uma periodização universal?

Não. As eras são convenções organizacionais do MAT, úteis para navegar, localizar e comparar registros. Suas fronteiras não determinam os pesos dos marcos nem integram a fórmula do índice. A distribuição dos registros por era também depende da cobertura documental e editorial.

A revisão historiográfica dessas fronteiras e a comparação de periodizações alternativas são possibilidades futuras.

**Leia também:** [Cobertura historiográfica](COBERTURA.md).

---

## 3. Rubricas e formulação matemática

### 3.1. Por que foram escolhidas onze rubricas?

A obra historiográfica inspirou a perspectiva qualitativa da avaliação. A divisão em onze rubricas, a escala e as equações são uma sistematização autoral, organizada em três dimensões:

| Dimensão | Rubricas |
|---|---|
| Impacto | Difusão, magnitude, alcance e persistência. |
| Confiabilidade | Rastreabilidade, independência das evidências, datação e consistência. |
| Fator fundacional | Aplicabilidade, aprimoramento e complementaridade. |

As rubricas tornam os critérios explícitos, mas sua escolha e sua capacidade de distinguir acontecimentos ainda exigem calibração e validação independente.

**Leia também:** [Origem das rubricas](../metodologia/ORIGEM_DAS_RUBRICAS.md) · [Rubricas](../metodologia/RUBRICAS.md).

### 3.2. Como o peso individual e o Têmporis são calculados?

Sejam S_I, S_C e S_F as somas das notas nas três dimensões. Os coeficientes vigentes são:

$$I_i = 1 + 9\frac{S_{I,i}}{12},\qquad C_i = \frac{S_{C,i}}{12},\qquad F_i = 1 + 0{,}5\frac{S_{F,i}}{9}$$

O peso individual e o acumulado são dados por:

$$w_i = \left(\frac{I_i}{10}\right)^2 C_i F_i,\qquad K(t)=\sum_{i:t_i\leq t}w_i$$

Na soma, consideram-se exclusivamente os registros elegíveis. Por exemplo, somas 8, 9 e 6 produzem os coeficientes 7, 0,75 e 4/3, resultando em peso 0,49. O expoente do impacto e o fator fundacional são escolhas exploratórias, examinadas por análises de sensibilidade, e não constantes universais demonstradas.

**Leia também:** [Fórmulas](../metodologia/FORMULAS.md).

### 3.3. Por que a escala vigente vai de 1 a 3? Ela será ampliada?

A escala discreta foi adotada no contexto exploratório do TCC I, para tornar a avaliação operacional e os descritores explícitos. Não foi demonstrado que seja a escala ideal.

Pretende-se investigar uma escala de 0 a 100 para as onze rubricas em uma etapa futura. Sua adoção dependerá de critérios verificáveis, recalibração das equações, análise de sensibilidade e concordância entre avaliadores. Mais níveis não significam automaticamente maior precisão histórica.

**Leia também:** [Rubricas](../metodologia/RUBRICAS.md) · [Manual operacional](../metodologia/MANUAL_OPERACIONAL_RUBRICAS.md).

### 3.4. Por que há notas provisórias? Ausência de evidência equivale a baixa importância?

Não. Parte das fichas recebeu notas mínimas provisórias por insuficiência documental. Na prática histórica, o valor 1 isoladamente não distingue baixo desempenho de documentação insuficiente. Isso pode reduzir o peso de acontecimentos importantes, especialmente de épocas com menor cobertura.

Foram realizados testes retirando as fichas provisórias. A metodologia prospectiva prevê distinguir explicitamente a nota mínima fundamentada da ausência de evidência, sem alterar retroativamente os dados dos experimentos publicados.

**Leia também:** [Rubricas](../metodologia/RUBRICAS.md) · [Manual operacional](../metodologia/MANUAL_OPERACIONAL_RUBRICAS.md) · [Síntese dos resultados](../experimentos/revisao_complementar/SINTESE_RESULTADOS.md).

---

## 4. Inteligência artificial e validação

### 4.1. Qual foi o papel da inteligência artificial?

O Gemini 2.5 Flash (`gemini-2.5-flash`), integrado ao MAT por API, auxiliou a extração por capítulos, a triagem e a estruturação de candidatos. O ChatGPT apoiou a pesquisa externa, a proposição das onze notas, justificativas e referências, bem como a organização e revisão textual. Os ensaios com Ollama foram exploratórios; Codex e ChatGPT também apoiaram a revisão experimental de dezembro de 2026.

As decisões metodológicas, a revisão e a interpretação couberam ao pesquisador. Não houve treinamento adicional dos modelos. A curadoria individual não equivale à avaliação independente.

**Leia também:** [Rastreabilidade da IA](../prompts/RASTREABILIDADE_IA.md) · [Protocolos de utilização](../prompts/LEIA-ME.md).

### 4.2. Os prompts e configurações originais podem ser reproduzidos integralmente?

Não. Durante o desenvolvimento não foram preservadas integralmente as datas, versões e configurações das diferentes IAs. Os protocolos disponíveis formalizam retrospectivamente os procedimentos de extração e avaliação; não são transcrições completas das interações históricas.

A documentação prospectiva define informações a preservar em novas avaliações. A ausência de registros históricos não impede a reprodução dos cálculos sobre as bases congeladas, mas limita a reprodução da atribuição das notas.

**Leia também:** [Rastreabilidade da IA](../prompts/RASTREABILIDADE_IA.md) · [Extração com Gemini](../prompts/gemini_extracao.md) · [Avaliação com ChatGPT](../prompts/chatgpt_avaliacao.md).

### 4.3. Houve avaliação independente das notas? Foi medida a concordância entre IA e pesquisador?

Nenhum registro das bases A e B estava homologado. A avaliação independente permanece futura. Está previsto um piloto de 40 marcos, dois avaliadores e análise de concordância ordinal pelo alfa de Krippendorff, com meta prospectiva de 0,80 por rubrica.

Em 12/11/2026, antes das aprovações humanas de 15/11, já havia 43 divergências em 2.484 pares de campos de 290 marcos. Todas constavam do refinamento de R3 para R4. Assim, **1,73% é a proporção de divergências entre campos históricos**. Esse valor não indica quantas notas o pesquisador alterou.

As 290 aprovações registram decisões sobre fichas inteiras. Mesmo com as propostas parciais recuperadas, não foi possível vincular uma nota original de IA a uma revisão ou confirmação humana da mesma rubrica. Por isso, não é possível calcular o kappa ponderado entre IA e pesquisador com esses registros.

**Leia também:** [Divergências por rubrica](REVISAO_CIENTIFICA.md#divergências-por-rubrica) · [Rastreabilidade da IA](../prompts/RASTREABILIDADE_IA.md) · [Protocolo de validação](validacao/PROTOCOLO.md).

---

## 5. Experimentos e interpretação

### 5.1. Por que existem duas bases e por que elas apresentam tendências diferentes?

As bases A e B são etapas sucessivas do mesmo catálogo, não amostras independentes.

| Indicador | Base A | Base B |
|---|---:|---:|
| Candidatos | 800 | 1.538 |
| Elegíveis | 667 | 1.292 |
| Elegíveis provisórios | 556 | 556 |
| Elegíveis com alerta de evidência insuficiente | 265 | 265 |
| Homologados | 0 | 0 |
| Taxa quadrática, 1900–1950 | 0,522 | 1,894 |
| Taxa quadrática, 1950–2000 | 0,446 | 3,523 |
| Variação entre as taxas | −14,7% | +86,0% |

A ampliação acrescentou 625 registros elegíveis, mantendo datas, notas, pesos e elegibilidade dos identificadores compartilhados. A concentração temporal das novas inclusões inverteu o contraste entre as taxas. A fórmula não mudou. Esse resultado evidencia a influência da composição do catálogo, sem demonstrar uma aceleração ou desaceleração universal.

**Leia também:** [Versões do catálogo](../reproducao/VERSOES_DO_CATALOGO.md) · [Síntese dos resultados](../experimentos/revisao_complementar/SINTESE_RESULTADOS.md).

### 5.2. As rubricas acrescentam algo à simples contagem de acontecimentos?

A contagem informa a quantidade de registros, enquanto a ponderação distingue suas contribuições segundo critérios explícitos. Nos testes do modelo exponencial de janela e horizonte de 50 anos, a previsão direta do índice apresentou WAPE de 31,13% em A e 29,16% em B; a previsão por contagem, convertida ao mesmo alvo, apresentou 36,80% e 46,80%, respectivamente.

A vantagem não se repetiu em todas as configurações. Esses resultados são condicionados aos catálogos e não demonstram validade histórica independente ou superioridade universal da ponderação.

**Leia também:** [Síntese dos resultados](../experimentos/revisao_complementar/SINTESE_RESULTADOS.md).

### 5.3. Existe um modelo de previsão universalmente superior?

Não. Foram examinados onze modelos em diferentes horizontes. Na Base A, a aceleração local teve o menor WAPE pontual nos horizontes examinados, incluindo 26,0% aos 50 anos; na Base B, esse resultado não se manteve, e o exponencial de mesma janela e horizonte apresentou menor WAPE do que a aceleração local.

O WAPE descreve erro absoluto agregado em relação aos incrementos observados. O MAE expressa erro na unidade do índice. Na ampliação do catálogo, o WAPE exponencial de 50 anos caiu de 31,13% para 29,16%, enquanto o MAE passou de 5,35 para 19,06 pontos. Como as séries têm magnitudes diferentes, a redução do WAPE não comprova melhora geral da capacidade preditiva. Outros modelos e métricas poderão ser investigados.

**Leia também:** [Modelos de previsão](../metodologia/MODELOS_DE_PREVISAO.md) · [Verificação dos modelos](../experimentos/revisao_complementar/VERIFICACAO_MODELOS.md).

### 5.4. Os testes retrospectivos comprovam capacidade de prever o futuro?

Não. Os ajustes consideram somente os acontecimentos até cada corte, mas as notas históricas podem incorporar conhecimento posterior, particularmente sobre persistência e relevância fundacional. As janelas também se sobrepõem e não constituem observações independentes.

A comparação com a contagem simples reduz a influência das notas, mas não elimina o viés de seleção histórica. Os erros apresentados descrevem os ensaios realizados, não probabilidades de acerto futuro.

**Leia também:** [Modelos de previsão](../metodologia/MODELOS_DE_PREVISAO.md) · [Revisão científica](REVISAO_CIENTIFICA.md).

---

## 6. Reprodução e utilização do MAT

### 6.1. Quais resultados podem ser reproduzidos?

Os resultados computacionais centrais podem ser examinados a partir das entradas públicas, das fórmulas, dos filtros e dos scripts documentados. A verificação pública anterior à última complementação documental registrou 178 controles aprovados e 34 casos unitários públicos. A revisão complementar mais ampla registrou 69 verificações unitárias, 2.109 previsões e 176 resultados agregados conferidos.

Na distribuição sanitizada original (`8b46427e`), foram conferidos 338 links relativos. Após a complementação documental, a conferência de um clone público da versão citada no artigo (`997a7176`) confirmou a integridade dos 436 arquivos e das 209 entradas dos manifestos e a validade dos 352 links relativos. Essa conferência documental não repetiu os experimentos históricos. Os roteiros distinguem resultados regeneráveis de resultados apenas arquivados.

**Leia também:** [Instruções de reprodução](../reproducao/INSTRUCOES.md) · [Verificação pública](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md) · [Versões](../reproducao/VERSOES.md).

### 6.2. É necessário utilizar IA ou credenciais do autor para executar os cálculos?

Não. A consulta ao catálogo e a reprodução computacional dos cálculos dispensam serviços de IA. Em uma instalação independente, pesquisadores que desejarem empregar IA em novas etapas deverão fornecer suas próprias ferramentas, configurações e credenciais.

**Leia também:** [Instruções de reprodução](../reproducao/INSTRUCOES.md) · [Arquitetura](ARQUITETURA.md).

### 6.3. Posso aplicar a metodologia a um catálogo próprio?

Sim, desde que sejam observados os formatos de entrada, os campos obrigatórios, os critérios de elegibilidade, a escala vigente e as condições de cálculo. A aplicação a novos catálogos é distinta da reprodução dos resultados publicados: scripts específicos das bases A e B podem exigir adaptações para aceitar outros conjuntos de dados.

Não se pressupõe importação automática de qualquer catálogo nem compatibilidade imediata com todas as rotinas experimentais.

**Leia também:** [Instruções de reprodução](../reproducao/INSTRUCOES.md) · [Esquema dos dados](../reproducao/ESQUEMA_DADOS.md).

### 6.4. Por que alguns dados e ensaios não estão integralmente disponíveis?

A distribuição pública foi sanitizada para resguardar informações pessoais, credenciais e conteúdos de terceiros. Alguns ensaios dependem de entradas privadas, como a lista utilizada no cenário de retirada de 16 possíveis repetições. O resultado desse cenário está documentado, mas sua regeneração integral não é disponibilizada publicamente.

O software está sob licença MIT; os materiais autorais indicados estão sob CC BY-NC-ND 4.0. Essas licenças não abrangem direitos de terceiros.

**Leia também:** [Banco de dados](BANCO_DE_DADOS.md) · [Versões](../reproducao/VERSOES.md) · [Instruções de reprodução](../reproducao/INSTRUCOES.md).

---

## 7. Continuidade da pesquisa

### 7.1. Quais são as próximas etapas?

- Ampliar e diversificar as referências historiográficas, aprofundando a cobertura regional, temporal e temática.
- Aperfeiçoar a curadoria documental, o tratamento de evidências insuficientes e a detecção de duplicações.
- Realizar a avaliação independente prevista no protocolo da hipótese principal.
- Calibrar as onze rubricas e investigar uma possível escala de 0 a 100.
- Comparar outras metodologias de previsão e métricas de erro sob condições equivalentes.
- Aprimorar a documentação prospectiva das interações com IA e examinar a validade externa da medida.

Essas atividades são propostas de continuidade, não resultados já demonstrados. A execução do protocolo de validação depende da anuência do orientador.

**Leia também:** [Validação futura](VALIDACAO_FUTURA.md) · [Protocolo de validação](validacao/PROTOCOLO.md) · [Cobertura historiográfica](COBERTURA.md).

---

**Consideração final.** Antes de afirmar o ritmo da evolução tecnológica, importa conhecer os limites da régua com que se pretende medi-lo. O Têmporis oferece uma metodologia computacional examinável; a sua validade histórica permanece objeto de investigação.
