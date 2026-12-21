---
title: Uniform convergence and convergence on compact sets
---

Let $(Y, d)$ be a metric space. N3 measured the distance of two maps by the largest distance of their values (@def:nsp-uniform-convergence). The largest distance may be infinite, so we cut $d$ at $1$. On $Y^X$ put
$$ \rho(f, g) = \sup_{x \in X} \min \bigl( d(f(x), g(x)), 1 \bigr) . $$
This is a metric, the *uniform metric*, and a sequence converges in it exactly when it [[uniform-convergence-metric|converges uniformly]]. Its topology is the *topology of uniform convergence*. A ball around $f$ is a band around the graph of $f$ (@fig:fsp-uniform). If $X$ is a space, the uniform limit of continuous maps is continuous (@thm:nsp-uniform-limit), so $C(X, Y)$ is closed in $Y^X$ for this metric.

::: figure fig:fsp-uniform {fig=g1-fsp-uniform width=0.7}
A ball of radius $\varepsilon$ around $f$ for the uniform metric: the maps whose graphs stay in the band of height $2 \varepsilon$ around the graph of $f$, over the whole line. The map $g$ stays in the band over $[-3, 3]$ and leaves it far out, so it is not in the ball.
:::

The uniform metric asks too much for maps on $\mathbb{R}$. The maps $f_n(x) = x/n$ converge to $0$ at each point, and uniformly on each bounded interval, but $\rho(f_n, 0) = 1$ for each $n$. A third topology lies between the two.

::: definition def:fsp-compact-convergence (Topology of compact convergence)
Let $X$ be a topological space and $(Y, d)$ a metric space. For $f \in Y^X$, a compact set $K \subseteq X$ and $\varepsilon > 0$, let
$$ B_K(f, \varepsilon) = \Bigl\{ g \in Y^X : \sup_{x \in K} d(f(x), g(x)) < \varepsilon \Bigr\} . $$
The **topology of compact convergence** on $Y^X$ has the sets $B_K(f, \varepsilon)$ as a basis.
:::

::: lean def:fsp-compact-convergence
:::

These sets form a basis. If $g \in B_K(f, \varepsilon)$, let $\delta = \varepsilon - \sup_K d(f, g) > 0$. Then $B_K(g, \delta) \subseteq B_K(f, \varepsilon)$ by the triangle inequality. So for $g$ in $B_{K_1}(f_1, \varepsilon_1) \cap B_{K_2}(f_2, \varepsilon_2)$, with the numbers $\delta_1$ and $\delta_2$ found in this way, the set $B_{K_1 \cup K_2}(g, \min(\delta_1, \delta_2))$ lies in the intersection. A net $f_i$ converges to $f$ in this topology exactly when it converges uniformly on each compact set. So $f_n(x) = x/n$ converges to $0$ (@fig:fsp-compact).

::: figure fig:fsp-compact {fig=g1-fsp-compact width=0.7}
A basic neighbourhood $B_K(f, \varepsilon)$ for the topology of compact convergence, with $K = [-2, 2]$. Only the part of the band over $K$ counts. The map $g$ leaves the band outside $K$ and still lies in the neighbourhood.
:::

::: proposition prop:fsp-comparison (Comparison of the topologies)
Let $X$ be a topological space and $(Y, d)$ a metric space. On $Y^X$,
$$ \text{pointwise} \subseteq \text{compact convergence} \subseteq \text{uniform} . $$
If $X$ is compact, the last two topologies are equal. If each compact set of $X$ is finite, as for a discrete $X$, the first two are equal.
:::

::: proof
Let $f \in \{ g : g(x) \in U \}$, and take $\varepsilon$ with $B(f(x), \varepsilon) \subseteq U$. Then $B_{\{ x \}}(f, \varepsilon)$ lies in this subbasic set, so the pointwise topology is coarser. Let $g \in B_K(f, \varepsilon)$ and $\delta$ as above. If $\rho(g, h) < \min(\delta, 1)$, then $d(g(x), h(x)) < \delta$ for all $x$, so $h \in B_K(g, \delta) \subseteq B_K(f, \varepsilon)$. So the topology of compact convergence is coarser than the uniform one. If $X$ is compact and $\varepsilon \le 1$, the uniform ball of radius $\varepsilon$ about $f$ is $B_X(f, \varepsilon)$. If $K = \{ x_1, \dots, x_k \}$ is finite, then $B_K(f, \varepsilon)$ is the basic set of the pointwise topology given by the balls $B(f(x_i), \varepsilon)$.
:::

Each continuous map is continuous on each compact set, and a uniform limit of continuous maps on $K$ is continuous on $K$. So the limit of a net of continuous maps in the topology of compact convergence is continuous on each compact set. If $X$ is locally compact, each point has a compact neighbourhood, and such a limit is continuous on $X$. So for a locally compact $X$ the set $C(X, Y)$ is closed in $Y^X$ for this topology.

::: check chk:fsp-uniform
1. On $C(\mathbb{R}, \mathbb{R})$, does $f_n(x) = \sin(x/n)$ converge to $0$ uniformly? In the topology of compact convergence?
2. On $C([0, 1], \mathbb{R})$, do the maps $x^n$ converge in the topology of compact convergence?
3. Give a compact set $K$ and an $\varepsilon$ with $B_K(0, \varepsilon)$ inside the pointwise neighbourhood $\{ g : |g(1)| < 1, |g(2)| < 3 \}$ of $0$ in $\mathbb{R}^{\mathbb{R}}$.
:::
