---
title: Several groups and rank correlation
---

The rank-sum test compares two groups. The same idea compares $k$ groups, and it also measures how two variables move together. This section gives the test of Kruskal and Wallis, the rank correlations of Spearman and Kendall, and a permutation test of independence.

## The Kruskal-Wallis test

Let group $i$ hold $n_i$ values, for $i = 1, \dots, k$, with $N = n_1 + \dots + n_k$ in all, and test the hypothesis that all groups come from one continuous law. Rank the $N$ pooled values and let $\bar R_i$ be the mean rank in group $i$. Under $H_0$ each $\bar R_i$ is near the overall mean rank $\frac{N+1}{2}$.

::: definition def:perm-kruskal-wallis (Kruskal-Wallis statistic)
The Kruskal-Wallis statistic is
$$ H = \frac{12}{N(N+1)} \sum_{i=1}^k n_i \Bigl(\bar R_i - \frac{N+1}{2}\Bigr)^2 . $$
The **Kruskal-Wallis test** rejects $H_0$ for large $H$.
:::

::: lean def:perm-kruskal-wallis
:::

For $k = 2$, $H$ is the square of the standardized rank sum, $\frac{(W - E W)^2}{\operatorname{Var} W}$. In general $H$ is a rank statistic, so its null law is the same for every continuous law, and a program can compute it by permuting the ranks. Its mean and its limit are simple.

::: proposition prop:perm-kruskal-wallis-limit (The mean and the limit of $H$) {lean="none: needs the central limit theorem for samples without replacement; Mathlib does not have it"}
Under $H_0$, with no ties, $E H = k - 1$. As every $n_i \to \infty$, $H$ converges in distribution to the [[chi-squared-distribution|chi-squared law]] $\chi^2(k - 1)$.
:::

::: proof
We prove the mean and state the limit [@kruskal1952]. The ranks in group $i$ are $n_i$ draws without replacement from $\{1, \dots, N\}$. By the covariance $-\frac{N+1}{12}$ of two ranks, found in the proof of @prop:perm-rank-sum-moments,
$$ \operatorname{Var} \bar R_i = \frac{1}{n_i^2} \Bigl( n_i \frac{N^2-1}{12} - n_i (n_i - 1) \frac{N+1}{12} \Bigr) = \frac{(N+1)(N - n_i)}{12 \, n_i} . $$
Since $E \bar R_i = \frac{N+1}{2}$, this is $E(\bar R_i - \frac{N+1}{2})^2$. Hence $E H = \frac{12}{N(N+1)} \sum_i \frac{(N+1)(N - n_i)}{12} = \frac1N \sum_i (N - n_i) = k - 1$.
:::

::: example ex:perm-three-groups (Three fertilizers)
Tom, Ana and Kenji each try a fertilizer on their tomato beds and record the yield of each bed in kilograms (simulated, seed 81):

- Tom: 21.1, 21.6, 18.6, 21.0, 22.5, 20.1;
- Ana: 24.7, 24.3, 21.5, 23.3, 23.2;
- Kenji: 26.2, 24.1, 19.9, 24.3, 24.9, 23.9.

The two values 24.3 share the midrank 13.5. The rank sums are 28, 53.5 and 71.5, so the mean ranks are 4.67, 10.70 and 11.92 against the overall 9 (@fig:perm-kruskal). Then $H = 6.99$, and the $\chi^2(2)$ law gives the p-value $e^{-H/2} = 0.030$. A Monte Carlo permutation test of the ranks with $B = 9999$ (seed 82) gives 0.021.
:::

::: figure fig:perm-kruskal {fig=p2-perm-kruskal width=0.82}
The yields of the three groups of @ex:perm-three-groups (left) and their ranks in the pooled sample of 17 (right). The short bars are the mean ranks 4.67, 10.70 and 11.92, and the dashed line is the overall mean rank 9.
:::

Chapter 11 compares the means of groups by the $F$ test of the analysis of variance. The Kruskal-Wallis test is its rank version, with the same use and no normal model.

## Rank correlation

For pairs $(X_1, Y_1), \dots, (X_n, Y_n)$, the [[correlation]] measures how close the points lie to a line. Ranks measure something wider: how close the relation is to a monotone one. Let $R_i$ be the rank of $X_i$ among the $X$ values and $S_i$ the rank of $Y_i$ among the $Y$ values.

::: definition def:perm-spearman (Spearman's and Kendall's rank correlations)
The **Spearman rank correlation** $\rho_s$ is the correlation of the pairs $(R_i, S_i)$. Call the pairs $i < j$ concordant when $(X_i - X_j)(Y_i - Y_j) > 0$ and discordant when it is negative. With $C$ concordant and $D$ discordant pairs, **Kendall's tau** is $\tau = \frac{C - D}{n(n-1)/2}$.
:::

::: lean def:perm-spearman
:::

Both lie in $[-1, 1]$, and both equal 1 when $Y$ is an increasing function of $X$, even when the function is curved. With no ties, $\sum_i R_i = \sum_i S_i = \frac{n(n+1)}{2}$ and $\sum_i R_i^2 = \sum_i S_i^2 = \frac{n(n+1)(2n+1)}{6}$. With $d_i = R_i - S_i$, this gives the formula
$$ \rho_s = 1 - \frac{6 \sum_i d_i^2}{n(n^2 - 1)} . $$ {#eq:perm-spearman-d}

::: example ex:perm-curved (A curved relation)
Ten pairs were simulated with $Y = e^X$ plus noise (seed 83). The correlation is $r = 0.846$, Spearman's $\rho_s = 0.809$ and Kendall's $\tau = 0.674$ (@fig:perm-spearman). The point with $y = 33.9$ pulls $r$ up. In the ranks it is one more step at the top.
:::

::: figure fig:perm-spearman {fig=p2-perm-spearman width=0.82}
Left: the ten pairs of @ex:perm-curved, a curved and increasing cloud with one point far above the rest. Right: the same pairs as ranks $(R_i, S_i)$, which climb the $10 \times 10$ grid near its diagonal. The far point is the top right corner, one step above the next.
:::

## A permutation test of independence

If the pairs are i.i.d. and $X$ is independent of $Y$, then given the $X$ values, the $Y$ values are an i.i.d. sample, hence exchangeable. So every assignment of the $Y$ values to the $X$ values is equally likely, and @thm:perm-exact-level applies with permutations of the $Y$ values. Any measure of dependence can serve as the statistic. Under $H_0$, $\rho_s$ has the mean 0 and the variance $\frac{1}{n-1}$ (@exr:perm-spearman-null). For the data of @ex:perm-curved, $9999$ permutations (seed 84) give $|\rho_s| \ge 0.809$ in 67 cases, and $\hat p = \frac{68}{10\,000} = 0.0068$.

::: check chk:perm-kruskal
1. Three groups of 2 values have the rank sums 3, 7 and 11. Find $H$.
2. Five pairs have the ranks $(1, 2), (2, 1), (3, 3), (4, 5), (5, 4)$. Find $\rho_s$ by @eq:perm-spearman-d.
3. For the pairs of question 2, find $C$, $D$ and $\tau$.
:::
