---
title: Solutions
---

## Check yourself

::: answer chk:bay-test
1. The false positive rate is $1 - 0.9 = 0.1$, or 10%.
2. Of 10 000 people, 500 are ill: 400 have a positive result and 100 a negative result. The other 9500 are healthy: 950 have a positive result and 8550 a negative result. In total, 1350 results are positive and 8650 are negative.
3. $P(I \mid T) = \frac{400}{1350} = \frac{8}{27} \approx 0.30$ and $P(I \mid T^{c}) = \frac{100}{8650} = \frac{2}{173} \approx 0.012$.
:::

::: answer chk:bay-rule
1. $P(B) = 0.7 \cdot 0.2 + 0.1 \cdot 0.8 = 0.22$, and $P(A \mid B) = \frac{0.14}{0.22} = \frac{7}{11}$.
2. $\frac{0.99 \cdot 0.01}{0.99 \cdot 0.01 + 0.01 \cdot 0.99} = \frac{1}{2}$. Even with this good test, a positive result gives only an even chance.
3. The term $0.05 \cdot 0.99 = 0.0495$ in the denominator, the path through "healthy" to "positive".
:::

::: answer chk:bay-causes
1. $P(\text{not faulty}) = 1 - 0.021 = 0.979$, and the path through factory 3 has the probability $0.2 \cdot 0.95 = 0.19$. So the answer is $\frac{0.19}{0.979} = \frac{190}{979} \approx 0.19$.
2. Each box has the probability $\frac{1}{3}$, and $P(\text{gold} \mid \text{box } 1) = 1$, $P(\text{gold} \mid \text{box } 2) = \frac{1}{2}$, $P(\text{gold} \mid \text{box } 3) = 0$. The other coin is gold exactly when the box is box 1, and $P(\text{box } 1 \mid \text{gold}) = \frac{\frac{1}{3}}{\frac{1}{3} + \frac{1}{6}} = \frac{2}{3}$.
3. $P(H \mid C_1) = \frac{1}{3}$, $P(H \mid C_2) = P(H \mid C_3) = \frac{1}{2}$ and $P(H \mid C_4) = 0$. The denominator is $\frac{1}{4} \left( \frac{1}{3} + \frac{1}{2} + \frac{1}{2} \right) = \frac{1}{3}$. So $P(C_1 \mid H) = \frac{1}{4}$ and $P(C_2 \mid H) = \frac{3}{8}$.
:::

::: answer chk:bay-update
1. The odds are 1 to 4 and 9 to 1. The odds 3 to 7 give the probability $\frac{3}{10}$.
2. For a positive result, $\frac{0.8}{0.1} = 8$. For a negative result, $\frac{0.2}{0.9} = \frac{2}{9}$.
3. The odds before are 5 to 95, or $\frac{1}{19}$. After two positive results they are $\frac{1}{19} \cdot 8 \cdot 8 = \frac{64}{19}$, so the probability is $\frac{64}{83} \approx 0.77$.
:::

## Exercises

::: solution exr:bay-table
Of 10 000 people, 200 are ill: 190 positive and 10 negative. Of the 9800 healthy people, 980 are positive and 8820 negative. So $P(I \mid T) = \frac{190}{190 + 980} = \frac{19}{117} \approx 0.16$ and $P(I \mid T^{c}) = \frac{10}{10 + 8820} = \frac{1}{883} \approx 0.0011$.
:::

::: solution exr:bay-formula
$P(B) = 0.6 \cdot 0.3 + 0.2 \cdot 0.7 = 0.32$. $P(A \mid B) = \frac{0.18}{0.32} = \frac{9}{16}$. Also $P(B^{c}) = 0.68$ and $P(B^{c} \mid A) \cdot P(A) = 0.4 \cdot 0.3 = 0.12$, so $P(A \mid B^{c}) = \frac{0.12}{0.68} = \frac{3}{17}$.
:::

::: solution exr:bay-words
The sensitivity is 85%, the specificity is 92% and the base rate is 0.3%. Then
$$ P(I \mid T) = \frac{0.85 \cdot 0.003}{0.85 \cdot 0.003 + 0.08 \cdot 0.997} = \frac{0.00255}{0.08231} \approx 0.031. $$
About 3 in 100 positive results come from people with cancer.
:::

::: solution exr:bay-odds-convert
$\frac{1}{2}$ gives 1 to 1, $\frac{3}{4}$ gives 3 to 1, and $0.01$ gives 1 to 99. The odds 1 to 4 give $\frac{1}{5}$, and 5 to 2 give $\frac{5}{7}$.
:::

::: solution exr:bay-bags
$P(\text{red} \mid A) = \frac{3}{5}$ and $P(\text{red} \mid B) = \frac{1}{5}$, each bag with probability $\frac{1}{2}$. So $P(A \mid \text{red}) = \frac{\frac{3}{10}}{\frac{3}{10} + \frac{1}{10}} = \frac{3}{4}$.
:::

::: solution exr:bay-forecast
$\frac{0.9 \cdot 0.2}{0.9 \cdot 0.2 + 0.1 \cdot 0.8} = \frac{0.18}{0.26} = \frac{9}{13} \approx 0.69$.
:::

::: solution exr:bay-machines
The paths to "faulty" are $0.25 \cdot 0.05 = 0.0125$, $0.35 \cdot 0.04 = 0.014$ and $0.40 \cdot 0.02 = 0.008$, with the sum $0.0345$. So the probabilities are $\frac{125}{345} = \frac{25}{69} \approx 0.36$, $\frac{140}{345} = \frac{28}{69} \approx 0.41$ and $\frac{80}{345} = \frac{16}{69} \approx 0.23$.
:::

::: solution exr:bay-clinic
(a) 10 people, from the table of @ex:bay-table. (b) Of 10 000 patients, 3000 are ill: 2700 positive and 300 negative. Of the 7000 healthy patients, 350 are positive and 6650 negative. So $P(I \mid T) = \frac{2700}{3050} = \frac{54}{61} \approx 0.89$ and $P(I \mid T^{c}) = \frac{300}{6950} = \frac{6}{139} \approx 0.043$. In the clinic a positive result means much more, and a negative result means less.
:::

::: solution exr:bay-rare
$$ P(I \mid T) = \frac{0.99 \cdot 0.0001}{0.99 \cdot 0.0001 + 0.01 \cdot 0.9999} = \frac{99}{99 + 9999} = \frac{99}{10\,098} = \frac{1}{102}. $$
Multiply the top and the bottom by $10^6$ to get the whole numbers.
:::

::: solution exr:bay-taxi
Let $B$ be "the taxi was blue" and $S$ "the witness says blue". Then $P(S \mid B) = 0.8$ and $P(S \mid B^{c}) = 0.2$. So $P(B \mid S) = \frac{0.8 \cdot 0.15}{0.8 \cdot 0.15 + 0.2 \cdot 0.85} = \frac{0.12}{0.29} = \frac{12}{29} \approx 0.41$. The taxi was more likely green, although the witness is right 80% of the time.
:::

::: solution exr:bay-what-specificity
(a) $P(I \mid T) \ge \frac{1}{2}$ means that the path through "ill" is at least the path through "healthy": $s \cdot 0.01 \ge 0.05 \cdot 0.99 = 0.0495$. This needs $s \ge 4.95$, but $s \le 1$. (b) Let $f$ be the false positive rate. We need $0.9 \cdot 0.01 \ge f \cdot 0.99$, so $f \le \frac{0.009}{0.99} = \frac{1}{110}$. The specificity must be at least $\frac{109}{110} \approx 99.1\%$.
:::

::: solution exr:bay-plus-minus
The odds before are $\frac{1}{19}$. The likelihood ratios are 8 for a positive result and $\frac{2}{9}$ for a negative result. So the odds after are $\frac{1}{19} \cdot 8 \cdot \frac{2}{9} = \frac{16}{171}$, and the probability is $\frac{16}{187} \approx 0.086$.
:::

::: solution exr:bay-four-doors
You lose by a change only when the car is behind door 1, which has the probability $\frac{1}{4}$. In each other case, the host must leave the car behind the last closed door. So a change wins with probability $\frac{3}{4}$. With Bayes' rule: let the host leave door 4 closed. Then $P(H \mid C_1) = \frac{1}{3}$, $P(H \mid C_4) = 1$ and $P(H \mid C_2) = P(H \mid C_3) = 0$, so $P(C_4 \mid H) = \frac{\frac{1}{4}}{\frac{1}{12} + \frac{1}{4}} = \frac{3}{4}$.
:::

::: hint exr:bay-raise
For (a), the numerators add up to the denominator. For (b), divide the equation of @thm:cnd-swap by $P(A_j) \cdot P(B)$.
:::

::: solution exr:bay-raise
(a) The $k$ answers have the same denominator, and their numerators add up to $P(B \mid A_1) P(A_1) + \dots + P(B \mid A_k) P(A_k)$, which is the denominator. So the sum is 1. (b) By @thm:cnd-swap, $\frac{P(A_j \mid B)}{P(A_j)} = \frac{P(B \mid A_j)}{P(B)}$. The left side is greater than 1 exactly when the right side is greater than 1. So the evidence $B$ makes a cause more likely exactly when that cause makes $B$ more likely than it is on average.
:::

::: hint exr:bay-order
Use @thm:bay-odds twice, and note that $L_1 L_2 = L_2 L_1$. For the pair, use independence to write $P(T_1 \cap T_2 \mid I) = P(T_1 \mid I) \cdot P(T_2 \mid I)$.
:::

::: solution exr:bay-order
Let $o$ be the odds before. In the order test 1 then test 2, @thm:bay-odds gives $L_1 o$ after the first result and $L_2 L_1 o$ after the second. In the other order it gives $L_1 L_2 o$. The two numbers are equal, so the probabilities are equal. For the pair of results, the independence for ill people and for healthy people gives
$$ \frac{P(T_1 \cap T_2 \mid I)}{P(T_1 \cap T_2 \mid I^{c})} = \frac{P(T_1 \mid I) \, P(T_2 \mid I)}{P(T_1 \mid I^{c}) \, P(T_2 \mid I^{c})} = L_1 L_2. $$
:::

::: hint exr:bay-random-host
If the car is behind door 3 and he opens door 3, no goat is behind it.
:::

::: solution exr:bay-random-host
If the car is behind door 1, he opens door 3 with probability $\frac{1}{2}$, and a goat is always behind it: $P(G \mid C_1) = \frac{1}{2}$. If the car is behind door 2, he opens door 3 with probability $\frac{1}{2}$, and a goat is behind it: $P(G \mid C_2) = \frac{1}{2}$. If the car is behind door 3, the event $G$ cannot happen: $P(G \mid C_3) = 0$. The denominator is $\frac{1}{3} \left( \frac{1}{2} + \frac{1}{2} + 0 \right) = \frac{1}{3}$, so $P(C_1 \mid G) = P(C_2 \mid G) = \frac{\frac{1}{6}}{\frac{1}{3}} = \frac{1}{2}$. A change neither helps nor hurts.
:::

::: hint exr:bay-blood
Count the people with the blood type in the city.
:::

::: solution exr:bay-blood
The person who left the blood has the type. Of the other 199 999 people, about $\frac{199\,999}{1000} \approx 200$ have the type too. The man was chosen only because he has the type, so he is like one person chosen at random from the about 201 people with the type. The probability that he left the blood is about $\frac{1}{201}$, not $1 - \frac{1}{1000}$.
:::

::: hint exr:bay-many-tests
Each positive result multiplies the odds by 18. For (b), the odds $L^n o$ grow without bound, and the probability is $\frac{\text{odds}}{1 + \text{odds}}$.
:::

::: solution exr:bay-many-tests
(a) The odds before are $\frac{1}{99}$, and the probability is at least 0.999 when the odds are at least 999. After $n$ positive results the odds are $\frac{18^n}{99}$. For $n = 3$ this is $\frac{5832}{99} \approx 59$, too small. For $n = 4$ it is $\frac{104\,976}{99} \approx 1060$, which is enough. So 4 positive results are needed, and the probability is then about 0.9991.

(b) Let $o > 0$ be the odds before. After $n$ positive results the odds are $L^n o$, and the probability is $p_n = \frac{L^n o}{1 + L^n o} = 1 - \frac{1}{1 + L^n o}$. Since $L > 1$, $L^n$ grows without bound, so $\frac{1}{1 + L^n o}$ tends to 0 and $p_n$ tends to 1.

(c) Let $L_{+}$ and $L_{-}$ be the likelihood ratios of a positive and a negative result, and $o$ the odds before. By @thm:bay-odds for each result in turn, the odds after are $o \cdot L_{+}^{k} \cdot L_{-}^{m}$. The order of the results does not matter.
:::
