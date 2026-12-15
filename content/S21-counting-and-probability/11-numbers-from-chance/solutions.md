---
title: Solutions
---

## Check yourself

::: answer chk:rvr-numbers
1. $D(2, 5) = 3$, $D(4, 4) = 0$ and $D(6, 1) = 5$. The event $D = 4$ is $\{(1, 5), (5, 1), (2, 6), (6, 2)\}$.
2. With $h$ heads there are $3 - h$ tails, so $X = 2h - 3$ takes the values $-3$, $-1$, 1 and 3. The event $X = 1$ is the event of 2 heads, with 3 of the 8 outcomes, so $P(X = 1) = \frac{3}{8}$.
3. Name the balls $R_1$, $R_2$, $R_3$, $B_1$ and $B_2$. There are $5 \cdot 4 = 20$ ordered pairs of different balls. One red ball and one blue ball come in $3 \cdot 2 = 6$ pairs with the red ball first and 6 pairs with the blue ball first. So $P(X = 1) = \frac{12}{20} = \frac{3}{5}$.
4. $G = 1 \cdot W - 3$, so $a = 1$ and $b = -3$. $G > 0$ exactly when $W = 10$, so $P(G > 0) = \frac{6}{36} = \frac{1}{6}$.
:::

::: answer chk:rvr-distribution
1. No six comes in $5 \cdot 5 = 25$ of the 36 outcomes, two sixes in 1 outcome, and one six in the other $36 - 25 - 1 = 10$. So $P(N = 0) = \frac{25}{36}$, $P(N = 1) = \frac{10}{36}$ and $P(N = 2) = \frac{1}{36}$, and $25 + 10 + 1 = 36$.
2. $p = 1 - 0.1 - 0.3 - 0.4 = 0.2$, and $P(X \ge 2) = 0.3 + 0.4 + 0.2 = 0.9$.
3. The primes from 2 to 12 are 2, 3, 5, 7 and 11. So the probability is $\frac{1 + 2 + 4 + 6 + 2}{36} = \frac{15}{36} = \frac{5}{12}$.
4. $L \ge m$ says that both numbers are at least $m$, so $P(L \ge m) = \frac{(7 - m)^2}{36}$. Then $P(L = m) = \frac{(7 - m)^2 - (6 - m)^2}{36} = \frac{13 - 2m}{36}$: the probabilities are $\frac{11}{36}, \frac{9}{36}, \frac{7}{36}, \frac{5}{36}, \frac{3}{36}$ and $\frac{1}{36}$.
:::

::: answer chk:rvr-expected
1. $E(N) = 0 \cdot \frac{25}{36} + 1 \cdot \frac{10}{36} + 2 \cdot \frac{1}{36} = \frac{12}{36} = \frac{1}{3}$.
2. $E(X) = -2 \cdot 0.5 + 0 \cdot 0.3 + 5 \cdot 0.2 = 0$, and $E(4X - 1) = 4 \cdot 0 - 1 = -1$.
3. The expected win is $100 \cdot 0.01 + 10 \cdot 0.05 = 1.5$, so the expected gain is $1.5 - 2 = -0.5$.
4. $E(A) = \frac{0 \cdot 1128 + 1 \cdot 192 + 2 \cdot 6}{1326} = \frac{204}{1326} = \frac{2}{13}$.
:::

::: answer chk:rvr-linearity
1. $4 \cdot 3.5 = 14$.
2. Each answer is right with the probability $\frac{1}{4}$, so the expected number is $20 \cdot \frac{1}{4} = 5$.
3. There are 9 places, from the second toss to the tenth. At each place, the toss differs from the toss before it with the probability $\frac{1}{2}$. So the expected number of changes is $9 \cdot \frac{1}{2} = 4.5$.
4. $\frac{265}{720} \approx 0.368$. The expected number is 1, as in @ex:rvr-own-cards.
:::

::: answer chk:rvr-spread
1. The mean is 3, and the distance from 3 is always 2. So the variance is 4 and the standard deviation is 2.
2. $E(N) = \frac{1}{3}$ and $E(N^2) = \frac{10 + 4}{36} = \frac{7}{18}$, so $\operatorname{Var}(N) = \frac{7}{18} - \frac{1}{9} = \frac{5}{18}$. Also $N$ is the sum of the indicators of a six in the first roll and in the second roll. They are independent, and each has the variance $\frac{1}{6} \cdot \frac{5}{6} = \frac{5}{36}$. So $\operatorname{Var}(N) = \frac{10}{36} = \frac{5}{18}$.
3. $E(Y) = 2 \cdot 10 - 5 = 15$, and $Y$ has the standard deviation $2 \cdot 3 = 6$. $E(Z) = 100 - 10 = 90$, and $Z$ has the standard deviation $|-1| \cdot 3 = 3$.
4. There is no single right answer. The three games have the same expected win, so the expected value cannot help you choose. A player who wants no risk takes game A. A player who hopes for a large win takes game C, and accepts that they win nothing 9 times in 10.
:::

## Exercises

::: solution exr:rvr-diff
The numbers of outcomes are 6 for $D = 0$, 10 for $D = 1$, 8 for $D = 2$, 6 for $D = 3$, 4 for $D = 4$ and 2 for $D = 5$, out of 36. For example, $D = 5$ comes only from $(1, 6)$ and $(6, 1)$. So
$$ E(D) = \frac{0 \cdot 6 + 1 \cdot 10 + 2 \cdot 8 + 3 \cdot 6 + 4 \cdot 4 + 5 \cdot 2}{36} = \frac{70}{36} = \frac{35}{18} \approx 1.94. $$
:::

::: solution exr:rvr-missing
$p = 1 - 0.1 - 0.3 - 0.2 = 0.4$, and $P(X \ge 2) = 0.4 + 0.2 = 0.6$. Then $E(X) = 0.3 + 0.8 + 0.6 = 1.7$ and $E(X^2) = 0.3 + 1.6 + 1.8 = 3.7$. So $\operatorname{Var}(X) = 3.7 - 1.7^2 = 3.7 - 2.89 = 0.81$, and the standard deviation is $0.9$.
:::

::: solution exr:rvr-spinner
The expected win is $1 \cdot \frac{1}{2} + 3 \cdot \frac{1}{3} + 12 \cdot \frac{1}{6} = 0.5 + 1 + 2 = 3.5$. The gain is the win minus 4, so its mean is $3.5 - 4 = -0.5$ by @prop:rvr-linear. A player loses 0.5 per game on average.
:::

::: solution exr:rvr-scale
$E(3X - 2) = 3 \cdot 4 - 2 = 10$ and $\operatorname{Var}(3X - 2) = 9 \cdot 9 = 81$, so the standard deviation is 9. By @thm:rvr-shortcut, $E(X^2) = \operatorname{Var}(X) + E(X)^2 = 9 + 16 = 25$.
:::

::: solution exr:rvr-four-faces
The mean is $\frac{1 + 2 + 3 + 4}{4} = 2.5$. $E(X^2) = \frac{1 + 4 + 9 + 16}{4} = 7.5$, so the variance is $7.5 - 6.25 = 1.25$, and the standard deviation is $\sqrt{1.25} \approx 1.12$.
:::

::: solution exr:rvr-red
There are $5 \cdot 4 = 20$ ordered pairs of balls. Two blue balls come in $2 \cdot 1 = 2$ pairs, two red balls in $3 \cdot 2 = 6$ pairs, and one of each in the other 12 pairs. So $P(X = 0) = \frac{1}{10}$, $P(X = 1) = \frac{3}{5}$ and $P(X = 2) = \frac{3}{10}$, and $E(X) = \frac{3}{5} + 2 \cdot \frac{3}{10} = \frac{6}{5}$.

With indicators: let $A_1$ and $A_2$ be the events that the first and the second ball are red. Then $P(A_1) = \frac{3}{5}$, and $P(A_2) = \frac{3}{5}$ too, since each ball is the second ball in the same number of pairs as the first ball. So $E(X) = \frac{3}{5} + \frac{3}{5} = \frac{6}{5}$.
:::

::: solution exr:rvr-max-var
$E(M^2) = \frac{1 \cdot 1 + 4 \cdot 3 + 9 \cdot 5 + 16 \cdot 7 + 25 \cdot 9 + 36 \cdot 11}{36} = \frac{791}{36}$. So
$$ \operatorname{Var}(M) = \frac{791}{36} - \left(\frac{161}{36}\right)^2 = \frac{28\,476 - 25\,921}{1296} = \frac{2555}{1296} \approx 1.97, $$
and the standard deviation is about 1.40.
:::

::: solution exr:rvr-insurance
Let $I$ be the indicator of a payment. The profit is $50 - 2000 I$. Its mean is $50 - 2000 \cdot 0.02 = 10$. By @prop:rvr-var-linear its variance is $2000^2 \cdot 0.02 \cdot 0.98 = 78\,400$, so its standard deviation is 280. For 1000 independent policies, the mean of the total profit is $1000 \cdot 10 = 10\,000$. Its variance is $1000 \cdot 78\,400$, so its standard deviation is $280 \sqrt{1000} \approx 8854$. The mean grows 1000 times, but the standard deviation grows only about 32 times.
:::

::: solution exr:rvr-same-mean
For game A, $E(A) = 10 \cdot \frac{1}{2} = 5$ and $E(A^2) = 100 \cdot \frac{1}{2} = 50$, so $\operatorname{Var}(A) = 25$ and the standard deviation is 5. For game B, $E(B) = 100 \cdot \frac{1}{20} = 5$ and $E(B^2) = 10\,000 \cdot \frac{1}{20} = 500$, so $\operatorname{Var}(B) = 475$ and the standard deviation is about 21.8. Game B spreads more than four times as far.
:::

::: solution exr:rvr-heads-pairs
For $k = 2, \dots, 10$, let $A_k$ be the event that tosses $k - 1$ and $k$ are both heads. Then $P(A_k) = \frac{1}{4}$. The number of places is $I_{A_2} + \dots + I_{A_{10}}$, so its mean is $9 \cdot \frac{1}{4} = 2.25$. The events overlap, for example in HHH, but linearity does not care.
:::

::: solution exr:rvr-birthday
There are $\binom{23}{2} = 253$ pairs of pupils. Each pair has the same birthday with the probability $\frac{1}{365}$. So the expected number of pairs is $\frac{253}{365} \approx 0.69$. By @thm:eql-birthday the probability of at least one pair is about 0.51. The mean is larger, because some classes have two or more pairs.
:::

::: solution exr:rvr-bridge
Each of the 13 cards of the hand is an ace with the probability $\frac{4}{52}$, a heart with the probability $\frac{13}{52}$, and a picture card with the probability $\frac{12}{52}$. So the expected numbers are $13 \cdot \frac{4}{52} = 1$ ace, $13 \cdot \frac{13}{52} = 3.25$ hearts and $13 \cdot \frac{12}{52} = 3$ picture cards.
:::

::: solution exr:rvr-boxes
A given box is empty when each of the 5 balls misses it, with the probability $\left(\frac{4}{5}\right)^5 = \frac{1024}{3125}$. So the expected number of empty boxes is $5 \cdot \frac{1024}{3125} = \frac{1024}{625} \approx 1.64$.
:::

::: hint exr:rvr-own-var
Write $X = I_1 + \dots + I_n$ and expand $X^2$. A product $I_i I_j$ with $i \ne j$ is the indicator of the event that both pupils $i$ and $j$ get their own cards.
:::

::: solution exr:rvr-own-var
Let $I_i$ be the indicator that pupil $i$ gets their own card. Then
$$ X^2 = \sum_i I_i^2 + 2 \sum_{i < j} I_i I_j = X + 2 \sum_{i < j} I_i I_j, $$
since $I_i^2 = I_i$. Both pupils $i$ and $j$ get their own cards in $(n - 2)!$ of the $n!$ deals, so $E(I_i I_j) = \frac{1}{n(n - 1)}$. There are $\binom{n}{2} = \frac{n(n - 1)}{2}$ pairs, so $E(X^2) = 1 + 2 \cdot \frac{n(n - 1)}{2} \cdot \frac{1}{n(n - 1)} = 2$. By @thm:rvr-shortcut, $\operatorname{Var}(X) = 2 - 1^2 = 1$. For $n = 5$: $E(X^2) = \frac{45 \cdot 1 + 20 \cdot 4 + 10 \cdot 9 + 0 \cdot 16 + 1 \cdot 25}{120} = \frac{240}{120} = 2$.
:::

::: hint exr:rvr-best-guess
Write $X - c = (X - m) + (m - c)$ with $m = E(X)$, and expand the square.
:::

::: solution exr:rvr-best-guess
Let $m = E(X)$. Then $(X - c)^2 = (X - m)^2 + 2(m - c)(X - m) + (m - c)^2$. The mean of $X - m$ is 0, so the mean of the middle term is 0. So $E\big((X - c)^2\big) = \operatorname{Var}(X) + (m - c)^2$. The first term does not depend on $c$, and the second is smallest, 0, at $c = m$. So the mean $E(X)$ is the number with the smallest mean squared distance from $X$.
:::

::: hint exr:rvr-two-indicators
Use the last line of the proof of @thm:rvr-independent; it does not use independence until the end. Also $I_A I_B = I_{A \cap B}$.
:::

::: solution exr:rvr-two-indicators
The proof of @thm:rvr-independent shows, for all random variables $X$ and $Y$, that $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\big(E(XY) - E(X)E(Y)\big)$. Take $X = I_A$ and $Y = I_B$. Then $\operatorname{Var}(I_A) = p(1 - p)$ and $\operatorname{Var}(I_B) = q(1 - q)$. The product $I_A I_B$ is 1 exactly when both events happen, so $I_A I_B = I_{A \cap B}$ and $E(I_A I_B) = P(A \cap B)$. This gives the rule. For one coin, $p = q = \frac{1}{2}$ and $P(A \cap B) = 0$, so the rule gives $\frac{1}{4} + \frac{1}{4} + 2\left(0 - \frac{1}{4}\right) = 0$. This is right, because $I_A + I_B = 1$ at each outcome.
:::

::: hint exr:rvr-records
The number in place $k$ is a record exactly when it is the largest of the first $k$ numbers. Show that this has the probability $\frac{1}{k}$.
:::

::: solution exr:rvr-records
Let $A_k$ be the event that the number in place $k$ is a record, that is, the largest of the first $k$ numbers. Sort the orders into groups. Two orders are in the same group when they have the same set of numbers in the first $k$ places. They must also have the same numbers in the same order after place $k$. Each group has $k!$ orders, one for each order of the first $k$ numbers, and in $(k - 1)!$ of them the largest of the $k$ numbers is in place $k$. So $P(A_k) = \frac{(k - 1)!}{k!} = \frac{1}{k}$. The number of records is $I_{A_1} + \dots + I_{A_n}$, and its mean is $1 + \frac{1}{2} + \dots + \frac{1}{n}$.

For $n = 3$, the orders 123, 132, 213, 231, 312 and 321 have 3, 2, 2, 2, 1 and 1 records. The mean is $\frac{11}{6}$, and $1 + \frac{1}{2} + \frac{1}{3} = \frac{11}{6}$.
:::

::: hint exr:rvr-chebyshev
For (a), compare $X$ with $a I_A$, where $A$ is the event $X \ge a$, at each outcome.
:::

::: solution exr:rvr-chebyshev
(a) Let $A$ be the event $X \ge a$. At an outcome in $A$, $X \ge a = a I_A$. At an outcome not in $A$, $X \ge 0 = a I_A$. So $X \ge a I_A$ at each outcome, and by @thm:rvr-outcomes the means satisfy $E(X) \ge a E(I_A) = a P(X \ge a)$. Divide by $a$.

(b) Let $Y = \big(X - E(X)\big)^2$. It has no negative values, and $E(Y) = \operatorname{Var}(X) = \sigma^2$. The event $|X - E(X)| \ge k\sigma$ is the event $Y \ge k^2 \sigma^2$. By (a), its probability is at most $\frac{\sigma^2}{k^2 \sigma^2} = \frac{1}{k^2}$.

(c) $E(S) = 7$ and $\sigma = \sqrt{35/6} \approx 2.42$, so $2\sigma \approx 4.83$. The event $|S - 7| \ge 4.83$ is the event $S = 2$ or $S = 12$, with the probability $\frac{2}{36} \approx 0.056$. The bound of (b) is $\frac{1}{4}$. It is true, but far from sharp here.
:::
