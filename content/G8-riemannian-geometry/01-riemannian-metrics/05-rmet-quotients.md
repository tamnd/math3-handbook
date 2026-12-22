---
title: Quotients by covering actions
---

If the fibres of a submersion are discrete, then $H_p = T_pM$, and a Riemannian submersion is a local isometry. This is the case of coverings. The glued square of @fig:rmet-opening is the quotient of $\mathbb{R}^2$ by the translations $x \mapsto x + 2\pi m$, $m \in \mathbb{Z}^2$.

::: proposition prop:rmet-covering-metric (Metrics and coverings)
1. Let $(M, g)$ be a Riemannian manifold and $\pi \colon \tilde{M} \to M$ a covering map with $\tilde{M}$ connected. Then $\tilde{M}$ has exactly one smooth structure and one metric for which $\pi$ is a local isometry. Each deck transformation is an isometry of $\tilde{M}$.
2. Let $\Gamma$ be a group of isometries of a connected Riemannian manifold $(M, g)$ whose action is a covering space action. Then $M/\Gamma$ has exactly one smooth structure and one metric for which $q \colon M \to M/\Gamma$ is a local isometry.
:::

::: proof
*Part 1.* Two points of $\tilde{M}$ with different images have disjoint neighbourhoods, the preimages of such in $M$. Two points with the same image lie in disjoint sheets. So $\tilde{M}$ is Hausdorff.

Cover $M$ by countably many connected evenly covered chart domains $U_1, U_2, \dots$. The open set $U_i \cap U_j$ has countably many components, and over each of them a sheet over $U_i$ meets one sheet over $U_j$. So from one sheet we reach only countably many sheets by chains in which neighbours meet. Their union is open, and so is the union of all other sheets. Since $\tilde{M}$ is connected, these are all sheets, and $\tilde{M}$ is second countable.

The charts must be $x \circ \pi|_V$ for sheets $V$ over chart domains $U$ with charts $x$. The changes of charts are those of $M$. The metric must be $\pi^*g$. A deck transformation $\varphi$ is locally $(\pi|_{V'})^{-1} \circ \pi|_V$ for two sheets. So it is smooth, and $\varphi^*\pi^*g = (\pi \circ \varphi)^*g = \pi^*g$.

*Part 2.* By @thm:covr-orbit, $q$ is a covering map, and it is open. So $M/\Gamma$ is second countable. We show that it is Hausdorff. Let $x, y \in M$ lie in different orbits. There is $\epsilon > 0$ such that the sets $\gamma V$ are pairwise disjoint for the ball $V$ of radius $\epsilon$ about $y$ (@thm:tlie-distance-metrizes). So at most one point of the orbit of $x$ lies in $V$, and $\delta = \inf_\gamma d(\gamma x, y) > 0$. Let $B_x$, $B_y$ be the balls of radius $\frac{\delta}{2}$ about $x$ and $y$. If $\gamma B_x$ and $\gamma' B_y$ had a common point, then $d(\gamma'^{-1}\gamma x, y) < \delta$, which is false. So $q(B_x)$ and $q(B_y)$ are disjoint open sets.

The charts of $M/\Gamma$ must be $x \circ (q|_V)^{-1}$, where $V$ is the domain of a chart $x$ of $M$ and the sets $\gamma V$ are pairwise disjoint. Near each point, a map $(q|_{V'})^{-1} \circ q|_V$ is the action of one $\gamma \in \Gamma$, which is smooth. So these charts form a smooth atlas, and $q$ is a local diffeomorphism. Its fibres are the orbits of $\Gamma$. By @thm:rmet-quotient-metric there is exactly one metric for which $q$ is a Riemannian submersion, that is, a local isometry.
:::

## Projective spaces and lens spaces

The group $\{ 1, -1 \}$ acts on $S^n$ by isometries and without fixed points, so the action is a covering space action (@lem:covr-finite-free). So $\mathbb{R}P^n$ has a metric that is locally the metric of $S^n$. The distance of $[x]$ and $[y]$ is $\arccos |x \cdot y|$, the smaller of the distances of $x$ to $y$ and to $-y$. The reason is that a curve in $\mathbb{R}P^n$ lifts to a curve of the same length from $x$ to $y$ or to $-y$.

Let $\zeta = e^{2\pi i/p}$ and let $q$ be prime to $p$. The isometry $(z_1, z_2) \mapsto (\zeta z_1, \zeta^q z_2)$ of $S^3$ generates a group of order $p$ whose action is a covering space action (@prop:covr-lens). So the lens space $L(p, q)$ has a metric that is locally the metric of $S^3$.

## Flat tori

Let $v_1, \dots, v_n$ be a basis of $\mathbb{R}^n$. The set $\Lambda = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_n$ is a lattice in $\mathbb{R}^n$. Only finitely many points of $\Lambda$ lie in a given ball, since their coordinates in the basis are bounded integers. So $\Lambda$ has a shortest nonzero vector. If $\ell$ is its length and $V$ is a ball of radius $\frac{\ell}{2}$, then the sets $\lambda + V$, $\lambda \in \Lambda$, are pairwise disjoint. So the translations by $\Lambda$ are a covering space action.

::: definition def:rmet-flat-torus (Flat torus)
A **flat torus** of dimension $n$ is a quotient $\mathbb{R}^n/\Lambda$ by a lattice $\Lambda$, with the metric of @prop:rmet-covering-metric.
:::

The linear map that takes the standard basis to $v_1, \dots, v_n$ gives a diffeomorphism from $\mathbb{R}^n/\mathbb{Z}^n$ to $\mathbb{R}^n/\Lambda$. So all flat tori of one dimension are diffeomorphic, but lengths can tell them apart. A closed curve in $\mathbb{R}^n/\Lambda$ lifts to a curve from a point $x$ to $x + \lambda$ with $\lambda \in \Lambda$, and it is contractible exactly if $\lambda = 0$ (@thm:covr-orbit). Its length is at least $|\lambda|$, with equality for the segment. So the shortest closed curves that are not contractible have the length of the shortest nonzero vector of $\Lambda$.

::: example ex:rmet-square-hexagon (The square and the hexagonal torus)
The square lattice $\mathbb{Z}^2$ has the shortest length $1$. The hexagonal lattice is spanned by two vectors of one length $s$ with the angle $\frac{\pi}{3}$ between them. Its cell has the area $\frac{\sqrt3}{2} s^2$, which is $1$ for $s = \sqrt{2/\sqrt3} = 1.07457$. So the two tori have the same area and are not isometric (@fig:rmet-tori).
:::

::: figure fig:rmet-tori {fig=g8-rmet-tori width=0.95}
Two lattices with cells of area $1$, and their shortest nonzero vectors. (a) The square lattice has four of the length $1$. (b) The hexagonal lattice has six of the length $1.07457$.
:::

::: proposition prop:rmet-flat-tori (When flat tori are isometric)
Two flat tori $\mathbb{R}^n/\Lambda$ and $\mathbb{R}^n/\Lambda'$ are isometric exactly if there is an orthogonal matrix $A \in O(n)$ with $A\Lambda = \Lambda'$.
:::

::: proof
Let $q, q'$ be the two quotient maps. If $A\Lambda = \Lambda'$ with $A \in O(n)$, then $q(x) \mapsto q'(Ax)$ is a well defined bijection. Locally it is $q' \circ A \circ q^{-1}$, so it is an isometry.

Conversely, let $F \colon \mathbb{R}^n/\Lambda \to \mathbb{R}^n/\Lambda'$ be an isometry. Since $\mathbb{R}^n$ is simply connected, $F \circ q$ has a lift $\tilde{F} \colon \mathbb{R}^n \to \mathbb{R}^n$ with $q' \circ \tilde{F} = F \circ q$ (@cor:covr-simply-connected-lift). Let $\tilde{E}$ be the lift of $F^{-1} \circ q'$ with $\tilde{E}(\tilde{F}(0)) = 0$. Then $\tilde{E} \circ \tilde{F}$ and the identity are lifts of $q$ that agree at $0$, so they are equal. In the same way $\tilde{F} \circ \tilde{E}$ is the identity. So $\tilde{F}$ is bijective, and it is a local isometry because $q$, $q'$ and $F$ are. Hence it is an isometry of $\mathbb{R}^n$ and keeps distances.

Put $b = \tilde{F}(0)$ and $A(x) = \tilde{F}(x) - b$. Then $A$ keeps distances and $A(0) = 0$. From $2 \, x \cdot y = |x|^2 + |y|^2 - |x - y|^2$ it follows that $A$ keeps the dot product. So the $A(e_i)$ are an orthonormal basis, and $A(x) \cdot A(e_i) = x_i$ shows that $A$ is linear. Hence $A \in O(n)$.

For $\lambda \in \Lambda$ we have $q'(\tilde{F}(\lambda)) = F(q(\lambda)) = F(q(0)) = q'(\tilde{F}(0))$. So $A\lambda = \tilde{F}(\lambda) - \tilde{F}(0) \in \Lambda'$. The same holds for $\tilde{E}$, whose linear part is $A^{-1}$. So $A\Lambda = \Lambda'$.
:::

The matrix $A$ may have the determinant $-1$, so a lattice and its mirror image give isometric tori.

In dimension $2$ a computation decides the question. Call a basis $a, b$ of $\Lambda$ reduced if
$$ 0 \le 2 \langle a, b \rangle \le |a|^2 \le |b|^2 . $$ {#eq:rmet-reduced}

::: algorithm alg:rmet-lattice (A reduced basis of a plane lattice)
1. input: a basis $a, b$ of the lattice
2. if $|b| < |a|$, exchange $a$ and $b$
3. let $m$ be an integer closest to $\frac{\langle a, b \rangle}{|a|^2}$, and $c = b - ma$
4. if $|c| < |b|$, replace $b$ by $c$ and go to step 2
5. if $\langle a, b \rangle < 0$, replace $b$ by $-b$
6. return $a, b$
:::

Each return to step 2 makes $|a|^2 + |b|^2$ smaller, and only finitely many lattice vectors are shorter than a given one, so the loop ends. Then $|c| \ge |b|$, so $2|\langle a, b \rangle| \le |a|^2$, and @eq:rmet-reduced holds. The function `Reduce` in `examples/G8/metrics` turns $(4, 1), (7, 4)$ into $(-1, 2), (-4, -1)$, with $|a|^2 = 5$, $\langle a, b \rangle = 2$ and $|b|^2 = 17$.

The numbers $|a|^2, \langle a, b \rangle, |b|^2$ decide the isometry class of the torus. Let $k, l$ be integers with $l \ne 0$. By @eq:rmet-reduced,
$$ |ka + lb|^2 \ge (k^2 - |kl| + l^2) |a|^2 + l^2 (|b|^2 - |a|^2) \ge |b|^2 , $$ {#eq:rmet-lattice-minima}
since $k^2 - |kl| + l^2 \ge 1$. So $|a|$ is the shortest length of a nonzero vector, and $|b|$ is the least number $\rho$ such that the lattice vectors of length at most $\rho$ span the plane. The area of the cell, with the square $|a|^2|b|^2 - \langle a, b \rangle^2$, then fixes $\langle a, b \rangle \ge 0$. So the lattice determines the three numbers. Conversely, if they agree for two lattices, the linear map from one reduced basis to the other is orthogonal, and the tori are isometric by @prop:rmet-flat-tori.

::: check chk:rmet-quotients
1. Are the tori of the lattices spanned by $(1, 0), (0, 2)$ and by $(1, 0), (1, 2)$ isometric?
2. Compute the reduced numbers of the lattice spanned by $(2, 0)$ and $(1, 1)$. Which torus is it?
:::
