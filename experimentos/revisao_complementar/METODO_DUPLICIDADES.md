# Como o MAT trata possíveis duplicações

A busca surgiu porque o Gemini podia extrair um mesmo acontecimento mais de uma vez, por exemplo no corpo do texto, em uma legenda e em outro capítulo. O objeto de comparação é o episódio histórico. Duas menções podem documentar o mesmo ato, enquanto títulos quase iguais podem identificar atos diferentes.

## Procedimento implementado

No acervo do Observatório, o [detector de candidatos](../../MAT_Refinado_0_1/app/DuplicateDetector.php) normaliza nomes, reconhece siglas e usa o maior valor entre a similaridade de Levenshtein normalizada e o Jaccard de termos. Os parâmetros padrão de geração de sugestões são similaridade de 0,82 e tolerância de cinco anos quando as datas estão disponíveis. Essas regras pertencem ao cadastro de marcos do Observatório.

Na curadoria do catálogo, o [módulo de duplicatas](../../MAT_Refinado_0_1/app/CuradoriaDuplicatas.php) organiza vínculos de `duplicatas_json` pelo par de identificadores. Mostra os motivos registrados, a direção do vínculo, a categoria, os termos em comum e o Jaccard dos títulos normalizados e a distância entre anos. Prefere o ano validado e assinala a incerteza quando usa o original. Um título equivalente sem distância conhecida ou com distância até cinco anos é uma pista forte. Uma data extraída pode se referir a outro fato da página.

A [tela de comparação](../../MAT_Refinado_0_1/views/duplicatas.php) apoia a decisão humana. Comparar quem fez o quê, sobre qual objeto, em qual local, fase e data. Examinar a passagem e as referências de cada registro, distinguindo fontes independentes de cópias. Página ou URL coincidente facilita a conferência, mas pode reunir vários eventos. Fontes diferentes também podem descrever um único evento.

| Situação | Tratamento |
|---|---|
| Mesmo ato, ainda que com títulos ou idiomas diferentes | Indicar a ficha principal, justificar a equivalência, vincular a secundária e preservar todas as fontes. |
| Invenção, aperfeiçoamento ou difusão | Manter eventos separados se houver contribuição ou ato distinguível e sustentado. Demonstrar um componente, melhorar seu funcionamento e adotá-lo em equipamentos são ocorrências potencialmente distintas. |
| Dúvida sobre ato ou data | Registrar pendência e pedir conferência. A similaridade textual não autoriza retirar um registro. |

**Efeito no cálculo.** O parecer registra a decisão fundamentada em `cur_log`. Marcar os eventos como distintos retira o vínculo recíproco, preservando o histórico. Indicar qual manter ou pedir revisão manual não apaga fichas nem muda automaticamente a elegibilidade. Se a duplicação for confirmada e formalizada pela curadoria, somente o representante deve entrar no cálculo do escopo revisto. A exclusão da cópia exige uma decisão separada, rastreável pelo ID principal, ID secundário, justificativa, fontes e versão. O [motor congelado](../../MAT_Refinado_0_1/app/TemporisFinal.php) filtra o estado `REJEITADO` e não deduz uma rejeição de um parecer. Nos testes de sensibilidade a omissão ocorre apenas em memória. Nenhuma decisão nova foi aplicada a A ou B.

## Auditoria complementar já registrada

A triagem posterior de B reuniu vínculos do refino de 15/11, grupos dirigidos e pares encontrados por semelhança. Para os pares automáticos, o procedimento comparou conjuntos de termos normalizados de título e descrição pelo índice de Jaccard. Usou a distância entre anos, a mesma página e URLs coincidentes após normalização. A regra lexical admitiu Jaccard de títulos de pelo menos 0,50, ou de pelo menos 0,25 com diferença de até três anos, página ou URL comum. Outra via exigiu descrição com pelo menos 0,50, título com pelo menos 0,10 e diferença de até três anos. Pares automáticos com RFC em ambos os títulos ou W3C em ambos eram descartados se a distância fosse maior que três anos. O exame dirigido podia incluir pares fora dessas regras.

| Classificação final da fila | Pares |
|---|---:|
| Triagem | 268 |
| Prováveis | 34 |
| Já distinguidos | 12 |
| Relacionados | 11 |
| Inconclusivos | 3 |
| **Total** | **328** |

Os valores resumem o arquivo de trabalho `AUDITORIA_DUPLICIDADES.csv` da revisão complementar, sem publicar pareceres individuais. Dos **34 pares prováveis**, 20 tinham os dois membros elegíveis e 14 tinham apenas um. Em dois dos 34 havia parecer prévio de que os eventos eram distintos. Os outros 32 não exibiam parecer anterior no campo consultado. A classificação não certifica nenhuma exclusão definitiva. Não há base para declarar 34 duplicações confirmadas. Um trio de registros, por exemplo, forma três pares e teria apenas duas cópias excedentes se todos descrevessem um único ato.

## Evidências e limites

A [triangulação documental](../../documentacao/TRIANGULACAO.md) examinou sete episódios. Para a publicação de *Opticks* e o voo dos irmãos Wright, três registros por evento motivaram um cenário dirigido que conserva o menor ID de cada grupo. Essa regra identifica um representante para o cálculo e não estabelece precedência documental. As [quatro omissões simuladas](resultados/duplicacoes_dirigidas.csv) reduzem K(2026) em 0,35778 em cada versão. A [rotina pública](scripts/triangulacao.py) confere esse efeito sem alterar as entradas.

Na [análise de sensibilidade](resultados/sensibilidade_duplicacoes.csv), a união sem repetição de vários grupos de suspeitas omitiu hipoteticamente 16 registros elegíveis de B. Restaram 1.276, K(2026) passou de 459,46 a 455,16 e o WAPE de 29,16% a 30,13%. Esse cenário inclui as quatro omissões anteriores. Não somar os dois totais. O agregado está publicado. A fila completa, o julgamento documental e a seleção ampliada não são reproduzidos pelo script público.
