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

A revisão encontrou 43 diferenças em 2.484 pares de campos comparáveis. Sem autoria autenticada de cada intervenção, esses pares não permitem estimar kappa ou concordância IA–autor. Reduzir a dependência de convicções individuais foi um objetivo. O [protocolo prospectivo](../documentacao/validacao/PROTOCOLO.md) explica como investigar a hipótese.

## Registro prospectivo

Usar o [modelo vazio](modelo_registro_avaliacao.json). Para cada rodada e marco, registrar serviço, identificador devolvido, data e fuso, versão das instruções e do código, parâmetros conhecidos e localizador da entrada. Separar resposta original, proposta por rubrica, revisão, autoria autenticada, justificativa e estados anterior e posterior. Manter campos desconhecidos nulos. Conservar dados brutos somente em ambiente autorizado. Não publicar chaves, dados pessoais, textos protegidos ou conversas privadas.
