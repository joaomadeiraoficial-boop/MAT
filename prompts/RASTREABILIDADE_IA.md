# Assistência por IA e responsabilidade pela curadoria

## Procedimento histórico declarado pelo pesquisador

| Ferramenta ou responsável | Função | Limite da atribuição |
|---|---|---|
| Gemini 2.5 Flash (`gemini-2.5-flash`) | Extração de acontecimentos da obra historiográfica, triagem preliminar e estruturação dos registros para importação pela API usada no MAT. | O modelo foi informado pelo autor. O [roteiro de extração](gemini_extracao.md) documenta a tarefa. Os candidatos ainda exigiam revisão de escopo, datas e [possíveis repetições](../experimentos/revisao_complementar/METODO_DUPLICIDADES.md). |
| ChatGPT | Pesquisa externa, proposta das onze notas por acontecimento, justificativas e referências. | O [roteiro de avaliação](chatgpt_avaliacao.md) descreve a tarefa. Uma referência indicada pode estar inacessível ou não sustentar o ponto proposto. Não se pressupõe uso por API. |
| Pesquisador | Organização de lotes de dez marcos, análise das propostas, revisão humana e decisões de curadoria. | O tamanho dos lotes facilitava a conferência. Não houve ensaio para determinar tamanho ótimo. A aprovação administrativa não equivale a homologação independente. |

Os prompts publicados foram formalizados retrospectivamente. As versões históricas exatas do ChatGPT, as datas individuais das interações e as configurações completas não foram documentadas de forma recuperável. Não se atribuem versões a partir de datas, opções atuais do sistema ou nomes de serviços. Os ensaios com Ollama foram exploratórios. Não houve treinamento de um modelo próprio.

Alguns sites exigiam verificação humana. O autor relatou dificuldade de acesso pelo ChatGPT. Aplicam-se as distinções entre referência sugerida, tentativa de acesso e evidência conferida descritas nos [critérios de aceitação](../metodologia/CRITERIOS_DE_ACEITACAO.md). A falta de registro de leitura impede afirmar que todas as referências foram consultadas.

## Revisão científica e computacional de dezembro de 2026

O Codex auxiliou a revisão de documentação e scripts, o cotejo das [versões do catálogo](../reproducao/VERSOES_DO_CATALOGO.md), a conferência dos indicadores de curadoria e dos resultados de PHP e Python, a preparação das cópias sanitizadas e a [verificação do pacote público](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md). Os artefatos ligam os resultados a arquivos de código e dados. Não há evidência técnica vinculando toda essa revisão histórica a uma versão específica do Codex. Por isso, não se atribui número de versão. Assistência computacional não constitui avaliação independente nem verificação integral das fontes.

## Evidências recuperadas da curadoria

Os arquivos de triagem preservam propostas parciais. Esses registros documentam usos específicos das ferramentas e não permitem atribuir a elas as notas do catálogo principal.

| Registro de 2026 | Evidência recuperada | Limite da comparação |
|---|---|---|
| Triagem exploratória de 29 e 31/10 | Foram recuperadas oito fichas processadas. Das 88 posições, oito continham notas numéricas, distribuídas por três fichas e seis rubricas. O código da triagem previa consulta ao Ollama. | As fichas guardam a saída filtrada. Não foi localizada uma revisão individual vinculada a essas propostas. |
| Pontuação auxiliar com Gemini em 01/11 | Três fichas conferiram com os identificadores e hashes das entradas. Das 33 posições, 12 tinham nota informada e seis conservaram nota após a verificação automática de citação. | O filtro automático não registra uma decisão humana. Essa atividade é distinta da extração por capítulos descrita pelo pesquisador. |
| Edição de rubrica em 05/11 | O único evento `REVISAO_HUMANA_CRITERIO` de `cur_log` registrou a passagem de `SEM_EVIDENCIA` para 1 em Difusão. | Faltava uma nota numérica anterior para formar o par. |

### Cronologia das propostas e aprovações

O cotejo vinculou `nota_proposta` em `evidencias_json` à `nota` de `cur_criterios` pelo identificador do marco e pelo código da rubrica. Foram exigidos dois valores inteiros de 1 a 3. Outros 242 campos de proposta não traziam o identificador interno do marco e ficaram fora do cotejo. As cópias sucessivas de um mesmo par foram contadas uma única vez.

- **12/11/2026.** Os 290 marcos com pares comparáveis estavam em `NAO_REVISADO`. As 43 divergências já apareciam em 29 deles. Em todos esses casos, o bloco `refinamento_r4` preservava a proposta em `nota_r3`, a nota registrada em `nota_r4` e a indicação de correção. O bloco identifica as etapas, mas não autentica seus autores.
- **15/11/2026.** O histórico registrou 290 ações `REVISAO_HUMANA_APROVAR`, uma por marco, com passagem de `NAO_REVISADO` para `APROVADO`. Essas ações registram a decisão sobre a ficha. Não individualizam as notas mantidas ou alteradas pelo pesquisador.
- **16/11, 26/11, 30/11 e 12/12/2026.** Os 2.484 pares e as mesmas 43 divergências permaneceram nas exportações examinadas. A [conferência das exportações](../reproducao/VERSOES_DO_CATALOGO.md) detalha a proveniência das três últimas.

Na [tabela por rubrica](../documentacao/REVISAO_CIENTIFICA.md#divergências-por-rubrica), 1,73% mede a divergência entre campos históricos. Para estimar o kappa ponderado entre IA e pesquisador, seria necessário vincular a cada marco e rubrica a proposta original de autoria identificada e a decisão humana posterior, inclusive a confirmação de notas mantidas. Nenhum par reuniu essas evidências. Reduzir a dependência de convicções individuais permanece uma hipótese a investigar pelo [protocolo prospectivo](../documentacao/validacao/PROTOCOLO.md).

## Registro prospectivo

Usar o [modelo vazio](modelo_registro_avaliacao.json). Para cada rodada e marco, registrar serviço, identificador devolvido, data e fuso, versão das instruções e do código, parâmetros conhecidos e localizador da entrada. Separar resposta original, proposta por rubrica, revisão, autoria autenticada, justificativa e estados anterior e posterior. Manter campos desconhecidos nulos. Conservar dados brutos somente em ambiente autorizado. Não publicar chaves, dados pessoais, textos protegidos ou conversas privadas.
