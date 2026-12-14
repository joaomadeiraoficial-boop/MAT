# Versões do catálogo e proveniência

Documentação inicial de 12/12/2026, complementada em 14/12/2026. A Base A e o catálogo ampliado (B) representam etapas sucessivas do mesmo levantamento historiográfico, com a mesma metodologia.

| Etapa | Identificação | Candidatos | Elegíveis | Finalidade |
|---|---|---:|---:|---|
| Seleção inicial | Etapa exploratória | 54 | Não estabelecido | Motivação da metodologia; abandonada como base experimental |
| Base A | Exportação congelada 07/11/2026 | 800 | 667 | Experimentos originais e reprodução |
| Atlas | Visualização 20/11/2026 | 1.538 | Não demonstrado pelo painel | Distribuição de candidatos: 1.408 com ano e 130 sem ano |
| Catálogo ampliado (B) | Exportação disponível 12/12/2026 | 1.538 | 1.292 | Novos experimentos de sensibilidade |

## Conferência da exportação de 30/11/2026

A exportação isolada de 30/11 foi recuperada após a comparação inicial de 26/11 com 12/12. As três cópias privadas identificam o banco `mat_temporis_curadoria`. As datas e os horários abaixo são os que constam nos próprios arquivos.

| Data de 2026 | Proveniência | Evidência de conferência |
|---|---|---|
| 26/11 | Backup SQL compactado do MariaDB, concluído às 15h58min48s | Referência anterior à exportação recuperada. |
| 30/11 | Exportação SQL do phpMyAdmin 5.2.1, gerada às 14h06 | O histórico coincide também com a exportação avulsa de `cur_log` do mesmo horário. |
| 12/12 | Exportação SQL do phpMyAdmin 5.2.1, gerada às 15h23 | O SHA-256 confere com a entrada privada de 12/12 registrada na [proveniência dos dados](../experimentos/revisao_complementar/dados/PROVENIENCIA.json). |

Os arquivos de 30/11 e 12/12 diferem apenas na linha do cabeçalho que informa a geração. Para comparar os três arquivos, foram conferidas as chaves e todos os campos de cada linha nas quatro tabelas abaixo, independentemente da ordem dos registros.

| Tabela | Chave de comparação | Registros em cada exportação | Divergências |
|---|---|---:|---:|
| `cur_candidatos` | Identificador do candidato | 1.538 | 0 |
| `cur_criterios` | Candidato e código da rubrica | 16.918 | 0 |
| `cur_fontes` | Candidato e identificador da fonte | 2.924 | 0 |
| `cur_log` | Identificador do registro de histórico | 3.525 | 0 |

Coincidem os anos originais e validados, as onze rubricas por candidato, inclusive notas ausentes, os estados de curadoria, as fontes e os registros de revisão. A [cronologia das aprovações](../prompts/RASTREABILIDADE_IA.md#cronologia-das-propostas-e-aprovações) situa as 43 divergências entre campos em etapa anterior às três exportações.

Com as [regras vigentes](../experimentos/revisao_complementar/scripts/comum.py), os anos de cálculo e a elegibilidade dos 1.538 candidatos coincidem com os [dados numéricos publicados](../experimentos/revisao_complementar/dados/base_b.json). Os 1.292 pesos dos elegíveis coincidem integralmente, assim como os indicadores de provisoriedade e insuficiência documental. A recuperação não altera os resultados nem a referência de 12/12 adotada para B.

Para consultar o ano bibliográfico, prefira o [banco sanitizado](../MAT_Refinado_0_1/instalacao/banco/mat_temporis_curadoria.sql.gz), que preserva o texto de `cur_fontes.ano`. Em 261 referências do [JSON do catálogo](catalogo_ampliado.json), a representação inteira desse campo perdeu informação. Em 145 casos consta zero e em 116 consta apenas o número inicial. Essa diferença de formato entre SQL e JSON não afeta as datas dos acontecimentos usadas no índice.

## Filtros de inclusão

| Situação | A | B |
|---|---:|---:|
| Candidatos | 800 | 1.538 |
| Rejeitados | 3 | 3 |
| Excluídos adicionalmente por notas incompletas | 0 | 113 |
| Excluídos adicionalmente por ano ausente | 130 | 130 |
| Excluídos adicionalmente por ano posterior a 2026 | 0 | 0 |
| Elegíveis | 667 | 1.292 |
| Aprovados entre elegíveis | 543 | 1.140 |
| Notas provisórias entre elegíveis | 556 | 556 |
| Evidência insuficiente entre elegíveis | 265 | 265 |
| Homologados entre elegíveis | 0 | 0 |

Os quatro últimos estados não são categorias excludentes. A datação computacional não comprova precisão histórica. A aprovação interna não equivale a homologação.

## Comparação dos registros comuns

Os 800 identificadores de A estão presentes em B. A auditoria do Codex encontrou igualdade nos anos, onze notas, pesos e elegibilidade dos registros compartilhados. Sete estados de aprovação e três contagens de fontes mudaram, sem efeito sobre os pesos. B acrescentou 738 candidatos, 625 deles elegíveis. Destes, 136 pertencem a 1901–1950 e 326 a 1951–2000. O incremento assimétrico explica a inversão das velocidades das duas janelas examinadas.

| Cenário quadrático | A | B |
|---|---:|---:|
| K(1900) | 99,514531 | 152,155573 |
| K(1950) | 125,620078 | 246,876565 |
| K(2000) | 147,900095 | 423,022610 |
| K(2026) | 155,486207 | 459,462804 |
| V(1900,1950) | 0,522111 | 1,894420 |
| V(1950,2000) | 0,445600 | 3,522921 |

A ampliação explica a divergência numérica, mas não garante representatividade histórica do catálogo ampliado.

A [proveniência](../experimentos/revisao_complementar/dados/PROVENIENCIA.json) identifica as entradas e separa as fontes privadas dos arquivos distribuídos. As [versões reduzidas](../experimentos/revisao_complementar/dados/) permitem executar os cálculos sem o livro ou os bancos de trabalho.
