---
title: Continuous homomorphisms
---

A continuous map $f \colon \mathbb{R} \to \mathbb{R}$ need not have a derivative at any point. If also $f(s + t) = f(s) + f(t)$, then $f(t) = f(1) t$: it holds for rational $t$ first, and then for all $t$ by continuity. The same happens for all Lie groups. The product turns continuity into smoothness.

::: theorem thm:gexp-continuous-smooth (Continuous homomorphisms are smooth) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
Let $F \colon G \to H$ be a continuous homomorphism of Lie groups. Then $F$ is smooth.
:::

::: proof
*Step 1: square roots in $H$.* Take a norm on the Lie algebra $\mathfrak{h}$ of $H$ and $\rho > 0$ such that $\exp$ is a homeomorphism from the open ball $B_{2\rho}$ onto an open set. Let $V = \exp B_\rho$. We claim that each $\exp X$ with $X \in B_\rho$ has exactly one square root in $V$, which is $\exp \frac{1}{2} X$. Let $\exp K$ with $K \in B_\rho$ be a square root. Then $\exp 2K = \exp X$, and both $2K$ and $X$ lie in $B_{2\rho}$. So $2K = X$.

*Step 2: the case $G = \mathbb{R}$.* Let $\gamma \colon \mathbb{R} \to H$ be a continuous homomorphism. Choose $t_0 > 0$ with $\gamma(t) \in V$ for $|t| \le t_0$, and let $\gamma(t_0) = \exp(t_0 X)$ with $t_0 X \in B_\rho$. The element $\gamma(t_0/2)$ lies in $V$ and is a square root of $\gamma(t_0)$, so it is $\exp(t_0 X/2)$. By induction $\gamma(t_0/2^m) = \exp(t_0 X/2^m)$, and so $\gamma(t) = \exp(tX)$ for all $t = t_0 k/2^m$ with $k \in \mathbb{Z}$ and $m \ge 0$. These numbers are dense in $\mathbb{R}$. By continuity $\gamma(t) = \exp(tX)$ for all $t$.

*Step 3: the general case.* Let $E_1, \dots, E_n$ be a basis of $\mathfrak{g}$. By Step 2 there are $Y_i \in \mathfrak{h}$ with $F(\exp tE_i) = \exp(tY_i)$ for all $t$. So
$$ F\big( \exp(x_1 E_1) \cdots \exp(x_n E_n) \big) = \exp(x_1 Y_1) \cdots \exp(x_n Y_n) . $$ {#eq:gexp-second-kind-hom}
The right side is smooth in $x$. By @prop:gexp-coordinates the $x_i$ are coordinates on a neighborhood $U$ of $e$, so $F$ is smooth on $U$. For $g \in G$ and $u \in U$, $F(gu) = F(g) F(u)$, so $F$ is smooth on $gU$.
:::

::: example ex:gexp-circle-homs (Homomorphisms of the circle)
Let $F \colon S^1 \to S^1$ be a continuous homomorphism. Then $t \mapsto F(e^{it})$ is a continuous homomorphism $\mathbb{R} \to S^1$, so it is $e^{ict}$ for some $c \in \mathbb{R}$. Its value at $2\pi$ is $1$, so $c \in \mathbb{Z}$. The continuous homomorphisms $S^1 \to S^1$ are the powers $z \mapsto z^c$ with $c \in \mathbb{Z}$.
:::

::: corollary cor:gexp-unique-smooth (One smooth structure) {lean="none: the proof needs the exponential map of a Lie group, which Mathlib does not have"}
A [[topological-group|topological group]] has at most one smooth structure that makes it a Lie group with the given topology.
:::

::: proof
Let $G_1$ and $G_2$ be the Lie groups for two such structures. The identity map $G_1 \to G_2$ is a homomorphism, and it is continuous in both directions. By the theorem it is a diffeomorphism.
:::

For manifolds without a product this is false: the line has other smooth structures, for example with the chart $t^3$ (@prop:smf-cube-root). In that structure the addition is not smooth at $(0, 0)$, since it becomes $(u^{1/3} + v^{1/3})^3$. The topology must be given in the corollary. As groups without topology, $\mathbb{R}$ and $\mathbb{R}^2$ are isomorphic: by the axiom of choice both are vector spaces over $\mathbb{Q}$ with bases of the same cardinality.

::: pitfall pit:gexp-abstract-homs (Homomorphisms that are not continuous)
A homomorphism of the underlying groups need not be continuous. A basis of $\mathbb{R}$ over $\mathbb{Q}$ gives additive maps $\mathbb{R} \to \mathbb{R}$ that are not of the form $t \mapsto ct$. @exr:gexp-borel shows that no such map is Borel measurable.
:::

::: check chk:gexp-continuous
1. Find all continuous homomorphisms from $\mathbb{R}$ to the group $\mathbb{R}_{>0}$ of positive numbers with multiplication.
2. Where does Step 2 use that $\gamma$ is continuous? Name two places.
3. Is each continuous homomorphism $\mathbb{R}^2 \to S^1$ smooth? List them.
:::
