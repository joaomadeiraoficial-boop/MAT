# Conferência de reprodução

A [verificação da revisão complementar](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md) registra o resultado atual. As [instruções](../reproducao/INSTRUCOES.md) usam apenas o clone. A contagem de estados inclui 32 combinações em cada versão, 64 ao todo. Os relatórios anteriores descrevem os caminhos e versões que existiam na data de cada execução.

## Registro histórico — 12/12/2026

**Data:** 12/12/2026. Ambiente: Python 3.13.5, PHP 8.4.24, NumPy 2.3.5,
pandas 2.2.3, Linux. Foram executadas as etapas numéricas, com o motor
congelado e as entradas reduzidas do pacote. Sem acesso ao banco ativo e sem
chamadas a IA.

- 28 arquivos CSV regenerados e comparados com os resultados arquivados da
  revisão, sem divergência acima da tolerância estabelecida.
- 111 valores originalmente apresentados nas Tabelas 2–5 e na conclusão do
  artigo conferidos na precisão publicada.
- 800 IDs da Base A presentes em B; 625 novos registros elegíveis. Datas,
  notas, elegibilidade e pesos compartilhados preservados.
- WAPE exponencial 50, horizonte 50: 31,127126% em A e 29,157179% em B.

| Arquivo reexecutado | Linhas | Comparação |
|---|---:|---|
| `bootstrap.csv` | 48.000 | Conforme |
| `confiabilidade.csv` | 12 | Conforme |
| `correlacoes.csv` | 2 | Conforme |
| `cortes.csv` | 44.382 | Conforme |
| `cortes_comuns.csv` | 176 | Conforme |
| `cortes_invalidos.csv` | 3 | Conforme |
| `decomposicao.csv` | 18 | Conforme |
| `duplicacoes_dirigidas.csv` | 8 | Conforme |
| `erro_cobertura.csv` | 528 | Conforme |
| `estados.csv` | 10 | Conforme |
| `historico.csv` | 466 | Conforme |
| `janelas.csv` | 120 | Conforme |
| `mesmo_alvo.csv` | 88 | Conforme |
| `mesmo_alvo_cortes.csv` | 1.053 | Conforme |
| `novos.csv` | 10 | Conforme |
| `obra_apos_2006.csv` | 37 | Conforme |
| `obra_eras.csv` | 14 | Conforme |
| `obra_janelas.csv` | 4 | Conforme |
| `obra_paginas_em_branco.csv` | 0 | Conforme |
| `obra_partes.csv` | 12 | Conforme |
| `patentes_anual.csv` | 116 | Conforme |
| `patentes_correlacoes.csv` | 24 | Conforme |
| `perturbacoes.csv` | 18 | Conforme |
| `pesos.csv` | 43.098 | Conforme |
| `previsoes.csv` | 3.704 | Conforme |
| `series.csv` | 656 | Conforme |
| `sorteios.csv` | 400 | Conforme |
| `triangulacao.csv` | 21 | Conforme |

A comparação não verificou novamente os documentos históricos, as chamadas de
IA, o banco SQL integral ou os registros textuais de revisão. O resultado
`verificacao_execucao.json` registra a conferência numérica. A execução não é
uma avaliação independente por especialistas.
