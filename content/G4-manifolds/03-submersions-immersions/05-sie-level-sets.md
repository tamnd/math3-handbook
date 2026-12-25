---
title: Regular values and level sets
---

N2 proved that a level set $\mathbf{G} = \mathbf{c}$ of a smooth map on $\mathbb{R}^m$ is a smooth surface near each regular point (@def:regular-value, @prop:tangent-space-kernel). This section proves the same for smooth maps between manifolds, with the conclusion that the level set is an embedded submanifold. It is the main source of examples: spheres, the orthogonal groups and the special linear group all come out of it in a few lines.

## Critical points and regular values

::: definition def:sie-critical-point (Critical points and critical values)
Let $F \colon M \to N$ be a smooth map. A point $p \in M$ is a **critical point of a smooth map** $F$ when $dF_p \colon T_pM \to T_{F(p)}N$ is not onto, and a regular point of $F$ when $dF_p$ is onto. A point $c \in N$ is a **critical value of a smooth map** $F$ when the level set $F^{-1}(c)$ contains a critical point.
:::

::: lean def:sie-critical-point
:::

::: definition def:sie-regular-value (Regular value)
A point $c \in N$ is a **regular value of a smooth map** $F \colon M \to N$ when each point of $F^{-1}(c)$ is a regular point of $F$. A level set $F^{-1}(c)$ of a regular value is a **regular level set**.
:::

::: lean def:sie-regular-value
:::

So $F$ is a submersion exactly when each point of $M$ is a regular point. A point $c$ outside the image $F(M)$ is a regular value, since the condition on $F^{-1}(c) = \varnothing$ is empty. If $\dim M < \dim N$, then no $dF_p$ is onto, so each point of $M$ is critical, and the regular values are the points outside $F(M)$. For a function $f \colon M \to \mathbb{R}$, the point $p$ is critical exactly when $df_p = 0$, because a linear map to $\mathbb{R}$ is onto unless it is zero. On the torus of @ex:sie-torus-height, the height has four critical points, and its critical values are $3, 1, -1, -3$.

## The regular level set theorem

::: theorem thm:sie-regular-level-set (Regular level sets) {lean="none: the proof needs the inverse function theorem for manifolds, which Mathlib does not have"}
Let $F \colon M \to N$ be a smooth map, with $m = \dim M$ and $n = \dim N$, and let $c \in N$ be a regular value of $F$ with $F^{-1}(c) \ne \varnothing$. Then $S = F^{-1}(c)$ is a closed embedded submanifold of $M$ of dimension $m - n$, and for each $p \in S$
$$ T_pS = \ker dF_p . $$ {#eq:sie-kernel}
:::

::: proof
The set $S$ is closed, as the preimage of a point under a continuous map.

Let $W$ be the set of regular points of $F$, where the rank of $F$ is $n$. It is open: by @prop:sie-rank-semicontinuous the rank is at least $n$ near each point of $W$, and it is at most $n$. So $F|_W$ is a submersion, and $S \subseteq W$. Let $p \in S$. By @cor:sie-local-forms there are charts $(U, \varphi)$ at $p$ and $(V, \psi)$ at $c$, with $U \subseteq W$ and $F(U) \subseteq V$, in which $\psi \circ F \circ \varphi^{-1}(x^1, \dots, x^m) = (x^1, \dots, x^n)$. After we subtract the constant $\psi(c)$ from $\psi$ and the point $(\psi(c), \mathbf{0})$ from $\varphi$, we may take $\psi(c) = \mathbf{0}$. Then
$$ \varphi(U \cap S) = \{ \mathbf{x} \in \varphi(U) : x^1 = \dots = x^n = 0 \} . $$
After we move the first $n$ coordinates to the end, this is a slice chart for $S$ of dimension $m - n$. By @thm:sie-slice-chart, $S$ is an embedded submanifold of dimension $m - n$.

The map $F \circ \iota \colon S \to N$ is constant, so by the chain rule $dF_p \circ d\iota_p = 0$, and $T_pS \subseteq \ker dF_p$. The map $dF_p$ is onto $T_cN$, of dimension $n$, so its kernel has the dimension $m - n = \dim T_pS$. So the two spaces are equal.
:::

The proof uses only the regular points near $S$. So the same holds if $F^{-1}(c)$ is replaced by its intersection with an open set on which each point of the level set is regular.

The sphere is the first example. The function $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2$ on $\mathbb{R}^{n+1}$ has the differential $df_{\mathbf{x}}(\mathbf{v}) = 2\, \mathbf{x} \cdot \mathbf{v}$, which is onto $\mathbb{R}$ for $\mathbf{x} \ne \mathbf{0}$. So $1$ is a regular value, and $S^n = f^{-1}(1)$ is a closed embedded submanifold of dimension $n$ with $T_{\mathbf{p}} S^n = \mathbf{p}^\perp$. By @thm:sie-slice-chart there is only one such structure, so it is the structure of @thm:smf-sphere, as @sec:sie-submanifolds also showed with graphs.

## A cone

Let $g(x, y, z) = x^2 + y^2 - z^2$ on $\mathbb{R}^3$. Its differential has the matrix $(2x, 2y, -2z)$, which is zero only at the origin. So the only critical point is $\mathbf{0}$, and the only critical value is $g(\mathbf{0}) = 0$. @fig:sie-level-sets draws three level sets.

::: figure fig:sie-level-sets {fig=g4-sie-level-sets width=1.0}
Level sets of $g(x, y, z) = x^2 + y^2 - z^2$. (a) The regular level set $g = 1$, a hyperboloid of one sheet. (b) The regular level set $g = -1$, a hyperboloid of two sheets. (c) The level set $g = 0$ of the critical value, a double cone, with the critical point at its vertex.
:::

For $c \ne 0$ the level set $g^{-1}(c)$ is an embedded surface, by @thm:sie-regular-level-set. The cone $C = g^{-1}(0)$ is not an embedded submanifold of any dimension near $\mathbf{0}$. Suppose that it were, of dimension $k$. For each angle $u$ the line $t \mapsto t(\cos u, \sin u, 1)$ is a smooth curve in $\mathbb{R}^3$ with values in $C$. By @prop:sie-tangent-subspace its velocity $(\cos u, \sin u, 1)$ lies in $T_{\mathbf{0}}C$. These vectors span $\mathbb{R}^3$, so $k = 3$. An embedded submanifold of codimension $0$ is open, since in a slice chart it fills the chart domain. But $C$ contains no open ball. So $C$ is not an embedded submanifold.

The theorem gives a sufficient condition, not a necessary one. The function $h(x, y) = y^2$ on $\mathbb{R}^2$ has the critical value $0$, and each point of $h^{-1}(0)$ is critical, but $h^{-1}(0)$ is the $x$-axis, an embedded submanifold.

## Matrix groups

Let $M(n, \mathbb{R})$ be the space of real $n \times n$ matrices, a vector space of dimension $n^2$, and $\mathrm{Sym}(n)$ the subspace of symmetric matrices, of dimension $n(n+1)/2$. The orthogonal group $O(n)$ is the set of matrices $A$ with $A^{\mathsf{T}} A = I$.

::: proposition prop:sie-orthogonal-group (The orthogonal group) {lean="none: the proof needs the theorem on regular level sets, which this library has not stated yet"}
The orthogonal group $O(n)$ is a compact embedded submanifold of $M(n, \mathbb{R})$ of dimension $n(n-1)/2$. Its tangent space at $I$ is the space of skew matrices, $T_I O(n) = \{ B : B^{\mathsf{T}} = -B \}$.
:::

::: proof
Let $F \colon M(n, \mathbb{R}) \to \mathrm{Sym}(n)$, $F(A) = A^{\mathsf{T}} A$. Its values are symmetric, and $O(n) = F^{-1}(I)$. For a matrix $B$,
$$ dF_A(B) = \frac{d}{dt}\Big|_{t=0} (A + tB)^{\mathsf{T}} (A + tB) = B^{\mathsf{T}} A + A^{\mathsf{T}} B . $$
Let $A \in O(n)$ and $C \in \mathrm{Sym}(n)$, and put $B = AC/2$. Then $B^{\mathsf{T}} A + A^{\mathsf{T}} B = C^{\mathsf{T}} A^{\mathsf{T}} A/2 + A^{\mathsf{T}} A C/2 = C$. So $dF_A$ is onto, and $I$ is a regular value of $F$. By @thm:sie-regular-level-set, $O(n)$ is a closed embedded submanifold of dimension $n^2 - n(n+1)/2 = n(n-1)/2$, and $T_I O(n) = \ker dF_I = \{ B : B^{\mathsf{T}} + B = 0 \}$. The columns of $A \in O(n)$ are unit vectors, so the entries of $A$ lie in $[-1, 1]$, and $O(n)$ is bounded. Closed and bounded in $\mathbb{R}^{n^2}$, it is compact.
:::

For $n = 2$ the dimension is $1$. The matrices of $O(2)$ are the rotations $\begin{pmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{pmatrix}$ and the reflections $\begin{pmatrix} \cos t & \sin t \\ \sin t & -\cos t \end{pmatrix}$, two circles. The tangent vector at $I$ of the curve of rotations is $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, a skew matrix. @fig:sie-orthogonal draws them.

::: figure fig:sie-orthogonal {fig=g4-sie-orthogonal width=1.0}
The orthogonal group $O(2)$. (a) Its image under $A \mapsto (a_{11}, a_{21}, \det A)$: the rotations form the circle at height $1$ and the reflections the circle at height $-1$, with the identity $I$ and its skew tangent vector. (b) A matrix of $O(2)$ is a unit first column $\mathbf{a}_1$ and one of the two unit vectors orthogonal to it as the second column.
:::

The determinant of a matrix in $O(n)$ is $\pm 1$. So the special orthogonal group $SO(n) = \{ A \in O(n) : \det A = 1 \}$ is open and closed in $O(n)$, and it is an embedded submanifold of $M(n, \mathbb{R})$ of the same dimension, with the same tangent space at $I$.

::: proposition prop:sie-so3 (The two structures on the rotation group agree) {lean="none: the statement uses the Cayley atlas of the rotation group, which this library has not defined yet"}
The smooth structure of $SO(3)$ given by the Cayley charts of @thm:smf-so3 is the structure of an embedded submanifold of $M(3, \mathbb{R}) = \mathbb{R}^9$. So it agrees with the structure from @prop:sie-orthogonal-group, of dimension $3$.
:::

::: proof
The inverse of the Cayley chart, $\mathbf{w} \mapsto (I - \hat{\mathbf{w}})(I + \hat{\mathbf{w}})^{-1}$, is smooth into $\mathbb{R}^9$. The chart itself, $A \mapsto (I - A)(I + A)^{-1}$ followed by the map from skew matrices to $\mathbb{R}^3$, is the restriction of a smooth map on the open set $\{ \det(I + A) \ne 0 \}$ of $M(3, \mathbb{R})$. The same holds for the charts $c_B(A) = c(B^{-1}A)$. So the Cayley charts satisfy the conditions of @prop:tgt-level-set, and $d\iota_A$ is one to one at each $A$. The topology of Chapter 1 is the subspace topology, so the inclusion is a smooth embedding. By the uniqueness in @thm:sie-slice-chart, the two structures are equal.
:::

The special linear group $SL(n, \mathbb{R}) = \{ A : \det A = 1 \}$ is another regular level set. The function $\det$ is homogeneous of degree $n$, so $\det\big( (1 + t)A \big) = (1 + t)^n \det A$, and $d\det_A(A) = n \det A$. At $\det A = 1$ this is $n \ne 0$, so $d\det_A$ is onto $\mathbb{R}$. So $SL(n, \mathbb{R})$ is a closed embedded submanifold of dimension $n^2 - 1$. The expansion $\det(I + tB) = 1 + t \operatorname{tr} B + O(t^2)$ gives $d\det_I(B) = \operatorname{tr} B$, so $T_I SL(n, \mathbb{R})$ is the space of matrices of trace $0$.

The same method works for the group that preserves the form $x^2 + y^2 - z^2$ of the cone above. Let $J = \operatorname{diag}(1, 1, -1)$ and $O(2, 1) = \{ A \in M(3, \mathbb{R}) : A^{\mathsf{T}} J A = J \}$.

::: proposition prop:sie-lorentz (A group of the cone) {lean="none: the proof needs the theorem on regular level sets, which this library has not stated yet"}
The group $O(2, 1)$ is a closed embedded submanifold of $M(3, \mathbb{R})$ of dimension $3$, and it is not compact. The set $O^+(2, 1)$ of its matrices with $a_{33} \ge 1$ is open and closed in $O(2, 1)$.
:::

::: proof
Let $F(A) = A^{\mathsf{T}} J A$, from $M(3, \mathbb{R})$ to $\mathrm{Sym}(3)$. Then $dF_A(B) = B^{\mathsf{T}} J A + A^{\mathsf{T}} J B$. For $A \in O(2, 1)$ and $C \in \mathrm{Sym}(3)$, let $B = AJC/2$. With $J^2 = I$ and $A^{\mathsf{T}} J A = J$,
$$ B^{\mathsf{T}} J A + A^{\mathsf{T}} J B = \tfrac12 C J A^{\mathsf{T}} J A + \tfrac12 A^{\mathsf{T}} J A J C = \tfrac12 C J^2 + \tfrac12 J^2 C = C . $$
So $J$ is a regular value of $F$, and $O(2, 1) = F^{-1}(J)$ has the dimension $9 - 6 = 3$. Its tangent space at $I$ is the kernel of $dF_I$, the space of matrices $B$ with $B^{\mathsf{T}} J + J B = 0$. The matrices
$$ \begin{pmatrix} \cosh s & 0 & \sinh s \\ 0 & 1 & 0 \\ \sinh s & 0 & \cosh s \end{pmatrix} $$
lie in $O(2, 1)$ for all $s$, so the group is not bounded. The third column of $A \in O(2, 1)$ satisfies $a_{13}^2 + a_{23}^2 - a_{33}^2 = -1$, so $a_{33}^2 \ge 1$. So $O(2, 1)$ is the union of the two closed sets $\{ a_{33} \ge 1 \}$ and $\{ a_{33} \le -1 \}$, which are disjoint, and each is open in $O(2, 1)$.
:::

The matrices of $O(2, 1)$ map each level set $g = c$ of @fig:sie-level-sets to itself, and $O^+(2, 1)$ keeps each sheet of $g = -1$ in place. This group keeps the form $x^2 + y^2 - z^2$ on $\mathbb{R}^3$, and G2 studies it as the Lorentz group of that form.

## Computing the rank

A computer finds the rank of $dF_p$ from the Jacobian matrix in charts. The rank of a matrix computed in floating point is not a well defined integer, since rounding makes a matrix of rank $1$ into one of rank $2$. The singular values measure how far a matrix is from the matrices of each smaller rank, so we count the singular values above a tolerance.

::: algorithm alg:sie-rank (Numerical rank of a smooth map)
Input: a smooth map $F$ in coordinates, a point $\mathbf{x}$, a step $h$ and a tolerance $\tau$.

1. Compute the Jacobian matrix $A$ of $F$ at $\mathbf{x}$ by central differences, as in @alg:tgt-pushforward.
2. Compute the eigenvalues of $A^{\mathsf{T}} A$ by the cyclic Jacobi method, and take their square roots $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$, the singular values of $A$.
3. Count the $\sigma_i$ with $\sigma_i > \tau \max(\sigma_1, 1)$.

Output: the count, the numerical rank of $F$ at $\mathbf{x}$.
:::

```go file=examples/G4/rank/rank.go region=rank
// Rank returns the numerical rank of a: the number of its singular values above tol times the larger of 1 and the
// largest singular value.
func Rank(a [][]float64, tol float64) int {
    sv := SingularValues(a)
    r := 0
    for _, s := range sv {
        if s > tol*math.Max(sv[0], 1) {
            r++
        }
    }
    return r
}

// RankAt returns the numerical rank of the Jacobian matrix of f at x, by central differences with the step h.
func RankAt(f tangent.Map, x []float64, h, tol float64) int {
    return Rank(tangent.Jacobian(f, x, h), tol)
}
```

The tests check the map $(x, y) \mapsto (x^2, y)$ of @chk:sie-rank: its numerical rank is $2$ at $(0.5, 1)$ and $1$ at $(0, 1)$. The function `Critical` of the same package scans a grid on the square of angles for the points where the gradient is smallest, and refines them by Newton's method. For the torus height of @ex:sie-torus-height it finds the four critical points $(\pm\pi/2, 0)$ and $(\pm\pi/2, -\pi)$, with the critical values $-3, -1, 1, 3$. Each other value in $(-3, 3)$ is regular, and its level set on the torus is a compact embedded submanifold of dimension $1$.

::: check chk:sie-level-sets
1. Is $0$ a regular value of $f(x, y) = x^2 - y^2$? Is $1$?
2. What is the dimension of $O(4)$? Of $SL(3, \mathbb{R})$?
3. Show that $T_{\mathbf{p}} S^2 = \mathbf{p}^\perp$ from @eq:sie-kernel.
:::
