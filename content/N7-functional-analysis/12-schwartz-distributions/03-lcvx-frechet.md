---
title: Fréchet spaces
---

G1 found a complete metric on the real functions of $C(\mathbb{R})$ from its seminorms $p_k$ (@exr:fsp-metric-r). For complex functions, take real and imaginary parts. The same formula works for each countable family.

::: theorem thm:lcvx-frechet-metric (A countable family gives a metric)
Let $X$ be a locally convex space whose family is a sequence $p_1, p_2, \ldots$ of seminorms, and let
$$ d(x, y) = \sum_{k \ge 1} 2^{-k} \min \big( 1, p_k(x - y) \big) . $$ {#eq:lcvx-metric}

1. $d$ is a metric on $X$ with $d(x + z, y + z) = d(x, y)$.
2. The metric $d$ gives the topology of the family.
3. A sequence $(x_j)$ is a Cauchy sequence for $d$ exactly when $p_k(x_i - x_j) \to 0$ as $i, j \to \infty$, for each $k$.
:::

::: proof
Part 1. Each term is at most $2^{-k}$, and $d$ depends only on $x - y$. Since $p_k(-z) = p_k(z)$, $d(x, y) = d(y, x)$. If $d(x, y) = 0$, then $p_k(x - y) = 0$ for each $k$, so $x = y$. Since $t \mapsto \min(1, t)$ is increasing and $\min(1, a + b) \le \min(1, a) + \min(1, b)$ for $a, b \ge 0$, the triangle inequality holds term by term.

Part 2. Let $\varepsilon > 0$, and choose $N$ with $2^{-N} < \varepsilon/2$. If $\max_{k \le N} p_k(y - x) < \varepsilon/2$, then
$$ d(x, y) < \sum_{k \le N} 2^{-k} \frac{\varepsilon}{2} + \sum_{k > N} 2^{-k} < \frac{\varepsilon}{2} + 2^{-N} < \varepsilon . $$
So each ball $B_d(x, \varepsilon)$ contains a basic set at $x$. Conversely, let $U(x; p_{k_1}, \dots, p_{k_m}; r)$ be a basic set with $r \le 1$, and let $K = \max_i k_i$. If $d(x, y) < 2^{-K} r$, then for $k \le K$ the single term gives $\min(1, p_k(y - x)) < r \le 1$, so $p_k(y - x) < r$. So the ball $B_d(x, 2^{-K} r)$ lies in the basic set.

Part 3. The same two estimates, with $x_i$ and $x_j$ in place of $x$ and $y$, show that $d(x_i, x_j) \to 0$ exactly when each $p_k(x_i - x_j) \to 0$.
:::

::: lean thm:lcvx-frechet-metric
:::

The metric is not a norm, since $d \le 1$ on all of $X$. Replacing $p_k$ by $\max_{j \le k} p_j$ gives the same topology and an increasing family.

::: definition def:lcvx-frechet (Fréchet space)
A **Fréchet space** is a locally convex space whose topology comes from a sequence $p_1, p_2, \ldots$ of seminorms, and which is complete: each sequence $(x_j)$ with $p_k(x_i - x_j) \to 0$ as $i, j \to \infty$ for each $k$ converges in $X$.
:::

::: lean def:lcvx-frechet
:::

By @thm:lcvx-frechet-metric, a Fréchet space is a complete metric space with the invariant metric @eq:lcvx-metric.

::: example ex:lcvx-frechet-spaces (Fréchet spaces)
1. Each Banach space, with the single norm.
2. $C(\mathbb{R})$ with the seminorms $p_k$. Its metric @eq:lcvx-metric is complete by @exr:fsp-metric-r, applied to the real and imaginary parts.
3. $C^\infty[0, 1]$ with the norms $q_k$. @exr:lcvx-smooth-complete asks for the proof that it is complete.
4. $\mathbb{R}^{\mathbb{N}}$ with $p_n(x) = |x_n|$. A Cauchy sequence converges in each coordinate, so it converges. This Fréchet space has no continuous norm, by @cor:lcvx-no-norm.
:::

## The theorem of Baire applies

A Fréchet space is a complete metric space, so the theorem of Baire (@thm:baire-category) holds in it.

::: theorem thm:lcvx-frechet-baire (Open mapping and Banach-Steinhaus in Fréchet spaces)
Let $X$ and $Y$ be Fréchet spaces with the families $(p_k)$ and $(q_l)$.

1. A continuous linear map $T$ of $X$ onto $Y$ maps open sets to open sets. So a continuous linear bijection $T : X \to Y$ has a continuous inverse.
2. Let $T_j : X \to Y$ be continuous linear maps such that $T_j x$ converges for each $x \in X$. Then $T x = \lim_j T_j x$ is a continuous linear map. For each $l$ there are a $C$ and a $k$ with $q_l(T_j x) \le C \max_{i \le k} p_i(x)$ for all $j$ and $x$.
:::

::: lean thm:lcvx-frechet-baire
:::

The proofs of Chapter 5 go through with basic sets in place of balls, and we do not repeat them. In the proof of @thm:omap-open-mapping, step 1 applies the theorem of Baire in $Y$ to the closures of the sets $n \, T(V)$, for a convex balanced basic set $V$ at $0$. Step 2 uses only the completeness of $X$. For part 2, the sets
$$ F_n = \{ x \in X : q_l(T_j x) \le n \text{ for all } j \} $$
are closed and cover $X$. By the theorem of Baire one of them contains a basic set, and this gives the bound, as in @thm:baire-uniform-boundedness.

G1 promised that N7 makes $C(K)$ a basic example of a Banach space, with the theorem of Baire behind its main theorems. @thm:lcvx-frechet-baire shows that the same theorem is behind the Fréchet versions, for $C(\mathbb{R})$, $C^\infty[0, 1]$ and the spaces of the next section.

::: check chk:lcvx-frechet
1. In $\mathbb{R}^{\mathbb{N}}$ with the metric @eq:lcvx-metric, compute $d(0, x)$ for $x = (1, 1, 1, \ldots)$ and for $x = (0, 5, 0, 0, \ldots)$.
2. Does the sequence $x_j = (j, 0, 0, \ldots)$ have a convergent subsequence in $\mathbb{R}^{\mathbb{N}}$? Is it bounded for the metric?
3. In $C(\mathbb{R})$, does $g_j(x) = x/j$ converge? Find its limit.
:::
