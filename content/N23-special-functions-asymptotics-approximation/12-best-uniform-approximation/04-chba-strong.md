---
title: Strong uniqueness
---

## How fast the error grows

Uniqueness says that each $q \ne p$ in $V$ is worse than the best approximation $p$. How much worse? In a Euclidean space the square of the distance grows like $|p - q|^2$, so near the best point the distance itself grows slowly. For the maximum norm and Haar spaces it grows at once, at least like a multiple of $\lVert p - q \rVert$. This property is called **strong uniqueness**.

::: theorem thm:chba-strong (Strong uniqueness) {lean="none: Mathlib has no theorem on best uniform approximation; the proof comes with the Lean file of the volume"}
Let $V \subseteq C(K)$ be a Haar space, let $f \in C(K)$, and let $p$ be its best approximation in $V$. Then there is a number $\gamma > 0$, which depends on $f$, with
$$ \lVert f - q \rVert \ge \lVert f - p \rVert + \gamma \, \lVert p - q \rVert \qquad \text{for all } q \in V . $$ {#eq:chba-strong}
:::

::: proof
If $f \in V$, then $p = f$ and $\gamma = 1$ works. Let $f \notin V$, let $e = f - p$ and $d = \lVert e \rVert$, and let $n$ be the dimension of $V$. By @prop:chba-certificate there are $n + 1$ points $x_i$ with $|e(x_i)| = d$ and numbers $\lambda_i > 0$ such that, with $\sigma_i = \operatorname{sgn} e(x_i)$,
$$ \sum_{i=0}^n \lambda_i \, \sigma_i \, v(x_i) = 0 \qquad \text{for all } v \in V . $$
Let $M(v) = \max_i \sigma_i v(x_i)$ for $v \in V$. If $M(v) \le 0$, then all terms of the sum are at most 0, so all are 0. Then $v$ has $n + 1$ zeros, and $v = 0$. So $M(v) > 0$ for $v \ne 0$. The function $M$ is continuous, and the unit sphere $\{ v \in V : \lVert v \rVert = 1 \}$ is compact (@cor:nsp-finite-dim). Let $\gamma > 0$ be the least value of $M$ on it. Since $M(tv) = t M(v)$ for $t \ge 0$, we have $M(v) \ge \gamma \lVert v \rVert$ for all $v \in V$. For $q \in V$ and each $i$,
$$ \lVert f - q \rVert \ge \sigma_i \, (f - q)(x_i) = \sigma_i \, e(x_i) + \sigma_i \, (p - q)(x_i) = d + \sigma_i \, (p - q)(x_i) . $$
We take the largest right side. It is $d + M(p - q) \ge d + \gamma \lVert p - q \rVert$.
:::

::: example ex:chba-gamma (The number $\gamma$ for $x^2$ and lines)
On $[-1, 1]$ the best line for $x^2$ is $p = \frac12$, with the error $x^2 - \frac12$ and the alternation $-1$, $0$, $1$. For $v = \alpha + \beta x$ we have $\lVert v \rVert = |\alpha| + |\beta|$ and
$$ M(v) = \max(\alpha - \beta, \; -\alpha, \; \alpha + \beta) = \max( \alpha + |\beta|, \; -\alpha ) . $$
Let $\lVert v \rVert = 1$. If $\alpha \ge 0$, then $M(v) = 1$. If $\alpha < 0$, then $M(v) = \max(1 - 2|\alpha|, |\alpha|)$. This is least for $|\alpha| = \frac13$. So $\gamma = \frac13$. No larger number works. For $q = p - tv$ with $v = -\frac13 + \frac23 x$ and small $t > 0$ the error is $x^2 - \frac12 + tv$. Its largest value is at $x = 1$, and it is $\frac12 + \frac t3$. Its least value is $-\frac12 - \frac t3 - \frac{t^2}{9}$. So $\lVert f - q \rVert = \frac12 + \frac t3 + \frac{t^2}{9}$, and the quotient $\frac{\lVert f - q \rVert - \lVert f - p \rVert}{\lVert p - q \rVert}$ tends to $\frac13$ as $t \to 0$.
:::

## The best approximation as a function of $f$

For a Haar space $V$ let $Pf$ be the best approximation of $f$. The map $P \colon C(K) \to V$ is well defined by @thm:chba-haar.

::: corollary cor:chba-freud (The best approximation depends continuously on the function) {lean="none: Mathlib has no theorem on best uniform approximation; the proof comes with the Lean file of the volume"}
Let $V$ be a Haar space and $f \in C(K)$, and let $\gamma$ be a number as in @thm:chba-strong for this $f$. Then
$$ \lVert Pf - Pg \rVert \le \frac{2}{\gamma} \, \lVert f - g \rVert \qquad \text{for all } g \in C(K) . $$
:::

::: proof
We use @eq:chba-strong for $q = Pg$, and then that $Pg$ is at least as close to $g$ as $Pf$:
$$ \begin{aligned} \gamma \, \lVert Pf - Pg \rVert &\le \lVert f - Pg \rVert - \lVert f - Pf \rVert \le \lVert f - g \rVert + \lVert g - Pg \rVert - \lVert f - Pf \rVert \\ &\le \lVert f - g \rVert + \lVert g - Pf \rVert - \lVert f - Pf \rVert \le 2 \, \lVert f - g \rVert . \end{aligned} $$
:::

So a small error in the values of $f$, for example by rounding, moves the best approximation only a little. The constant belongs to $f$ and not to $g$.

::: pitfall pit:chba-nonlinear (The map $P$ is not linear)
For a sum $f + g$ the best approximation is in general not $Pf + Pg$. Take the constants on $[-1, 1]$, where $Pf = \frac12(\max f + \min f)$. For $f = x$ and $g = x^2$ we have $Pf = 0$ and $Pg = \frac12$. The function $x + x^2$ has the maximum 2 and the minimum $-\frac14$, so $P(f + g) = \frac78$. One rule remains: $P(af + v) = a \, Pf + v$ for $a \in \mathbb{R}$ and $v \in V$.
:::

::: check chk:chba-strong
1. Show that no $\gamma > 1$ can satisfy @eq:chba-strong for all $q \in V$, if $V \ne \{0\}$.
2. Let $V$ be the multiples of $x$ on $[0, 1]$ and $f = 1$, as in @ex:chba-many. Is there a $\gamma > 0$ for the best approximation $p = x$?
:::
