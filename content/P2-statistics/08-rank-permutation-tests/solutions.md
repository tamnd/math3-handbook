---
title: Solutions
---

## Check yourself

::: answer chk:perm-symmetry
1. In order the values are 0.3, 2.5, 4.0, 7.1, 7.1, and the two values 7.1 share the ranks 4 and 5. The ranks are $2, 4.5, 1, 4.5, 3$.
2. The other three ranks can be any of $3! = 6$ orders, so the probability is $\frac{6}{120} = \frac{1}{20}$.
3. No. Exchangeable variables have the same law, and $X$ and $2X$ have the same law only if $P(|X| > t) = P(|X| > 2^k t)$ for every $k$, which forces $X = 0$.
:::

::: answer chk:perm-sign
1. $P(S \ge 10) = \frac{66 + 12 + 1}{4096} = \frac{79}{4096} = 0.019$, so the two-sided p-value is $0.039$.
2. $1 - 2 \cdot \frac{1}{32} = 0.9375$.
3. One of the ten differences is 0. It carries no sign, so the test drops it.
:::

::: answer chk:perm-signed-rank
1. The signs of the ranks 1 and 2 give $W^+ = 0, 1, 2, 3$, each with the probability $\frac14$.
2. The absolute values 0.4, 1.5, 2.2, 3.1 have the ranks 1 to 4, so $W^+ = 1 + 3 + 4 = 8$. The Walsh averages with $-1.5$ are $-1.5$, $-0.55$, $0.35$ and $0.8$.
3. The null law of $W^+$ needs the signs to be fair coins independent of the sizes $|D_i|$, which holds when the law of $D$ is symmetric about $m_0$. The sign test uses only the signs, and $P(D > m_0) = \frac12$ holds for any law with the median $m_0$.
:::

::: answer chk:perm-rank-sum
1. In order: 2.0 ($y$), 3.1 ($x$), 4.2 ($y$), 5.4 ($x$), 6.6 ($y$). So $W = 1 + 3 + 5 = 9$ and $U = 2 + 1 = 3$, and $W = U + \frac{3 \cdot 4}{2} = 9$.
2. $E W = \frac{10 \cdot 21}{2} = 105$ and $\operatorname{Var} W = \frac{100 \cdot 21}{12} = 175$, so the standard deviation is $13.2$.
3. Two: $xyyx$ and $yxxy$.
:::

::: answer chk:perm-permutation
1. The $x$ groups $\{5, 7\}, \{5, 1\}, \{5, 2\}, \{7, 1\}, \{7, 2\}, \{1, 2\}$ give the differences $4.5, -1.5, -0.5, 0.5, 1.5, -4.5$. Only the observed split reaches 4.5, so the p-value is $\frac16$.
2. $\frac{1}{20} = 0.05$.
3. About $\sqrt{0.04 \cdot 0.96 / 999} = 0.0062$.
:::

::: answer chk:perm-kruskal
1. $H = \frac{12}{42} \cdot \frac{9 + 49 + 121}{2} - 21 = 25.571 - 21 = 4.571$.
2. The differences are $-1, 1, 0, -1, 1$, so $\sum d_i^2 = 4$ and $\rho_s = 1 - \frac{24}{120} = 0.8$.
3. The pairs of points 1 and 2, and 4 and 5, are discordant. So $D = 2$, $C = 8$ and $\tau = \frac{6}{10} = 0.6$.
:::

::: answer chk:perm-ks
1. $F_1$ is 0 below $u$ and 1 from $u$ on. The largest distance to $F_0(x) = x$ is $u$, as $x$ rises to $u$, or $1 - u$, at $x = u$. So $P(D_1 \le 0.9) = P(0.1 \le U \le 0.9) = 0.8$.
2. $\sqrt{400} \, D_n > 1.36$, that is $D_n > 0.068$.
3. $F_m(t)$ and $G_n(t)$ count the values of each sample at or below $t$. At the pooled data points these counts depend only on the order of the pooled sample, and the supremum is reached at a data point.
:::

::: answer chk:perm-efficiency
1. About $\frac{100}{0.637} = 157$.
2. $f(0) = \frac14$, so $4 \sigma^2 f(0)^2 = 4 \cdot \frac{\pi^2}{3} \cdot \frac{1}{16} = \frac{\pi^2}{12} = 0.822$.
3. The bound $fh \ge fg$ must hold wherever $f > 0$. The density $f$ may put mass outside $[-\sqrt5, \sqrt5]$, where $g < 0 = h$.
:::

## Exercises

::: solution exr:perm-sign-small
1. $P(S \ge 9) = \frac{220 + 66 + 12 + 1}{4096} = \frac{299}{4096} = 0.073$, so the two-sided p-value is $0.146$.
2. $P(S \ge 10) = \frac{79}{4096}$ gives the two-sided value $0.039$, while $S = 9$ gives $0.146$. The test rejects when 10 or more days favour one route, with the exact level $0.039$.
:::

::: solution exr:perm-rank-sum-small
1. In order: 1.8, 2.4 ($x$), 2.9 ($y$), 3.1 ($x$), 3.6, 4.0, 5.2 ($y$). So $W = 3 + 5 + 6 + 7 = 21$, and $U = 4 + 4 + 3 = 11$. Indeed $W = 11 + \frac{4 \cdot 5}{2}$.
2. $W_x = 1 + 2 + 4 = 7$. The subsets with the sum at most 7 are $\{1, 2, 3\}$ and $\{1, 2, 4\}$, so the p-value is $\frac{2}{35} = 0.057$.
:::

::: solution exr:perm-spearman-five
1. The ranks of $y$ are $2, 1, 4, 3, 5$. The differences are $-1, 1, -1, 1, 0$, so $\rho_s = 1 - \frac{6 \cdot 4}{120} = 0.8$. The pairs 1 and 2, and 3 and 4, are discordant, so $\tau = \frac{8 - 2}{10} = 0.6$.
2. The ranks do not change, so $\rho_s$ and $\tau$ stay the same. The Pearson correlation drops to $0.756$.
:::

::: solution exr:perm-signed-rank-four
1. $W^+$ is the sum of a subset of $\{1, 2, 3, 4\}$. The sums 3 to 7 have two subsets each, for example $3 = 3 = 1 + 2$; the others have one.
2. $E W^+ = \frac{80}{16} = 5 = \frac{4 \cdot 5}{4}$ and $E (W^+)^2 = \frac{520}{16} = 32.5$, so the variance is $7.5 = \frac{4 \cdot 5 \cdot 9}{24}$.
3. The smallest two-sided p-value is $\frac{2}{16} = 0.125$. It is $\frac{2}{2^n}$ in general, which is at most 0.05 from $n = 6$ on.
:::

::: solution exr:perm-rank-moments
1. $R_i$ is uniform on $1, \dots, N$, so $E R_i = \frac{N+1}{2}$ and $E R_i^2 = \frac{(N+1)(2N+1)}{6}$, which gives $\frac{N^2 - 1}{12}$.
2. The sum is constant, so $0 = \operatorname{Var} \sum_i R_i = N \operatorname{Var} R_1 + N(N-1) \operatorname{Cov}(R_1, R_2)$, and $\operatorname{Cov}(R_1, R_2) = -\frac{N+1}{12}$.
3. $W$ is a sum of $n$ ranks, so $E W = \frac{n(N+1)}{2}$ and $\operatorname{Var} W = n \frac{N^2 - 1}{12} - n(n-1) \frac{N+1}{12} = \frac{mn(N+1)}{12}$.
:::

::: solution exr:perm-hodges-lehmann
1. In order the Walsh averages are $-0.4$, 0.15, 0.35, 0.55, 0.7, 0.9, 0.95, 1.1, 1.1, 1.3, 1.5, 1.5, 1.7, 1.9, 2.3. The 8th is the estimate, 1.1. The mean is 1.04 and the median 1.1.
2. Only the smallest value in size is negative, so $W^+ = 15 - 1 = 14$. Only $W^+ = 14$ and $15$ are as large, so the p-value is $\frac{2}{32} = 0.0625$.
:::

::: solution exr:perm-median-interval
1. By @prop:perm-sign-interval the confidence is $1 - 2 P(S \le 3)$ with $S \sim \operatorname{Bin}(15, \frac12)$, and $P(S \le 3) = \frac{576}{32768}$. This gives $0.965$. With $P(S \le 4) = \frac{1941}{32768}$ the second interval has $0.882$.
2. The sorted differences give $[x_{(4)}, x_{(12)}] = [8, 49]$. The signed-rank interval $[4.0, 41.5]$ has about the same confidence and is shorter, because it also uses the sizes.
:::

::: solution exr:perm-two-sample-three
1. Every $x$ value exceeds every $y$ value, so no other split of the 6 values gives a larger $\bar x - \bar y$. The one-sided p-value is $\frac{1}{20}$, and the two-sided one is $\frac{2}{20} = 0.1$, from the observed split and its mirror.
2. The $x$ ranks are 4, 5, 6, the largest rank sum, so the p-values are the same. Each split and its mirror give the same $|\bar x - \bar y|$, so at least 2 of the 20 splits are always at or above the observed value.
:::

::: solution exr:perm-kw-two-groups
1. The left side is $\sum_i R_i - N \frac{N+1}{2} = 0$.
2. With $W = n_2 \bar R_2$, part 1 gives $n_2 (\bar R_2 - \frac{N+1}{2}) = W - E W = -n_1 (\bar R_1 - \frac{N+1}{2})$. So $\sum_i n_i (\bar R_i - \frac{N+1}{2})^2 = (W - E W)^2 (\frac{1}{n_1} + \frac{1}{n_2}) = \frac{N (W - EW)^2}{mn}$, and $H = \frac{12 (W - EW)^2}{mn(N+1)}$.
:::

::: solution exr:perm-ks-small
1. The orders $xxyy$ and $yyxx$ give $D = 1$; the other 4 give $D = \frac12$. So $P(D_{2,2} = 1) = \frac13$ and $P(D_{2,2} = \frac12) = \frac23$.
2. $D_{3,3} = 1$ only for $xxxyyy$ and $yyyxxx$. $D_{3,3} = \frac13$ when the two counts never differ by more than 1 along the order; there are 8 such orders. The remaining 10 give $\frac23$.
:::

::: solution exr:perm-compute
1. The values of $c$ are 3, 8, 25 and 52, with $P(W^+ \le c) = 0.020, 0.024, 0.024, 0.024$. The normal values are 4.0, 8.3, 25.5 and 52.5, so the normal approximation is close to the exact value from $n = 10$ on.
2. For $U$ the values are 2, 13 and 23, with the probabilities $0.016, 0.025, 0.022$. The normal values are 3.1, 13.3 and 24.1.
3. One run gave $0.0515$, within the Monte Carlo error $\sqrt{0.05 \cdot 0.95 / 2000} = 0.005$ of 0.05, as @prop:perm-monte-carlo-valid predicts.
:::

::: hint exr:perm-spearman-null
Ranks have the mean $\frac{n+1}{2}$ and the variance $\frac{n^2 - 1}{12}$, which gives the formula of part 1. Given $R$, the vector $S$ is still uniform. In part 2 expand the variance as a double sum and use the covariance $-\frac{n+1}{12}$ for $j \ne i$. In part 3, $0.809 \cdot 3 = 2.43$ gives the two-sided normal value $0.015$.
:::

::: hint exr:perm-randomized-level
$\gamma = \frac{0.05 \cdot 512 - 20}{72} = \frac{7}{90} = 0.078$. In general, pick the cut with $P(\text{beyond}) \le \alpha < P(\text{at or beyond})$ and put $\gamma = \frac{\alpha - P(\text{beyond})}{P(\text{at the cut})}$.
:::

::: hint exr:perm-are-laplace
Laplace: $\sigma^2 = 2$, $f(0) = \frac12$, $\int f^2 = \frac14$. Uniform: $\sigma^2 = \frac1{12}$, $f(0) = 1$, $\int f^2 = 1$. Logistic: $12 \cdot \frac{\pi^2}{3} \cdot \frac{1}{36} = \frac{\pi^2}{9} = 1.097$.
:::

::: hint exr:perm-wilcoxon1945
Map each rank $r$ to $2n + 1 - r$. There are 4 subsets with the sum at most 17 and 12 with the sum at most 19, out of 252, so the p-values are $0.016$ and $0.048$. For part 3, averaging the ranks of a tie group keeps their sum and lowers the sum of squared deviations.
:::

::: hint exr:perm-mann-whitney
If the largest value is a $Y$, it is above all $m$ values $X_i$ and adds $m$ to $U$. For part 2 use $E U = \frac mN E U_{m-1,n} + \frac nN (m + E U_{m,n-1})$ and the same for $E U^2$.
:::

::: hint exr:perm-hodges-lehmann-source
All terms of $f_c^2$ are nonnegative, and $\int \varphi^2 = \frac{1}{2\sqrt\pi}$. The variance is $1 - \varepsilon + \varepsilon c^2$. In part 3 divide @eq:perm-are-wilcoxon by @prop:perm-are-sign: the ratio is $\frac32$ for the normal law and 3 for the uniform law.
:::
