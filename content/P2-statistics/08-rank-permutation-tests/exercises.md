---
title: Exercises
---

::: exercise exr:perm-sign-small {level=1}
Kenji compares two routes to school on 12 days, timing both routes each day. The new route is faster on 9 days and slower on 3.

1. Find the two-sided p-value of the sign test of "no difference in the median".
2. How many days out of 12 must favour one route for the two-sided sign test to reject at the level 0.05? Find the exact level of this test.
:::

::: exercise exr:perm-rank-sum-small {level=1}
Two samples are $x = (1.8, 3.1, 2.4)$ and $y = (2.9, 4.0, 3.6, 5.2)$.

1. Rank the 7 values together. Find the rank sum $W$ of the $y$ sample and the count $U$ of pairs with $x_i < y_j$, and check @prop:perm-u-pairs.
2. Find the rank sum $W_x$ of the $x$ sample. List the subsets of 3 ranks out of 7 whose sum is at most $W_x$, and find the exact one-sided p-value for "$y$ tends to be larger".
:::

::: exercise exr:perm-spearman-five {level=1}
Five students report their hours of study, $x = (2, 3, 5, 6, 8)$, and their marks, $y = (61, 58, 70, 66, 79)$.

1. Find $\rho_s$ and Kendall's $\tau$.
2. The Pearson correlation of the data is $r = 0.901$. A typing error turns the mark 79 into 790. Which of $r$, $\rho_s$ and $\tau$ change?
:::

::: exercise exr:perm-signed-rank-four {level=2}
1. List the 16 sign patterns for $n = 4$ and show that the null law of $W^+$ on $0, 1, \dots, 10$ is $\frac{1}{16}(1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1)$.
2. Check the mean and the variance of @prop:perm-signed-rank-moments on this law.
3. Show that with $n = 4$ no two-sided signed-rank test of the level 0.05 ever rejects. What is the smallest $n$ for which one can?
:::

::: exercise exr:perm-rank-moments {level=2}
Let $(R_1, \dots, R_N)$ be uniform on the permutations of $1, \dots, N$, as in @thm:perm-ranks-uniform.

1. Show that $E R_i = \frac{N+1}{2}$ and $\operatorname{Var} R_i = \frac{N^2 - 1}{12}$.
2. Use $\sum_i R_i = \frac{N(N+1)}{2}$ to show that $\operatorname{Cov}(R_i, R_j) = -\frac{N+1}{12}$ for $i \ne j$.
3. Deduce the mean and the variance of the rank sum $W$ of @prop:perm-rank-sum-moments.
:::

::: exercise exr:perm-hodges-lehmann {level=2}
Five paired differences are $1.1, -0.4, 2.3, 0.7, 1.5$.

1. List the 15 Walsh averages and find the Hodges-Lehmann estimate. Compare it with the mean and the median.
2. Find $W^+$ and the exact one-sided p-value of the signed-rank test of $\theta = 0$ against $\theta > 0$.
:::

::: exercise exr:perm-median-interval {level=2}
1. For $n = 15$, show that $[X_{(4)}, X_{(12)}]$ is a confidence interval for the median with the confidence $0.965$, and that $[X_{(5)}, X_{(11)}]$ has the confidence $0.882$.
2. Find the first interval for the Darwin differences of @ex:perm-darwin, and compare it with the interval of the signed-rank test.
:::

::: exercise exr:perm-two-sample-three {level=2}
Two samples of 3 are $x = (12, 15, 19)$ and $y = (8, 10, 11)$.

1. Find the one-sided and the two-sided permutation p-values of $\bar x - \bar y$.
2. Show that the rank-sum test gives the same p-values here. Explain why no two-sided test based on the 20 splits can reach a p-value below 0.1.
:::

::: exercise exr:perm-kw-two-groups {level=2}
Take $k = 2$ groups in @def:perm-kruskal-wallis, with sizes $m$ and $n$ and $N = m + n$. Let $W$ be the rank sum of the second group.

1. Show that $n_1 (\bar R_1 - \frac{N+1}{2}) + n_2 (\bar R_2 - \frac{N+1}{2}) = 0$.
2. Deduce that $H = \frac{(W - E W)^2}{\operatorname{Var} W}$, with the moments of @prop:perm-rank-sum-moments. So for two groups the Kruskal-Wallis test is the two-sided rank-sum test with the normal approximation.
:::

::: exercise exr:perm-ks-small {level=2}
1. For $m = n = 2$, list the 6 orders of the pooled sample and find the null law of $D_{2,2}$.
2. For $m = n = 3$, show that $P(D_{3,3} = 1) = \frac{2}{20}$, $P(D_{3,3} = \frac23) = \frac{10}{20}$ and $P(D_{3,3} = \frac13) = \frac{8}{20}$.
:::

::: exercise exr:perm-compute {level=2 compute=true}
Use the package `examples/P2/rank`.

1. For $n = 8, 10, 15, 20$, use `SignedRankNull` to find the largest $c$ with $P(W^+ \le c) \le 0.025$. Compare $c$ with the normal value $\frac{n(n+1)}{4} - 1.96 \sqrt{\frac{n(n+1)(2n+1)}{24}}$.
2. Do the same for $U$ with `RankSumNull(m, m)` for $m = 5, 8, 10$.
3. Draw 2000 pairs of normal samples of size 5 with the same law, and run `PermutationTest` with `AbsDiffMeans` and $B = 99$ on each. Estimate the probability that $\hat p \le 0.05$.
:::

::: exercise exr:perm-spearman-null {level=3}
Let $X$ and $Y$ be independent, with continuous laws, and let $(X_i, Y_i)$ be i.i.d. copies.

1. Show that $\rho_s = \frac{12}{n(n^2 - 1)} \sum_i \bigl(R_i - \frac{n+1}{2}\bigr)\bigl(S_i - \frac{n+1}{2}\bigr)$, and that under independence the ranks $S$ are uniform and independent of the ranks $R$.
2. Use @exr:perm-rank-moments to show that $E \rho_s = 0$ and $\operatorname{Var} \rho_s = \frac{1}{n - 1}$.
3. For the data of @ex:perm-curved, with $n = 10$, compare $\rho_s \sqrt{n - 1}$ with the normal quantile and with the permutation p-value $0.0068$.
:::

::: exercise exr:perm-randomized-level {level=3}
The two-sided sign test with $n = 9$ has the levels $0.039$ and $0.180$ (@pit:perm-discrete-level).

1. Find $\gamma$ such that the test that rejects for $S \in \{0, 1, 8, 9\}$, and with the probability $\gamma$ for $S \in \{2, 7\}$, has the level exactly $0.05$.
2. Show that a [[randomized-test]] (@def:hyt-randomized) of this kind exists for every $\alpha$ and every $n$.
3. Two analysts with the same data can reach different decisions with this test. Discuss whether the exact level is worth this.
:::

::: exercise exr:perm-are-laplace {level=3}
Use @prop:perm-are-sign and @eq:perm-are-wilcoxon.

1. For the Laplace density $f(x) = \frac12 e^{-|x|}$, show that the efficiency of the sign test with respect to the $t$ test is 2, and that of the Wilcoxon test is $\frac32$.
2. For the uniform density on $[-\frac12, \frac12]$, show that the two efficiencies are $\frac13$ and 1.
3. For the logistic density of @chk:perm-efficiency, $\int f^2 = \frac16$. Find the efficiency of the Wilcoxon test.
:::

::: exercise exr:perm-wilcoxon1945 {level=4 source=wilcoxon1945}
Wilcoxon gave the rank-sum test for two samples of the same size $n$ and found its null law by counting [@wilcoxon1945].

1. Show that the null law of the rank sum of one of the samples is symmetric about $\frac{n(2n+1)}{2}$.
2. For $n = 5$, count the subsets of 5 ranks out of 10 with the sum at most 17, and at most 19. Find the one-sided p-values.
3. Wilcoxon gave tied values the mean of their ranks. Show that midranks keep the sum $\frac{N(N+1)}{2}$ of all the ranks, and that they lower the variance of the rank of a single value.
:::

::: exercise exr:perm-mann-whitney {level=4 source=mann1947}
Mann and Whitney found the null law of $U$ for unequal sample sizes by a recursion and proved that $U$ is asymptotically normal [@mann1947]. Let $p_{m,n}(u) = P(U = u)$ under $H_0$, with $U = \#\{(i, j) : X_i < Y_j\}$.

1. Condition on whether the largest of the $N = m + n$ values is an $X$ or a $Y$ to show that
$$ p_{m,n}(u) = \frac{m}{N} \, p_{m-1,n}(u) + \frac{n}{N} \, p_{m,n-1}(u - m) . $$
2. Use the recursion and induction on $N$ to prove $E U = \frac{mn}{2}$ and $\operatorname{Var} U = \frac{mn(N+1)}{12}$.
3. Compare the recursion with the one of @alg:perm-rank-sum-null.
:::

::: exercise exr:perm-hodges-lehmann-source {level=4 source=hodges1956}
Hodges and Lehmann proved the bound of @thm:perm-hodges-lehmann-bound and asked how large the efficiency can be [@hodges1956].

1. Let $f_c = (1 - \varepsilon)\varphi + \varepsilon \varphi_c$, where $\varphi$ is the standard normal density, $\varphi_c(x) = \frac1c \varphi(\frac xc)$ and $0 < \varepsilon < 1$. Show that $\int f_c^2 \ge \frac{(1 - \varepsilon)^2}{2\sqrt\pi}$.
2. Deduce that the efficiency of the Wilcoxon test with respect to the $t$ test tends to infinity as $c \to \infty$.
3. Show that the efficiency of the Wilcoxon test with respect to the sign test is $\frac{3 (\int f^2)^2}{f(0)^2}$, and find it for the normal and the uniform laws.
:::

## Talk about it

- A rank test throws away the sizes of the values and keeps their order. Discuss a study in which the sizes matter so much that a rank test would mislead, and one in which the order is all that can be trusted.
- The permutation test of Sara's beans rests on her random choice of plants. Discuss what changes if she had put the fertilizer on the 4 plants nearest the window.
- Two tests of the same data give the p-values 0.041 and 0.075. Discuss in a group what a report should say, and why it must name the test before looking at the data.
