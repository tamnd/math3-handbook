---
title: Transport
---

Concentration follows from a comparison of laws too. Let $S$ be a measurable space with a metric $d$ that is measurable on $S \times S$. A coupling of two laws $\nu$ and $\mu$ on $S$ is a law $\pi$ on $S \times S$ with the marginals $\nu$ and $\mu$. We see $\pi$ as a plan that moves the mass of $\nu$ to $\mu$, and $d(x, y)$ is the cost of moving a unit from $x$ to $y$. The least cost is
$$ W_1(\nu, \mu) = \inf_\pi \int d(x, y) \, d\pi(x, y) . $$ {#eq:lsi-w1}
@fig:lsi-coupling shows a plan with the least cost.

::: figure fig:lsi-coupling {fig=p8-lsi-coupling width=0.95 panels=2}
Two laws on the points $1, \ldots, 5$ with $d(x, y) = \lvert x - y \rvert$. Left: the masses of $\nu$ (left bar of each pair) and of $\mu$ (right bar). Right: a coupling with the least cost $W_1(\nu, \mu) = 0.75$. The area of the disc at $(x, y)$ is the mass that goes from $x$ to $y$, and the mass on the diagonal (thin line) stays.
:::

::: proposition prop:lsi-transport-concentration (From transportation cost to concentration) {lean="none: planned for finite sets only"}
Let $\mu$ be a probability measure on $S$ and $v > 0$, and let
$$ W_1(\nu, \mu)^2 \le 2v \, D(\nu \Vert \mu) \qquad \text{for all probability measures } \nu . $$ {#eq:lsi-transport}
Let $f$ be measurable, $1$-Lipschitz and integrable for $\mu$. Then for $\lambda \in \mathbb{R}$ and $t \ge 0$
$$ \int e^{\lambda(f - \int f d\mu)} \, d\mu \le e^{\lambda^2 v/2} , \qquad \mu\Big( f \ge \int f \, d\mu + t \Big) \le e^{-t^2/(2v)} . $$ {#eq:lsi-transport-tail}
:::

A bound like @eq:lsi-transport is a **transportation cost inequality**.

::: proof
Let $\lambda > 0$, and let $f$ first be bounded. For a coupling $\pi$ we have $\int f \, d\nu - \int f \, d\mu = \int (f(x) - f(y)) \, d\pi \le \int d \, d\pi$. The infimum over $\pi$ and the inequality $2\sqrt{ab} \le a + b$ give
$$ \int f \, d\nu - \int f \, d\mu \le \sqrt{2v \, D(\nu \Vert \mu)} \le \frac{\lambda v}{2} + \frac{D(\nu \Vert \mu)}{\lambda} . $$
So $\lambda \int f \, d\nu - D(\nu \Vert \mu) \le \lambda \int f \, d\mu + \frac{\lambda^2 v}{2}$ for each $\nu$. By @thm:lsi-variational the supremum of the left side is $\log \int e^{\lambda f} d\mu$. This is the first bound. For a general $f$ use the bounded functions $\max(\min(f, k), -k)$, which are $1$-Lipschitz, and let $k \to \infty$, with dominated convergence for their means and Fatou's lemma for the exponential means. For $\lambda < 0$ use $-f$. The tail bound is Chernoff's bound with $\lambda = t/v$.
:::

Sergey Bobkov and Friedrich Götze proved the converse on a complete separable metric space. The first bound in @eq:lsi-transport-tail for all bounded $1$-Lipschitz functions $f$ implies @eq:lsi-transport [@bobkovgotze1999].

Katalin Marton proved such inequalities for products. The metric counts the coordinates that differ, with weights.

::: theorem thm:lsi-marton (Marton's inequality) {lean="none: not in Mathlib"}
Let $S_1, \ldots, S_n$ be separable metric spaces with their Borel sets, $\mu = \mu_1 \otimes \cdots \otimes \mu_n$ a product of probability measures, and $c_1, \ldots, c_n > 0$. For the metric $d(x, y) = \sum c_i \mathbf{1}_{x_i \ne y_i}$ and each probability measure $\nu$ on the product,
$$ W_1(\nu, \mu)^2 \le \frac12 \sum_{i=1}^n c_i^2 \; D(\nu \Vert \mu) . $$ {#eq:lsi-marton}
:::

The proof moves one coordinate after the other. In each step it keeps as much of the mass as possible where it is, and Pinsker's inequality bounds the rest.

::: proof
*One coordinate.* Let $p \ge 0$ be a density for a probability measure $\mu_i$, and put $a = \int (p - 1)^+ d\mu_i = \int (1 - p)^+ d\mu_i$. Then $a = d_{TV}(p\mu_i, \mu_i)$: the set $\{p > 1\}$ gives the value $a$ in @eq:lsi-tv, and no set gives more. If $a > 0$, define a law on $S_i \times S_i$ by
$$ \pi_p(B) = \int \mathbf{1}_B(x, x) \min(p(x), 1) \, d\mu_i(x) + \frac1a \iint \mathbf{1}_B(x, y) (p(x) - 1)^+ (1 - p(y))^+ \, d\mu_i(x) \, d\mu_i(y) . $$
For $a = 0$ leave out the second term. The first marginal has the density $\min(p, 1) + (p - 1)^+ = p$, and the second one has the density $\min(p, 1) + (1 - p)^+ = 1$. The mass with $x \ne y$ is at most $a$.

*All coordinates.* Let $D(\nu \Vert \mu) < \infty$, let $h$ be the density of $\nu$, and let $h_k(x_1, \ldots, x_k)$ be its mean over the other coordinates for $\mu$. Put $p_k = h_k / h_{k-1}$ where $0 < h_{k-1} < \infty$, and $p_k = 1$ elsewhere. As a function of $x_k$ this is a density for $\mu_k$. Under $\nu$ we have $0 < h_{k-1} < \infty$ with probability $1$, and $p_k$ is the density of the law of $x_k$ under $\nu$ for given $x_1, \ldots, x_{k-1}$. Build a random pair $(X, Y)$ step by step: for given $X_1, \ldots, X_{k-1}$ and $Y_1, \ldots, Y_{k-1}$, the pair $(X_k, Y_k)$ has the law $\pi_{p_k}$. Then $X$ has the law $\nu$. The law of $Y_k$ is $\mu_k$ for each past, so $Y$ has the law $\mu$. Let $D_k$ be the relative entropy of $p_k \mu_k$ with respect to $\mu_k$, a function of $X_1, \ldots, X_{k-1}$. By @thm:lsi-pinsker, $\mathbb{P}(X_k \ne Y_k) \le \mathbb{E} \sqrt{D_k/2}$, and the Cauchy-Schwarz inequality gives
$$ \mathbb{E} \, d(X, Y) \le \sum_{k=1}^n c_k \, \mathbb{E} \sqrt{D_k/2} \le \Big( \sum_{k=1}^n c_k^2 \Big)^{1/2} \Big( \frac12 \sum_{k=1}^n \mathbb{E} D_k \Big)^{1/2} . $$
Finally $\log h(X) = \sum_k \log p_k(X_k)$, because $h_0 = 1$ and $h_n = h$. The mean of the term $k$ is $\mathbb{E} D_k$, so $\sum_k \mathbb{E} D_k = D(\nu \Vert \mu)$.
:::

A function with bounded differences $c_i$ is $1$-Lipschitz for the metric $d$. So, for separable metric spaces $S_i$ and $c_i > 0$, @prop:lsi-transport-concentration with $v = \frac14 \sum c_i^2$ proves @thm:lsi-bounded-differences a second time. The coupling also works for dependent variables, if the law of $X_k$ changes little with the past [@marton1996].

For Euclidean spaces the square of the distance is a better cost. Let $W_2(\nu, \mu)^2$ be the infimum of $\int \lvert x - y \rvert^2 d\pi$ over the couplings $\pi$.

::: theorem thm:lsi-otto-villani (Theorem of Otto and Villani) {lean="none: not in Mathlib; the statement is quoted"}
Let $\mu$ be a probability measure on $\mathbb{R}^n$ with finite second moments and a density $e^{-V}$. Let $V$ be twice continuously differentiable, with second derivatives bounded from below. If $\operatorname{Ent}_\mu(f^2) \le 2v \int \lvert \nabla f \rvert^2 d\mu$ for all smooth $f$ that are $0$ outside a ball, then
$$ W_2(\nu, \mu)^2 \le 2v \, D(\nu \Vert \mu) \qquad \text{for all probability measures } \nu . $$ {#eq:lsi-otto-villani}
:::

The theorem is from [@ottovillani2000]. By @thm:lsi-gauss the standard Gaussian law $\gamma^n$ satisfies @eq:lsi-otto-villani with $v = 1$. Michel Talagrand proved this case before [@talagrand1996c]. Since $W_1 \le W_2$, @prop:lsi-transport-concentration then gives @thm:lsi-herbst again.

::: check chk:lsi-transport
1. Compute $W_1$ for two point masses at $x$ and $y$.
2. Why is $W_1 \le W_2$?
:::
