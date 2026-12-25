---
title: Matrix groups
---

The rotations of the plane are the matrices $\begin{pmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{pmatrix}$, and their product adds the angles, as for $e^{it} \in S^1$. So $SO(2)$ and $S^1$ are the same Lie group in two forms, one inside $\mathrm{GL}_2(\mathbb{R})$ and one inside $\mathbb{C}$. Many Lie groups live inside $\mathrm{GL}_n(\mathbb{R})$ as level sets, and Chapter 3 has already found several of them.

## Subgroups that are submanifolds

Let $H$ be a subgroup of a Lie group $G$ that is also an embedded submanifold. The product $H \times H \to G$ is the restriction of $m$, so it is smooth, and its values lie in $H$. By @thm:sie-immersed-smooth it is smooth as a map into $H$, and the same holds for the inverse. So $H$ is a Lie group.

::: definition def:lgp-matrix-lie-group (Matrix Lie group)
A **matrix Lie group** is a subgroup of $\mathrm{GL}_n(\mathbb{R})$ that is a closed subset and an embedded submanifold of $\mathrm{GL}_n(\mathbb{R})$.
:::

::: lean def:lgp-matrix-lie-group
:::

By @sec:lgp-closed-subgroups the second condition follows from the first: each closed subgroup of $\mathrm{GL}_n(\mathbb{R})$ is a submanifold. A complex matrix $A + iB$ acts on $\mathbb{C}^n = \mathbb{R}^{2n}$ as the real matrix $\begin{pmatrix} A & -B \\ B & A \end{pmatrix}$. This puts $\mathrm{GL}_n(\mathbb{C})$ inside $\mathrm{GL}_{2n}(\mathbb{R})$ as a closed subgroup, so groups of complex matrices count as matrix Lie groups too.

We write $A^* = \bar{A}^{\mathsf{T}}$ for the conjugate transpose and $J = \operatorname{diag}(1, 1, -1)$. The groups of the next proposition are the orthogonal group $O(n)$, the special orthogonal group $SO(n)$ and the special linear group $SL(n, \mathbb{R})$. They also include the unitary group $U(n) = \{ A \in \mathrm{GL}_n(\mathbb{C}) : A^* A = I \}$, the special unitary group $SU(n) = \{ A \in U(n) : \det A = 1 \}$ and the group $O(2, 1)$ of @prop:sie-lorentz.

::: proposition prop:lgp-dimensions (The classical groups) {lean="none: Mathlib has the classical matrix groups, but not their structure as Lie groups"}
Each group in the table is a matrix Lie group, with the dimension and the tangent space at $I$ shown.

| group | dimension | tangent space at $I$ |
| --- | --- | --- |
| $O(n)$, $SO(n)$ | $n(n-1)/2$ | $B^{\mathsf{T}} = -B$ |
| $SL(n, \mathbb{R})$ | $n^2 - 1$ | $\operatorname{tr} B = 0$ |
| $U(n)$ | $n^2$ | $B^* = -B$ |
| $SU(n)$ | $n^2 - 1$ | $B^* = -B$ and $\operatorname{tr} B = 0$ |
| $O(2, 1)$ | $3$ | $B^{\mathsf{T}} J + J B = 0$ |

The groups $O(n)$, $SO(n)$, $U(n)$ and $SU(n)$ are compact, and $SL(n, \mathbb{R})$ for $n \ge 2$ and $O(2, 1)$ are not.
:::

::: proof
Each group is defined by polynomial equations in the entries, so it is closed in $\mathrm{GL}_n$. The groups $O(n)$ and $SO(n)$ are @prop:sie-orthogonal-group, $SL(n, \mathbb{R})$ is the level set of $\det$ that follows it, and $O(2, 1)$ is @prop:sie-lorentz. The matrices $\operatorname{diag}(t, 1/t, 1, \dots, 1)$ show that $SL(n, \mathbb{R})$ is not bounded.

For $U(n)$, let $F(A) = A^* A$, a map from $M(n, \mathbb{C}) = \mathbb{R}^{2n^2}$ to the space $\mathrm{Herm}(n)$ of the matrices with $C^* = C$, of real dimension $n^2$. Then $dF_A(B) = B^* A + A^* B$. For $A \in U(n)$ and $C \in \mathrm{Herm}(n)$, the matrix $B = AC/2$ gives $B^* A + A^* B = C$, exactly as for $O(n)$. So $I$ is a regular value, $U(n)$ has the dimension $2n^2 - n^2 = n^2$, and its tangent space at $I$ is $\ker dF_I = \{ B : B^* + B = 0 \}$. The columns of a unitary matrix are unit vectors of $\mathbb{C}^n$, so $U(n)$ is bounded and compact.

For $SU(n)$, the map $\det \colon U(n) \to S^1$ has values in $S^1$, since $|\det A|^2 = \det(A^* A) = 1$. The curve $A \operatorname{diag}(e^{it}, 1, \dots, 1)$ lies in $U(n)$, and its determinant $e^{it} \det A$ runs around $S^1$ with nonzero speed. So $d\det_A$ is onto $T S^1$, and $SU(n) = \det^{-1}(1)$ is a regular level set of dimension $n^2 - 1$. Its tangent space is the kernel of $d\det_I(B) = \operatorname{tr} B$ on $T_I U(n)$.
:::

The table gives $U(1) = S^1$ for $n = 1$ and $SO(2) = S^1$ for $n = 2$, both of dimension $1$. $SO(3)$ and $O(2, 1)$ both have dimension $3$, and @sec:lgp-link-g2 compares them.

## The group SU(2) is the sphere

A matrix $A \in SU(2)$ has a unit first column $(\alpha, \beta) \in \mathbb{C}^2$, and its second column is a unit vector orthogonal to the first. Such a vector is $\lambda(-\bar{\beta}, \bar{\alpha})$ with $|\lambda| = 1$, and then $\det A = \lambda(|\alpha|^2 + |\beta|^2) = \lambda$. So $\det A = 1$ forces
$$ A = \begin{pmatrix} \alpha & -\bar{\beta} \\ \beta & \bar{\alpha} \end{pmatrix} , \qquad |\alpha|^2 + |\beta|^2 = 1 . $$ {#eq:lgp-su2}
The map $A \mapsto (\alpha, \beta)$ is the restriction of a linear map, and it is a diffeomorphism from $SU(2)$ onto $S^3 \subset \mathbb{C}^2$. It respects the group structure of $S^3$ found in @sec:lgp-lie-groups. Send the quaternion $q = a + bi + cj + dk$ to
$$ \varphi(q) = \begin{pmatrix} a + bi & -c - di \\ c - di & a - bi \end{pmatrix} . $$ {#eq:lgp-quaternion-matrix}
The map $\varphi$ is linear, and $\varphi(i)^2 = \varphi(j)^2 = \varphi(k)^2 = -I$ and $\varphi(i)\varphi(j) = \varphi(k)$ by direct multiplication. So $\varphi$ respects the rules @eq:lgp-hamilton and is multiplicative, with $\det \varphi(q) = |q|^2$. It is of the form @eq:lgp-su2 with $\alpha = a + bi$ and $\beta = c - di$. So $\varphi$ is an isomorphism of Lie groups from the unit quaternions onto $SU(2)$.

## Components

The group $O(2)$ is two circles, the rotations and the reflections (@fig:sie-orthogonal). In the same way $\det \colon O(n) \to \{ 1, -1 \}$ splits $O(n)$ into the two closed and open sets $SO(n)$ and $\det^{-1}(-1)$. For $n = 3$ the first is connected: each rotation is $R(\mathbf{n}, \theta)$ for an axis $\mathbf{n}$ (@lem:smf-axis), and $t \mapsto R(\mathbf{n}, t\theta)$ joins it to $I$. Multiplication by $\operatorname{diag}(1, 1, -1)$ maps $SO(3)$ onto the other set. So $O(3)$ has exactly two components. @fig:lgp-orthogonal shows them by the images of the standard frame: a rotation keeps the frame right-handed, and the other component turns it left-handed.

::: figure fig:lgp-orthogonal {fig=g4-lgp-orthogonal width=1.0}
The two components of the orthogonal groups. (a) $O(2)$ acting on the frame $\mathbf{e}_1, \mathbf{e}_2$: the images under four rotations keep the turning sense from the first vector to the second, and the images under four reflections reverse it. (b) $O(3)$ acting on $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$: a rotation gives a right-handed frame, and the rotation followed by $\operatorname{diag}(1, 1, -1)$ gives a left-handed one.
:::

The component of a Lie group $G$ that contains $e$ is its identity component $G_e$. For $O(3)$ it is $SO(3)$. A path argument shows that $G_e$ is a subgroup, open in $G$. The next lemma shows how a small piece of a connected group controls the whole group.

::: lemma lem:lgp-generated (A neighbourhood generates)
Let $G$ be a connected Lie group, and let $U$ be an open set that contains $e$. Then each element of $G$ is a product $u_1 u_2 \cdots u_k$ of elements of $U$ and their inverses.
:::

::: proof
Let $H$ be the set of these products, a subgroup of $G$. For $h \in H$ the open set $hU$ lies in $H$, so $H$ is open. Each coset $gH$ is open too, as the image of $H$ under the diffeomorphism $L_g$. The complement of $H$ is a union of cosets, so it is open, and $H$ is closed. As $G$ is connected and $H \ne \emptyset$, $H = G$.
:::

::: lean lem:lgp-generated
:::

## The Lorentz group and the hyperboloid

G2 built the hyperbolic plane as the upper sheet $\mathbf{H}^2 = \{ x^2 + y^2 - z^2 = -1, z > 0 \}$ (@def:hyb-hyperboloid) and found its motions in the group $O^+(2, 1)$ of the matrices of $O(2, 1)$ that keep the upper sheet (@def:hyb-lorentz-group). By @lem:hyb-keep-sheet these are the matrices with $a_{33} > 0$, and by @prop:sie-lorentz they form an open and closed subgroup of $O(2, 1)$. So $O^+(2, 1)$ is a matrix Lie group of dimension $3$. It contains the rotations $R_\theta$ about the $z$-axis and the boosts $B_t$ of G2, and @sec:lgp-actions shows that it acts on $\mathbf{H}^2$ as $SO(3)$ acts on $S^2$.

::: check chk:lgp-matrix-groups
1. Find the dimensions of $SO(4)$, $SL(3, \mathbb{R})$ and $U(3)$.
2. Write the quaternion $\frac{1}{2}(1 + i + j + k)$ as a matrix of $SU(2)$ by @eq:lgp-quaternion-matrix, and check that its determinant is $1$.
3. Show that $\mathrm{GL}_n(\mathbb{R})$ has two components, the sets $\det > 0$ and $\det < 0$, given that the first is connected. Which one is the identity component?
:::
