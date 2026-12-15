---
title: Solutions
---

## Check yourself

::: answer chk:cnd-restrict
1. The new sample space is $\{3, 4, 5, 6\}$, and 4 and 6 are even: $\frac{2}{4} = \frac{1}{2}$.
2. The news keeps HH, HT and TH, so the probability is $\frac{1}{3}$.
3. Of the 120 pupils who passed, 72 did the course: $\frac{72}{120} = 0.6$.
4. The blue die must show 4, 5 or 6: $\frac{3}{6} = \frac{1}{2}$.
:::

::: answer chk:cnd-definition
1. $P(A \mid B) = \frac{0.2}{0.5} = 0.4$ and $P(B \mid A) = \frac{0.2}{0.6} = \frac{1}{3}$.
2. $P(\text{failed} \mid \text{no course}) = \frac{72}{120} = 0.6$ and $P(\text{no course} \mid \text{failed}) = \frac{72}{80} = 0.9$.
3. $P(\text{odd}) = 0.5 + 0.2 = 0.7$, so $P(1 \mid \text{odd}) = \frac{0.5}{0.7} = \frac{5}{7}$.
4. The definition divides by $P(B)$, and we cannot divide by 0. Also, we cannot learn that an event of probability 0 has happened.
:::

::: answer chk:cnd-product
1. $\frac{26}{52} \cdot \frac{25}{51} = \frac{25}{102} \approx 0.25$.
2. $P(\mathrm{RR}) + P(\mathrm{BB}) = \frac{20}{56} + \frac{6}{56} = \frac{13}{28}$.
3. $\frac{8}{10} \cdot \frac{7}{9} \cdot \frac{6}{8} = \frac{7}{15}$.
4. $0.4 \cdot 0.25 = 0.1$.
:::

::: answer chk:cnd-total
1. $0.6 \cdot 0.1 + 0.4 \cdot 0.3 = 0.06 + 0.12 = 0.18$.
2. $\frac{1}{2} \cdot \frac{1}{6} + \frac{1}{2} \cdot \frac{11}{36} = \frac{6 + 11}{72} = \frac{17}{72}$.
3. Bag 1 now has the probability $\frac{1}{2}$: $\frac{1}{2} \cdot \frac{3}{4} + \frac{1}{2} \cdot \frac{1}{3} = \frac{13}{24}$.
4. $0.4 \cdot 0.75 + 0.6 \cdot 0.5 = 0.6$, so 60% of the class.
:::

::: answer chk:cnd-reverse
1. $P(\text{boy} \mid \text{football}) = \frac{8}{12} = \frac{2}{3}$ and $P(\text{football} \mid \text{boy}) = \frac{8}{15}$.
2. $P(B \mid A) = \frac{0.3 \cdot 0.5}{0.2} = 0.75$.
3. $\frac{0.010}{0.029} \approx 0.34$.
4. Almost every dog has four legs, so the first is close to 1. Many animals with four legs are not dogs, so the second is small. The two numbers divide the same intersection by the dogs and by the animals with four legs.
:::

## Exercises

::: solution exr:cnd-die
The new sample space is $\{4, 5, 6\}$. (a) $\frac{2}{3}$. (b) $\frac{1}{3}$. The even numbers are 2, 4 and 6, and two of them are greater than 3, so the last answer is also $\frac{2}{3}$.
:::

::: solution exr:cnd-cards
(a) $\frac{13}{26} = \frac{1}{2}$. (b) 1. (c) There are 40 cards that are not face cards, and 4 of them are aces: $\frac{1}{10}$. (d) There are 48 cards that are not aces, and 12 of them are face cards: $\frac{1}{4}$.
:::

::: solution exr:cnd-numbers
$P(A \mid B) = \frac{0.3}{0.5} = 0.6$, $P(B \mid A) = \frac{0.3}{0.6} = 0.5$ and $P(A^{c} \mid B) = 1 - 0.6 = 0.4$. Also $P(A \cap B^{c}) = 0.6 - 0.3 = 0.3$ and $P(B^{c}) = 0.5$, so $P(A \mid B^{c}) = 0.6$. The news about $B$ does not change the probability of $A$. Chapter 9 calls such events independent.
:::

::: solution exr:cnd-pets
| | Girl | Boy | Total |
|---|---:|---:|---:|
| Pet | 8 | 4 | 12 |
| No pet | 7 | 11 | 18 |
| Total | 15 | 15 | 30 |

$P(\text{pet} \mid \text{girl}) = \frac{8}{15}$, $P(\text{girl} \mid \text{pet}) = \frac{8}{12} = \frac{2}{3}$ and $P(\text{pet} \mid \text{boy}) = \frac{4}{15}$.
:::

::: solution exr:cnd-two-cards
(a) $\frac{26}{52} \cdot \frac{25}{51} = \frac{25}{102}$. (b) $\frac{13}{52} \cdot \frac{12}{51} = \frac{1}{17}$. (c) $\frac{26}{52} \cdot \frac{26}{51} = \frac{13}{51}$.
:::

::: solution exr:cnd-sum-ten
Given a red 6, the blue die must show 4: $\frac{1}{6}$. The sum 10 has the outcomes $(4, 6)$, $(5, 5)$ and $(6, 4)$, and one of them has a red 6: $\frac{1}{3}$.
:::

::: solution exr:cnd-firms
The tree has the branches 0.7 and 0.3, and then "faulty" with 0.01 and 0.04. So $P(\text{faulty}) = 0.7 \cdot 0.01 + 0.3 \cdot 0.04 = 0.007 + 0.012 = 0.019$.
:::

::: solution exr:cnd-boys
(a) The news keeps BB, BG and GB: $\frac{1}{3}$. (b) With the older child first, the news keeps BB and GB: $\frac{1}{2}$. (c) The news keeps BG, GB and GG, and two of them have one boy and one girl: $\frac{2}{3}$.
:::

::: solution exr:cnd-hearts-again
With replacement, $\left(\frac{1}{4}\right)^3 = \frac{1}{64}$. Without replacement, no heart has the probability $\frac{39}{52} \cdot \frac{38}{51} \cdot \frac{37}{50} = \frac{703}{1700}$, so at least one heart has the probability $\frac{997}{1700} \approx 0.59$.
:::

::: solution exr:cnd-blue
All blue: $\frac{6}{10} \cdot \frac{5}{9} \cdot \frac{4}{8} = \frac{1}{6}$. By counting, $\frac{\binom{6}{3}}{\binom{10}{3}} = \frac{20}{120} = \frac{1}{6}$. Exactly one red is RBB, BRB or BBR. Each path has the probability $\frac{4 \cdot 6 \cdot 5}{10 \cdot 9 \cdot 8} = \frac{1}{6}$, so the answer is $\frac{1}{2}$. By counting, $\frac{4 \cdot \binom{6}{2}}{120} = \frac{60}{120}$.
:::

::: solution exr:cnd-firm-back
$P(\text{firm } 2 \mid \text{faulty}) = \frac{0.012}{0.019} = \frac{12}{19} \approx 0.63$. Firm 2 sells 30% of the bulbs but makes about 63% of the faulty ones, because its bulbs fail four times as often.
:::

::: solution exr:cnd-raise
$P(A \mid B) > P(A)$ means $\frac{P(A \cap B)}{P(B)} > P(A)$, that is, $P(A \cap B) > P(A) \cdot P(B)$. Divide by $P(A)$: $\frac{P(A \cap B)}{P(A)} > P(B)$, that is, $P(B \mid A) > P(B)$. In words: if the news of $B$ makes $A$ more likely, then the news of $A$ makes $B$ more likely.
:::

::: solution exr:cnd-subset
If $A \subseteq B$, then $A \cap B = A$, so $P(A \mid B) = \frac{P(A)}{P(B)}$ and $P(B \mid A) = \frac{P(A)}{P(A)} = 1$. For the die, $P(6 \mid \text{at least } 5) = \frac{1/6}{2/6} = \frac{1}{2}$.
:::

::: solution exr:cnd-product-even
The product is odd only for two odd numbers, in 9 outcomes, so it is even in 27 outcomes. Both numbers are even in $3 \cdot 3 = 9$ outcomes, and these all have an even product. The answer is $\frac{9}{27} = \frac{1}{3}$.
:::

::: hint exr:cnd-simpson
Write the overall pass rate of each school as a weighted mean of its two course rates. Look at the weights.
:::

::: solution exr:cnd-simpson
School A passes 80% and 50%, school B 85% and 60%, so B is better in each course. Overall, A passes $\frac{90}{120} = 75\%$ and B passes $\frac{77}{120} \approx 64\%$. Choose a pupil at random from one school. By the law of total probability, the pass rate is
$$ P(\text{basic}) \cdot P(\text{pass} \mid \text{basic}) + P(\text{advanced}) \cdot P(\text{pass} \mid \text{advanced}). $$
In school A the weights are $\frac{100}{120}$ and $\frac{20}{120}$, so most of its pupils are in the easy course. In school B the weights are $\frac{20}{120}$ and $\frac{100}{120}$, so most are in the hard course. The overall rate of B is close to its advanced rate, 60%, and that of A is close to its basic rate, 80%. A comparison of overall rates hides the different mix of courses.
:::

::: hint exr:cnd-three-cards
Do not count cards. Count the six sides: each side is equally likely to be the side up.
:::

::: solution exr:cnd-three-cards
The three cards have six sides, and each side is equally likely to be up. Three sides are red: the two sides of the red card and the red side of the mixed card. Given a red side up, these three are equally likely. For two of them, the side down is red. So the probability is $\frac{2}{3}$, not $\frac{1}{2}$. The red card shows red with the probability 1, and the mixed card only with the probability $\frac{1}{2}$, so a red side makes the red card more likely.
:::

::: hint exr:cnd-urn
Split by the colour of the first counter, and use the law of total probability. After a red first draw the bag has $r + c$ red counters out of $r + b + c$.
:::

::: solution exr:cnd-urn
By the law of total probability,
$$ P(\text{second red}) = \frac{r}{r + b} \cdot \frac{r + c}{r + b + c} + \frac{b}{r + b} \cdot \frac{r}{r + b + c} = \frac{r(r + c + b)}{(r + b)(r + b + c)} = \frac{r}{r + b}. $$
For $c = 0$ the counter only goes back, and for $c = -1$ it stays out, a draw without replacement. So the result also covers @ex:cnd-bag.
:::

::: hint exr:cnd-chain
For the step from $n$ to $n + 1$, apply the multiplication rule to the two events $A_1 \cap \dots \cap A_n$ and $A_{n + 1}$.
:::

::: solution exr:cnd-chain
For $n = 1$ the rule says $P(A_1) = P(A_1)$. Suppose that it holds for $n$ events, and let $C = A_1 \cap \dots \cap A_n$ with $P(C) > 0$. Each shorter intersection $A_1 \cap \dots \cap A_k$ contains $C$, so its probability is positive too, and all the conditional probabilities are defined. By the multiplication rule, $P(C \cap A_{n+1}) = P(C) \cdot P(A_{n+1} \mid C)$. By the rule for $n$ events, $P(C)$ is the product of the first $n$ factors. So the rule holds for $n + 1$ events.

Let $A_i$ be "card number $i$ is not an ace". Then
$$ P(\text{no ace in five}) = \frac{48}{52} \cdot \frac{47}{51} \cdot \frac{46}{50} \cdot \frac{45}{49} \cdot \frac{44}{48} = \frac{35\,673}{54\,145} \approx 0.659. $$
By counting, $\frac{\binom{48}{5}}{\binom{52}{5}} = \frac{1\,712\,304}{2\,598\,960}$, the same number. Chapter 7 found the complement, at least one ace, as about 0.341.
:::
