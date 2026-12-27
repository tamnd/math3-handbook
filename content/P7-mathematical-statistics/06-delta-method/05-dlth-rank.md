---
title: Rank statistics
---

Ranks are dependent, since their sum is fixed. But under equal laws a statistic of ranks is nearly a sum of independent terms.

## Linear rank statistics

Let $X_1, \ldots, X_n$ be independent with one continuous distribution function $F$, and let $R_i$ be the rank of $X_i$. With probability $1$ there are no ties. Let $c_1, \ldots, c_n$ be fixed numbers that may depend on $n$, and let $a(1), \ldots, a(n)$ be numbers, the *scores*. Then
$$ T_n = \sum_{i=1}^n c_i \, a(R_i) $$ {#eq:dlth-linear-rank}
is a **linear rank statistic**. For two samples let $c_i = 1$ for the second sample and $c_i = 0$ for the first one. Then $a(i) = i$ gives the [[rank-sum-test|rank sum]] of Wilcoxon.

We take scores from a function $\varphi$ on $(0, 1)$. The variables $U_i = F(X_i)$ are uniform on $(0, 1)$ and have the same ranks. Let $U_{(1)} < \cdots < U_{(n)}$ be the ordered values, and let $a(i) = E \varphi(U_{(i)})$.

::: theorem thm:dlth-rank (Linear rank statistics under equal laws) {lean="none: Mathlib has no rank statistics"}
Let $\varphi$ be square integrable on $(0, 1)$ and not almost everywhere constant, with the mean $\bar\varphi$ and the variance $\sigma_\varphi^2$ under the uniform law. Let $\bar c = \frac1n \sum_i c_i$ and $C_n^2 = \sum_i (c_i - \bar c)^2 > 0$, and let
$$ \max_i \, (c_i - \bar c)^2 / C_n^2 \to 0 . $$ {#eq:dlth-noether}
For the scores $a(i) = E \varphi(U_{(i)})$ we have $E T_n = n \bar c \, \bar\varphi$ and
$$ \frac{T_n - E T_n}{C_n} = \frac{1}{C_n} \sum_{i=1}^n (c_i - \bar c) \, \varphi(U_i) + o_P(1) \Rightarrow N(0, \sigma_\varphi^2) . $$ {#eq:dlth-rank}
The relations @eq:dlth-rank also hold for the scores $\varphi \big( \frac{i}{n + 1} \big)$ if $\varphi$ is continuous on $[0, 1]$ or monotone.
:::

::: proof
Let $d_i = c_i - \bar c$, so $\sum_i d_i = 0$. For any scores $b$ the sum $\sum_i b(R_i)$ is fixed, so $T_n - E T_n = \sum_i d_i \, b(R_i)$ for the statistic with these scores. For $b = a$ the sum of all scores is $E \sum_i \varphi(U_i) = n \bar\varphi$, which gives $E T_n$.

*A bound.* Let $D_i = \varphi(U_i) - b(R_i)$. The law of $(D_1, \ldots, D_n)$ does not change under permutations of the indices. The sum of $d_i d_j$ over $i \ne j$ is $-C_n^2$, and $E(\sum_i D_i)^2 \ge 0$ gives $- E D_1 D_2 \le E D_1^2/(n - 1)$. So
$$ E \Big( \sum_i d_i D_i \Big)^2 = C_n^2 \, (E D_1^2 - E D_1 D_2) \le \frac{n}{n - 1} \, C_n^2 \, E D_1^2 . $$ {#eq:dlth-exchangeable}
It remains to show $E D_1^2 \to 0$ for the scores of the theorem.

*The scores $a$.* By symmetry the ordered values are independent of the ranks. So $a(R_1) = E(\varphi(U_1) \mid R_1, \ldots, R_n)$, and this is the best approximation of $\varphi(U_1)$ by a function of the ranks. Let $\varepsilon > 0$ and let $\psi$ be continuous on $[0, 1]$ with $\int_0^1 (\varphi - \psi)^2 < \varepsilon$ (@thm:lsp-dense). Then
$$ E D_1^2 \le E \big( \varphi(U_1) - \psi ( \tfrac{R_1}{n + 1} ) \big)^2 \le 2 \varepsilon + 2 E \big( \psi(U_1) - \psi( \tfrac{R_1}{n + 1} ) \big)^2 . $$
Given $R_1 = i$, the variable $U_1 = U_{(i)}$ has the mean $\frac{i}{n + 1}$ and a variance of at most $\frac{1}{4(n + 2)}$. Since $\psi$ is bounded and uniformly continuous, the last mean goes to $0$. This holds for every $\varepsilon$.

*The scores $\varphi(\frac{i}{n+1})$.* If $\varphi$ is continuous on $[0, 1]$, take $\psi = \varphi$. Now let $\varphi$ be nondecreasing. For a function $g$ let $M_i(g)$ be its mean over the interval from $\frac{i - 1}{n + 1}$ to $\frac{i}{n + 1}$. Then $M_i(\varphi) \le \varphi(\frac{i}{n + 1}) \le M_{i+1}(\varphi)$ for $1 \le i \le n$. So it is enough that the scores $M_i(\varphi)$ and $M_{i+1}(\varphi)$ have $E D_1^2 \to 0$. For the continuous $\psi$ this holds as before. The change from $\psi$ to $\varphi$ costs little, because $\frac1n \sum_i M_i(\varphi - \psi)^2 \le \frac{n + 1}{n} \varepsilon$ over $1 \le i \le n + 1$.

*The limit.* The variables $d_i (\varphi(U_i) - \bar\varphi)/(C_n \sigma_\varphi)$ are independent, and their variances have the sum $1$. Let $m_n = \max_i \lvert d_i \rvert / C_n$. Lindeberg's sum is at most $\sigma_\varphi^{-2} E (\varphi(U_1) - \bar\varphi)^2 \mathbf{1}\{ m_n \lvert \varphi(U_1) - \bar\varphi \rvert > \varepsilon \sigma_\varphi \}$. It goes to $0$ since $m_n \to 0$. So @thm:lind-lindeberg-feller applies.
:::

::: example ex:dlth-two-scores (Two scores for two samples)
Let the samples have the sizes $m$ and $n$, and let $N = m + n$. Then $C_N^2 = mn/N$, and the maximum in @eq:dlth-noether is at most $1/\min(m, n)$. So both sample sizes must go to infinity, and nothing else is needed.

*Wilcoxon.* For $\varphi(u) = u$ we have $\sigma_\varphi^2 = \frac1{12}$. The theorem gives the variance $\frac{mn}{12N}$ for the rank sum divided by $N + 1$, and the exact value is $\frac{mn}{12(N + 1)}$ (@prop:perm-rank-sum-moments).

*Normal scores.* Let $\varphi = \Phi^{-1}$, so $\sigma_\varphi^2 = 1$. This function is not bounded, but it is monotone and square integrable. So the sum of $\Phi^{-1}(\frac{R_j}{N + 1})$ over the second sample, divided by $\sqrt{mn/N}$, has the limit law $N(0, 1)$.
:::

## Wilcoxon's statistic for any two laws

Under two different laws the ranks lose their symmetry, but the projection still works. Let $X_1, \ldots, X_m$ have the law $P$ and $Y_1, \ldots, Y_n$ the law $Q$, all independent. Ties may occur. Let $k(x, y)$ be $1$ for $x < y$, $\frac12$ for $x = y$ and $0$ for $x > y$. Let $\theta = E \, k(X_1, Y_1)$, and let
$$ \hat\theta = \frac{1}{mn} \sum_{i=1}^m \sum_{j=1}^n k(X_i, Y_j) . $$
Without ties $mn \hat\theta$ is the statistic of Mann and Whitney (@prop:perm-u-pairs). Let $P^\circ(y) = E \, k(X_1, y)$ and $Q^\circ(x) = E \, k(Y_1, x)$. For continuous laws these are the two distribution functions.

::: proposition prop:dlth-wilcoxon-projection (The projection of Wilcoxon's statistic) {lean="none: rests on thm:dlth-hajek-projection"}
1. For any two laws
$$ \hat\theta - \theta = \frac1n \sum_{j=1}^n \big( P^\circ(Y_j) - \theta \big) - \frac1m \sum_{i=1}^m \big( Q^\circ(X_i) - (1 - \theta) \big) + \rho_{mn} , $$ {#eq:dlth-wilcoxon}
where $E \rho_{mn} = 0$ and $E \rho_{mn}^2 \le \frac{1}{4mn}$.
2. Let $N = m + n \to \infty$ with $m/N \to \lambda \in (0, 1)$. Then
$$ \sqrt N \, (\hat\theta - \theta) \Rightarrow N \Big( 0, \, \frac{\operatorname{Var} Q^\circ(X_1)}{\lambda} + \frac{\operatorname{Var} P^\circ(Y_1)}{1 - \lambda} \Big) . $$
3. This variance is $0$ only if $\hat\theta$ is almost surely constant: $X_1 < Y_1$ almost surely, or $X_1 > Y_1$ almost surely, or both laws are the same point mass.
:::

::: proof
1. We have $k(x, y) + k(y, x) = 1$, so $E(k(X_1, Y_1) \mid X_1) = 1 - Q^\circ(X_1)$. The sum in @eq:dlth-wilcoxon is $\hat T - \theta$ for the projection $\hat T$ of $\hat\theta$. The rest $\rho_{mn}$ is the mean of the $mn$ variables $w(X_i, Y_j)$ with $w(x, y) = k(x, y) - P^\circ(y) + Q^\circ(x) - 1 + \theta$. Here $E(w \mid X_i) = 0 = E(w \mid Y_j)$, so two different terms have the covariance $0$. By @eq:dlth-pythagoras for $k(X_1, Y_1) \in [0, 1]$ the variance of $w(X_1, Y_1)$ is at most $\operatorname{Var} k(X_1, Y_1) \le \frac14$.
2. $N E \rho_{mn}^2 \to 0$. The two sums are independent, and the central limit theorem holds for each.
3. Let both variances be $0$, so $P^\circ(Y_1) = \theta$ and $Q^\circ(X_1) = 1 - \theta$ almost surely. For $\theta = 0$ or $\theta = 1$ we have the first two cases. Let $0 < \theta < 1$, and let $A$ be the set of all $x$ with $Q^\circ(x) = 1 - \theta$, so $P(A) = 1$. If $x < x'$ are in $A$, then $Q([x, x']) = 0$. Suppose that $A$ has two points. Then $Y_1$ is almost surely below all points of $A$ or above all of them. So $P^\circ(Y_1)$ is $0$ or $1$, which contradicts $P^\circ(Y_1) = \theta$. Hence $P$ is a point mass, and by symmetry $Q$ is one too. Now $0 < \theta < 1$ gives the same point.
:::

For equal continuous laws both variances are $\frac{1}{12}$, and the limit has the variance $\frac{1}{12 \lambda (1 - \lambda)}$, as in @thm:dlth-rank. For unequal laws it can be another number. So a test for the hypothesis $\theta = \frac12$ must estimate the two variances from the data.

::: check chk:dlth-rank
1. Compute $C_N^2$ for the coefficients $0$ ($m$ times) and $1$ ($n$ times).
2. Let $c_1 = 1$ and all other $c_i = 0$. Which law has $T_n$ for $a(i) = i/(n + 1)$? Which condition fails?
3. For data with the values $0$ and $1$ show $k(x, y) = \frac12 (1 + y - x)$. How large is $\rho_{mn}$?
:::
