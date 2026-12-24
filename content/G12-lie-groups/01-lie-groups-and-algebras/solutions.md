---
title: Answers and solutions
---

## Check yourself

::: answer chk:gliea-opening
1. $R_x(\pi)$ and $R_y(\pi)$ are the diagonal matrices $(1, -1, -1)$ and $(-1, 1, -1)$. They commute, and each is its own inverse. So $P(\pi) = I$. The formula gives $4\arcsin 1 = 2\pi$, a full turn, which is also $I$.
2. $\sin^2 30^\circ = \frac14$, and $4\arcsin\frac14 = 57.9^\circ$.
3. We need $\sin^2\frac t2 \le \sin 0.25^\circ = 0.004363$, so $\sin\frac t2 \le 0.06606$ and $t \le 7.57^\circ$.
:::

::: answer chk:gliea-classical
1. $A^{\mathsf{T}}A = I$ says that $\sum_k a_{kj}^2 = 1$, and squares of complex numbers can cancel. For instance $\cosh^2 t + (-i\sinh t)^2 = 1$ for all $t$.
2. $X \in \mathbb{H}$ with $\bar X = -X$, so $X = xi + yj + zk$. The complex matrices of these $X$ by @eq:gliea-quaternionic are the skew-Hermitian ones with trace $0$, which is $\mathfrak{su}(2)$.
3. $SU(2, 1)$ has $m = 3$, so the dimension is $8$. $Sp(4, \mathbb{R})$ has $n = 2$, so the dimension is $10$.
:::

::: answer chk:gliea-components
1. Two. By @prop:gliea-connected $SO(3)$ is connected, and the matrices with determinant $-1$ are the coset $-SO(3)$. Only $SO(3)$ contains $I$, so it is the subgroup.
2. $\mathbb{R}^\times$ is not connected. The open subgroup contains the identity component, and here it equals it.
3. There are none. A finite subgroup is discrete, so by part 3 of @prop:gliea-components it lies in $Z(G) = \{e\}$.
:::

::: answer chk:gliea-functor
1. The kernel is $2\pi\mathbb{Z}$, of dimension $0$. The rank is $1$, and $1 - 1 = 0$.
2. No. By part 3 of @prop:gliea-constant-rank its differential would be an injective linear map from a space of dimension $3$ to one of dimension $2$.
3. $\mathbb{R}^2$ and $\mathbb{R} \times U(1)$.
:::

::: answer chk:gliea-semidirect
1. $(b, R)^{-1} = (-R^{-1}b, R^{-1})$, since $(b, R)(-R^{-1}b, R^{-1}) = (b - b, I)$.
2. The products agree exactly if $\alpha_h(n') = n'$ for all $h$ and $n'$, so only for the trivial action.
3. $\delta(A)b' = Ab'$, so the bracket is $(Ab' - A'b, \, AA' - A'A)$.
:::

::: answer chk:gliea-adjoint
1. Put $a = e^{tx'}$ and let $b$ have the derivative $y'$ at $t = 0$. The derivative of $(x, ay - bx)$ is $(0, x'y - y'x)$. This is $\operatorname{ad}(x', y')(x, y)$. Exchange the names of the two vectors.
2. $\operatorname{Ad}(\exp X)X = e^{\operatorname{ad}X}X = X + [X, X] + \cdots = X$. Also $\exp X$ commutes with $\exp tX$.
3. $SU(2)$ is connected, so the kernel is the center $\{I, -I\}$ (@ex:gliea-center-sun).
:::

::: answer chk:gliea-complex
1. No. It is a complex subspace, so $\mathfrak{g} \cap i\mathfrak{g} = \mathfrak{g} \ne 0$, and the sum is not direct.
2. $i\mathbb{R}$. Each real line through $0$ in $\mathbb{C}$ is a real form, so there are infinitely many. Each is an abelian Lie algebra of dimension $1$, so there is one up to isomorphism.
3. $\operatorname{Ad}(G)$ is not bounded. For $H$ with the diagonal $(1, -1)$ the map $\operatorname{Ad}(\exp tH)$ has the eigenvalue $e^{2t}$.
:::

::: answer chk:gliea-computing
1. The form is $x_1x_1'$. $A$ preserves it exactly if the first row of $A$ is $(1, 0)$ or $(-1, 0)$. The second row is free with a last entry that is not $0$. The dimension is $2$.
2. $Sp(5)$ acts on $\mathbb{R}^{20}$. There are $400$ unknowns, and four forms give $4 \cdot 400 = 1600$ equations.
3. No. Let $\mathbb{R}$ act on $\mathbb{R}^2$ by $A$ with the diagonal $(1, \lambda)$, $0 < \lambda \le 1$. The algebra $\mathbb{R}^2 \rtimes \mathbb{R}$ has the center $0$ and the signature $(1, 0)$, since $\kappa$ of the generator of $\mathbb{R}$ is $1 + \lambda^2$. Different $\lambda$ give different algebras by @exr:gliea-bianchi.
:::

## Exercises

::: solution exr:gliea-dims
$\dim U(2) = 4$, $\dim SU(4) = 16 - 1 = 15$, $\dim Sp(3) = 3 \cdot 7 = 21$ and $\dim SO(7) = 7 \cdot 6/2 = 21$. The groups $Sp(3)$ and $SO(7)$ are not isomorphic. $Sp(3)$ contains $-I \ne I$, and $-I$ is in its center. An element $A$ of the center of $SO(7)$ commutes with the diagonal matrices in $SO(7)$ that have exactly two entries $-1$. For $j \ne k$ the plane of $e_j$ and $e_k$ is the space where such a matrix is $-1$, so $A$ preserves it. Two such planes meet in the line of $e_j$, so $A$ is diagonal. It commutes with the quarter turns in these planes, so $A = \pm I$, and $\det A = 1$ gives $A = I$. (Chapter 10 shows that the Lie algebras differ as well.)
:::

::: solution exr:gliea-plane-motions
By Section 1.5 each isometry is $x \mapsto Rx + b$ with $R \in O(2)$, so $E(2)$ is the manifold $\mathbb{R}^2 \times O(2)$. The circle $SO(2)$ and its coset $O(2) \setminus SO(2)$ are connected and open, so $E(2)$ has the two components $\mathbb{R}^2 \times SO(2)$ and $\mathbb{R}^2 \times (O(2) \setminus SO(2))$. The first one consists of the translations and the rotations about all points. The second one consists of the reflections and the glide reflections, the maps that reverse the orientation.
:::

::: solution exr:gliea-affine
Let $X = xv_1 + yv_2$. For $k \ge 1$ the matrix $X^k$ has the first row $(x^k, x^{k-1}y)$ and the second row $0$. So for $x \ne 0$
$$ \exp X = \Big( e^x, \, \frac{e^x - 1}{x} y \Big) , $$
and $\exp X = (1, y)$ for $x = 0$. By @ex:gliea-ad-affine, $\operatorname{Ad}(a, b)$ has the matrix $\begin{pmatrix} 1 & 0 \\ -b & a \end{pmatrix}$ in the basis $v_1, v_2$, and $\operatorname{ad} X$ has the matrix $D = \begin{pmatrix} 0 & 0 \\ -y & x \end{pmatrix}$. Here $D^k$ has the second row $(-x^{k-1}y, x^k)$. For $x \ne 0$ the series $e^D$ has the second row $\big( -\frac{e^x - 1}{x}y, e^x \big)$, which is $(-b, a)$. For $x = 0$ it is $(-y, 1)$, which is again $(-b, a)$.
:::

::: solution exr:gliea-centers
*$U(n)$.* Let $A$ be in the center. $A$ commutes with $SU(n)$, so for $n \ge 2$ the argument of @ex:gliea-center-sun gives $A = zI$, now with $|z| = 1$ and no other condition. For $n = 1$ the group is abelian. So $Z(U(n)) = \{ zI : |z| = 1 \}$, a circle.

*$SO(4)$.* The argument for $SO(7)$ in @exr:gliea-dims works for each $n \ge 3$, because the planes of $e_j, e_k$ and of $e_j, e_l$ with $l \ne k$ meet in the line of $e_j$. So a central $A$ is $I$ or $-I$. For $n = 4$ both have the determinant $1$. The center of $SO(4)$ is $\{I, -I\}$.
:::

::: solution exr:gliea-gl-components
1. The polynomial $p(z) = \det(I + z(A - I))$ has $p(0) = 1$ and $p(1) = \det A \ne 0$. It is not the zero polynomial, so it has finitely many zeros. The plane $\mathbb{C}$ without finitely many points is path connected: of the infinitely many circular arcs from $0$ to $1$ only finitely many meet a zero. Along a path $z(t)$ from $0$ to $1$ that avoids the zeros, $I + z(t)(A - I)$ is a path in $GL(n, \mathbb{C})$ from $I$ to $A$.
2. Let $\det A = d > 0$, and let $D_s$ be the diagonal matrix $(s, 1, \dots, 1)$. Then $D_{1/d}A \in SL(n, \mathbb{R})$. This group is connected by @prop:gliea-connected. So $A$ is joined to $D_d$ in $GL(n, \mathbb{R})$, and $D_d$ to $I$ by $D_s$ with $s$ between $1$ and $d$. The matrices with $\det A < 0$ are the coset $D_{-1} \cdot \{ \det > 0 \}$. So the two sets are connected. They are open, since $\det$ is continuous, and they are disjoint.
:::

::: solution exr:gliea-un-quotient
1. Scalars commute with matrices, so $F$ is a homomorphism. Let $B \in U(n)$, and choose $z$ with $z^n = \det B$. Then $|z| = 1$, $\det(z^{-1}B) = 1$, and $F(z^{-1}B, z) = B$. The kernel is $\{ (z^{-1}I, z) : z \in U(1), \, z^{-n} = 1 \}$. The map $(z^{-1}I, z) \mapsto z$ takes it to the $n$-th roots of unity, a cyclic group of order $n$.
2. Let $D(w)$ be the diagonal matrix $(w, 1, \dots, 1)$. The map $B \mapsto \big( B \, D(\det B)^{-1}, \det B \big)$ from $U(n)$ to $SU(n) \times U(1)$ is smooth, and $(A, w) \mapsto A \, D(w)$ is its smooth inverse. It is not a homomorphism for $n \ge 2$.
3. The center of $SU(n) \times U(1)$ is $\{ (\zeta I, z) : \zeta^n = 1 \}$, a union of $n \ge 2$ circles. By @exr:gliea-centers the center of $U(n)$ is one circle. An isomorphism would give a homeomorphism of the centers.
:::

::: solution exr:gliea-o2-normal
For $m \ge 3$ let $N_m$ be the group of the rotations by multiples of $2\pi/m$. For a reflection $S$ and a rotation $R$ we have $SRS^{-1} = R^{-1}$. So $N_m$ is normal in $O(2)$. It is finite, so it is discrete. A rotation in the center satisfies $R = R^{-1}$, so $R = \pm I$. Since $m \ge 3$, $N_m$ contains other rotations. The group $O(2)$ is not connected, so @prop:gliea-components is not contradicted.
:::

::: solution exr:gliea-sp-intersection
By @prop:gliea-quaternionic, $A \in Sp(n)$ says that the complex matrix $B$ satisfies $B^*B = I$ and $BJ = JB$. For $v \in \mathbb{C}^{2n}$, @eq:gliea-j is $J(v) = -J_n\bar v$. So $BJ = JB$ means $BJ_n\bar v = J_n\bar B\bar v$ for all $v$, which is $BJ_n = J_n\bar B$. For unitary $B$ we have $\bar B = (B^{\mathsf{T}})^{-1}$. So the condition is $BJ_nB^{\mathsf{T}} = J_n$. This says that $B^{\mathsf{T}} \in Sp(2n, \mathbb{C})$. Take the inverse of both sides and use $J_n^{-1} = -J_n$: we get $(B^{\mathsf{T}})^{-1}J_nB^{-1} = J_n$, so $J_n = B^{\mathsf{T}}J_nB$. The steps can be reversed. So $Sp(n) = U(2n) \cap Sp(2n, \mathbb{C})$.
:::

::: solution exr:gliea-heisenberg
$(x, y, z)$ commutes with $(x', y', z')$ exactly if $xy' = x'y$. This holds for all $x', y'$ only if $x = y = 0$. So the center is $\{ (0, 0, z) \}$.

The inverse of $(x, y, z)$ is $(-x, -y, -z + xy)$. Then $(x, y, z)(a, b, c)(x, y, z)^{-1}$ is
$$ (x + a, \, y + b, \, z + c + xb)(-x, -y, -z + xy) = (a, \, b, \, c + xb - ya) . $$
The last entry is $z + c + xb - z + xy - (x + a)y$. The formula is linear in $(a, b, c)$, so it is also $\operatorname{Ad}(x, y, z)(a, b, c)$ on the Lie algebra $\mathbb{R}^3$. It is $(a, b, c)$ for all $a, b$ exactly if $x = y = 0$, and this is the center. For @eq:gliea-ad take a curve $g(t)$ with $g(0) = e$ and $g'(0) = (x, y, z)$. The derivative of $\operatorname{Ad}(g(t))(a, b, c)$ is $(0, 0, xb - ya)$. The bracket with $[x, y] = z$ for the basis vectors gives the same.
:::

::: solution exr:gliea-ker-ad
$\mathfrak{g} = \mathfrak{so}(2)$ is a line, spanned by the quarter turn $Q$. A rotation $R$ commutes with $Q$, so $\operatorname{Ad}(R) = 1$. For a reflection $S$, $SQS^{-1} = Q^{-1} = -Q$, so $\operatorname{Ad}(S) = -1$. So $\ker \operatorname{Ad} = SO(2)$. The center contains no reflection, since $SRS^{-1} = R^{-1} \ne R$ for a rotation $R \ne \pm I$. By the same formula a central rotation is $\pm I$, and these commute with all matrices. So the center is $\{I, -I\}$.

For $R \in SO(2)$, $C_R$ and the identity have the same differential at $e$. They agree only on the identity component. The step "since $G$ is connected, they are equal" fails.
:::

::: solution exr:gliea-dim-two
The abelian algebra $\mathbb{R}^2$ belongs to $\mathbb{R}^2$ and to the torus $U(1) \times U(1)$. One is compact and the other is not. The algebra with $[x, y] = y$ belongs to the group of the maps $x \mapsto ax + b$ with $a > 0$, because $[v_1, v_2] = v_2$. It is connected, as a half-plane.
:::

::: solution exr:gliea-aut-heisenberg
Let $D$ be an automorphism. The center of $\mathfrak{n}_3$ is spanned by $z$, so $Dz = \lambda z$ with $\lambda \ne 0$. Write $Dx = ax + cy + ez$ and $Dy = bx + dy + fz$. Then $[Dx, Dy] = (ad - bc)z$, and this must be $D[x, y] = \lambda z$. So $\lambda = ad - bc$. The other brackets of the basis are $0$ on both sides. So the automorphisms are the matrices
$$ \begin{pmatrix} a & b & 0 \\ c & d & 0 \\ e & f & ad - bc \end{pmatrix} , \qquad ad - bc \ne 0 . $$
They form a group, which is closed in $GL(3, \mathbb{R})$. So it is a matrix Lie group. As a manifold it is $GL(2, \mathbb{R}) \times \mathbb{R}^2$, of dimension $4 + 2 = 6$. By @exr:gliea-gl-components it has two components.
:::

::: solution exr:gliea-momentum
Let $g = (c, \Lambda)$ with $c \in \mathbb{R}^{1,3}$ and $\Lambda \in O(1, 3)$, and let $X$ be in the ideal $V = \mathbb{R}^{1,3}$ of the translations. By @eq:gliea-conjugation, conjugation by $(0, \Lambda)$ takes the translation by $X$ to the one by $\Lambda X$. Conjugation by $(c, I)$ does not change translations. So $\operatorname{Ad}(g)X = \Lambda X$ on $V$. Let $p$ be the row vector $(p_0, \dots, p_3)$ of the restriction of $\ell$ to $V$. The row vector of $g \cdot \ell$ is $p' = p\Lambda^{-1}$.

Put $S = I_{1,3}$. The number of the exercise is $pSp^{\mathsf{T}}$. From $\Lambda^{\mathsf{T}}S\Lambda = S$ we get $\Lambda^{-1} = S\Lambda^{\mathsf{T}}S$, since $S^2 = I$. So
$$ \Lambda^{-1}S(\Lambda^{-1})^{\mathsf{T}} = S\Lambda^{\mathsf{T}}S \cdot S \cdot S\Lambda S = S\Lambda^{\mathsf{T}}S\Lambda S = S \cdot S \cdot S = S . $$
Then $p'S(p')^{\mathsf{T}} = pSp^{\mathsf{T}}$. In physics this number is the square of the mass, in units where the speed of light is $1$.
:::

::: solution exr:gliea-sl2-real-forms
The Killing form $\kappa$ of $\mathfrak{g}$ is the restriction of $4\operatorname{tr}(XY)$, and it is nondegenerate on $\mathfrak{g}$: a basis of $\mathfrak{g}$ is a complex basis of $\mathfrak{sl}(2, \mathbb{C})$, where the form is nondegenerate.

*Case 1: $\kappa(X, X) > 0$ for some $X \in \mathfrak{g}$.* As a matrix, $X$ has the eigenvalues $\mu, -\mu$ with $8\mu^2 = \kappa(X, X) > 0$. So $\mu$ is real, and a real factor makes $\mu = 1$. Call the result $H$. In a basis of eigenvectors of $\mathbb{C}^2$ it is diagonal, and there $\operatorname{ad} H$ has the eigenvalues $2, 0, -2$ on $\mathfrak{sl}(2, \mathbb{C})$. The matrix of $\operatorname{ad} H$ on $\mathfrak{g}$ is real with the same eigenvalues. So $\mathfrak{g}$ has vectors $E, F \ne 0$ with $[H, E] = 2E$ and $[H, F] = -2F$. By the Jacobi identity $[H, [E, F]] = 0$, so $[E, F] = cH$ with $c$ real. In $\mathfrak{sl}(2, \mathbb{C})$ the vectors $E$ and $F$ are nonzero multiples of the two matrix units, so $c \ne 0$. Replace $F$ by $F/c$. Then $H, E, F$ have the brackets of $\mathfrak{sl}(2, \mathbb{R})$.

*Case 2: $\kappa(X, X) \le 0$ for all $X \in \mathfrak{g}$.* A form that is nondegenerate and not positive anywhere is negative definite. By @eq:kill-skew each $\operatorname{ad} X$ is skew-symmetric in an orthonormal basis of $-\kappa$. So $\operatorname{ad}$ is a homomorphism from $\mathfrak{g}$ to $\mathfrak{so}(3)$. Its kernel is the center of $\mathfrak{g}$, which is $0$, because a central vector is in the kernel of $\kappa$. Both algebras have dimension $3$. So $\mathfrak{g} \cong \mathfrak{so}(3)$. The algebra $\mathfrak{su}(2)$ is also in case 2, so $\mathfrak{su}(2) \cong \mathfrak{so}(3) \cong \mathfrak{g}$.
:::

::: solution exr:gliea-schur-commuting
*Triangular form.* A family of commuting complex matrices has a common eigenvector. If all are multiples of $I$, each vector is one. Otherwise some $S$ in the family has an eigenspace that is not the whole space. It is invariant under the others, since they commute with $S$, and we use induction on the dimension. Apply this to the quotient by the common eigenvector, and so on. So one basis makes all matrices of $\mathcal{A}$ upper triangular.

*The bound.* We follow [@mirzakhani1998]. We show by induction on $n$ that a space $\mathcal{A}$ of commuting upper triangular matrices has dimension at most $\lfloor n^2/4 \rfloor + 1$. For $n = 1$ the bound is $1$. Let $n \ge 2$. For $A \in \mathcal{A}$ let $A'$ be the block without the first row and column, and $A''$ the block without the last row and column. For triangular matrices, $A \mapsto A'$ and $A \mapsto A''$ respect products, so the spaces $\mathcal{A}'$ and $\mathcal{A}''$ of all these blocks are commuting and triangular. By induction their dimensions are at most $k = \lfloor (n-1)^2/4 \rfloor + 1$.

The kernel $\mathcal{T}$ of $A \mapsto A'$ consists of matrices in $\mathcal{A}$ with only the first row $t$ not $0$. The kernel $\mathcal{S}$ of $A \mapsto A''$ consists of matrices with only the last column $s$ not $0$. For $T \in \mathcal{T}$ and $S \in \mathcal{S}$, $TS$ has the entry $t \cdot s = \sum_i t_is_i$ in the place $(1, n)$ and $0$ elsewhere. Also $(ST)_{ij} = s_iT_{nj} = 0$, because the last row of $T$ is $0$ for $n \ge 2$. Since $TS = ST$, $t \cdot s = 0$. So the rows $t$ and the columns $s$ form subspaces of $\mathbb{C}^n$ that annihilate each other, and $\dim \mathcal{T} + \dim \mathcal{S} \le n$. One of the two dimensions is at most $\lfloor n/2 \rfloor$. The rank formula for the corresponding map gives
$$ \dim \mathcal{A} \le k + \lfloor n/2 \rfloor = \lfloor (n-1)^2/4 \rfloor + \lfloor n/2 \rfloor + 1 = \lfloor n^2/4 \rfloor + 1 . $$
The last step: for $n = 2m$ it is $m(m - 1) + m = m^2$, and for $n = 2m + 1$ it is $m^2 + m$.

*The bound is reached.* Let $p = \lfloor n/2 \rfloor$ and $q = n - p$. Take all matrices $cI + N$, where $N$ has a free $p \times q$ block in the upper right corner and $0$ elsewhere. The product of two such $N$ is $0$. So this is a commutative algebra of dimension $pq + 1 = \lfloor n^2/4 \rfloor + 1$.
:::

::: solution exr:gliea-bianchi
*$\dim \mathfrak{g}' = 0$.* $\mathfrak{g}$ is abelian, so $\mathfrak{g} \cong \mathbb{R}^3$.

*$\dim \mathfrak{g}' = 1$.* Let $\mathfrak{g}' = \mathbb{R}z$ and $[x, y] = \beta(x, y)z$ with a skew form $\beta \ne 0$ on $\mathfrak{g}$. A skew form in dimension 3 has rank 2, so its radical, the center of $\mathfrak{g}$, is a line. If $z$ is in the center, choose $x, y$ with $\beta(x, y) = 1$. Then $[x, y] = z$ and $\mathfrak{g} \cong \mathfrak{n}_3$. If not, some $x$ has $[x, z] = z$ after scaling. The span of $x, z$ is the nonabelian algebra of dimension 2. The center $\mathbb{R}c$ is not in this span, since $\beta$ is nondegenerate on it. So $\mathfrak{g}$ is the product of the nonabelian algebra and $\mathbb{R}$.

*$\dim \mathfrak{g}' = 2$.* First, $\mathfrak{g}'$ is abelian. Otherwise it has a basis $u, v$ with $[u, v] = v$. Each $\operatorname{ad} x$ restricts to a derivation of $\mathfrak{g}'$, and all derivations of this algebra have values in $\mathbb{R}v$ (@exr:lalg-der-two). So $[x, u]$, $[x, v]$ and $[u, v]$ lie in $\mathbb{R}v$ for a third basis vector $x$, and $\mathfrak{g}'$ would be a line. Now take $x \notin \mathfrak{g}'$. Then $\mathfrak{g}' = [x, \mathfrak{g}']$, so $A = \operatorname{ad} x$ restricted to $\mathfrak{g}' = \mathbb{R}^2$ is invertible. The algebra is $\mathbb{R}^2 \rtimes \mathbb{R}$ with $\delta(1) = A$. Conversely each invertible $A$ gives such an algebra. Another basis of $\mathfrak{g}'$ conjugates $A$. Another choice $x' = cx + w$ with $c \ne 0$, $w \in \mathfrak{g}'$ replaces $A$ by $cA$. An isomorphism preserves $\mathfrak{g}'$. So the algebras of $A$ and $B$ are isomorphic exactly if $B$ is conjugate to $cA$ for some $c \ne 0$. For the diagonal matrices $(1, \lambda)$ with $0 < \lambda \le 1$ the ratio of the eigenvalues shows that all these algebras differ. So there are infinitely many.

*$\dim \mathfrak{g}' = 3$.* Identify $\mathfrak{g}$ with $\mathbb{R}^3$. The brackets of basis vectors determine a linear map $L$ with $[x, y] = L(x \times y)$. $L$ is onto, so it is invertible. For $x \in \mathfrak{g}$ let $\operatorname{tr} \operatorname{ad} x$ be the trace. It is $0$ on brackets, so it is $0$ on $\mathfrak{g}' = \mathfrak{g}$. The trace of $y \mapsto L(x \times y)$ is $\sum_i L^{\mathsf{T}}e_i \cdot (x \times e_i) = x \cdot \sum_i e_i \times L^{\mathsf{T}}e_i$. This is $0$ for all $x$ only if $L$ is symmetric. So a rotated basis $e_1, e_2, e_3$ consists of eigenvectors, and
$$ [e_1, e_2] = \lambda_3 e_3 , \quad [e_2, e_3] = \lambda_1 e_1 , \quad [e_3, e_1] = \lambda_2 e_2 , \qquad \lambda_1 \lambda_2 \lambda_3 \ne 0 . $$
Put $f_i = c_ie_i$ with $c_1 = |\lambda_2\lambda_3|^{-1/2}$, and $c_2, c_3$ in the same way. Then $\lambda_i$ becomes $\lambda_i c_jc_k/c_i = \pm 1$ with the old sign. The map $x \mapsto -x$ changes all three signs. So we may take the signs $(+, +, +)$ or $(+, +, -)$ up to a cyclic order. The first is $\mathfrak{so}(3)$. The second is $\mathfrak{sl}(2, \mathbb{R})$: there $\kappa$ has a positive value, for example $\kappa(e_1, e_1) = -2\lambda_2\lambda_3 = 2$. The algebra $\mathfrak{sl}(2, \mathbb{R})$ has $\mathfrak{g}' = \mathfrak{g}$ and is not $\mathfrak{so}(3)$, so it must be the second one.
:::

::: solution exr:gliea-cubic
The curve $e^{tX}$ is in the group exactly if $f(e^{tX}v)$ is constant in $t$ for all $v$. Its derivative at $t$ is $df_w(Xw)$ at $w = e^{tX}v$. So the Lie algebra consists of the $X$ with $df_v(Xv) = 0$ for all $v$. The left side is a cubic form in $v$ whose ten coefficients are linear in the nine entries of $X$. The program writes them down, with a form as a map from exponents to coefficients:

```go file=examples/G12/liealgebra/groups.go region=cubic
func (f Cubic) Equations() Matrix {
    row := map[[3]int]int{}
    eqs := Matrix{}
    for e, coeff := range f {
        for i := 0; i < 3; i++ {
            if e[i] == 0 {
                continue
            }
            // the term d/dx_i of the monomial times X[i][j] x_j
            for j := 0; j < 3; j++ {
                m := e
                m[i]--
                m[j]++
                r, ok := row[m]
                if !ok {
                    r = len(eqs)
                    row[m] = r
                    eqs = append(eqs, New(1, 9)[0])
                }
                x := eqs[r][3*i+j]
                x.Add(x, big.NewRat(coeff*int64(e[i]), 1))
            }
        }
    }
    return eqs
}
```

Then `Algebra(3, f.Equations())` is a basis of the Lie algebra.

For $xyz$ the condition is $yz(Xv)_1 + xz(Xv)_2 + xy(Xv)_3 = 0$. The coefficient of $y^2z$ is $X_{12}$, and in the same way all entries off the diagonal are $0$. The coefficient of $xyz$ is the trace. So the dimension is $2$: the diagonal matrices with trace $0$. For $x^3 + y^3 + z^3$ the condition is $\sum_{i,j} v_i^2X_{ij}v_j = 0$. All monomials $v_i^2v_j$ are different, so $X = 0$. The null space is $0$ exactly if some $9 \times 9$ minor of the linear system is not $0$. This holds for $x^3 + y^3 + z^3$, so it holds outside the zeros of a polynomial that is not the zero polynomial. So most cubic forms in three variables have a discrete group. The tests of `examples/G12/liealgebra` find $0$ also for $100$ forms with random coefficients from $-9$ to $9$. For quadratic forms the dimension is at least $3$.
:::

::: solution exr:gliea-lean
Both sides expand into two products. The factors $g^{-1}g$ in the middle cancel.

```lean
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Algebra.Lie.OfAssociative
import Mathlib.Basic.Real.Basic

example {n : Type*} [Fintype n] [DecidableEq n] (g : (Matrix n n ℝ)ˣ)
    (X Y : Matrix n n ℝ) :
    (g : Matrix n n ℝ) * ⁅X, Y⁆ * (↑g⁻¹ : Matrix n n ℝ) =
      ⁅(g : Matrix n n ℝ) * X * (↑g⁻¹ : Matrix n n ℝ),
        (g : Matrix n n ℝ) * Y * (↑g⁻¹ : Matrix n n ℝ)⁆ := by
  simp only [Ring.lie_def, mul_sub, sub_mul, mul_assoc, Units.inv_mul_cancel_left]
```

For matrix groups this is the statement that $\operatorname{Ad}(g)$ respects brackets.
:::
