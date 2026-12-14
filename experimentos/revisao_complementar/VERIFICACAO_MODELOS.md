# Verificação dos modelos

A revisão complementar confrontou as onze regras de previsão em PHP com uma implementação de referência em Python. Foram conferidas 2.109 previsões válidas e 176 resultados agregados para as duas versões, séries quadrática e contagem, e horizontes de 10, 25, 50 e 100 anos. Tolerâncias das previsões: absoluta 10⁻⁸ e relativa 10⁻¹¹. O motor local exige histórico positivo adicional em certos casos; essa diferença não afetou os cortes históricos avaliados. Ver as condições no código e em ../../metodologia/MODELOS_DE_PREVISAO.md.

No horizonte de 50 anos, a aceleração local obteve 26,02% em A; o exponencial de 50 anos obteve 29,16% em B. O ajuste de Gompertz selecionou a maior assíntota da grade nas 13 origens distintas de B, o que limita a interpretação de um teto histórico. Não há superioridade universal demonstrada.

Tabelas: [modelos](resultados/modelos.csv), [previsões conferidas](resultados/conferencia_previsoes.csv), [ajustes de saturação](resultados/ajustes_saturacao.csv), [casos sem previsão](resultados/sem_previsao.csv). Os resultados foram extraídos da revisão complementar de 13/12/2026. Este conjunto de tabelas não é, por si só, uma reprodução completa do motor.
