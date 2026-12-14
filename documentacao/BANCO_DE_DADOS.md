# Banco de dados — MAT

Três bancos independentes, todos em `utf8mb4`. Os dumps desta revisão não carregam contas de usuários. Consulte o [guia de importação e sanitização](../MAT_Refinado_0_1/instalacao/banco/LEIA-ME.md).

## 1. `mat_observatorio` — acervo

Esquema: `MAT_Refinado_0_1/database/schema.sql` (v6.2).

| Tabela | Papel |
| --- | --- |
| `usuarios` | Operadores; senha com `password_hash`. Não exportar |
| `marcos` | Marco histórico: título, ano (negativo para a.C.), precisão, categoria, descrição, procedência e avaliação |
| `fontes` | Metadados bibliográficos |
| `marco_fontes` | Relação N:N com papel, trecho e página |
| `import_lotes` / `import_itens` | Staging de importação CSV; linha bruta em JSON |
| `revisoes` | Log de criação/edição, com antes e depois |
| `duplicate_candidates` | Pares possivelmente duplicados, sempre revisáveis |

Campos de escopo relevantes em `marcos`: `natureza`,
`sugestao_elegibilidade` (não vinculante), `elegibilidade_temporis` (parecer
humano), `motivo_escopo`, `escopo_revisado`, `incluir_temporis`.

`marcos.status`: `demonstracao`, `importado`, `pendente`, `aprovado`,
`rejeitado`. **Só `aprovado` participa da Têmporis.**

## 2. `mat_temporis_curadoria` — curadoria de trabalho

Esquema: `MAT_Refinado_0_1/database/curadoria_cientifica_schema_novo.sql`.

| Tabela | Papel |
| --- | --- |
| `cur_candidatos` | Candidato extraído, com data original/validada, categoria, estado de revisão e textos operacionais |
| `cur_criterios` | 11 rubricas por candidato: `codigo`, `nota` 0–3 ou `NULL` (as bases históricas usam 1–3), `situacao`, justificativa, evidências e pendências |
| `cur_fontes` | Fontes do dossiê por candidato |
| `cur_rodadas` | Rodadas de curadoria |
| `cur_log` | Trilha de ações |
| `cur_triagem_assistida` / `cur_triagem_assistida_log` | Tabelas auxiliares da triagem de 750 (não alteram a curadoria) |

Estados de `estado_revisao_humana` observados: `NAO_REVISADO`, `EM_REVISAO`,
`APROVADO`, `REJEITADO`. `homologado` é um ato separado.

### Contagens de referência (exportação de 2026-12-12)

| Item | Total |
| --- | --- |
| Candidatos | 1.538 |
| Elegíveis | 1.292 |
| Aprovados entre elegíveis | 1.140 |
| Provisórios entre elegíveis | 556 |
| Com alerta entre elegíveis | 265 |
| Homologados | 0 |
| Critérios | 16.918 |
| Fontes | 2.924 |
| Rodadas | 166 |

Esses números mudam com a curadoria. O retrato versionado está em
`reproducao/catalogo_ampliado.json`.

## 3. `mat_final_curadoria` — base histórica isolada

Base de leitura do MAT Final, com a mesma estrutura `cur_*`. É a base do
snapshot de **07/11/2026**:

- 800 candidatos;
- 8.800 critérios (11 por candidato);
- 667 elegíveis para o cálculo.

Arquivos:

| Arquivo | Conteúdo |
| --- | --- |
| `MAT_Refinado_0_1/instalacao/temporis_final_snapshot.json` | Snapshot JSON (fonte de fallback do site) |
| `reproducao/base_A.json` | Cópia idêntica do snapshot para reprodução |
| `MAT_Refinado_0_1/instalacao/banco/mat_final_curadoria_snapshot.sql.gz` | Dump comprimido equivalente |

As duas cópias SQL de A contêm 800 candidatos. Use o snapshot de 07/11 para a verificação histórica e importe cada cópia em instância separada. Os hashes estão no [guia dos bancos](../MAT_Refinado_0_1/instalacao/banco/LEIA-ME.md).

## 4. Critérios de participação no Observatório

Um marco entra no cálculo somente com **todos** os itens:

1. `status = aprovado`;
2. escopo revisado como **SIM**;
3. `incluir_temporis = 1`;
4. fonte formalmente vinculada em `marco_fontes`;
5. 11 notas completas, com justificativa;
6. data utilizável.

Texto livre no campo `fonte` não basta. Nota provisória não é homologação.

### Elegibilidade computacional da curadoria

Na coorte de `cur_candidatos`, `TemporisFinal::processar` aplica outro filtro,
mais permissivo: exclui, nesta ordem, rejeitados, registros sem todas as 11
notas aceitas pelo código, registros sem ano calculável e registros posteriores
ao ano-limite (2026 nos experimentos). **Não há exigência obrigatória de
`APROVADO` ou homologação para a coorte ampla.** Por isso, elegibilidade,
aprovação, qualidade documental e homologação são conceitos distintos.
Detalhes em [`../metodologia/CRITERIOS_DE_ACEITACAO.md`](../metodologia/CRITERIOS_DE_ACEITACAO.md).

## 5. Integridade e migrações

- Verificação: `database/verificacao_consistencia_curadoria.sql` e
  `cli/verificar_consistencia_db.php`.
- Migrações: `database/migrations/`.
- Antes de qualquer importação: backup do banco e de `config.local.php`.
- O dump de snapshot é instalado por
  `MAT_Refinado_0_1/ops/INSTALAR_SNAPSHOT_MAT_FINAL.ps1`, que localiza a raiz
  do projeto e importa o `.sql.gz`.
- Diagnóstico pós-instalação:
  `MAT_Refinado_0_1/ops/MAT_DIAGNOSTICO_POS_INSTALACAO.sql`.

## 6. O que nunca versionar

- Dumps de `usuarios` ou de qualquer tabela com dados pessoais.
- `config.local.php`.
- Chaves de API e tokens.
- Bancos temporários de teste.

## 7. Relação com a metodologia

As notas de `cur_criterios` alimentam as dimensões `I`, `C` e `F` descritas em
[`../metodologia/FORMULAS.md`](../metodologia/FORMULAS.md).
As regras de aceitação estão em
[`../metodologia/CRITERIOS_DE_ACEITACAO.md`](../metodologia/CRITERIOS_DE_ACEITACAO.md).
