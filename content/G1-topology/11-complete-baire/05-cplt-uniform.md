---
title: Uniform spaces
---

A topology says when points are near one point. It does not say when two pairs of points are equally close, and Cauchy sequences, uniform continuity and completeness need this. A metric says it with the sets $\{ (x, y) : d(x, y) < \varepsilon \}$. A uniform space keeps these sets and drops the numbers.

For relations $U, V \subseteq X \times X$, write $U^{-1} = \{ (y, x) : (x, y) \in U \}$, $V \circ V = \{ (x, z) : (x, y), (y, z) \in V \text{ for some } y \}$, and $\Delta_X = \{ (x, x) : x \in X \}$ for the diagonal.

::: definition def:cplt-uniform-space (Uniform space)
A **uniform structure** on a set $X$ is a [[set-filter|filter]] $\mathcal{U}$ on $X \times X$ with these properties.

1. Each $U \in \mathcal{U}$ contains $\Delta_X$.
2. If $U \in \mathcal{U}$, then $U^{-1} \in \mathcal{U}$.
3. For each $U \in \mathcal{U}$ there is a $V \in \mathcal{U}$ with $V \circ V \subseteq U$.

A set $X$ with a uniform structure is a **uniform space**.
:::

::: lean def:cplt-uniform-space
:::

::: definition def:cplt-entourage (Entourage)
The members of a uniform structure $\mathcal{U}$ are its **entourages**. For an entourage $U$ and $x \in X$, put $U[x] = \{ y : (x, y) \in U \}$.
:::

::: lean def:cplt-entourage
:::

Read $(x, y) \in U$ as "$x$ and $y$ are $U$-close". Condition 3 is the triangle inequality: two steps of size $V$ make at most one step of size $U$ (@fig:cplt-entourage). A uniform space has a topology: a set $N$ is a neighbourhood of $x$ when $U[x] \subseteq N$ for some entourage $U$. @exr:cplt-uniform-topology checks the axioms. A map $f \colon X \to Y$ of uniform spaces is uniformly continuous when for each entourage $V$ of $Y$ the set $\{ (x, x') : (f(x), f(x')) \in V \}$ is an entourage of $X$.

::: figure fig:cplt-entourage {fig=g1-cplt-entourage width=0.85}
Entourages of $\mathbb{R}$ drawn in the square $X \times X$. (a) The band $U_\varepsilon$ of the pairs at distance less than $\varepsilon$ around the diagonal $\Delta_X$; the vertical slice through $x$ is $U_\varepsilon[x] = (x - \varepsilon, x + \varepsilon)$. (b) An entourage $V$ with $V \circ V \subseteq U$: the band of half the width.
:::

::: proposition prop:cplt-metric-uniform (The uniform structure of a metric)
Let $(X, d)$ be a metric space, and let $U_\varepsilon = \{ (x, y) : d(x, y) < \varepsilon \}$. The sets that contain some $U_\varepsilon$ with $\varepsilon > 0$ form a uniform structure. Its topology is the metric topology, and its uniformly continuous maps between metric spaces are those of N3.
:::

::: proof
The sets $U_\varepsilon$ form a filter base, since $U_\varepsilon \cap U_\delta = U_{\min(\varepsilon, \delta)}$. Each contains $\Delta_X$, each is symmetric, and $U_{\varepsilon/2} \circ U_{\varepsilon/2} \subseteq U_\varepsilon$ by the triangle inequality. The set $U_\varepsilon[x]$ is the ball $B(x, \varepsilon)$, so the neighbourhoods are those of the metric. The condition on $f$ says: for each $\varepsilon > 0$ there is a $\delta > 0$ with $d(f(x), f(x')) < \varepsilon$ when $d(x, x') < \delta$. This is [[uniformly-continuous-map|uniform continuity]].
:::

::: lean prop:cplt-metric-uniform
:::

Equivalent metrics can give different uniform structures. On $(0, 1)$ the metric $\rho$ of Section 1 makes the map $h$ uniformly continuous, and the usual metric does not. So the uniform structure carries more than the topology and less than the metric.

::: proposition prop:cplt-group-uniform (The uniform structure of a topological group)
Let $G$ be a [[topological-group|topological group]] with identity $e$. For a neighbourhood $V$ of $e$, let $U_V = \{ (x, y) : x^{-1} y \in V \}$. The sets that contain some $U_V$ form a uniform structure on $G$, and its topology is the topology of $G$.
:::

::: proof
The sets $U_V$ form a filter base, since $U_V \cap U_W = U_{V \cap W}$. Each contains $\Delta_G$, since $e \in V$. We have $U_V^{-1} = U_{V^{-1}}$, since $y^{-1} x = (x^{-1} y)^{-1}$, and $V^{-1}$ is a neighbourhood of $e$ because the inverse is continuous. The multiplication is continuous at $(e, e)$, so there is a neighbourhood $W$ of $e$ with $W W \subseteq V$. If $x^{-1} y \in W$ and $y^{-1} z \in W$, then $x^{-1} z = (x^{-1} y)(y^{-1} z) \in V$, so $U_W \circ U_W \subseteq U_V$. Last, $U_V[x] = x V$, and the left translation by $x$ is a homeomorphism, so the sets $x V$ are the neighbourhoods of $x$.
:::

## Cauchy filters and completeness

A sequence $(x_n)$ in a metric space is a Cauchy sequence when for each $\varepsilon$ some tail $\{ x_n : n \ge N \}$ has all its pairs in $U_\varepsilon$. A filter replaces the tails.

::: definition def:cplt-cauchy-filter (Cauchy filter)
A filter $\mathcal{F}$ on a uniform space $X$ is a **Cauchy filter** when for each entourage $U$ there is an $A \in \mathcal{F}$ with $A \times A \subseteq U$. The space $X$ is complete when each Cauchy filter converges.
:::

::: lean def:cplt-cauchy-filter
:::

A convergent filter is a Cauchy filter. Let $\mathcal{F} \to x$ (@def:fil-filter-limit), and let $U$ be an entourage. Take a symmetric entourage $V$ with $V \circ V \subseteq U$, for example $W \cap W^{-1}$ for a $W$ with $W \circ W \subseteq U$. Then $A = V[x]$ is a neighbourhood of $x$, so $A \in \mathcal{F}$, and two points of $A$ are $V \circ V$-close.

::: proposition prop:cplt-metric-complete (Two meanings of complete)
A metric space is complete as a uniform space exactly when each Cauchy sequence converges.
:::

::: proof
Let the space be complete as a uniform space, and let $(x_n)$ be a Cauchy sequence. The tails of the sequence form a filter base, and its filter is a Cauchy filter. It converges to some $x$, so each ball about $x$ contains a tail, and $x_n \to x$. Conversely, let each Cauchy sequence converge, and let $\mathcal{F}$ be a Cauchy filter. Choose $A_n \in \mathcal{F}$ with $A_n \times A_n \subseteq U_{1/n}$, and $x_n \in A_1 \cap \dots \cap A_n$. For $m \ge n$ the points $x_m$ and $x_n$ lie in $A_n$, so $d(x_m, x_n) < 1/n$, and $x_n \to x$ for some $x$. Each point of $A_n$ lies within $1/n$ of $x_n$, so $A_n \subseteq B(x, 1/n + d(x_n, x))$, and this ball belongs to $\mathcal{F}$. Its radius tends to $0$, so each ball about $x$ belongs to $\mathcal{F}$, and $\mathcal{F} \to x$.
:::

::: lean prop:cplt-metric-complete
:::

So a topological group has its own Cauchy filters and its own completeness, with no metric. The group $\mathbb{Q}$ under addition is not complete, and its completion is $\mathbb{R}$. The topology of a uniform space has the separation property of @def:ury-completely-regular, and it is a $T_1$ topology exactly when the entourages have the intersection $\Delta_X$. Conversely, each completely regular space has a uniform structure that gives its topology [@engelking1989]. @fig:cplt-classes shows the three kinds of structure.

::: figure fig:cplt-classes {fig=g1-cplt-classes width=0.8}
From metrics to topologies. A metric gives a uniform structure, and a uniform structure with $T_1$ topology gives a completely regular topology. Each arrow forgets something: two metrics on $(0, 1)$ with the same topology can give different uniform structures. Each completely regular topology comes from a uniform structure, but only a metrizable one comes from a metric. The group $\{ 0, 1 \}^{\mathbb{R}}$ has a uniform structure and no compatible metric.
:::

::: check chk:cplt-uniform
1. Show that $\{ (x, y) \in \mathbb{R}^2 : |x - y| < 1 + |x| \}$ is an entourage of the metric uniform structure of $\mathbb{R}$.
2. In the group $(\mathbb{R}, +)$, what is the entourage $U_V$ for $V = (-1, 1)$?
3. On a set $X$, is the family of all sets that contain $\Delta_X$ a uniform structure? What is its topology?
:::
