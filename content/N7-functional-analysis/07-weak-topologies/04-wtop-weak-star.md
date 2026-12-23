---
title: The weak-star topology
---

The dual $X^*$ of a normed space is a normed space, so it has its own weak topology, the initial topology of all $\xi \in X^{**}$. A smaller family of functionals on $X^*$ is the image $J(X)$ of the canonical embedding (@def:hahn-bidual): the evaluations $f \mapsto f(x)$ at the points $x \in X$. It gives a coarser topology, and that topology has more compact sets.

::: definition def:wtop-weak-star (Weak-star topology)
Let $X$ be a normed space. The **weak-star topology** of $X^*$ is the initial topology of the maps $f \mapsto f(x)$, for $x \in X$. A net $(f_\alpha)$ in $X^*$ converges weak-star to $f$ if $f_\alpha(x) \to f(x)$ for each $x \in X$.
:::

::: lean def:wtop-weak-star
:::

As in Section 7.2, the sets
$$ V(f_0; x_1, \dots, x_n; \varepsilon) = \{ f \in X^* : |f(x_i) - f_0(x_i)| < \varepsilon \text{ for } i = 1, \dots, n \} $$ {#eq:wtop-basic-star}
with $x_1, \dots, x_n \in X$ and $\varepsilon > 0$ form a basis of the weak-star neighbourhoods of $f_0$. The convergence of a net is the convergence of a net of functions at each point of $X$. So the weak-star topology is the topology of pointwise convergence on $X$, restricted to $X^*$. Addition and multiplication by scalars are continuous for it, since they are continuous at each point $x$.

The weak-star topology is Hausdorff. If $f \ne g$ in $X^*$, then $f(x) \ne g(x)$ for some $x \in X$, and the sets $V(f; x; \varepsilon)$ and $V(g; x; \varepsilon)$ are disjoint for $\varepsilon = \frac12 |f(x) - g(x)|$. Each map $f \mapsto f(x)$ is $J x \in X^{**}$, so it is continuous for the weak topology of $X^*$. Hence the weak-star topology is coarser than the weak topology of $X^*$, which is coarser than the norm topology. If $J(X) = X^{**}$, then the weak and the weak-star topologies of $X^*$ are equal.

The two topologies differ on $\ell^1 = c_0^*$ (@sec:bop-dual). The unit vectors $e_n \in \ell^1$ act on $x \in c_0$ by $e_n(x) = x_n$, which tends to $0$. So $e_n \to 0$ weak-star. In the weak topology of $\ell^1$ the sequence $(e_n)$ has no limit, as @exr:wtop-unit-vectors shows. So the weak-star topology of $\ell^1$ is strictly coarser than its weak topology.

## Measures

Let $K$ be a compact Hausdorff space. By @thm:rmk-dual, each $f \in C(K)^*$ is $f(u) = \int_K u \, d\nu$ for exactly one signed Radon measure $\nu$ on $K$, with $\lVert f \rVert = |\nu|(K)$. We identify $f$ with $\nu$, as in @sec:bop-measures. A sequence of measures $\nu_n$ then tends weak-star to $\nu$ exactly when
$$ \int_K u \, d\nu_n \to \int_K u \, d\nu \qquad \text{for each } u \in C(K) . $$ {#eq:wtop-measures}
For positive measures this is the weak convergence of measures of @def:rmk-weak-convergence, since each continuous function on $K$ is bounded. By @prop:rmk-riemann-sums, the Riemann sums $\frac1n (\delta_{1/n} + \dots + \delta_{n/n})$ tend weak-star to Lebesgue measure on $[0, 1]$.

::: proposition prop:wtop-dirac (Dirac measures)
Let $K$ be a compact Hausdorff space.

1. The map $t \mapsto \delta_t$ from $K$ to $C(K)^*$ is continuous for the weak-star topology, and it is a homeomorphism of $K$ onto its image.
2. If $s \ne t$, then $\lVert \delta_s - \delta_t \rVert = 2$.
:::

::: proof
Let $t_\alpha \to t$ be a convergent net in $K$. For each $u \in C(K)$, $\delta_{t_\alpha}(u) = u(t_\alpha) \to u(t) = \delta_t(u)$, so $\delta_{t_\alpha} \to \delta_t$ weak-star. By @thm:fil-continuity-nets the map is continuous. It is one to one by part 2. A continuous one to one map of a compact space into a Hausdorff space is a homeomorphism onto its image (@thm:tcpt-homeomorphism).

For part 2, $|u(s) - u(t)| \le 2 \lVert u \rVert_\infty$, so $\lVert \delta_s - \delta_t \rVert \le 2$. Urysohn's lemma (@thm:ury-urysohn) gives a continuous $u \colon K \to [-1, 1]$ with $u(s) = 1$ and $u(t) = -1$. Then $(\delta_s - \delta_t)(u) = 2$.
:::

::: lean prop:wtop-dirac
:::

In $C[0, 1]^*$ the point masses $\delta_{1/n}$ thus tend weak-star to $\delta_0$, while $\lVert \delta_{1/n} - \delta_0 \rVert = 2$ for each $n$. @fig:wtop-dirac shows a function $u$ and the values $u(1/n)$.

::: figure fig:wtop-dirac {fig=n7-wtop-dirac width=0.95}
A continuous function $u$ on $[0, 1]$, and the point masses $\delta_{1/n}$ for $n = 1, \dots, 8$ drawn as spikes at $1/n$. The pairing $\delta_{1/n}(u) = u(1/n)$ is the height of $u$ above each spike, and it tends to $u(0)$.
:::

## Polar sets

::: definition def:wtop-polar (Polar set)
Let $A$ be a subset of a normed space $X$. The **polar set** of $A$ is
$$ A^\circ = \{ f \in X^* : |f(x)| \le 1 \text{ for each } x \in A \} . $$
:::

::: lean def:wtop-polar
:::

The polar is the intersection of the sets $\{ f : |f(x)| \le 1 \}$ for $x \in A$. Each of them is weak-star closed and convex, so $A^\circ$ is weak-star closed and convex. A larger set has a smaller polar. The polar of the closed unit ball is $\overline{B}_X^\circ = \overline{B}_{X^*}$, by the definition of the norm of $X^*$. The polar of the ball $\{ \lVert x \rVert \le r \}$ is the ball $\{ \lVert f \rVert \le 1/r \}$.

## Separation in the dual

A weak-star closed convex set of $X^*$ is separated from each point outside it by a point of $X$, not only by a point of $X^{**}$. Let $C \subseteq X^*$ be convex and weak-star closed, and let $f_0 \in X^* \setminus C$. Then there is an $x \in X$ with
$$ \sup_{f \in C} f(x) < f_0(x) . $$ {#eq:wtop-separation}

To see this, take a basic set $V(f_0; x_1, \dots, x_n; \varepsilon)$ that misses $C$. Let $Q f = (f(x_1), \dots, f(x_n))$, a linear map from $X^*$ to $\mathbb{R}^n$. Then $Q(C)$ is convex, and its points are at the distance at least $\varepsilon$ from $Q f_0$ in the max norm. So $Q f_0$ is not in the closure $D$ of $Q(C)$, which is closed and convex. @thm:hahn-separation-strict in $\mathbb{R}^n$, with the sets $D$ and $\{ Q f_0 \}$, gives numbers $a_1, \dots, a_n$ with $\sup_{y \in D} \sum_i a_i y_i < \sum_i a_i f_0(x_i)$. The point $x = \sum_i a_i x_i$ satisfies @eq:wtop-separation, since $f(x) = \sum_i a_i f(x_i)$.

::: check chk:wtop-weak-star
1. Let $f_n = n e_n$ in $\ell^1 = c_0^*$. Does $(f_n)$ converge weak-star? Is it bounded?
2. Let $\nu_n$ be the measure with density $n$ on $[0, \frac1n]$ and $0$ elsewhere in $[0, 1]$. Find $\lim_n \int u \, d\nu_n$ for $u \in C[0, 1]$, and the weak-star limit of $\nu_n$.
3. Find the polar of the set $\{ e_1, e_2 \}$ in $(\mathbb{R}^2)^*$, with the functionals $f(x) = a x_1 + b x_2$ written as points $(a, b)$.
:::
