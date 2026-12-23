---
title: The boundary
---

In the disc model each radius from $0$ ends at a point of the unit circle. This circle is not a part of $\mathbb{H}^2$, but the geodesics see it. Each hyperbolic space has such a boundary. In this section $X$ is a proper $\delta$-hyperbolic space, for instance the Cayley graph of a hyperbolic group.

Two geodesic rays $c, c'$ in $X$ are equivalent if the distances $d(c(t), c'(t))$, $t \geq 0$, are bounded.

::: definition def:hypg-boundary (Boundary)
The **Gromov boundary** $\partial X$ is the set of the equivalence classes of geodesic rays in $X$. For a hyperbolic group $G$, $\partial G$ is the boundary of its Cayley graph.
:::

::: lemma lem:hypg-rays (Rays and classes)
1. Let $c, c'$ be rays, and let $c(t)$ be within $K$ of the image of $c'$ for all $t \geq 0$. Then $d(c(t), c'(t)) \leq 2K + d(c(0), c'(0))$ for all $t$, so $c$ and $c'$ are equivalent.
2. Let $c$ be a ray and $o \in X$. There is a ray from $o$ equivalent to $c$, with each of its points within $\delta + d(o, c(0)) + 1$ of $c$.
3. If $c$ and $c'$ are equivalent and $c(0) = c'(0)$, then $d(c(t), c'(t)) \leq 4\delta$ for all $t$.
:::

::: proof
1. Let $d(c(t), c'(s)) \leq K$. Then $|s - t| \leq K + d(c(0), c'(0))$, and $d(c(t), c'(t)) \leq K + |s - t|$.

2. Let $c_n$ be a geodesic from $o$ to $c(n)$. In the triangle $o, c(0), c(n)$ each point of $c_n$ is within $\delta + d(o, c(0))$ of $c$. By @lem:hypg-limit a subsequence of the $c_n$ converges to a ray from $o$. Now use part 1.

3. With $o = c(0)$ we have $(c(n) \mid c'(n))_o = n - \frac12 d(c(n), c'(n)) \to \infty$. Use part 2 of @lem:hypg-product.
:::

## The topology

Fix a point $o \in X$. Let $\mathcal{R}_o$ be the set of all rays from $o$ with the metric $\sum_{n \geq 1} 2^{-n} \min\bigl( 1, \max_{t \leq n} d(c(t), c'(t)) \bigr)$. Its convergence is the uniform convergence on compact sets. By @lem:hypg-limit $\mathcal{R}_o$ is compact. By part 2 of the last lemma the map $\pi \colon \mathcal{R}_o \to \partial X$ to the classes is onto. We give $\partial X$ the quotient topology: a set $U$ is open if $\pi^{-1}(U)$ is open.

::: proposition prop:hypg-boundary-compact (The boundary is compact and metrizable)
1. With this topology $\partial X$ is compact and metrizable.
2. Let $c_n$ and $c$ be rays from $o$ in the classes $\xi_n$ and $\xi$. Then $\xi_n \to \xi$ exactly if there is a number $K$ such that for each $t \geq 0$ we have $d(c_n(t), c(t)) \leq K$ for all large $n$.
:::

::: proof
1. As the image of a compact space $\partial X$ is compact. By part 3 of @lem:hypg-rays the set $E$ of all pairs of equivalent rays in $\mathcal{R}_o \times \mathcal{R}_o$ is given by $d(c(t), c'(t)) \leq 4\delta$ for all $t$. So $E$ is closed, and it is compact.

The map $\pi$ is closed. If $F \subseteq \mathcal{R}_o$ is closed, then $\pi^{-1}(\pi(F))$ is the projection of the compact set $E \cap (F \times \mathcal{R}_o)$, so it is closed. Hence for each open $U \subseteq \mathcal{R}_o$ the set $U^* = \{ \xi : \pi^{-1}(\xi) \subseteq U \}$ is open, as its complement is $\pi(\mathcal{R}_o \setminus U)$.

Two different classes are disjoint compact sets in $\mathcal{R}_o$, so they have disjoint open neighbourhoods $U_1$ and $U_2$. The sets $U_1^*$ and $U_2^*$ separate the two points of $\partial X$. So $\partial X$ is a compact Hausdorff space, hence regular. Let $\mathcal{B}$ be a countable base of the compact metric space $\mathcal{R}_o$. The sets $U^*$ for finite unions $U$ of members of $\mathcal{B}$ are a countable base of $\partial X$: if $\xi \in W$ and $W$ is open, then finitely many members of $\mathcal{B}$ inside $\pi^{-1}(W)$ cover the compact set $\pi^{-1}(\xi)$, and $\xi \in U^* \subseteq W$ for their union $U$. By @thm:metz-urysohn $\partial X$ is metrizable.

2. Suppose $\xi_n \to \xi$ and that the condition fails for $K = 4\delta + 1$. Then there are a $t$ and a subsequence with $d(c_n(t), c(t)) > 4\delta + 1$, and a part of it converges to a ray $c'$. By the continuity of $\pi$ the class of $c'$ is $\xi$, but $d(c'(t), c(t)) \geq 4\delta + 1$. This contradicts @lem:hypg-rays. Now let the condition hold. Each subsequence of $c_n$ has a part that converges to a ray $c'$. Then $d(c'(t), c(t)) \leq K$ for all $t$, so $c'$ is in the class $\xi$, and $\xi_n \to \xi$ along this part. So $\xi_n \to \xi$.
:::

::: theorem thm:hypg-boundary-map (Quasi-isometries and the boundary)
Let $f \colon X \to Y$ be a quasi-isometry of proper hyperbolic geodesic spaces. For each ray $c$ in $X$ there is a ray in $Y$ at bounded distance from $f \circ c$, and its class depends only on the class of $c$. The map $\partial f \colon \partial X \to \partial Y$ obtained in this way is a homeomorphism, for each choice of the base points in $X$ and $Y$. In particular the topology of $\partial X$ does not depend on $o$.
:::

::: proof
Let $o \in X$ and $o' \in Y$ be the base points. For a ray $c$ from $o$ the map $f \circ c$ is a quasi-geodesic. By @cor:hypg-rays there is a ray from $f(o)$ near it, and by @lem:hypg-rays one from $o'$. So there are a constant $K_1$, not depending on $c$, and a ray $c^f$ from $o'$ such that each point of $c^f$ is within $K_1$ of a point of $f \circ c$, and conversely. If $c_1$ and $c_2$ are equivalent, then $f \circ c_1$ and $f \circ c_2$ have a bounded distance, so $c_1^f$ and $c_2^f$ are equivalent by part 1 of @lem:hypg-rays. So $\partial f$ is well defined, and it does not depend on the choice of $c^f$.

*Continuity.* Let $\xi_n \to \xi$ with rays $c_n, c$ from $o$, and let $K$ be as in @prop:hypg-boundary-compact. Let $s \geq 0$. Then $c^f(s)$ is within $K_1$ of some $f(c(t))$. For all large $n$ this point is within $LK + C$ of $f(c_n(t))$, which is within $K_1$ of some $c^f_n(s')$. So $d(c^f(s), c^f_n(s')) \leq K_2 = 2K_1 + LK + C$. Both rays start at $o'$, so $|s - s'| \leq K_2$ and $d(c^f(s), c_n^f(s)) \leq 2K_2$. By the same proposition $\partial f(\xi_n) \to \partial f(\xi)$.

*The inverse.* By the definition $\partial(f' \circ f) = \partial f' \circ \partial f$, and $\partial f$ is the identity if $f \colon X \to X$ has a bounded distance from the identity. So a quasi-inverse of $f$ gives a continuous inverse of $\partial f$. For $f = \mathrm{id}_X$ with two base points we get the last statement.
:::

So $\partial G$ does not depend on the finite generating set, and quasi-isometric hyperbolic groups have homeomorphic boundaries. The left multiplications are isometries of the Cayley graph, so $G$ acts on $\partial G$ by homeomorphisms.

## Two boundaries

::: example ex:hypg-boundaries (The circle and the Cantor set)
1. *The hyperbolic plane.* In the disc model the rays from $0$ are the radii. Two radii with the angle $\gamma \neq 0$ satisfy $\cosh d(c(t), c'(t)) = 1 + \sinh^2 t \, (1 - \cos\gamma)$ by @eq:qiso-cosine, which is not bounded. So the direction gives a bijection from the circle $S^1$ to $\partial\mathbb{H}^2$. It is continuous, so it is a homeomorphism (@thm:tcpt-homeomorphism). By @thm:qiso-octagon, $\partial\pi_1(M_g) \cong S^1$ for $g \geq 2$.
2. *Free groups.* Let $F_n$ be free of rank $n \geq 2$. The rays from $1$ in the tree are the infinite reduced words, and different ones are not equivalent, by part 3 of @lem:hypg-rays with $\delta = 0$. Two words are near each other if they have a long common beginning. We code a word by zeros and ones. For $n = 2$ the first letter is one of four, and we write $00, 01, 10, 11$ for them. Each next letter is one of three, and we write $0, 10, 11$. Each sequence in $\{0, 1\}^{\mathbb{N}}$ can be decoded in exactly one way. This is a continuous bijection between compact Hausdorff spaces, so $\partial F_2 \cong \{0, 1\}^{\mathbb{N}}$, and this is the Cantor set (@thm:tych-cantor-cube, @fig:hypg-boundary). For $n > 2$ use the codes $0, 10, 110, \dots, 1 \cdots 10, 1 \cdots 11$ of the right number.
:::

::: figure fig:hypg-boundary {fig=g17-hypg-boundary width=1.0}
(a) The Cayley tree of $F_2$. A ray from $1$ ends at a point of the boundary. (b) The parts of the boundary that belong to the words with $1$, $2$, $3$ and $4$ letters, drawn as intervals. A word with $k$ letters has three continuations. The points that stay for all $k$ form a Cantor set.
:::

::: corollary cor:hypg-surface-not-free (Surface groups are not virtually free)
For $g \geq 2$ the group $\pi_1(M_g)$ has no free subgroup of finite index.
:::

::: proof
Let $F$ be such a subgroup. It is finitely generated (@prop:qiso-first), so it has a finite rank $n$, and $\partial F$ is homeomorphic to a circle. But $\partial F$ is empty for $n = 0$, it has two points for $n = 1$, and it is a Cantor set for $n \geq 2$. A circle is infinite and connected, and a Cantor set is not connected.
:::

::: check chk:hypg-boundary
1. What is the boundary of a bounded space, and of $\mathbb{Z} \times \mathbb{Z}/2$?
2. In $\mathbb{R}^2$ take the rays from $0$ modulo bounded distance. What is this set? The spiral of @prop:qiso-spiral is a quasi-geodesic. Which statement of @cor:hypg-rays fails for it?
3. How far apart are the infinite words $ababab\cdots$ and $abbbbb\cdots$ at the time $t$?
:::
