---
title: Solutions
---

## Check yourself

::: answer chk:bdi-trials
1. (a) Yes, with $n = 20$: the town is large, so each pick is left-handed with almost the same probability. (b) Yes, with $n = 5$ and $p = \frac{6}{36} = \frac{1}{6}$. (c) No. The draws are not independent, and the ace of hearts comes exactly once.
2. Each sequence of 6 tosses has the probability $\left(\frac{1}{2}\right)^6 = \frac{1}{64}$, also $HHHHHH$.
3. $\frac{1}{6} \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{5}{216}$.
4. $0.2^2 \cdot 0.8^3 = 0.02048$. Each sequence with 2 successes has this probability, and there are $\binom{5}{2} = 10$ of them.
:::

::: answer chk:bdi-formula
1. $P(X = 3) = \frac{\binom{5}{3}}{32} = \frac{10}{32} = \frac{5}{16}$, and $P(X \ge 1) = 1 - \frac{1}{32} = \frac{31}{32}$.
2. $0.9^8 \approx 0.430$, and $0.9^8 + 8 \cdot 0.1 \cdot 0.9^7 \approx 0.430 + 0.383 = 0.813$.
3. $P(X = 0) = 0.6^3 = 0.216$, $P(X = 1) = 3 \cdot 0.4 \cdot 0.36 = 0.432$, $P(X = 2) = 3 \cdot 0.16 \cdot 0.6 = 0.288$ and $P(X = 3) = 0.064$. They add up to 1.
4. $(q + p)^3 = q^3 + 3q^2 p + 3q p^2 + p^3$. The terms are $\binom{3}{k} p^k q^{3-k}$ for $k = 0, 1, 2, 3$.
:::

::: answer chk:bdi-shape
1. For $\operatorname{Bin}(15, 0.3)$, $m = 16 \cdot 0.3 = 4.8$, so the most likely value is 4. For $\operatorname{Bin}(19, 0.25)$, $m = 20 \cdot 0.25 = 5$, so 4 and 5 are both most likely.
2. $\frac{P(X = 8)}{P(X = 7)} = \frac{3}{8} \cdot \frac{0.7}{0.3} = \frac{7}{8}$. This is less than 1, so the bar at 7 is taller.
3. If $Y$ has the distribution $\operatorname{Bin}(10, 0.3)$, then $10 - Y$ has the distribution $\operatorname{Bin}(10, 0.7)$. So $P(Y = 7) = \binom{10}{3} (0.7)^3 (0.3)^7 \approx 0.009$.
4. Here $m = 5p$. The value 0 is the only most likely value when $5p < 1$, that is, $p < \frac{1}{5}$. For $p = \frac{1}{5}$, the values 0 and 1 are equally likely.
:::

::: answer chk:bdi-mean
1. $E(X) = 50 \cdot 0.2 = 10$, $\operatorname{Var}(X) = 10 \cdot 0.8 = 8$, and $\sigma = \sqrt{8} \approx 2.83$.
2. $np = 6$ and $np(1 - p) = 4.2$, so $1 - p = 0.7$. Then $p = 0.3$ and $n = 20$.
3. The number of sixes has the mean $180 \cdot \frac{1}{6} = 30$, the variance $30 \cdot \frac{5}{6} = 25$, and $\sigma = 5$. The proportion has the mean $\frac{1}{6}$ and the standard deviation $\frac{5}{180} = \frac{1}{36} \approx 0.028$.
4. $p(1 - p) = \frac{1}{4} - \left(p - \frac{1}{2}\right)^2$ is largest for $p = \frac{1}{2}$, and then $\operatorname{Var}(X) = \frac{n}{4}$.
:::

::: answer chk:bdi-decide
1. By the symmetry, the probability is about $2 \cdot 0.021 = 0.041$. This is less than 0.05, so it gives some reason to doubt the coin, but less than 16 heads.
2. $P(X \ge 7) = \frac{120 + 45 + 10 + 1}{1024} = \frac{176}{1024} \approx 0.17$. This is not small, so there is no good reason to doubt the coin.
3. Each single value has a small probability, even the mean: $P(X = 10) \approx 0.18$ in 20 tosses. A small $P(X = 16)$ says little. We ask how likely a result is that is at least as far from the mean as the result that we saw.
4. $P(X \ge 4) = 1 - \sum_{k=0}^{3} \binom{20}{k} (0.05)^k (0.95)^{20-k} \approx 1 - 0.984 = 0.016$. This is small, so there is a reason to doubt the claim of 5%.
:::

## Exercises

::: solution exr:bdi-which
(a) Yes: $n = 10$ and $p = \frac{2}{6} = \frac{1}{3}$. (b) No: the cards are not put back, so the trials are not independent. (c) No: the number of throws is not fixed. (d) Yes: $n = 50$ and $p = 0.8$.
:::

::: solution exr:bdi-family
The number of boys has the distribution $\operatorname{Bin}(4, \frac{1}{2})$. So $P(2 \text{ boys}) = \frac{6}{16} = \frac{3}{8}$. Three of one sex and 1 of the other means 3 boys or 1 boy, with the probability $\frac{4 + 4}{16} = \frac{1}{2}$. This is more likely.
:::

::: solution exr:bdi-shooter
$P(X = 3) = \binom{8}{3} (0.4)^3 (0.6)^5 = 56 \cdot 0.064 \cdot 0.07776 \approx 0.279$, and $P(X \ge 1) = 1 - 0.6^8 \approx 0.983$. The mean is $8 \cdot 0.4 = 3.2$, and the standard deviation is $\sqrt{8 \cdot 0.4 \cdot 0.6} = \sqrt{1.92} \approx 1.39$.
:::

::: solution exr:bdi-bulbs
The number of broken bulbs has the distribution $\operatorname{Bin}(20, 0.03)$. $P(X = 0) = 0.97^{20} \approx 0.544$, and $P(X \le 1) = 0.97^{20} + 20 \cdot 0.03 \cdot 0.97^{19} \approx 0.544 + 0.336 = 0.880$. The expected number is $20 \cdot 0.03 = 0.6$.
:::

::: solution exr:bdi-seven
The probabilities are $\frac{1}{128}, \frac{7}{128}, \frac{21}{128}, \frac{35}{128}, \frac{35}{128}, \frac{21}{128}, \frac{7}{128}, \frac{1}{128}$ for $k = 0, \dots, 7$. Here $m = 8 \cdot \frac{1}{2} = 4$ is a whole number, so 3 and 4 are the most likely values, each with the probability $\frac{35}{128}$.
:::

::: solution exr:bdi-np
$np = 12$ and $np(1 - p) = 9$, so $1 - p = \frac{3}{4}$. Then $p = \frac{1}{4}$ and $n = 48$.
:::

::: solution exr:bdi-rolls
We need $1 - \left(\frac{5}{6}\right)^n > 0.9$, that is, $\left(\frac{5}{6}\right)^n < 0.1$. Now $\left(\frac{5}{6}\right)^{12} \approx 0.112$ and $\left(\frac{5}{6}\right)^{13} \approx 0.093$. So 13 rolls are needed.
:::

::: solution exr:bdi-planes
The number of passengers who come has the distribution $\operatorname{Bin}(52, 0.9)$. Too many come when 51 or 52 come:
$$ P(X \ge 51) = 52 \cdot 0.9^{51} \cdot 0.1 + 0.9^{52} \approx 0.0241 + 0.0042 = 0.028. $$
The expected number is $52 \cdot 0.9 = 46.8$.
:::

::: solution exr:bdi-series
Imagine that the teams play all 7 games, also after the series is decided. If A wins 4 games first, then B wins at most 3 of the 7 games, so A wins at least 4. If A wins at least 4 of the 7 games, then B wins at most 3, so B cannot reach 4 first. So the two events are the same. The probability is $\sum_{k=4}^{7} \binom{7}{k} (0.6)^k (0.4)^{7-k} \approx 0.290 + 0.261 + 0.131 + 0.028 = 0.710$.
:::

::: solution exr:bdi-mirror
$P(Y = n - k) = \binom{n}{n-k} (1 - p)^{n-k} p^{k}$. Since $\binom{n}{n-k} = \binom{n}{k}$ by @thm:cmb-symmetry, this is $\binom{n}{k} p^k (1 - p)^{n-k} = P(X = k)$.
:::

::: solution exr:bdi-guess
The number of right answers has the distribution $\operatorname{Bin}(12, \frac{1}{3})$. The mean is 4, and the standard deviation is $\sqrt{12 \cdot \frac{1}{3} \cdot \frac{2}{3}} = \sqrt{\frac{8}{3}} \approx 1.63$. A sum of the 7 terms of the formula for $k = 6$ to 12 gives $P(X \ge 6) \approx 0.178$.
:::

::: solution exr:bdi-which-p
Here $m = 21p$. By @prop:bdi-mode, 5 is the only most likely value when $5 < 21p < 6$. For $21p = 5$ the most likely values are 4 and 5, and for $21p = 6$ they are 5 and 6. So 5 is a most likely value exactly when $\frac{5}{21} \le p \le \frac{2}{7}$.
:::

::: solution exr:bdi-six-tosses
$P(X \ge 5) = \frac{6 + 1}{64} = \frac{7}{64}$, and with the other side $\frac{14}{64} \approx 0.22$. This is not small, so we do not doubt the coin. For 6 heads, or for 0 heads, the probability is $\frac{2}{64} \approx 0.031$, which is less than 0.05. So only 0 or 6 heads give a reason for doubt.
:::

::: hint exr:bdi-even
Expand $(q + p)^n$ and $(q - p)^n$ with @thm:bnt-binomial, and add.
:::

::: solution exr:bdi-even
By @thm:bnt-binomial, $(q + p)^n = \sum_k \binom{n}{k} p^k q^{n-k}$ and $(q - p)^n = \sum_k \binom{n}{k} (-1)^k p^k q^{n-k}$. In the sum of the two, the terms with odd $k$ cancel, and the terms with even $k$ come twice. So $1 + (q - p)^n = 2 P(X \text{ is even})$. For $n = 2$: $P(X \text{ is even}) = q^2 + p^2$, and $\frac{1 + (q - p)^2}{2} = \frac{(q + p)^2 + (q - p)^2}{2} = q^2 + p^2$.
:::

::: hint exr:bdi-mean-direct
For the mean, take the factor $np$ out of the sum, and put $j = k - 1$.
:::

::: solution exr:bdi-mean-direct
By @prop:cmb-chair and @thm:bnt-binomial,
$$ \begin{aligned} E(X) &= \sum_{k=1}^{n} k \binom{n}{k} p^k q^{n-k} = np \sum_{k=1}^{n} \binom{n-1}{k-1} p^{k-1} q^{n-k} \\ &= np \sum_{j=0}^{n-1} \binom{n-1}{j} p^{j} q^{n-1-j} = np\,(p + q)^{n-1} = np. \end{aligned} $$
:::

::: hint exr:bdi-sum
$X + Y$ counts the successes in all $m + n$ trials. For the second way, sort by the value $j$ of $X$.
:::

::: solution exr:bdi-sum
$X + Y$ is the number of successes in $m + n$ Bernoulli trials, so $P(X + Y = r) = \binom{m+n}{r} p^r q^{m+n-r}$. On the other hand, $X + Y = r$ when $X = j$ and $Y = r - j$ for some $j$. The two counts come from different trials, so these events are independent, and
$$ P(X + Y = r) = \sum_{j} \binom{m}{j} p^j q^{m-j} \binom{n}{r-j} p^{r-j} q^{n-r+j} = p^r q^{m+n-r} \sum_{j} \binom{m}{j} \binom{n}{r-j}. $$
Compare the two forms for $0 < p < 1$, and divide by $p^r q^{m+n-r}$. This gives $\sum_j \binom{m}{j} \binom{n}{r-j} = \binom{m+n}{r}$, the rule of @exr:bnt-vandermonde.
:::

::: hint exr:bdi-points
In 4 more rounds, either A wins at least 2 or B wins at least 3. Imagine that all 4 rounds are played, as in @exr:bdi-series.
:::

::: solution exr:bdi-points
(a) In 4 rounds, A wins at most 1 round only if B wins at least 3. So after 4 rounds one of the two has won. (b) As in @exr:bdi-series, A wins the stake exactly when A wins at least 2 of 4 rounds. This has the probability $\frac{6 + 4 + 1}{16} = \frac{11}{16}$. So A gets $\frac{11}{16} \cdot 32 = 22$ coins and B gets 10. (c) The game ends in at most $a + b - 1$ rounds, and A wins when A wins at least $a$ of them:
$$ P(\text{A wins}) = \frac{1}{2^{a+b-1}} \sum_{k=a}^{a+b-1} \binom{a + b - 1}{k}. $$
:::

::: hint exr:bdi-how-many
Use (b) of @exr:rvr-chebyshev for $\frac{X}{n}$, with $k\sigma = 0.1$, and use $p(1 - p) \le \frac{1}{4}$.
:::

::: solution exr:bdi-how-many
(a) $\frac{X}{n}$ has the mean $p$ and the variance $\sigma^2 = \frac{p(1 - p)}{n}$. If $\sigma = 0$, the probability is 0. Otherwise, take $k = \frac{0.1}{\sigma}$ in (b) of @exr:rvr-chebyshev. The bound is $\frac{1}{k^2} = \frac{\sigma^2}{0.01} = \frac{p(1 - p)}{0.01\, n}$. Since $p(1 - p) \le \frac{1}{4}$, this is at most $\frac{25}{n}$. (b) $\frac{25}{n} \le 0.05$ for $n \ge 500$. So 500 tosses are enough for each $p$. (c) With $\varepsilon$ in place of 0.1, the same steps give the bound $\frac{1}{4 \varepsilon^2 n}$, which goes to 0 as $n$ grows.
:::
