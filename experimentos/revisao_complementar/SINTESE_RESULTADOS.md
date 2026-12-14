# Síntese científica da segunda revisão complementar

Resultados da revisão de 13/12/2026. A [verificação pública](VERIFICACAO_PUBLICA.md) informa quais etapas foram reexecutadas e quais dependem de dados privados.

| Ensaio | Resultado e interpretação | Evidência |
|---|---|---|
| Verificação matemática | 69 verificações unitárias aprovadas; 2.109 previsões válidas e 176 resultados agregados conferidos em Python. Há diferença de admissibilidade de históricos parciais entre motores. Não demonstra validade histórica. | `TESTES_UNITARIOS.md`, `VERIFICACAO_MODELOS.md` |
| Ampliação | 136 e 326 inclusões elegíveis em 1901–1950 e 1951–2000; pesos médios 0,5045 e 0,4720; contribuições 68,62 e 153,87. Predomina a quantidade de inclusões. | `resultados/decomposicao_ampliacao.csv` |
| Possíveis duplicações | Em B, omitir 16 registros hipotéticos reduz 1.292 para 1.276 elegíveis, K(2026) de 459,46 para 455,16 e eleva WAPE de 29,16% para 30,13%. O sinal do contraste permanece. Não são duplicações comprovadas nem exclusões definitivas. | `resultados/sensibilidade_duplicacoes.csv` |
| Persistência | Em B, nota 2 fixa resulta em K(2026)=445,25; retirada com reescala, 431,11; vigente, 459,46. A direção das taxas permanece. | `SENSIBILIDADE_PERSISTENCIA.csv` |
| Incerteza | Bootstrap em blocos de cinco anos: faixa percentílica do contraste de taxas −0,36 a 0,18 em A; 1,14 a 2,14 em B. Condicional ao catálogo. | `INCERTEZA_JANELAS.md`, `resultados/intervalos.csv` |
| Contagem | WAPE convertido 36,80% e 46,80%, frente a 31,13% e 29,16% da ponderada no exponencial 50/50. Não demonstra superioridade universal; seleção permanece retrospectiva. | `COMPARACAO_CONTAGEM.csv` |

O WAPE é medida descritiva calculada sobre incrementos não negativos; seu denominador deve ser positivo. A comparação entre séries de magnitudes distintas exige cautela. Hyndman (2025) discute limitações em séries não estacionárias e métricas alternativas: https://robjhyndman.com/hyndsight/wape.html. MASE e RMSSE são possibilidades futuras, não resultados executados nesta revisão.

O motor desta versão reconhece as marcas explícitas de B. A reconstrução dos registros originais de IA e a homologação historiográfica continuam fora do alcance da reprodução numérica.
