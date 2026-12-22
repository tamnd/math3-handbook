---
title: Between $H^1$ and $L^2$
---

A Calderón-Zygmund operator is bounded on $L^2$ and from $H^1$ to $L^1$. Do these two bounds give the bounds on $L^p$ for $1 < p < 2$, for any linear operator? The theorems of Chapter 2 do not say this, because their end point is $L^1$ or weak $L^1$, and $H^1$ is smaller.

::: theorem thm:hhs-interpolation (Interpolation between $H^1$ and $L^2$) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Let $T$ be a linear operator on $L^2(\mathbb{R}^n)$ with $\lVert Tf \rVert_2 \le A_2 \lVert f \rVert_2$ for $f \in L^2$ and $\lVert Tf \rVert_1 \le A_1 \lVert f \rVert_{H^1}$ for $f \in L^2 \cap H^1$, where $A_1, A_2 > 0$. Then for $1 < p < 2$
$$ \lVert Tf \rVert_p \le C \, A_1^{2/p - 1} \, A_2^{2 - 2/p} \, \lVert f \rVert_p \qquad (f \in L^2 \cap L^p) $$ {#eq:hhs-interpolation}
with $C$ that depends only on $n$ and $p$. So $T$ has exactly one continuous extension to $L^p(\mathbb{R}^n)$.
:::

As in Chapter 4 we cut $f$ at each height $\alpha$ into a bounded part $g$ and a part $b$ with means $0$. In place of the weak bound on $b$ we use its norm in $H^1$. The pieces of $b$ are not bounded, but they are multiples of $L^q$ atoms with $q > 1$. So we choose the cubes with the means of $|f|^q$.

::: proof
Let $q = \frac{1 + p}{2}$, so $1 < q < p$, and let $Nf = (M_d (|f|^q))^{1/q}$ with the dyadic maximal function $M_d$. As $|f|^q \in L^{p/q}$, @eq:hmx-dyadic-lp gives $\lVert Nf \rVert_p \le C \lVert f \rVert_p$. Let $\beta > 0$; we choose it at the end.

*The parts at the height $\alpha$.* Let $Q_1, Q_2, \dots$ be the maximal dyadic cubes on which the mean of $|f|^q$ is above $(\beta \alpha)^q$. The mean over $Q$ is at most $|Q|^{-q/p} \lVert f \rVert_p^q$ by Hölder's inequality, so the sides of such cubes are bounded and the maximal cubes exist. They are disjoint with the union $\{Nf > \beta \alpha\}$. The mean over the parent of $Q_k$ is at most $(\beta \alpha)^q$, so the mean over $Q_k$ is at most $2^n (\beta \alpha)^q$. Let
$$ b = \sum_k b_k , \qquad b_k = (f - f_{Q_k}) \, 1_{Q_k} , \qquad g = f - b . $$
Then $\int b_k = 0$ and $\big( \frac{1}{|Q_k|} \int |b_k|^q \big)^{1/q} \le 2 \cdot 2^{n/q} \beta \alpha$. So $b_k$ is $2^{n+1} \beta \alpha |Q_k|$ times an $L^q$ atom on $Q_k$, and by @prop:hhs-l2-atoms
$$ \lVert b \rVert_{H^1} \le C \beta \alpha \sum_k |Q_k| = C \beta \alpha \, |\{Nf > \beta \alpha\}| . $$ {#eq:hhs-bad-norm}
We also have $\lVert b \rVert_2 \le 2 \lVert f \rVert_2$, so $b$ and $g$ are in $L^2$. On $\{Nf > \beta \alpha\}$ we have $|g| \le 2^n \beta \alpha$, and elsewhere $g = f$ and $|f| \le Nf \le \beta \alpha$ almost everywhere.

*The sum over all heights.* Since $\{|Tf| > \alpha\}$ is contained in $\{|Tg| > \frac\alpha2\} \cup \{|Tb| > \frac\alpha2\}$, Markov's inequality and the two hypotheses give
$$ |\{|Tf| > \alpha\}| \le \frac{4 A_2^2}{\alpha^2} \int_{\{Nf \le \beta \alpha\}} |f|^2 \, dx + C \big( A_2^2 \beta^2 + A_1 \beta \big) \, |\{Nf > \beta \alpha\}| . $$
We multiply by $p \alpha^{p-1}$ and integrate over $\alpha$ (@eq:hmx-layer-cake). In the first term Tonelli's theorem gives the integral over $\alpha \ge Nf / \beta$, which converges because $p < 2$:
$$ \int |f|^2 \int_{Nf / \beta}^\infty p \alpha^{p-3} \, d\alpha \, dx = \frac{p}{2 - p} \, \beta^{2-p} \int |f|^2 (Nf)^{p-2} \, dx \le \frac{p}{2 - p} \, \beta^{2-p} \, \lVert Nf \rVert_p^p . $$
The integral of $p \alpha^{p-1} |\{Nf > \beta \alpha\}|$ is $\beta^{-p} \lVert Nf \rVert_p^p$. Together
$$ \lVert Tf \rVert_p^p \le C \big( A_2^2 \, \beta^{2-p} + A_1 \, \beta^{1-p} \big) \lVert f \rVert_p^p . $$
For $\beta = A_1 / A_2^2$ both terms are $A_1^{2-p} A_2^{2p-2}$. Take the root of order $p$.
:::

So $H^1$ takes the place of $L^1$ for singular integrals, as BMO takes the place of $L^\infty$. With @thm:hbm-interpolation we get all $p$ with $1 < p < \infty$ from three bounds: on $L^2$, from $H^1$ to $L^1$, and from $L^\infty$ to BMO. @fig:hhs-chart shows the scale.

::: figure fig:hhs-chart {fig=n13-hhs-chart width=0.95}
The spaces on an axis with $\frac1p$. For $0 < \frac1p < 1$ they are the spaces $L^p$. At $\frac1p = 1$ the space $H^1$ takes the place of $L^1$, and at $\frac1p = 0$ the space BMO takes the place of $L^\infty$. To the right of $1$ are the spaces $H^p$ with $p < 1$, and the numbers of moments that must be $0$ for their atoms, for $n = 1$.
:::

## Exponents below 1

For $0 < p < 1$ one defines $H^p(\mathbb{R}^n)$ with distributions. It consists of the $f \in \mathcal{S}'(\mathbb{R}^n)$ with $M_\Phi f \in L^p$, for one Schwartz function $\Phi$ with $\int \Phi = 1$. All $\Phi$ give the same space [@feffermanstein1972]. An $H^p$ atom on $Q$ is $0$ outside $Q$ and satisfies
$$ |a| \le |Q|^{-1/p} , \qquad \int x^\gamma \, a(x) \, dx = 0 \quad \text{for } |\gamma| \le n \Big( \frac1p - 1 \Big) . $$ {#eq:hhs-p-atoms}
Each $f \in H^p$ is a sum $\sum_j c_j a_j$ of atoms in the sense of distributions, and the infimum of $\big( \sum_j |c_j|^p \big)^{1/p}$ is equivalent to $\lVert M_\Phi f \rVert_p$ [@coifman1974; @latter1978].

Why are more moments necessary? If the moments of $a$ up to the order $m$ are $0$, then $a * \Phi_t(x)$ decays like $|x|^{-n-m-1}$, by Taylor's formula in place of the difference in @eq:hhs-atom-grand. This is in $L^p$ at infinity if and only if $p(n + m + 1) > n$, that is, $m + 1 > n(\frac1p - 1)$. For $p = 1$ we need $m = 0$, one condition.

::: check chk:hhs-interpolation
1. Why does the proof use $|f|^q$ with $q > 1$ and not $|f|$?
2. How many moments of an $H^{1/2}$ atom on the line are $0$? And of an $H^{1/2}$ atom on the plane?
3. Which bound does @eq:hhs-interpolation give for $T = I$?
:::
