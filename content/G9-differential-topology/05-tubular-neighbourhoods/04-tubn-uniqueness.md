---
title: Uniqueness
---

You can draw a tube of a curve with straight normal segments, with bent ones, thick or thin. This section shows that for a compact $S$ all choices are the same up to an ambient isotopy that keeps $S$ fixed.

## The normal derivative

Let $S$ be a compact submanifold of $M$, both without boundary, and let $e \colon \nu_S \to M$ be a tube as in @sec:tubn-tubes. For $(z, v) \in \nu_S$ let $A_e(z, v)$ be the normal part of the derivative of $t \mapsto e(z, tv)$ at $t = 0$, that is, its orthogonal projection to the fibre of $\nu_S$ over $z$. The map $A_e \colon \nu_S \to \nu_S$ is linear on the fibres. It is an isomorphism of bundles: $de$ at $(z, \mathbf{0})$ is an isomorphism and the identity on $T_zS$, so it induces an isomorphism on $T_zM / T_zS$. We call $A_e$ the *normal derivative* of $e$. For the tubes of @thm:tubn-tubular it is the identity.

## Under the microscope

Look at $S$ through a microscope. If you enlarge a small neighbourhood of a point of $S$ more and more, the bent fibres look straight, as in @fig:tubn-microscope. The enlargement by the factor $1/t$ is an isotopy, and at $t = 0$ the picture is linear.

::: figure fig:tubn-microscope {fig=g9-tubn-microscope width=1.0}
The images of the fibres and of the lines parallel to $S$ under a map $f$ with $f(z, \mathbf{0}) = z$, seen at three scales. (a) The map $f_1 = f$. (b) The map $f_t$ for $t = 1/3$, which is the part of $f$ near $S$, enlarged three times in the normal direction. (c) The limit $f_0$ is linear on each fibre.
:::

::: lemma lem:tubn-microscope (Microscope) {lean="none: Mathlib has no normal bundle of a submanifold"}
Let $c > 0$, and let $f$ be a smooth embedding of the open set $D_{2c}\nu_S = \{ |v| < 2c \}$ in $\nu_S$, with $f(z, \mathbf{0}) = (z, \mathbf{0})$ for all $z \in S$. Let $m_t(z, v) = (z, tv)$. The maps
$$ f_t = m_{1/t} \circ f \circ m_t \quad (0 < t \leq 1) , \qquad f_0(z, v) = (z, A_f(z, v)) $$ {#eq:tubn-microscope}
form a smooth map on $D_{2c}\nu_S \times [0, 1]$. Here $A_f$ is the normal derivative of $f$, defined as for tubes from the derivative along $S$. Each $f_t$ is a smooth embedding that is the identity on $S$.
:::

::: proof
For $t > 0$ the map $f_t$ is smooth in all variables, and it is an embedding as a composite of embeddings. The map $f_0$ is an isomorphism of bundles. The smoothness at $t = 0$ is a local question. Let $z_0 \in S$. Choose a neighbourhood $V$ of $z_0$ in $S$ with coordinates and a trivialization of $\nu_S$ over $V$, and let $x_0$ be the coordinates of $z_0$. There $f(x, y) = (p(x, y), q(x, y))$ for $x$ near $x_0$ and small $y \in \mathbb{R}^k$, with $p(x, \mathbf{0}) = x$ and $q(x, \mathbf{0}) = \mathbf{0}$. By the fundamental theorem of calculus
$$ q(x, y) = \int_0^1 \frac{d}{ds} q(x, sy) \, ds = B(x, y) \, y , \qquad B(x, y) = \int_0^1 \frac{\partial q}{\partial y}(x, sy) \, ds . $$ {#eq:tubn-hadamard}
The matrix $B$ is smooth in $(x, y)$. The map $m_{1/t}$ multiplies the fibre coordinate by $1/t$ in each trivialization, so for $t > 0$
$$ f_t(x, y) = \Bigl( p(x, ty) , \ \tfrac1t \, q(x, ty) \Bigr) = \bigl( p(x, ty) , \ B(x, ty) \, y \bigr) . $$ {#eq:tubn-smooth-at-zero}
The right side is smooth in $(x, y, t)$, also at $t = 0$, for $x$ near $x_0$ and small $ty$. For $t = 0$ it is $(x, B(x, \mathbf{0}) y)$. Since $B(x, \mathbf{0}) = \frac{\partial q}{\partial y}(x, \mathbf{0})$, this is $f_0$.
:::

## The theorem

::: theorem thm:tubn-uniqueness (Uniqueness of tubes) {lean="none: Mathlib has no tubular neighbourhoods"}
Let $S \subseteq M$ be a compact submanifold, both without boundary, and let $e_0, e_1 \colon \nu_S \to M$ be tubes of $S$. Put $A = A_{e_1}^{-1} \circ A_{e_0}$. For each $c > 0$ there is an ambient isotopy $\Phi$ of $M$ with compact support such that $\Phi_t(z) = z$ for all $z \in S$ and all $t$, and
$$ \Phi_1 \circ e_0 = e_1 \circ A \qquad \text{on } \overline{D}_c\nu_S . $$ {#eq:tubn-uniqueness}
:::

::: proof
All isotopies below are maps on the compact manifold $\overline{D}_c\nu_S$ with boundary, and they are the identity on $S$.

*Step 1: into the other tube.* Since $S$ is compact, there is an $r \in (0, 1)$ with $e_0(D_{2rc}\nu_S) \subseteq e_1(\nu_S)$. The maps $e_0 \circ m_s$ with $s$ from $1$ to $r$ are an isotopy from $e_0$ to $e_0 \circ m_r$.

*Step 2: the microscope.* The map $f = e_1^{-1} \circ e_0 \circ m_r$ is an embedding of $D_{2c}\nu_S$ in $\nu_S$. By @lem:tubn-microscope the maps $e_1 \circ f_t$ with $t$ from $1$ to $0$ are an isotopy from $e_0 \circ m_r$ to $e_1 \circ f_0$. By the chain rule $A_f = A_{e_1}^{-1} \circ A_{e_0} \circ m_r = A \circ m_r$.

*Step 3: back to the old size.* The maps $e_1 \circ A \circ m_s$ with $s$ from $r$ to $1$ are an isotopy from $e_1 \circ f_0$ to $e_1 \circ A$.

So the embeddings $e_0$ and $e_1 \circ A$ of $\overline{D}_c\nu_S$ are isotopic, by an isotopy $F$ that is the identity on $S$. @thm:tubn-isotopy-extension gives $\Phi$ with $\Phi_t \circ F_0 = F_t$. At $t = 1$ this is @eq:tubn-uniqueness, and for $z \in S$ it says $\Phi_t(z) = z$.
:::

The isomorphism $A$ is necessary. Turn all the normal vectors of a line in $\mathbb{R}^3$ by an angle that grows along the line. The result is again a tube, with another normal derivative on $S$. An isotopy that fixes $S$ cannot remove it in general: over a circle in $\mathbb{R}^3$ the number of full turns stays the same.

For $S$ a point in $M = \mathbb{R}^n$ and $c = 1$ this says that an embedded ball can be moved to its linear part. @sec:tubn-discs starts from this.

## Closed tubes as sets

The set $e(\overline{D}_c\nu_S)$ does not depend on the choice of $e$ and $c$, up to an ambient isotopy.

::: corollary cor:tubn-closed-tubes (Closed tubes are unique) {lean="none: Mathlib has no tubular neighbourhoods"}
Let $e_0$ and $e_1$ be tubes of the compact submanifold $S$ of $M$, and let $c, c' > 0$. There is an ambient isotopy $\Phi$ with compact support that fixes the points of $S$, with $\Phi_1(e_0(\overline{D}_c\nu_S)) = e_1(\overline{D}_{c'}\nu_S)$. So the manifolds $e(\overline{D}_c\nu_S)$ and $M \setminus e(D_c\nu_S)$ do not depend on $e$ and $c$, up to diffeomorphisms.
:::

::: proof
By the theorem we may start from $e_1 \circ A$. On each fibre let $B = (A^{\mathsf T}A)^{-1/2}$, the positive definite square root. It is smooth in $z$, since the square root is a smooth map on the positive definite matrices, as the inverse of the local diffeomorphism $X \mapsto X^2$. For $0 \leq s \leq 1$ the map $(1 - s) I + s B$ is positive definite, so $A_s = A \, ((1 - s) I + s B)$ is invertible. The maps $e_1 \circ A_s$ on $\overline{D}_c\nu_S$ are an isotopy from $e_1 \circ A$ to $e_1 \circ O$ with $O = A (A^{\mathsf T}A)^{-1/2}$. This $O$ preserves lengths, since $O^{\mathsf T}O = I$. So $O$ maps $\overline{D}_c\nu_S$ onto itself. A last isotopy $e_1 \circ O \circ m_s$ with $s$ from $1$ to $c'/c$ changes the radius. Extend the isotopies by @thm:tubn-isotopy-extension.
:::

::: example ex:tubn-knot-exterior (The exterior of a knot)
Let $C \subset \mathbb{R}^3$ be a knot, the image of a smooth embedding of $S^1$. Its closed tube $T$ is diffeomorphic to $S^1 \times D^2$, since $\nu_C$ is orientable and so trivial (@exr:vbd-tube-curve). By @cor:tubn-closed-tubes the manifold $\mathbb{R}^3 \setminus \operatorname{int} T$ depends only on $C$. It is the *exterior* of the knot, a manifold with a torus as its boundary. By @cor:tubn-complements isotopic knots have diffeomorphic exteriors.

The set $T$ is determined, but not a diffeomorphism $T \cong S^1 \times D^2$. The tubes $e \circ A_j$, with $A_j$ the rotation of the fibre at the angle $\varphi$ by $j\varphi$, are different for different integers $j$. This choice of $j$ is a *framing* of the knot. In @sec:tubn-gluing the choice matters: different gluings along $\partial T$ give different manifolds.
:::

::: check chk:tubn-uniqueness
1. Compute $f_t$ and $f_0$ for $f(z, y) = (z + y^2, \, y + zy^2)$ near $S = \{ y = 0 \}$ in the plane.
2. Why does the proof of @thm:tubn-uniqueness need Step 1?
3. Let $S$ be a point. What is $\nu_S$, and what does @cor:tubn-closed-tubes say?
4. Where does the proof use that $S$ is compact? Name two places.
:::
