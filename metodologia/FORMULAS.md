# Formulação matemática do Índice Têmporis

**Versão documental 1.0 — 12/12/2026.** A regra vigente e os cenários foram conferidos com o artigo original, os CSVs da revisão e o módulo `TemporisFinal.php` do commit público `065c9cd3cd234a171d2eb68ac95c29ea6444cbf3`. Nenhuma nota histórica foi alterada.

## 1. Componentes e peso individual

Sejam $S_{I,i}$, $S_{C,i}$ e $S_{F,i}$ as somas das quatro rubricas de impacto, quatro de confiabilidade e três de fator fundacional, respectivamente (notas inteiras de 1 a 3):

$$I_i=1+9\frac{S_{I,i}}{12},\qquad C_i=\frac{S_{C,i}}{12},\qquad F_i=1+0{,}5\frac{S_{F,i}}{9}.$$

$$w_i=\left(\frac{I_i}{10}\right)^2 C_iF_i.$$

Para notas completas nessa escala, $4\le I_i\le10$, $1/3\le C_i\le1$, $7/6\le F_i\le1{,}5$; logo $0{,}062222\ldots\le w_i\le1{,}5$. A potência 2 amplia o contraste entre impactos, a confiabilidade atenua e o fator fundacional acrescenta relevância habilitadora. Essas escolhas são exploratórias, não constantes empíricas universais.

**Exemplo hipotético:** somas 8, 9 e 6 produzem $I=7$, $C=0{,}75$, $F=4/3$ e $w=0{,}49$. No exemplo da roda com raios da apresentação, somas hipotéticas 10, 10 e 8 produzem $I=8{,}5$, $C=5/6$, $F=13/9$ e $w\approx0{,}869676$. Os exemplos não constituem avaliações históricas validadas.

## 2. Índice acumulado e velocidade

$$K(t)=\sum_{i:\,t_i\leq t}w_i.$$

O ano calculável $t_i$ define a posição temporal. A regra não depende de ano-base. A soma é crescente por construção, sem descontar obsolescência, perda de conhecimento ou tecnologias abandonadas. Não representa diretamente um estoque de tecnologias em uso.

$$V(a,b)=\frac{K(b)-K(a)}{b-a},\qquad b>a.$$

O incremento inclui acontecimentos em $(a,b]$. A mudança $V(1950,2000)-V(1900,1950)$ descreve o contraste das duas janelas, não uma lei mundial de aceleração. Não confundir aumento do acumulado com aumento de sua velocidade.

## 3. Transformações anteriores de visualização

Com ano de referência $b$ tal que $K(b)>0$:

| Transformação | Expressão |
|---|---|
| Proporcional | $100K(t)/K(b)$ |
| Legada | $100[K(t)/K(b)]^{0{,}65}$ |
| Logarítmica | $100\ln[1+K(t)]/\ln[1+K(b)]$ |

A escala 1900 = 100 empregada em gráficos é opcional. Não integra a formulação vigente. O motor também dispõe de uma escala opcional de potência 1,25, não usada como regra principal. Transformar a visualização não acrescenta evidência histórica nem representa ajuste preditivo.

## 4. Ponderações alternativas e sensibilidade

Com $u_i=I_i/10$ e $f_i=F_i/1{,}5$:

- Linear: $u_iC_iF_i$.
- Geométrica: $(u_iC_if_i)^{1/3}$.
- Média aritmética: $(u_i+C_i+f_i)/3$.
- Contagem simples: $w_i=1$.
- Expoentes 1; 1,5; 2; 3: $u_i^pC_iF_i$.
- Sem confiabilidade: fixar $C_i=1$; sem fator fundacional: fixar $F_i=1$.
- Bônus fundacional alternativo: $F_i=1+\gamma S_{F,i}/9$, com $\gamma=0{,}25$ ou $0{,}75$.
- Retirada de uma rubrica: excluir sua contribuição e dividir pela nova soma máxima do grupo, ou seja, três vezes a quantidade remanescente de rubricas.
- Filtros de estados e cenários de data inicial/final: recalcular com os mesmos pesos, variando apenas inclusão ou posição temporal.

As magnitudes absolutas de séries com escalas diferentes não devem ser comparadas como se compartilhassem uma unidade. A análise examina variações dentro de cada cenário.

## 5. Experimentos estocásticos da revisão

Para cada base, 200 perturbações independentes das notas: movimentos −1, 0 e +1 com probabilidades 0,05; 0,90; 0,05, limitados a [1,3]. Sementes `410000 + 1000*idx + i`, com `idx=0` para A, `idx=1` para B e `i=0..199`. Recalcular todos os pesos quadráticos. A limitação nos extremos pode introduzir assimetria; não se trata de estimativa de erro real dos avaliadores.

Bootstrap exploratório: 2.000 reamostragens de n registros com reposição para cada base, usando `default_rng(20261212+idx)` e multiplicidades multinomiais. Os percentis de 2,5% e 97,5% das velocidades das janelas (50 anos, avanço de 25) descrevem a sensibilidade à reamostragem dos registros observados. Não medem omissões históricas nem corrigem seleção enviesada ou dependência entre marcos.

Os resultados e scripts correspondentes estão em [experimentos](../experimentos/revisao_complementar/README.md). Os modelos e métricas de previsão estão em [MODELOS_DE_PREVISAO.md](MODELOS_DE_PREVISAO.md).
