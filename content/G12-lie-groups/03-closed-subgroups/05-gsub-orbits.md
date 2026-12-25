---
title: Orbits
---

G4 sketched a proof that a manifold with a transitive action is a quotient of the group (@thm:lgp-homogeneous). With @thm:gsub-quotient we can treat each [[orbit|orbit]] of each smooth action, and complete that proof.

::: proposition prop:gsub-orbit (Orbits are quotients) {lean="none: the proof needs the smooth structure on the quotient G/H, which Mathlib does not have"}
Let a Lie group $G$ act smoothly on a manifold $M$. Let $x \in M$ have the orbit $Gx$ and the stabilizer $G_x$, and let
$$ j \colon G/G_x \to M , \qquad j(gG_x) = gx . $$ {#eq:gsub-orbit-map}

1. $j$ is an injective immersion with the image $Gx$. It satisfies $j(g \cdot p) = g \cdot j(p)$. The dimension of $G/G_x$ is the dimension of the vector space $\{ V_X(x) : X \in \mathfrak{g} \}$.
2. Let the topology of $G$ have a countable base. If $Gx$ is locally closed, which means that it is a closed subset of some open set of $M$, then $j$ is an embedding. So $Gx$ is an embedded submanifold.
3. Let the topology of $G$ have a countable base. If $G$ acts transitively, then $j$ is a diffeomorphism $G/G_x \to M$.
:::

::: proof
1\. $G_x$ is closed, so $G/G_x$ is a manifold. The map $j$ is well defined and injective, and $j \circ \pi$ is the smooth map $\theta(g) = gx$. So $j$ is smooth. Let $dj_p(v) = 0$ at the point $p = eG_x$, and let $v = d\pi_e(X)$. Then $0 = d\theta_e(X) = V_X(x)$, so $X$ is in the Lie algebra of $G_x$ by @cor:gsub-centralizer. By @thm:gsub-quotient, $v = 0$. So $dj$ is injective at $eG_x$, and its image is the set of all $V_X(x)$. The equation $j(g \cdot p) = g \cdot j(p)$ is clear from the definition of $j$. Since $g$ acts by diffeomorphisms on both sides, $dj$ is injective everywhere.

2\. We show that $\theta \colon G \to Gx$ is an open map, for the subspace topology of $Gx$. Then $j$ is open onto its image, and so it is an embedding. A locally closed subset of a manifold is a locally compact Hausdorff space, so $Gx$ is a [[baire-space|Baire space]] (@thm:cplt-baire-lch). Let $U$ be a neighborhood of $e$. Choose a compact neighborhood $A$ of $e$ with $A^{-1}A \subseteq U$. Since $G$ has a countable base, countably many sets $g_iA$ cover $G$. So $Gx$ is the union of the compact sets $g_iAx$, which are closed in $Gx$. By the Baire property one of them has an interior point in $Gx$, and so $Ax$ has one, say $ax$ with $a \in A$. Then $x$ is an interior point of $a^{-1}Ax \subseteq Ux$. We have shown that $Ux$ is a neighborhood of $x$ in $Gx$, for each $U$. If $U' \subseteq G$ is open and $g \in U'$, then $g^{-1}U'x$ is a neighborhood of $x$, so $U'x$ is a neighborhood of $gx$. Hence $U'x$ is open in $Gx$.

3\. Now $Gx = M$ is closed in $M$. By part 2, $M$ is an embedded submanifold of $M$ of the dimension of $G/G_x$. In a slice chart we see that this dimension is $\dim M$. So $j$ is a bijective immersion between manifolds of the same dimension, and a diffeomorphism.
:::

An orbit that is not locally closed is still an immersed submanifold. The group $\mathbb{R}$ acts on $T^2$ by $t \cdot (u, v) = (u + t, v + \sqrt 2 \, t)$, and all its orbits are dense. If $G$ is compact, each orbit is compact, so each orbit is embedded. And if the topology of $G$ has no countable base, part 3 can fail. The discrete group $\mathbb{R}$ acts transitively on $\mathbb{R}$ by translations.

::: example ex:gsub-sl2-orbits (The adjoint orbits of $SL(2, \mathbb{R})$)
Write an element of $\mathfrak{sl}(2, \mathbb{R})$ as $X = \begin{pmatrix} x & y + z \\ y - z & -x \end{pmatrix}$. Then $-\det X = x^2 + y^2 - z^2$, and $gXg^{-1}$ has the same determinant. So each orbit lies in a level set $x^2 + y^2 - z^2 = c$. For $X \ne 0$ the matrices of $\mathfrak{sl}(2, \mathbb{R})$ that commute with $X$ are the multiples of $X$, so each orbit except $\{0\}$ has the dimension $3 - 1 = 2$. A level set without $0$ is a surface by @thm:sie-regular-level-set. The orbit map of $X$ is an injective immersion of a manifold of dimension $2$ into it, so the orbit is an open subset of this surface. The group is connected, so each orbit is connected. Different orbits are disjoint, so the orbits are exactly the components of the level sets without $0$, and $\{0\}$. For $c > 0$ the orbit is a hyperboloid of one sheet. For $c < 0$ each of the two sheets is an orbit. For $c = 0$ the cone falls into $\{0\}$ and two half cones (@fig:gsub-orbits). A half cone is locally closed but not closed.
:::

::: figure fig:gsub-orbits {fig=g12-gsub-orbits width=1.0}
The adjoint orbits of $SL(2, \mathbb{R})$ in the coordinates $(x, y, z)$ of @ex:gsub-sl2-orbits. (a) The cone $c = 0$ consists of the point $0$ and two half cones. (b) A hyperboloid of one sheet, with $c > 0$, is one orbit. (c) With $c < 0$ the two sheets are two orbits.
:::

## Frames, subspaces and flags

Let $F$ be $\mathbb{R}$ or $\mathbb{C}$, and let $K(n)$ be $O(n)$ or $U(n)$.

**Frames.** The **Stiefel manifold** $V_k(F^n)$ is the set of the $k$-tuples of orthonormal vectors in $F^n$, for $0 \le k \le n$. We see it as a set of $n \times k$ matrices $A$ with $A^*A = I$. The group $K(n)$ acts on it by $gA$, and transitively, because we can complete a $k$-tuple to an orthonormal basis. The stabilizer of $(e_1, \dots, e_k)$ consists of the matrices $\operatorname{diag}(I, B)$ with $B \in K(n - k)$. By @prop:gsub-orbit the Stiefel manifold is embedded in the space of matrices, and
$$ V_k(\mathbb{R}^n) \cong O(n)/O(n - k) , \qquad V_k(\mathbb{C}^n) \cong U(n)/U(n - k) . $$ {#eq:gsub-stiefel}
The dimensions are $k(2n - k - 1)/2$ and $k(2n - k)$. For $k = 1$ this is a sphere. For $k < n$ the groups $SO(n)$ and $SU(n)$ are transitive too, since we can change the sign or the phase of the last vector of the basis. So $S^{n-1} \cong SO(n)/SO(n - 1)$ for $n \ge 2$ and $S^{2n-1} \cong SU(n)/SU(n - 1)$ for $n \ge 2$. In the same way $S^{4n-1} \cong Sp(n)/Sp(n - 1)$ for $n \ge 1$.

**Subspaces.** The [[grassmannian|Grassmannian]] $\mathrm{Gr}(k, n)$ is the set of the $k$-planes in $F^n$. The stabilizer of the plane of $e_1, \dots, e_k$ in $K(n)$ is $K(k) \times K(n - k)$. Over $\mathbb{R}$ the dimension is $k(n - k)$, as G4 shows, and over $\mathbb{C}$ it is $2k(n - k)$. So the real $\mathrm{Gr}(2, 4)$ has the dimension $4$.

**Flags.** A [[flag|complete flag]] in $F^n$ is a chain of subspaces $E_1 \subset E_2 \subset \dots \subset E_{n-1}$ with $\dim E_i = i$. The **flag manifold** is the set of all complete flags. Each flag has an orthonormal basis $v_1, \dots, v_n$ with $E_i$ spanned by $v_1, \dots, v_i$, and $v_i$ is unique up to a factor of absolute value $1$. So $K(n)$ acts transitively, and the flag manifold has the smooth structure of the quotient of $K(n)$ by a stabilizer. The complex Grassmannian has its structure in the same way. In $U(n)$ the stabilizer of the standard flag is the group $T^n$ of the diagonal matrices. In $O(n)$ it is the finite group $\{\pm 1\}^n$. The dimensions are $n^2 - n = n(n - 1)$ and $n(n - 1)/2$.

::: example ex:gsub-flags (Dimension 6, twice)
The flags in $\mathbb{C}^3$ form a manifold of dimension $9 - 3 = 6$. The flags in $\mathbb{R}^4$ form a manifold of dimension $6 - 0 = 6$. In $\mathbb{R}^3$ the dimension is $3$. In the projective plane such a flag is a point $p$ on a line $\ell$ (@fig:gsub-flag). Two numbers fix $p$, and one more fixes the direction of $\ell$.
:::

::: figure fig:gsub-flag {fig=g12-gsub-flag width=0.95}
A complete flag in $\mathbb{R}^3$. (a) A line $E_1$ in a plane $E_2$. (b) The section with the plane $z = 1$ gives a point $p$ on a line $\ell$ of the projective plane.
:::

::: proposition prop:gsub-flag (Two groups, one flag manifold) {lean="none: the proof needs the smooth structure on the quotient G/H, which Mathlib does not have"}
Let $B$ be the group of the invertible upper triangular matrices in $GL(n, \mathbb{C})$. The map $U(n)/T^n \to GL(n, \mathbb{C})/B$, $gT^n \mapsto gB$, is a diffeomorphism.
:::

::: proof
The stabilizer in $GL(n, \mathbb{C})$ of the standard flag is $B$. It is closed, so $GL(n, \mathbb{C})/B$ is a manifold, and $U(n)$ acts smoothly on it. This action is transitive, because $U(n)$ is transitive on the flags. The stabilizer of the point $eB$ is $U(n) \cap B$. A unitary upper triangular matrix has an upper triangular inverse, which is its conjugate transpose and so lower triangular. So it is diagonal, and $U(n) \cap B = T^n$. Part 3 of @prop:gsub-orbit gives the claim.
:::

Chapters 9 and 11 come back to these two sides of the flag manifold. For a chain of subspaces of the dimensions $n_1$, $n_1 + n_2, \dots$ with $n_1 + \dots + n_r = n$ the same argument gives $U(n)/(U(n_1) \times \dots \times U(n_r))$. This is the Grassmannian for $r = 2$.

::: check chk:gsub-orbits
1. Find the stabilizers of $e_1$ and of the line $\mathbb{R}e_1$ in $GL(2, \mathbb{R})$, and the dimensions of the two orbits.
2. What is $V_n(\mathbb{R}^n)$? How many components does it have?
3. Compute the dimension of $U(4)/(U(2) \times U(1) \times U(1))$.
:::
