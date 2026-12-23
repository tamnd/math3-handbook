---
title: The universal covering group
---

The map $\rho \colon SU(2) \to SO(3)$ is a [[covering-map|covering map]] and a homomorphism, and $SU(2)$ is simply connected. We show that each connected Lie group $G$ has such a covering. The [[universal-cover|universal cover]] of G5 is a space; here it becomes a group.

## Homomorphisms that are coverings

::: lemma lem:lcor-covering-hom (Homomorphisms with a bijective differential)
Let $G$ and $H$ be connected Lie groups, and let $F \colon G \to H$ be a homomorphism of Lie groups such that $dF_e \colon \mathfrak{g} \to \mathfrak{h}$ is bijective.

1. $F$ is onto, and $\ker F$ is a discrete subgroup of the center of $G$.
2. $F$ is a covering map.
3. If $H$ is simply connected, then $F$ is an isomorphism.
:::

::: proof
1\. The rank of $F$ is the same at each point (@prop:gliea-constant-rank), so $F$ is a local diffeomorphism. Its image is an open subgroup of the connected group $H$, so it is $H$ (@prop:gliea-components). Let $N = \ker F$. Since $F$ is one to one near $e$, some neighborhood of $e$ meets $N$ only in $e$, so $N$ is discrete. A discrete normal subgroup of a connected group is central, again by @prop:gliea-components.

2\. Let $W$ be an open neighborhood of $e$ such that $F$ is a diffeomorphism from $W$ onto an open set, and such that $w^{-1}w' \in N$ with $w, w' \in W$ holds only for $w = w'$. Let $y = F(x)$. If $F(z) \in yF(W)$, then $F(z) = F(xw)$ for some $w \in W$, so $z = xwn$ with $n \in N$. Since $n$ is central,
$$ F^{-1}(yF(W)) = \bigcup_{n \in N} nxW . $$
These open sets are disjoint: if $nxw = n'xw'$, then $w^{-1}w' = n(n')^{-1} \in N$, so $w = w'$ and $n = n'$. And $F$ maps each of them diffeomorphically onto $yF(W)$. So $yF(W)$ is evenly covered.

3\. Let $n \in N$, and let $\gamma$ be a path in $G$ from $e$ to $n$. Then $F \circ \gamma$ is a loop at $e$. Since $H$ is simply connected, it is homotopic to the constant loop with fixed end points. So its lift $\gamma$ ends at the same point as the constant path at $e$ (@cor:covr-path-homotopy). Hence $n = e$. So $F$ is one to one, onto and a local diffeomorphism, which makes it an isomorphism.
:::

## The cover as a group

Let $G$ be a connected Lie group. As a manifold it is path-connected, locally path-connected and [[semilocally-simply-connected|semilocally simply connected]]. So it has a universal cover $p \colon \widetilde G \to G$ by @thm:covr-universal: a covering map with $\widetilde G$ simply connected.

::: theorem thm:lcor-universal-cover-group (The universal covering group)
Let $G$ be a connected Lie group, $p \colon \widetilde G \to G$ its universal cover, and $\tilde e$ a point of $\widetilde G$ with $p(\tilde e) = e$.

1. $\widetilde G$ has exactly one structure of a Lie group with the neutral element $\tilde e$ for which $p$ is a homomorphism and a local diffeomorphism. So $dp_{\tilde e}$ is an isomorphism of Lie algebras.
2. The kernel of $p$ is a discrete subgroup of the center of $\widetilde G$.
3. For a loop $\gamma$ in $G$ at $e$ let $\tilde\gamma$ be its lift that starts at $\tilde e$. Then $[\gamma] \mapsto \tilde\gamma(1)$ is an isomorphism from $\pi_1(G, e)$ to $\ker p$.
4. If $p' \colon G' \to G$ is a homomorphism of Lie groups with $G'$ simply connected and $dp'$ bijective, then there is exactly one isomorphism $f \colon \widetilde G \to G'$ with $p' \circ f = p$.
:::

We call $\widetilde G$ with this structure the **universal covering group** of $G$. The plan of the proof is to lift the product and the inverse of $G$. The group laws hold because a lift is determined by its value at one point.

::: proof
*Step 1: the product.* The spaces $\widetilde G \times \widetilde G$ and $\widetilde G \times \widetilde G \times \widetilde G$ are simply connected (@prop:fgrp-product) and locally path-connected. By @cor:covr-simply-connected-lift the continuous map $(x, y) \mapsto p(x)p(y)$ has exactly one lift $\tilde m \colon \widetilde G \times \widetilde G \to \widetilde G$ with $\tilde m(\tilde e, \tilde e) = \tilde e$. So $p(\tilde m(x, y)) = p(x)p(y)$. In the same way $x \mapsto p(x)^{-1}$ has a lift $\tilde\iota$ with $\tilde\iota(\tilde e) = \tilde e$.

*Step 2: the group laws.* The maps $(x, y, z) \mapsto \tilde m(\tilde m(x, y), z)$ and $(x, y, z) \mapsto \tilde m(x, \tilde m(y, z))$ are lifts of the same map $(x, y, z) \mapsto p(x)p(y)p(z)$, and they agree at $(\tilde e, \tilde e, \tilde e)$. Two lifts on a connected space that agree at one point are equal (@prop:covr-unique-lift). So $\tilde m$ is associative. The maps $x \mapsto \tilde m(x, \tilde e)$, $x \mapsto \tilde m(\tilde e, x)$ and $x \mapsto x$ are lifts of $p$ that fix $\tilde e$, so they are equal. The maps $x \mapsto \tilde m(x, \tilde\iota(x))$ and $x \mapsto \tilde m(\tilde\iota(x), x)$ are lifts of the constant map $e$ with the value $\tilde e$ at $\tilde e$, so they are constant. Hence $\widetilde G$ is a group with continuous product and inverse, and $p$ is a homomorphism.

*Step 3: the smooth structure.* As a covering of a Hausdorff space, $\widetilde G$ is Hausdorff. Each point has an open neighborhood that $p$ maps homeomorphically onto the domain of a chart of $G$. These maps, followed by the charts of $G$, are charts of $\widetilde G$. Their transition maps are transition maps of $G$, so they are smooth.

We need a countable base. Let $K$ be a compact neighborhood of $\tilde e$ with $K = K^{-1}$. The union of the sets $K^j$ of the products of $j$ elements of $K$ is an open subgroup, so it is closed too, and it is $\widetilde G$ because $\widetilde G$ is connected. Each $K^j$ is compact, so finitely many domains of charts cover it. So countably many domains cover $\widetilde G$, and each has a countable base.

With this structure $p$ is a local diffeomorphism. Near each point $\tilde m$ is $(x, y) \mapsto p(x)p(y)$ followed by a local inverse of $p$. So $\tilde m$ is smooth, and in the same way $\tilde\iota$ is.

*Step 4: uniqueness.* In any structure as in part 1 the product and the inverse are lifts with the value $\tilde e$ at $\tilde e$, so they are $\tilde m$ and $\tilde\iota$. The charts are fixed because $p$ is a local diffeomorphism. This proves part 1. Part 2 is @lem:lcor-covering-hom.

*Step 5: part 3.* The map is well defined, since homotopic loops have lifts with the same end (@cor:covr-path-homotopy). It is onto: for $x \in \ker p$ take a path from $\tilde e$ to $x$ and project it. It is one to one: if $\tilde\gamma(1) = \tilde e$, then $\tilde\gamma$ is a loop in a simply connected space, so it can be shrunk, and $p$ carries the homotopy to $G$. Now let $\gamma$ and $\delta$ be two loops and $a = \tilde\gamma(1) \in \ker p$. The lift of the path that first runs along $\gamma$ and then along $\delta$ is $\tilde\gamma$ followed by $a\tilde\delta$, because $p(a\tilde\delta(t)) = \delta(t)$. It ends at $a\tilde\delta(1) = \tilde\gamma(1)\tilde\delta(1)$. So the map is a homomorphism.

*Step 6: part 4.* By @lem:lcor-covering-hom the map $p'$ is a covering, so $p$ has exactly one lift $f \colon \widetilde G \to G'$ with $p' \circ f = p$ and $f(\tilde e) = e'$, where $e'$ is the neutral element of $G'$. The maps $(x, y) \mapsto f(xy)$ and $(x, y) \mapsto f(x)f(y)$ are lifts of the same map and agree at $(\tilde e, \tilde e)$, so $f$ is a homomorphism. Near $\tilde e$ it is $p$ followed by a local inverse of $p'$. So it is smooth and $df$ is bijective, and $f$ is an isomorphism by part 3 of @lem:lcor-covering-hom.
:::

@fig:lcor-cover shows the first example, the circle group and its universal covering group $\mathbb{R}$.

::: figure fig:lcor-cover {fig=g12-lcor-cover width=1.0}
(a) The universal covering $p(t) = e^{it}$ of the circle, with $\mathbb{R}$ drawn as a helix over the circle. The points over $1$ are the kernel $2\pi\mathbb{Z}$. (b) The same kernel on the line. A loop that runs $k$ times around the circle lifts to a path from $0$ to $2\pi k$. After the loops $\gamma$ with $k = 2$ and $\delta$ with $k = -1$ the lift is at $4\pi - 2\pi = 2\pi$.
:::

::: proposition prop:lcor-pi1-abelian (Fundamental groups of Lie groups)
Let $G$ be a connected Lie group. Then $\pi_1(G, e)$ is abelian. For two loops $\gamma$ and $\delta$ at $e$, the loop $t \mapsto \gamma(t)\delta(t)$ is in the class $[\gamma][\delta]$.
:::

::: proof
By @thm:lcor-universal-cover-group the group $\pi_1(G, e)$ is isomorphic to a subgroup of the center of $\widetilde G$. The lift of $t \mapsto \gamma(t)\delta(t)$ from $\tilde e$ is $t \mapsto \tilde\gamma(t)\tilde\delta(t)$, because $p$ is a homomorphism. Its end is $\tilde\gamma(1)\tilde\delta(1)$, which is the image of $[\gamma][\delta]$.
:::

So a surface of genus $2$ or a figure eight, whose fundamental groups are not abelian, cannot be a Lie group. The proposition also computes: to multiply classes, multiply the loops.

::: example ex:lcor-un-cover (The universal covering group of $U(n)$)
Let $n \ge 1$ and let $p \colon SU(n) \times \mathbb{R} \to U(n)$, $p(A, t) = e^{it}A$. This is a homomorphism, since scalars commute with matrices. Its differential $(X, s) \mapsto X + isI$ is bijective, because $Y \in \mathfrak{u}(n)$ is $\big(Y - \frac1n(\operatorname{tr} Y)I\big) + \frac1n(\operatorname{tr} Y)I$ and $\operatorname{tr} Y \in i\mathbb{R}$. By Chapter 3 the group $SU(n)$ is simply connected, so $SU(n) \times \mathbb{R}$ is simply connected. By @thm:lcor-universal-cover-group it is the universal covering group of $U(n)$.

The kernel consists of the pairs $(e^{-it}I, t)$ with $\det(e^{-it}I) = e^{-int} = 1$, that is $t = 2\pi k/n$ with $k \in \mathbb{Z}$. So
$$ \ker p = \{ (e^{-2\pi ik/n}I, 2\pi k/n) : k \in \mathbb{Z} \} \cong \mathbb{Z} , $$
and $\pi_1(U(n)) \cong \mathbb{Z}$, as in Chapter 3. For $n \ge 2$ the generator is not in the factor $\mathbb{R}$.
:::

::: pitfall pit:lcor-cover-choice (The neutral element is a choice)
The space $\widetilde G$ has no group structure until we choose $\tilde e$ over $e$. Another choice $\tilde e'$ gives another product on the same space. The two groups are isomorphic by part 4 of @thm:lcor-universal-cover-group, but the identity map is not a homomorphism between them.
:::

::: check chk:lcor-universal-cover
1. Find the universal covering group of the torus $\mathbb{R}^n/\mathbb{Z}^n$ and the kernel.
2. The group $O(3)$ is not connected. Which hypothesis of @thm:lcor-universal-cover-group fails, and where does the proof use it?
3. Can the space $\mathbb{R}^2$ without two points be a Lie group?
:::
