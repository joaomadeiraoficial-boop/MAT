# Prompts das IAs — MAT

Protocolos usados no apoio à curadoria do MAT. Ambos foram formalizados
retrospectivamente, a partir do uso real, para orientar execuções futuras.

| Arquivo | Identificador | Papel |
| --- | --- | --- |
| [`gemini_extracao.md`](gemini_extracao.md) | MAT-EXTRACAO-v1.0 | Extração historiográfica: identifica e estrutura candidatos a partir do material fornecido. Modelo de referência: Gemini 2.5 Flash. |
| [`chatgpt_avaliacao.md`](chatgpt_avaliacao.md) | MAT-AVALIACAO-v1.0 | Pesquisa documental e proposta de notas para as onze rubricas. Modelo: ChatGPT. |

Os dois protocolos são deliberadamente separados: a extração não atribui
notas nem decide inclusão, e a avaliação não recalcula o índice. Em ambos, o
pesquisador mantém a decisão final, e a nota proposta por IA não equivale a
avaliação humana independente.

Cada documento pede que o modelo e a versão efetivamente utilizados sejam
registrados na execução. Nenhum arquivo desta pasta contém chaves de API ou
dados de acesso; a configuração local fica em `config.local.php`, que não é
versionado.
