# Critérios de aceitação e curadoria de marcos

**Versão documental de 12/12/2026, complementada em 13/12/2026.** Síntese do procedimento relatado no TCC e na apresentação. Os registros sugeridos ao final são propostas de melhoria de rastreabilidade, não informações recuperadas de todas as chamadas históricas.

## Escopo e unidade de análise

A unidade é o acontecimento científico ou tecnológico identificável. Invenções e aperfeiçoamentos tecnológicos ou científicos integram o escopo. Fatos exclusivamente políticos, sociais ou culturais não são marcos por si mesmos, embora possam contextualizar uma contribuição tecnológica. Invenção, aperfeiçoamento, aplicação ou difusão podem ser acontecimentos distintos quando o ato, a data ou a contribuição estiverem documentalmente delimitados. Uma passagem temática, um personagem ou uma técnica sem ocorrência delimitada não justificam automaticamente um novo registro.

## Seis critérios de conferência

| Critério | Verificação | Registro recomendado |
|---|---|---|
| Datação | O ano, intervalo ou aproximação corresponde ao acontecimento, não a uma menção incidental ou publicação posterior? | Expressão original, ano utilizado, fonte, natureza da data e incerteza. |
| Fundamentação documental | Há evidência localizável de existência e natureza do acontecimento? | Autor/instituição, obra, edição e localizador; separar fonte consultada de sugerida. |
| Contextualização histórica | A descrição informa o problema, o contexto, a região e a contribuição sem anacronismo? | Síntese histórica e ressalvas. |
| Relevância tecnológica | Trata-se de contribuição científica ou tecnológica distinguível, dentro do escopo? | Tipo de marco, justificativa de inclusão/exclusão e relações com outros registros. |
| Justificativa das avaliações | Cada nota das onze rubricas está acompanhada de razão compatível com seu descritor? | Nota proposta, evidências, limitações e eventual revisão. |
| Rastreabilidade | Outra pessoa consegue conferir os dados e a decisão? | Identificador, fontes, localizadores, histórico e versão das instruções. |

Os seis critérios são verificações do processo de curadoria, não onze novas rubricas nem fatores matemáticos extras. Não se pressupõe que todos os candidatos históricos tenham passado integralmente por todas as verificações.

## Fluxo de trabalho

1. O Gemini auxilia a extração por capítulos da obra historiográfica de referência, com candidatos, contexto, data e origem. A extração não produz homologação.
2. O MAT organiza os candidatos e a pesquisa em lotes. O ChatGPT auxilia a pesquisa documental e a proposição de notas e justificativas, em rodadas de dez marcos, escolha operacional empírica.
3. O pesquisador examina evidências, eventuais repetições, escopo, datação e avaliações. A aprovação interna registra uma decisão de curadoria; não equivale a homologação independente.
4. O MAT aplica os filtros computacionais e calcula os pesos dos elegíveis. O cálculo não substitui a análise histórica.

## Da indicação bibliográfica à evidência aceita

O pesquisador relatou que diversas páginas exigiam verificação de acesso humano, o que dificultava a consulta pelo ChatGPT. Uma URL sugerida pela ferramenta demonstra que existe uma indicação bibliográfica. Para saber se ela sustenta uma afirmação, é preciso localizar e ler o trecho pertinente. Não há registro histórico completo de quais páginas foram abertas por cada participante.

### Procedimento recomendado para novas conferências

| Estado de acesso | O que registrar | Consequência documental |
|---|---|---|
| Sugerida | Quem indicou, título ou entidade, identificador ou URL e afirmação a conferir. | Permanece como pista. Não contar como consulta, nem como corroboração. |
| Inacessível | Data da tentativa, obstáculo e alternativa procurada. Manter o localizador sem credenciais. | Deixar a afirmação pendente quando faltar fonte substituta. Uma barreira de acesso não é evidência de inexistência do fato. |
| Consultada | Quem consultou, data, edição ou versão, página, seção ou cota e síntese do conteúdo observado. | Indicar, para cada afirmação, se a passagem a sustenta, a contradiz, dá apenas contexto ou é insuficiente. |

Quando possível, o pesquisador deve abrir a fonte em meio autorizado, confirmar a identidade da publicação e conferir separadamente acontecimento, data ou intervalo e justificativa de cada nota. Se houver bloqueio, procurar uma edição acessível, o registro institucional ou outra fonte independente. Guardar a indicação original e identificar qual alternativa foi efetivamente lida. Várias páginas derivadas de uma mesma notícia constituem uma cadeia documental.

**Aceite por afirmação.** Exigir fonte identificável, localizador recuperável e conteúdo pertinente que sustente a afirmação específica. Uma página que confirma a invenção pode nada dizer sobre o ano de adoção. Aceitar o primeiro ponto não resolve o segundo. Se a página foi examinada e não contém suporte, registrar ausência de sustentação **nessa fonte**, sem generalizar para todo o acervo. Quando houver conflito, registrar as versões concorrentes e o motivo da escolha ou da suspensão da decisão.

Para cada pendência, guardar ID do marco, rubrica ou campo, afirmação, estado de acesso, motivo, ação seguinte e responsável pela revisão. Encerrar somente com evidência conferida ou decisão fundamentada de manter a incerteza. Esse roteiro complementa a [rastreabilidade da IA](../prompts/RASTREABILIDADE_IA.md) e não atribui consultas retrospectivas às fichas históricas.

## Elegibilidade computacional (código congelado)

A rotina `TemporisFinal::processar` exclui, nesta ordem, rejeitados, registros sem todas as onze notas aceitas pelo código, registros sem ano calculável e registros posteriores ao ano-limite (2026 nos experimentos). Embora o código aceite zero por compatibilidade, as notas presentes nas bases históricas são de 1 a 3. A rotina de datação prioriza ano validado, depois intervalo admitido pelo módulo e depois ano extraído, conforme a implementação congelada. Não há filtro obrigatório de aprovação ou homologação para a coorte ampla.

Uma ficha com nota provisória ou evidência insuficiente pode ser elegível. Portanto, elegibilidade, aprovação, qualidade documental e homologação são conceitos distintos. Os cenários que excluem registros sinalizados não alteram a base original.

## Duplicações e decisões divergentes

Comparar ato, objeto, agentes, contexto, fase e data, inclusive variantes de nomes. Se duas referências descrevem o mesmo episódio, conservar a proveniência de ambas e encaminhar a consolidação à curadoria; não remover automaticamente por coincidência de título. Se duas datas discordarem, manter o conflito documentado até avaliação. Diferenciar referência temática de evidência específica do acontecimento.

O [método de duplicidades](../experimentos/revisao_complementar/METODO_DUPLICIDADES.md) detalha o tratamento dos vínculos e a distinção entre alerta, decisão e retirada do cálculo.

## Registro recomendado para futuras rodadas

Conservar ID do marco, ID da rodada, modelo efetivo, data e fuso, versão/commit das instruções, parâmetros conhecidos, referência ao material de entrada, proposta original, decisão do autor, justificativa e estado antes/depois. Se o dado não foi registrado, indicá-lo como indisponível. Não armazenar chaves de API em arquivos públicos nem redistribuir o texto integral da obra.

Os protocolos detalhados do Gemini e do ChatGPT encontram-se em `prompts/`. Sua formalização retrospectiva não constitui uma transcrição integral dos prompts históricos.
