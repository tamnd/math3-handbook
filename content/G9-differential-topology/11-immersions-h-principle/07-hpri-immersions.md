---
title: Immersions
---

The theorem for ample relations now gives the classification of immersions into a manifold of larger dimension. For the sphere in space the rest is a computation in $SO(3)$.

## The relation of immersions

::: proposition prop:hpri-immersions-ample (Immersions are an ample relation) {lean="none: Mathlib has no relations as sets of jets; the Lean project on the sphere eversion proves this outside of Mathlib"}
If $m < n$, the relation $\mathcal{R}_{\mathrm{imm}} \subseteq J^1(M, N)$ of immersions is open and ample.
:::

::: proof
A linear map is injective exactly if one of the $m \times m$ minors of its matrix is not $0$. So $\mathcal{R}_{\mathrm{imm}}$ is open. Let $L$, $H$ and $v$ be as in @def:hpri-ample. If $L$ is not injective on $H$, the slice is empty. Let $L$ be injective on $H$. Then $W = L(H)$ is a subspace of $T_yN$ of dimension $m - 1 \leq n - 2$. The map $L'$ is injective exactly if $L'(v) \notin W$. So the slice is $T_yN \setminus W$.

*The slice is connected.* The quotient space $T_yN / W$ has the dimension at least $2$, so it stays connected without the point $0$. Let $w_0, w_1 \notin W$. Join their classes by a path in $(T_yN / W) \setminus \{0\}$, and lift it with a linear map $T_yN / W \to T_yN$ that is a right inverse of the projection. The ends of the lifted path differ from $w_0$ and $w_1$ by vectors of $W$. Segments parallel to $W$ join them to $w_0$ and $w_1$, outside $W$.

*Its convex hull is $T_yN$.* A point $w \notin W$ lies in the slice. For $w \in W$ take a vector $z \notin W$. Then $w \pm z \notin W$, and $w = \frac{1}{2}(w + z) + \frac{1}{2}(w - z)$.
:::

For $m = n$ the space $W$ has codimension $1$, and the slice consists of two half spaces. For $T^2 \to \mathbb{R}^2$ or for a closed curve in the line the theorem must fail. The torus and the circle are parallelizable, so formal immersions exist. But a closed manifold of dimension $n \geq 1$ has no immersion in $\mathbb{R}^n$: the image would be open and compact.

::: theorem thm:hpri-smale-hirsch (Smale-Hirsch theorem) {lean="none: Mathlib has immersions, but no formal immersions and no regular homotopies"}
Let $M$ and $N$ be manifolds without boundary, compact or not, with $m < n$.

1. Each formal immersion $(f, A)$ of $M$ in $N$ can be joined to the differential of an immersion $g \colon M \to N$ by a homotopy of formal immersions. The map $g$ can be chosen as near to $f$ in distance as we like.
2. Two immersions $f_0, f_1 \colon M \to N$ are regularly homotopic if and only if the formal immersions $(f_0, df_0)$ and $(f_1, df_1)$ are homotopic. It is enough that they are homotopic through continuous injective bundle homomorphisms.
:::

So $f \mapsto df$ is a bijection from the set of the classes of immersions up to regular homotopy to the set of the classes of formal immersions up to homotopy. This is the **Smale-Hirsch theorem**. It replaces a problem on nonlinear differential conditions by a problem of homotopy theory.

::: proof
By @thm:msrd-whitney we may take $N$ as a submanifold of some $\mathbb{R}^K$ that is closed as a subset. Part 1 is @thm:hpri-ample for the relation $\mathcal{R}_{\mathrm{imm}}$, where $P$ is a point and $C = \varnothing$.

2. A regular homotopy $f_t$ gives the homotopy $(f_t, df_t)$. Conversely, let a homotopy of formal immersions from $(f_0, df_0)$ to $(f_1, df_1)$ be given. By @lem:hpri-smoothing we may take it smooth. With the step $h$ we make it constant for $t \leq 1/3$ and for $t \geq 2/3$, and we extend it to all $t \in \mathbb{R}$. This is a family $F_t$ of formal solutions with the parameter manifold $P = \mathbb{R}$. It is holonomic for $t < 1/3$ and for $t > 2/3$. Apply @thm:hpri-ample with the closed set $C = \bigl( (-\infty, 1/4] \cup [3/4, \infty) \bigr) \times M$. At the end of the homotopy all members of the new family are holonomic, so they are the differentials of immersions $g_t$, and $g_t(x)$ is smooth in $(t, x)$. Since nothing changes near $C$, we have $g_0 = f_0$ and $g_1 = f_1$. So $g_t$ is a regular homotopy from $f_0$ to $f_1$.
:::

The proof uses the family itself as the place for the corrugation, and the parameter $t$ is one of the coordinates of the loops. No theorem on fibrations is needed. The same proof with other parameter spaces shows more: the map $f \mapsto df$ from the space of immersions to the space of formal immersions is a weak homotopy equivalence [@eliashberg2002]. We only state this.

## Spheres in space

::: corollary cor:hpri-smale-sphere (Smale) {lean="none: Mathlib has no regular homotopies; the Lean project on the sphere eversion proves the eversion outside of Mathlib"}
All immersions $S^2 \to \mathbb{R}^3$ are regularly homotopic.
:::

::: proof
*Plan.* We show that all formal immersions of $S^2$ in $\mathbb{R}^3$ are homotopic. With the normal vector they become maps $S^2 \to SO(3)$. Such a map lifts to $S^3$, and there it is homotopic to a constant map.

*From immersions to matrices.* A formal immersion is a map $f \colon S^2 \to \mathbb{R}^3$ with injective linear maps $A_x \colon T_xS^2 \to \mathbb{R}^3$. The homotopy $((1 - t) f, A)$ moves $f$ to $\mathbf{0}$, so only $A$ matters. Let $(u, v)$ be a positive orthonormal basis of $T_xS^2$. Extend $A_x$ to a linear map $B_x \colon \mathbb{R}^3 \to \mathbb{R}^3$ with
$$ B_x(x) = A_x(u) \times A_x(v) . $$
This does not depend on the choice of the basis. The images of $x, u, v$ satisfy $\det(A_x(u) \times A_x(v), A_x(u), A_x(v)) = |A_x(u) \times A_x(v)|^2 > 0$. So $B$ is a continuous map from $S^2$ to the group $GL_3^+$ of the matrices with positive determinant. If $B$ and $B'$ are homotopic in $GL_3^+$, the restrictions of the maps $B_{x,t}$ to $T_xS^2$ are a homotopy of injective bundle homomorphisms from $A$ to $A'$.

*From matrices to rotations.* Write $B_x = R_x T_x$ with $R_x \in SO(3)$ and an upper triangular matrix $T_x$ with positive diagonal. The orthogonalization of Gram and Schmidt gives $R_x$ and $T_x$, and they depend continuously on $x$. The matrices $R_x \bigl( (1 - t) T_x + t I \bigr)$ stay in $GL_3^+$ and join $B$ to the map $R \colon S^2 \to SO(3)$.

*From rotations to $S^3$.* By @thm:lgp-su2-so3 the map $\rho \colon S^3 \to SO(3)$ is the quotient by $\{1, -1\}$ and a local diffeomorphism. So it is a [[covering-map|covering map]] with two sheets. The sphere $S^2$ is [[simply-connected-space|simply connected]] (@prop:fgrp-sphere). By @cor:covr-simply-connected-lift there is a continuous $\tilde{R} \colon S^2 \to S^3$ with $\rho \circ \tilde{R} = R$. By @exr:trnv-sphere-null $\tilde{R}$ is homotopic to a constant map: a smooth map near $\tilde{R}$ misses a point, and $S^3$ without this point can be contracted. So $R$ is homotopic to a constant map. The group $SO(3)$ is the image of the connected space $S^3$, so any two constant maps to it are homotopic.

So all formal immersions of $S^2$ in $\mathbb{R}^3$ are homotopic through continuous ones. By @thm:hpri-smale-hirsch all immersions are regularly homotopic.
:::

In the language of higher homotopy groups, which this chapter does not need, the last step says $\pi_2(SO(3)) = 0$. The circle has no such argument: $\pi_1(S^1) = \mathbb{Z}$ is the group of the turning numbers.

::: theorem thm:hpri-eversion (Sphere eversion) {lean="none: Mathlib does not have it; the Lean project on the sphere eversion proves it outside of Mathlib"}
There is a regular homotopy from the inclusion $\iota \colon S^2 \to \mathbb{R}^3$ to the map $-\iota \colon x \mapsto -x$.
:::

Such a regular homotopy is called a **sphere eversion**. By @sec:hpri-opening it turns the sphere inside out.

::: proof
This is a case of @cor:hpri-smale-sphere. But the formal homotopy has a formula, and then we do not need the maps to $SO(3)$. For $x \in S^2$ and $v \in T_xS^2$ let
$$ f_t(x) = (1 - 2t) x, \qquad A_{t,x}(v) = \cos(\pi t) \, v + \sin(\pi t) \, x \times v . $$ {#eq:hpri-formal-eversion}
The map $A_{t,x}$ is the rotation of the plane $T_xS^2$ by the angle $\pi t$ around the axis $x$. So it is injective. We have $A_{0,x}(v) = v = d\iota_x(v)$ and $A_{1,x}(v) = -v = d(-\iota)_x(v)$. So $(f_t, A_t)$ is a homotopy of formal immersions from $(\iota, d\iota)$ to $(-\iota, d(-\iota))$. By part 2 of @thm:hpri-smale-hirsch the immersions $\iota$ and $-\iota$ are regularly homotopic.
:::

The formula shows where dimension $2$ enters. The tangent plane of $S^2$ has a rotation from $1$ to $-1$ that depends continuously on $x$. For the circle in the plane the tangent line has only two directions, and no path of rotations of the line leads from $1$ to $-1$. We could rotate in the plane, but then the angle $\pi t$ is the same for all $x$. It brings the tangent loop of the circle to its negative, which has the turning number $1$ again. The reversed circle has $-1$.

A picture in dimension $2$ also hides the size of the surfaces that the proof makes. The proof of @thm:hpri-ample adds waves on waves in every chart, with a large $N$ each time. Nobody would recognize a sphere in them. @sec:hpri-computing gives an eversion that can be drawn.

::: pitfall pit:hpri-antipodal (Inside out depends on the dimension)
On $S^2$ the map $x \mapsto -x$ puts the red side inside. On $S^1$ and on every $S^n$ with $n$ odd it does not: there $-I$ has the determinant $1$ on $\mathbb{R}^{n+1}$, and rotations join it to the identity. In these dimensions the sphere turned inside out is the mirror image $x \mapsto r(x)$ for a reflection $r$ of $\mathbb{R}^{n + 1}$ in a hyperplane. For $S^2$ the maps $-\iota$ and $r \circ \iota$ differ by a rotation.
:::

::: check chk:hpri-immersions
1. How many classes of immersions $S^1 \to \mathbb{R}^3$ are there up to regular homotopy? Which formal immersions must be compared?
2. In the proof of part 2 of @thm:hpri-smale-hirsch, why is $C$ not the set where $t \leq 1/3$ or $t \geq 2/3$?
3. Compute $A_{1/2, x}$ of @eq:hpri-formal-eversion at the north pole as a matrix in the basis $(1, 0, 0), (0, 1, 0)$.
:::
