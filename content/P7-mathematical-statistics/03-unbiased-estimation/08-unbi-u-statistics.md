---
title: U-statistics
---

Now nothing is known about the law $P$ of the data, except that it has a density. Some numbers $\psi(P)$ still have a best unbiased estimator.

## A mean over subsets

::: definition def:unbi-u-statistic (U-statistic)
Let $h \colon \mathbb{R}^r \to \mathbb{R}$ be measurable and symmetric in its $r$ arguments, and let $n \ge r$. The **U-statistic** with the **kernel** $h$ for the data $X_1, \ldots, X_n$ is the mean of $h$ over all subsets with $r$ elements,
$$ U_n = \binom nr^{-1} \sum_{1 \le i_1 < \cdots < i_r \le n} h(X_{i_1}, \ldots, X_{i_r}) . $$ {#eq:unbi-u-statistic}
:::

If the $X_i$ are independent with the law $P$, and $\psi(P) = E_P h(X_1, \ldots, X_r)$ exists, then $E_P U_n = \psi(P)$. These statistics were studied by Hoeffding in 1948 [@hoeffding1948].

- The kernel $h(x) = x$ gives the sample mean.
- The kernel $\frac12 (x - y)^2$ gives the sample variance $S^2$, since $\sum_{i < j} (X_i - X_j)^2 = n \sum_i (X_i - \bar X)^2$.
- The kernel $\lvert x - y \rvert$ gives the mean difference of Corrado Gini. For the five numbers $2, 3, 5, 8, 12$ it is $\frac{50}{10} = 5$. Their sample variance is $16.5$.
- The kernel $\mathbf{1}\{x + y > 0\}$ estimates $P(X_1 + X_2 > 0)$. Let the law have a density. Then Wilcoxon's [[wilcoxon-signed-rank-test|signed-rank statistic]] $W^+$ is almost surely the number of pairs $i \le j$ with $X_i + X_j > 0$: count each pair at its element with the larger absolute value, which must be positive. So $W^+ = \binom n2 U_n + \lvert \{i : X_i > 0\} \rvert$.

::: theorem thm:unbi-u-best (U-statistics are best unbiased) {lean="none: Mathlib has no complete statistics"}
Let $\mathcal{P}$ be a set of laws on $\mathbb{R}$ with densities with respect to Lebesgue measure. Let $\mathcal{P}$ contain all laws $Q_\eta$ of @eq:smod-power-family for the sample size $n$. Let $h$ be a symmetric kernel with $E_P h(X_1, \ldots, X_r)^2 < \infty$ for every $P \in \mathcal{P}$. Then $U_n$ is the best unbiased estimator of $\psi(P) = E_P h$ for a sample of size $n$ from an unknown $P \in \mathcal{P}$. Any other best one agrees with it $P$-almost surely for every $P \in \mathcal{P}$.
:::

::: proof
The statistic $U_n$ is a symmetric function of the data, so it is a measurable function of the ordered sample. It is unbiased, and its variance is finite under each $P \in \mathcal{P}$. The ordered sample is sufficient and complete for $\mathcal{P}$ by @thm:smod-order-complete. So @thm:unbi-convex-loss, for the squared loss, gives the claim.
:::

If $\lvert h(x) \rvert \le C (1 + \lvert x_1 \rvert^q + \cdots + \lvert x_r \rvert^q)$, then all laws $Q_\eta$ meet the condition, since their densities decrease faster than any power. So we may take for $\mathcal{P}$ all laws with a density and a finite moment of order $2q$. For $S^2$ this means four moments. For the kernel $\frac{1}{\lvert x - y \rvert}$ the mean under each $Q_\eta$ is infinite, and the theorem says nothing.

## The variance

For $1 \le c \le r$ let $h_c(x_1, \ldots, x_c) = E \, h(x_1, \ldots, x_c, X_{c + 1}, \ldots, X_r)$, the mean of the kernel when $c$ arguments are known. Let $\zeta_c = \operatorname{Var} h_c(X_1, \ldots, X_c)$.

::: theorem thm:unbi-u-variance (Hoeffding's formula) {lean="none: Mathlib has no U-statistics"}
Let $X_1, \ldots, X_n$ be independent with the same law, and let $E \, h(X_1, \ldots, X_r)^2 < \infty$. Then
$$ \operatorname{Var} U_n = \binom nr^{-1} \sum_{c=1}^r \binom rc \binom{n - r}{r - c} \zeta_c . $$ {#eq:unbi-u-variance}
For $n \to \infty$ we have $n \operatorname{Var} U_n \to r^2 \zeta_1$. If $\zeta_1 = 0$, then $n^2 \operatorname{Var} U_n \to \frac12 r^2 (r - 1)^2 \zeta_2$ for $r \ge 2$.
:::

::: proof
By @thm:fub-fubini $h_c$ is defined almost everywhere, and $h_c(X_1, \ldots, X_c)$ is the conditional mean of $h(X_1, \ldots, X_r)$ given $X_1, \ldots, X_c$. So $\zeta_c \le \zeta_r < \infty$.

For a set $A$ of $r$ indices write $h(X_A)$. Let $A$ and $B$ have $c$ indices in common. Given the $c$ common variables, $h(X_A)$ and $h(X_B)$ are independent with the same conditional mean $h_c$. So $E \, h(X_A) h(X_B) = E \, h_c^2$, and the covariance is $\zeta_c$. For $c = 0$ it is $0$. There are $\binom nr$ choices of $A$, and then $\binom rc \binom{n - r}{r - c}$ choices of $B$ with $\lvert A \cap B \rvert = c$. The sum of all covariances, divided by $\binom nr^2$, is @eq:unbi-u-variance.

For fixed $r$ and $c$ we have $n^c \binom{n - r}{r - c} / \binom nr \to \frac{r!}{(r - c)!}$. So the first term times $n$ tends to $r^2 \zeta_1$, and the second times $n^2$ to $\binom r2 \, r (r - 1) \zeta_2$. The other terms are smaller.
:::

::: example ex:unbi-u-variance (Two kernels)
*Sample variance.* Let $X$ have the mean $0$, the variance $\sigma^2$ and the fourth moment $\mu_4$. Then $h_1(x) = \frac12 (x^2 + \sigma^2)$, so $\zeta_1 = \frac14 (\mu_4 - \sigma^4)$. Also $\zeta_2 = \frac14 (2 \mu_4 + 6 \sigma^4) - \sigma^4 = \frac12 (\mu_4 + \sigma^4)$. Hence
$$ \operatorname{Var} S^2 = \frac{4(n - 2) \zeta_1 + 2 \zeta_2}{n(n - 1)} = \frac1n \Big( \mu_4 - \frac{n - 3}{n - 1} \sigma^4 \Big) . $$ {#eq:unbi-variance-of-variance}
For a normal law $\mu_4 = 3 \sigma^4$, and this is $\frac{2 \sigma^4}{n - 1}$. If $X = \pm 1$ with the chance $\frac12$ each, then $\mu_4 = \sigma^4 = 1$. So $\zeta_1 = 0$, and the variance is only $\frac{2}{n(n - 1)}$.

*Wilcoxon's kernel.* Let the law have a density that is symmetric about $0$, with the distribution function $F$. Then $h_1(x) = P(X_2 > -x) = F(x)$. The variable $F(X_1)$ is uniform on $(0, 1)$, so $\zeta_1 = \frac{1}{12}$. The indicator has $\zeta_2 = \frac14$. So $\operatorname{Var} U_n = \frac{2n - 1}{6n(n - 1)}$ for all these laws, and $n \operatorname{Var} U_n \to \frac13$.
:::

If $\zeta_1 > 0$, the law of $U_n$ is nearly normal for large $n$ (Section 6.4). The case $\zeta_1 = 0$ is called degenerate. Then the limit law is another one.

::: check chk:unbi-u-statistics
1. Write $\binom n2^{-1} \sum_{i < j} X_i X_j$ as a function of $\bar X$ and $S^2$. What does it estimate? When is $\zeta_1 = 0$?
2. Which kernel gives an unbiased estimator of $F(t)$ for a fixed $t$? Compute its variance with @eq:unbi-u-variance.
3. Three values are $-1, 2, 4$. Compute the signed-rank statistic $W^+$ by ranks and by pairs.
:::
