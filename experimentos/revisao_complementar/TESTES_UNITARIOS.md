# Testes unitários

A revisão complementar registrou 69 verificações com êxito: 34 asserções para cada uma das duas implementações PHP e uma verificação da ponte APE. Vetores sintéticos em memória; tolerância absoluta de 10⁻¹², relativa zero. Resultados: [unitarios.csv](resultados/unitarios.csv).

- Onze notas 1: peso 14/225; onze notas 2: 98/225; onze notas 3: 1,5.
- Somas de impacto, confiabilidade e fator fundacional 8, 9 e 6: peso 0,49.
- Quatro pesos 0,40, 0,70, 0,20 e 0,90: acumulado 2,20; ordem de entrada não altera o total.
- Casos de rejeição, data ausente, ano futuro e rubrica ausente foram conferidos.
- WAPE indefinido se a soma de incrementos observados for zero; MAE permanece definido se houver previsões válidas.
- Há diferença de admissibilidade entre motores em históricos parciais. A verificação lexical de acentos da aplicação é separada dos testes matemáticos. Ela passou em `MAT_Refinado_0_1/tests/test_science.php` nesta revisão.

Não se infere validade historiográfica a partir de equivalência numérica. Este resumo não substitui o código necessário para reexecutar os testes.
