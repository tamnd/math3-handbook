---
title: Surgery
---

A cobordism can be complicated. A Morse function cuts it into slices with one critical point each, and what happens at one critical point is a surgery (@def:hndl-surgery). A tube $S^{\lambda-1} \times D^{m-\lambda+1}$ goes away and a tube $D^\lambda \times S^{m-\lambda}$ with the same boundary comes in. @fig:cobd-surgery shows two cases in dimension 2.

::: figure fig:cobd-surgery {fig=g9-cobd-surgery width=0.95}
Two surgeries on surfaces. (a) $\lambda = 1$: two discs around the points $p$ and $q$ go away, and a tube $D^1 \times S^1$ comes in. (b) $\lambda = 2$: a band around the circle $C$ goes away, and two discs $D^2 \times S^0$ come in. Each surgery undoes the other one.
:::

For a surface there are four kinds of surgery. The next table shows what each of them does.

| $\lambda$ | goes away | comes in | effect on a surface |
| --- | --- | --- | --- |
| 0 | nothing | $D^0 \times S^2$ | a new sphere appears beside the surface |
| 1 | $S^0 \times D^2$, two discs | $D^1 \times S^1$, a tube | two components are joined, or one gets a handle |
| 2 | $S^1 \times D^1$, a band | $D^2 \times S^0$, two discs | a component is cut, or it loses a handle |
| 3 | $S^2 \times D^0$, a sphere | nothing | a component that is a sphere disappears |

The Euler characteristic changes by $+2$, $-2$, $+2$ and $-2$. In general let $M_\varphi$ come from a closed $m$-manifold $M$ by surgery on a sphere of dimension $\lambda - 1$. The two pieces that go and come are glued along the same $S^{\lambda-1} \times S^{m-\lambda}$, and a disc has $\chi = 1$. The Euler characteristic of a union is $\chi(A) + \chi(B) - \chi(A \cap B)$, by the sequence of Mayer and Vietoris (@thm:exc-mayer-vietoris). So
$$ \chi(M_\varphi) - \chi(M) = \chi(S^{m-\lambda}) - \chi(S^{\lambda-1}) = (-1)^\lambda \bigl( 1 + (-1)^m \bigr) . $$ {#eq:cobd-surgery-euler}
So a surgery changes $\chi$ by an even number. In odd dimensions it does not change it.

## Each cobordism is a chain of surgeries

Let $M$ be oriented. The part of $M$ outside the tube stays in $M_\varphi$. We call the surgery *oriented* if $M_\varphi$ has an orientation that agrees there with the one of $M$ and the trace is oriented with $\partial W = M_\varphi - M$. By part 4 of @prop:hndl-trace this is no condition for $\lambda \neq 1$. For $\lambda = 1$ it means that $\varphi$ preserves the orientation on one of the two discs and reverses it on the other. For $\lambda = 0$ the new sphere may have both orientations.

::: theorem thm:cobd-surgery (Cobordism is surgery) {lean="none: Mathlib has no Morse functions and no cobordism relation"}
Let $M$ and $M'$ be closed manifolds of the same dimension.

1. They are cobordant exactly if $M'$ comes from $M$ by finitely many surgeries, up to a diffeomorphism.
2. Let both be oriented. They are oriented cobordant exactly if $M'$ comes from $M$ by finitely many oriented surgeries, up to a diffeomorphism that preserves the orientation.
:::

::: proof
Part 1 is part 3 of @prop:hndl-trace. The proof there takes a handle decomposition relative to $M$ and reads each handle as a surgery of the upper boundary. We follow the orientations through it.

*From surgeries to a cobordism.* Each oriented surgery has an oriented trace from $M$ to $M_\varphi$, and a diffeomorphism that preserves the orientation gives a cobordism too. Glue them, as in part 1 of @thm:cobd-group.

*From a cobordism to surgeries.* Let $W$ be compact and oriented with $\partial W = M' - M$. By @cor:hndl-existence there are manifolds $[0, 1] \times M \cong W_0 \subset W_1 \subset \dots \subset W_r \cong W$, where $W_j$ comes from $W_{j-1}$ by a handle on the upper boundary $N_{j-1}$, and all diffeomorphisms are the identity on $M = \{0\} \times M$. Give each $W_j$ the orientation of $W$, and $N_j$ the boundary orientation. So $\partial W_j = N_j - M$. We have $N_0 \cong M$ and $N_r \cong M'$ as oriented manifolds. Let $\varphi$ be the attaching map of the handle $h$ from $W_{j-1}$ to $W_j$, of index $\lambda$. By part 1 of @prop:hndl-trace $N_j$ is $(N_{j-1})_\varphi$. The orientations of $N_{j-1}$ and $N_j$ agree outside the tube, since both come from $W$ with the outward vector first.

For $\lambda = 1$ part 5 of @lem:hndl-side says that $\varphi$ reverses the orientation of $S^0 \times D^m$ as a part of $\partial h$. The boundary orientations of $1 \times D^m$ and $-1 \times D^m$ are opposite. So $\varphi$ preserves the orientation of $D^m$ on one disc and reverses it on the other. Hence each step is an oriented surgery.
:::

The case $\lambda = 0$ is needed: a sphere is cobordant to $\emptyset$, and we cannot do a surgery on the empty manifold in any other way. If $M$ is not empty and $W$ is connected, @prop:hndl-one-zero-handle finds a chain without the index $0$. If also $M'$ is not empty, the index $m + 1$ is not needed either.

::: example ex:cobd-rp2-surgery (Two ways to undo a Klein bottle)
@fig:cobd-surgery (b) has a version on $\mathbb{R}P^2 \mathbin{\#} \mathbb{R}P^2$. The surface is a sphere with two crosscaps, joined by a neck.

*Cut the neck.* Let $C$ be the circle around the neck. Surgery on $C$ with its band gives $\mathbb{R}P^2 \sqcup \mathbb{R}P^2$. This is the boundary of $[0, 1] \times \mathbb{R}P^2$.

*Cut along a circle through both crosscaps.* The Klein bottle is the rectangle $[0, 1]^2$ with $(x, 0) \sim (x, 1)$ and $(0, y) \sim (1, 1 - y)$. The image $C'$ of the line $x = 1/2$ is a circle with a band $(1/2 - \varepsilon, 1/2 + \varepsilon) \times S^1$ around it. If we cut the surface along $C'$, we get one annulus. Two discs close it to a sphere $S^2$, and $S^2$ bounds a ball.

So one surgery and one ball show again that $\mathbb{R}P^2 \mathbin{\#} \mathbb{R}P^2$ bounds. The 3-manifold of the second way is the solid Klein bottle of @ex:cobd-klein.
:::

## A simply connected representative

A surgery on a circle fills the circle with a disc. So surgeries can make the fundamental group smaller. There is room for this from dimension 4 on.

::: proposition prop:cobd-simply-connected (Kill the fundamental group) {lean="none: Mathlib has no surgery on manifolds"}
Let $m \geq 4$. Each closed oriented $m$-manifold is oriented cobordant to a [[simply-connected-space|simply connected]] one.
:::

::: proof
*Connected.* If $M = \emptyset$, take $S^m$. If $M$ has two or more components, an oriented surgery with $\lambda = 1$ on a point in each of two components joins them. After finitely many steps $M$ is connected.

*Finitely many generators.* By @thm:mrse-cw $M$ is homotopy equivalent to a finite connected CW complex. The fundamental group of its 1-skeleton is free of finite rank, and it maps onto the group of the complex (@thm:svk-attach-cell, @prop:svk-higher-cells). So there are $g_1, \dots, g_r$ that generate $\pi_1(M)$.

*An embedded circle.* Let a loop $\gamma \colon S^1 \to M$ represent $g_1$. Since $m \geq 3 = 2 \cdot 1 + 1$, the loop is homotopic to an embedding $c \colon S^1 \to M$ with an image $C$. This is @prop:trnv-discs, whose proof works for a circle in dimension $3$ or more, as the text after it says. The homotopy may move the base point. So $c$ represents a conjugate of $g_1$, after we join it to the base point by a path.

*Its normal bundle is trivial.* Pull $\nu_C$ back to $[0, 1]$. There it is trivial, so it comes from $[0, 1] \times \mathbb{R}^{m-1}$ by gluing the ends with a matrix $A \in \mathrm{GL}_{m-1}(\mathbb{R})$. Since $M$ and $S^1$ are oriented, so is $\nu_C$, and $\det A > 0$. The matrices of positive determinant are connected by paths. A path from $A$ to the identity gives a frame of $\nu_C$. So there is an embedding $\varphi \colon S^1 \times D^{m-1} \to M$ with $\varphi(u, 0) = c(u)$, by @thm:tubn-tubular.

*The effect of the surgery.* Let $M_0 = M \setminus \varphi(S^1 \times \operatorname{int} D^{m-1})$. Then
$$ M_\varphi = M_0 \cup (D^2 \times S^{m-2}) \quad \text{along } T = S^1 \times S^{m-2} . $$
The complement $M \setminus C$ can be pushed to $M_0$ along the radii of the tube. Since $C$ has the codimension $m - 1 \geq 3$, by @prop:trnv-complement $M_0$ is connected and $\pi_1(M_0) \to \pi_1(M)$ is an isomorphism.

For $M_\varphi$ we use the theorem of van Kampen (@thm:svk-van-kampen), with the two pieces made larger by open collars of $T$. Since $m - 2 \geq 2$, the sphere $S^{m-2}$ is simply connected. So $D^2 \times S^{m-2}$ is simply connected, and $\pi_1(T) = \mathbb{Z}$ is generated by $t = [S^1 \times w]$. Hence $\pi_1(M_\varphi)$ is the quotient of $\pi_1(M_0)$ by the normal subgroup that the image of $t$ generates. In $\pi_1(M)$ this image is a conjugate of $g_1$, because $\varphi(S^1 \times w)$ is homotopic to $c$. Hence $\pi_1(M_\varphi)$ is $\pi_1(M)$ modulo the normal subgroup of $g_1$. The images of $g_2, \dots, g_r$ generate it. The surgery has $\lambda = 2$, so it is oriented, and $M_\varphi$ is connected. After $r$ steps the group is trivial.
:::

For $m = 4$ the first case is $M = S^1 \times S^3$ with the circle $S^1 \times w$. What remains is $S^1 \times D^3$, and with $D^2 \times S^2$ it gives the boundary of $D^2 \times D^3$. So one surgery makes $S^4$ from $S^1 \times S^3$.

The proof uses $m \geq 4$ at two places: the circle must have codimension at least $3$, and $S^{m-2}$ must be simply connected. For $m = 3$ the new piece $D^2 \times S^1$ has a fundamental group of its own, and one surgery can bring in as much as it takes away. The next step would be to kill the homology in dimension 2 by surgeries on spheres. In dimension $2q$ such an attempt meets an obstruction in the middle dimension. For $4k$-manifolds one part of it is the signature of Section 8.6.

::: check chk:cobd-surgery
1. Suppose that a surgery with $\lambda = 1$ on two points of the same component of an oriented surface is not oriented. Which surface does it make from $S^2$?
2. Which surgeries lead from three spheres $S^2$ to the empty set? What does the cobordism look like?
3. Check @eq:cobd-surgery-euler for the surgery from $S^1 \times S^3$ to $S^4$.
:::
