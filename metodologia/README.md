# Metodologia — MAT / Índice Têmporis

Esta pasta reúne a metodologia científica do MAT, os modelos de previsão e os
experimentos. A documentação complementar de arquitetura, cobertura e validação
está em [`../documentacao/`](../documentacao/ARQUITETURA.md).

| Documento | Conteúdo |
| --- | --- |
| [`RUBRICAS.md`](RUBRICAS.md) | Manual das 11 rubricas, escala 1–3 e registro de evidências |
| [`ORIGEM_DAS_RUBRICAS.md`](ORIGEM_DAS_RUBRICAS.md) | Inspiração historiográfica e escolhas autorais das onze rubricas |
| [`MANUAL_OPERACIONAL_RUBRICAS.md`](MANUAL_OPERACIONAL_RUBRICAS.md) | Critérios propostos para o piloto de avaliação independente |
| [`FORMULAS.md`](FORMULAS.md) | Formulação matemática do peso, de `K(t)`, velocidades e sensibilidades |
| [`MODELOS_DE_PREVISAO.md`](MODELOS_DE_PREVISAO.md) | Os 11 modelos, backtesting, APE/WAPE/MAE/Bias |
| [`CRITERIOS_DE_ACEITACAO.md`](CRITERIOS_DE_ACEITACAO.md) | Escopo, seis critérios de conferência e elegibilidade computacional |
| [`experimentos/`](experimentos/README.md) | Scripts e resultados versionados; pacote de reprodução externo |

Documentos relacionados:

- [`../documentacao/COBERTURA.md`](../documentacao/COBERTURA.md) — cobertura editorial e contraste com patentes.
- [`../documentacao/TRIANGULACAO.md`](../documentacao/TRIANGULACAO.md) — triangulação de sete acontecimentos.
- [`../documentacao/VERIFICACAO.md`](../documentacao/VERIFICACAO.md) — registro de reexecução e conferência.
- [`../reproducao/VERSOES_DO_CATALOGO.md`](../reproducao/VERSOES_DO_CATALOGO.md) — Base A, catálogo ampliado e proveniência.
- [`../documentacao/VALIDACAO_FUTURA.md`](../documentacao/VALIDACAO_FUTURA.md) — protocolo proposto para o TCC II.

## Princípio central

O MAT produz um **estoque catalogado e ponderado de marcos tecnológicos**, não
uma medida de toda a inovação mundial. O índice depende de decisões de
curadoria (inclusão, datação e notas) e, por isso, a metodologia separa
explicitamente:

- **dado extraído ou proposto por IA** — não é validação;
- **nota provisória** — não é homologação;
- **`APROVADO` no sistema** — é um status administrativo da curadoria;
- **homologação** — ato separado, auditável, que ainda não equivale a verdade
  histórica definitiva nem confirma a hipótese de aceleração.

## Relação com o site

O site em [`../MAT_Refinado_0_1/`](../MAT_Refinado_0_1/) é a implementação de
referência desta metodologia:

| Página | Papel |
| --- | --- |
| `index.php?page=temporis` | Índice bruto `K(t)`, séries, velocidades e detalhes da curadoria |
| `index.php?page=projecoes` | Projeções por modelo e horizonte, WAPE e comparação de métodos |
| `index.php?page=backtesting` | Comparação exploratória dos modelos e cortes históricos |
| `index.php?page=demonstracao_formulas` | Cálculo do peso e de `K(t)` |
| `index.php?page=metodo` | Fundamentação e versões históricas da formulação |

Código de referência: [`app/TemporisFinal.php`](../MAT_Refinado_0_1/app/TemporisFinal.php)
(peso, índice e modelos) e [`app/AssistenteCientifico.php`](../MAT_Refinado_0_1/app/AssistenteCientifico.php)
(rubricas e orientações de nota).

## Versão da metodologia

A formulação vigente é a de **12 de novembro de 2026** (Fórmula Final com
impacto quadrático). Formulações anteriores permanecem documentadas apenas
para comparação histórica. O detalhamento das mudanças está em
[`../reproducao/VERSOES.md`](../reproducao/VERSOES.md).
