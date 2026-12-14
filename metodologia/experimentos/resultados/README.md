# Experimentos — resultados

Estes registros identificam a etapa do catálogo usada em cada execução. Para reproduzir a versão ampliada de 12/12/2026, consulte as [instruções](../../../reproducao/INSTRUCOES.md).

## Triagem assistida de 750 candidatos

Pasta: [`triagem_750/`](triagem_750/)

| Arquivo | Conteúdo |
| --- | --- |
| `METRICAS.json` | Contagens, distribuição de notas, estados de revisão e hash do dump |
| `RELATORIO_DA_TRIAGEM_750.md` | Relatório legível da triagem |
| `FILA_COMPLETA_750.csv` | Fila operacional completa |
| `TRIAGEM_DE_ESCOPO.csv` | Classificação de escopo |
| `AUDITORIA_PRIORITARIA.csv` | Casos que exigem conferência prioritária |
| `PROBLEMAS_DE_INTEGRIDADE.csv` | Inconsistências detectadas |
| `EXEMPLOS_CONFERENCIA_DOCUMENTAL.csv` | Amostra para conferência de fontes |
| `MAT_FILA_CURADORIA_750.xlsx` | Planilha de trabalho da curadoria |

Resumo da execução (`METRICAS.json`): 750 candidatos, 8.250 critérios, 1.114
fontes, 75 rodadas; 110 candidatos com as 11 notas preenchidas, 640 com notas
incompletas e 5.950 critérios sem evidência. A triagem **não** aprova nem
homologa marcos.

## WAPE por base (registros históricos)

Números preservados de testes anteriores; não são leituras automáticas da
curadoria atual.

| Base | Elegíveis | Cortes conferidos | WAPE |
| --- | --- | --- | --- |
| **07/11/2026** (snapshot / Base A) | 667 de 800 | 5,92% · 6,08% · 0,19% | 31,13% |
| **12/11/2026** (ensaio da Fórmula Final) | 1.257 informados | registro preservado, não reexecutado | 29,20% |
| **16/11/2026** (`mat_temporis_curadoria`) | 1.292 de 1.538 | 1,94% · 1,28% · 16,65% | 29,16% |

Notas:

- O erro de 0,19% do corte 1900–1950 na base de 07/11 **não se repete** na base
  de 16/11 (16,65%). O catálogo foi ampliado entre as duas execuções.
- A base de 16/11 foi reprocessada por ferramenta externa, com o motor original,
  e produziu exatamente os mesmos números (1,94% · 1,28% · 16,65%, WAPE 29,16%,
  1.292 elegíveis de 1.538, 16.918 critérios).
- O WAPE é erro agregado retrospectivo; não é intervalo de confiança nem
  previsão de erro futuro.

## Reprodução

- [O teste do snapshot](../../../MAT_Refinado_0_1/tests/test_previsoes_50_anos_snapshot.php) reproduz os cortes e o WAPE da
  Base A.
- A Base A versionada está em [`../../../reproducao/base_A.json`](../../../reproducao/base_A.json).
- Metodologia dos cálculos: [`../../FORMULAS.md`](../../FORMULAS.md).
