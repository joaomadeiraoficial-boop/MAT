# Onze modelos de previsão do MAT

**Versão documental 1.0 — 12/12/2026.** Descrição da implementação congelada `MAT_Refinado_0_1/app/TemporisFinal.php`, cujo conteúdo corresponde ao commit de referência `a49e48321cb3eae9feee4cbc3e8b4c5112f9192b`. Não são ajustes novos. A revisão comparou os resultados principais do motor local e público; as condições de admissibilidade diferem em casos com histórico inicial nulo. O pacote público utiliza o motor arquivado no repositório, não a versão instalada fora dele.

## 1. Oito extrapolações diretas

Para corte $c$ e horizonte inteiro $h$, seja $k=K(c)$, $k_j=K(c-j)$, $[x]_+=\max(0,x)$, $r_j=[(k-k_j)/j]_+$ para $j=50,100$ e $r_-=[(k_{50}-k_{100})/50]_+$.

| Modelo | Nível previsto em c+h |
|---|---|
| Sem crescimento (`sem_avanco`) | $k$ |
| Linear 50 (`linear50`) | $L_{50}=k+hr_{50}$ |
| Linear 100 (`linear100`) | $L_{100}=k+hr_{100}$ |
| Exponencial 50 (`exponencial50`) | $E_{50}=k\exp\{\min(80,(h/50)\ln(k/k_{50}))\}$ |
| Exponencial 100 (`exponencial100`) | $E_{100}=k\exp\{\min(80,(h/100)\ln(k/k_{100}))\}$ |
| Aceleração local (`aceleracao`) | $k+[r_{50}s+as^2/2]_+$, com $a=(r_{50}-r_-)/50$ |
| Tendência amortecida (`amortecida`) | $k+r_{50}(1-d^h)/(1-d)$, com $d=0{,}5^{1/50}$ |
| Mediana (`mediana`) | $\operatorname{mediana}(L_{50},L_{100},E_{50})$ |

Na aceleração, $s=h$ se $a\ge0$ e $s=\min(h,[-r_{50}/a]_+)$ se $a<0$. A integração cessa quando a velocidade se anula. Na mediana, substitui-se $E_{50}$ ausente por $L_{50}$. O expoente 80 é um teto computacional. Os modelos requerem níveis positivos conforme a janela empregada; consulte `projetar` para os casos de admissibilidade. O amortecimento corresponde à redução da taxa pela metade após 50 passos anuais.

## 2. Ímpeto (`impeto`)

Para $t=c-200,c-180,\ldots,c-20$, formar $x_t=K(t)$ e $v_t=[K(t+20)-K(t)]/20$. Reter $x_t>0$, exigir no mínimo seis pares e amplitude de $\ln x_t$ de pelo menos 0,2. Com $m$ igual à média dos $x_t$ retidos, testar $\beta=-1,-0{,}9,\ldots,2{,}5$:

$$q_t=(x_t/m)^\beta,\quad \alpha=\left[\frac{\sum q_tv_t}{\sum q_t^2}\right]_+,\quad S=\sum(v_t-\alpha q_t)^2.$$

Descartar denominador menor que $10^{-15}$; escolher o primeiro par que minimiza S. A integração de Euler inicia em $z_0=k$ e usa $2h$ passos:

$$z_{j+1}=z_j+0{,}5\alpha(\max(z_j,10^{-12})/m)^\beta.$$

A previsão é $z_{2h}$, ou ausente se o ajuste for inválido, se o incremento for negativo ou não finito, ou se o próximo nível superar $10^{15}$.

## 3. Logístico (`logistico`) e Gompertz (`gompertz`)

Usar 11 pares $(x,y)$, com $x=-250,-225,\ldots,0$ e $y=K(c+x)>0$. Exigir pelo menos cinco níveis distintos após arredondamento a cinco casas. Para a assíntota L, testar os múltiplos de k: 1,05; 1,1; 1,2; 1,4; 1,7; 2,1; 2,8; 4; 6; 10; 20; 40. Exigir $q=y/L$ entre 0 e 1.

Ajustar por mínimos quadrados $\ell(x)=b+sx$ a $\ln(q/(1-q))$ no logístico ($s>0$) e a $\ln(-\ln q)$ em Gompertz ($s<0$). Definir $D(u)=\max(-100,\min(100,u))$:

$$P_{log}(x)=\frac{L}{1+\exp(D(-\ell(x)))},\qquad P_{Gom}(x)=L\exp[-\exp(D(\ell(x)))].$$

Escolher o primeiro L que minimiza $\sum_x[P(x)-y]^2$ na escala dos níveis; prever $\max(k,P(h))$. Sem ajuste admissível, o corte é ausente. A grade finita não constitui conhecimento de um limite tecnológico mundial.

## 4. Backtesting e erros

Os cortes começam em 1700, avançam 25 anos e respeitam $c+h\le2026$, para horizontes de 10, 25, 50 e 100 anos. As previsões são ajustadas até o corte; as notas históricas podem incorporar informação posterior, de modo que o teste não elimina todo vazamento de informação. As janelas se sobrepõem.

Defina $d=K(c+h)-K(c)$ e $e=\widehat K(c+h)-K(c)-d$. As métricas agregam incrementos, não o nível absoluto:

$$APE=100|e|/d\ (d>0),\quad WAPE=100\frac{\sum|e|}{\sum d}\ (\sum d>0),\quad MAE=\frac{\sum|e|}{n},\quad Bias=\frac{\sum e}{n}.$$

O erro individual fica indefinido quando d = 0; o corte pode contribuir ao numerador do WAPE. O MAE fornece magnitude absoluta na unidade da série. O controle sem crescimento tem WAPE de 100% quando há soma observada positiva. Erros acima de 100% são possíveis. Não confundir WAPE com média simples de APE ou probabilidade de acerto.

Saídas ausentes são excluídas, com registro de n. Em B, ímpeto a 100 anos não produziu previsão em dois cortes ponderados e um corte de contagem. A comparação em interseção dos cortes evita favorecer um modelo apenas por ausência de resultados. A retirada de um corte por vez fornece faixa descritiva de sensibilidade, não intervalo de confiança independente.

## 5. Contagem como controle

A série $N(t)$ conta os registros elegíveis. Pode ser submetida aos mesmos modelos, mas os erros de N e K referem-se a alvos diferentes. Como contraste auxiliar para o mesmo alvo, a previsão de incremento da contagem foi multiplicada por $K(c)/N(c)$, peso médio até o corte, e confrontada com o incremento observado de K. Trata-se de comparação exploratória.

Resultados: [`experimentos/revisao_complementar/resultados/`](../experimentos/revisao_complementar/resultados/),
com destaque para `modelos.csv`, `conferencia_previsoes.csv`,
`ajustes_saturacao.csv` e `sem_previsao.csv`. Para reproduzir, seguir
[`experimentos/revisao_complementar/README.md`](../experimentos/revisao_complementar/README.md)
e [`AMBIENTE.md`](../experimentos/revisao_complementar/AMBIENTE.md).

## 6. Admissibilidade e reprodução pública

O motor público do repositório admite um histórico parcial no caso sintético e
retorna `parcial = 3`. Uma instalação local fora do repositório pode conter
versão mais restritiva e retornar `parcial = null`. A diferença é de
**admissibilidade**, não de fórmula: ela decide se um corte com histórico
insuficiente produz previsão, sem alterar as equações nem os cortes históricos
já avaliados.

A reexecução pública confere 34 casos sintéticos do motor e reproduz os onze
modelos em Python: 176 agregados, 104 ajustes de saturação, 2.109 previsões
válidas e 3 casos sem previsão. As tolerâncias são absoluta \(10^{-8}\) e
relativa \(10^{-11}\) para as previsões. No horizonte de 50 anos, o exponencial
50 obteve WAPE de 31,127126% em A e 29,157179% em B; a aceleração local obteve
26,024544% em A. Não há superioridade universal demonstrada.

A reprodução é matemática, não validação histórica. O ajuste de Gompertz
selecionou a maior assíntota da grade nas 13 origens distintas de B, o que
limita a interpretação de um teto histórico. Ver
[`VERIFICACAO_PUBLICA.md`](../experimentos/revisao_complementar/VERIFICACAO_PUBLICA.md).

## 7. Comparações futuras

À medida que o catálogo crescer, pretende-se comparar os modelos atuais com métodos alternativos. Em cada rodada, todos os modelos deverão usar a mesma versão dos dados, a mesma variável-alvo e os mesmos cortes e horizontes. Para cada horizonte, convém registrar as previsões ausentes e comparar os erros nos cortes comuns aos modelos.

O MAE mede a magnitude do erro na unidade do alvo e o viés indica a direção média dos desvios. O WAPE exige soma positiva dos incrementos observados e requer cautela em séries não estacionárias. Outra possibilidade é investigar as métricas MASE e RMSSE, discutidas por [Hyndman (2025)](https://robjhyndman.com/hyndsight/wape.html). Para ambas, é preciso definir previamente a previsão de referência, dispor de histórico suficiente e calcular a escala com os erros dessa referência apenas no período de treino. Se o denominador for zero, a métrica fica indefinida. O MASE usa erros absolutos e o RMSSE dá maior peso a desvios grandes. Um indicador isolado não estabelece superioridade universal.
