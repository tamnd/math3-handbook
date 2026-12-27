---
title: Projections
---

Many statistics are not sums, but they are close to one. Which sum is the best approximation, and when is it good enough to give the limit law?

## The best sum

Let $X_1, \ldots, X_n$ be independent, not necessarily with the same law. Let $\mathcal{S}$ be the set of all sums $\sum_i g_i(X_i)$ with measurable $g_i$ and $E g_i(X_i)^2 < \infty$. For a statistic $T = T(X_1, \ldots, X_n)$ with $E T^2 < \infty$ let
$$ \hat T = \sum_{i=1}^n E(T \mid X_i) - (n - 1) E T . $$ {#eq:dlth-projection}
This is the **Hájek projection** of $T$.

::: theorem thm:dlth-hajek-projection (Hájek projection) {lean="none: Mathlib has conditional expectations, but not this projection"}
1. For each $S \in \mathcal{S}$ we have $E (T - \hat T) S = 0$. So $\hat T$ is the element of $\mathcal{S}$ with the least distance $E(T - S)^2$, and it is almost surely the only one. Moreover $E \hat T = E T$ and
$$ \operatorname{Var} T = \operatorname{Var} \hat T + \operatorname{Var}(T - \hat T) . $$ {#eq:dlth-pythagoras}
2. For each $n$ let $T_n$ be a statistic of $n$ independent variables with $0 < \operatorname{Var} T_n < \infty$. If $\operatorname{Var} \hat T_n / \operatorname{Var} T_n \to 1$, then
$$ \frac{T_n - E T_n}{\operatorname{sd} T_n} - \frac{\hat T_n - E T_n}{\operatorname{sd} \hat T_n} \to 0 \quad \text{in } L^2 . $$
So if one of the two standardized statistics has a limit law, the other one has the same.
:::

::: proof
1. For $i \ne j$ the variables $X_i$ and $X_j$ are independent, so $E(E(T \mid X_i) \mid X_j) = E T$. Hence $E(\hat T \mid X_j) = E(T \mid X_j) + (n - 1) E T - (n - 1) E T = E(T \mid X_j)$. So $E(T - \hat T \mid X_j) = 0$ and $E (T - \hat T) g_j(X_j) = 0$ for each $j$. The sum over $j$ is the first claim. Since $\hat T - S \in \mathcal{S}$, we get $E(T - S)^2 = E(T - \hat T)^2 + E(\hat T - S)^2$. The case of a constant $S$ gives the means and @eq:dlth-pythagoras.
2. By the first part $\operatorname{Cov}(T_n, \hat T_n) = \operatorname{Var} \hat T_n$. So the difference of the two standardized variables has the second moment $2 - 2 \operatorname{sd} \hat T_n / \operatorname{sd} T_n \to 0$. Rule 3 of @lem:dlth-rules moves the limit law from one to the other.
:::

The projection replaces a question on a limit law by a question on two variances.

## U-statistics

Let $h$ be a symmetric [[kernel-of-u-statistic|kernel]] of the order $r$, and let $U_n$ be the mean of $h$ over all subsets of $r$ data (@def:unbi-u-statistic). Let $\theta = E \, h(X_1, \ldots, X_r)$. As in Section 3.8 let $h_1(x) = E \, h(x, X_2, \ldots, X_r)$ and $\zeta_1 = \operatorname{Var} h_1(X_1)$. In this section $r$ is the order of a kernel.

::: theorem thm:dlth-u-statistics (The limit law of a U-statistic) {lean="none: Mathlib has no U-statistics"}
Let $X_1, X_2, \ldots$ be independent with one law, and let $E \, h(X_1, \ldots, X_r)^2 < \infty$. Then $U_n$ is asymptotically linear with the function $r (h_1 - \theta)$:
$$ \sqrt n \, (U_n - \theta) = \frac{r}{\sqrt n} \sum_{i=1}^n \big( h_1(X_i) - \theta \big) + o_P(1) \Rightarrow N(0, r^2 \zeta_1) . $$ {#eq:dlth-u-statistic}
For $\zeta_1 = 0$ the limit is the point $0$.
:::

::: proof
A share $\frac rn$ of the subsets contains the index $i$. The conditional expectation of $h(X_{i_1}, \ldots, X_{i_r})$ given $X_i$ is $h_1(X_i)$ for these subsets and $\theta$ for the others. So $E(U_n \mid X_i) = \theta + \frac rn (h_1(X_i) - \theta)$, and the projection is
$$ \hat U_n = \theta + \frac rn \sum_{i=1}^n \big( h_1(X_i) - \theta \big) , \qquad n \operatorname{Var} \hat U_n = r^2 \zeta_1 . $$
By @thm:unbi-u-variance $n \operatorname{Var} U_n \to r^2 \zeta_1$. Now @eq:dlth-pythagoras gives $n E (U_n - \hat U_n)^2 \to 0$. So $\sqrt n \, (U_n - \hat U_n) = o_P(1)$, and the central limit theorem for $\hat U_n$ gives the law.
:::

::: example ex:dlth-signed-pairs (Wilcoxon's kernel)
Let the law have a density that is symmetric about $0$, and let $h(x, y) = \mathbf{1}\{x + y > 0\}$. Then $\theta = \frac12$, and @ex:unbi-u-variance found $h_1 = F$ and $\zeta_1 = \frac1{12}$. So $\sqrt n \, (U_n - \frac12) \Rightarrow N(0, \frac13)$ for every such law. This gives a test of symmetry about $0$ that needs no variance: reject if $\sqrt{3n} \, \lvert U_n - \frac12 \rvert > 1.96$. For $n = 15$ already $\operatorname{Var} \hat U_n / \operatorname{Var} U_n = \frac{2(n - 1)}{2n - 1} = 0.966$, so the correlation of $U_n$ and $\hat U_n$ is $0.983$ (@fig:dlth-projection).
:::

::: figure fig:dlth-projection {fig=p7-dlth-projection width=0.62}
The statistic $U_n$ of @ex:dlth-signed-pairs (height) and its projection $\hat U_n$ for $500$ samples of size $15$ from $N(0, 1)$. The line is $U_n = \hat U_n$.
:::

## Degenerate kernels

If $\zeta_1 = 0$, the rate $\sqrt n$ is too slow, as in @thm:dlth-second-order. The kernel $h(x, y) = xy$ for a law with the mean $0$ and the variance $1$ has $h_1 = 0$. Here
$$ n U_n = \frac{n}{n - 1} \Big( \big( \tfrac{1}{\sqrt n} \textstyle\sum_i X_i \big)^2 - \tfrac1n \sum_i X_i^2 \Big) \Rightarrow Z^2 - 1 $$ {#eq:dlth-degenerate}
with a standard normal $Z$. In general let $h_2(x, y) = E \, h(x, y, X_3, \ldots, X_r)$. If $\zeta_1 = 0$, then
$$ n (U_n - \theta) \Rightarrow \binom r2 \sum_j \lambda_j (Z_j^2 - 1) $$
with independent standard normal $Z_j$. The $\lambda_j$ are the eigenvalues of the map $g \mapsto E \big( h_2(x, X) - \theta \big) g(X)$ on $L^2(P)$. We state this without a proof; see Chapter 12 of [@vandervaart1998]. @exr:dlth-degenerate proves it for $r = 2$ and finitely many eigenvalues.

::: check chk:dlth-projections
1. Find the projection of $X_1 X_2$ for independent variables with the means $\mu_1$ and $\mu_2$.
2. Let $T = \max(X_1, X_2)$ for two independent variables that are uniform on $(0, 1)$. Show that $E(T \mid X_1) = \frac12 (1 + X_1^2)$.
3. Is $\hat U_n$ an estimator? Which unknown does it contain?
:::
