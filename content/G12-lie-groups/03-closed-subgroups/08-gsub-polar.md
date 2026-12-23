---
title: The polar decomposition of a matrix group
---

A2 writes each invertible matrix in exactly one way as $A = UP$ with $U$ unitary and $P$ positive definite (@thm:spec-polar). For many groups of matrices both factors stay in the group. Then the topology of the group is that of a compact group.

::: theorem thm:gsub-polar (Polar decomposition of a matrix group)
Let $S$ be a set of polynomials with real coefficients in the real and imaginary parts of the entries of an $n \times n$ matrix. Suppose that $G = \{ A \in GL(n, \mathbb{C}) : p(A) = 0 \text{ for all } p \in S \}$ is a group, and that $A^* \in G$ for each $A \in G$. Let
$$ K = G \cap U(n) , \qquad \mathfrak{p} = \{ X \in \mathfrak{g} : X^* = X \} . $$ {#eq:gsub-kp}

1. The map $K \times \mathfrak{p} \to G$, $(k, X) \mapsto k \, e^X$, is a diffeomorphism.
2. $K$ is a compact subgroup, and no larger subgroup of $G$ is compact. Its Lie algebra $\mathfrak{k}$ consists of the $X \in \mathfrak{g}$ with $X^* = -X$, and $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$.
:::

::: proof
$G$ is closed in $GL(n, \mathbb{C})$, so it is a Lie group. Let $\operatorname{Herm}(n)$ be the real vector space of the Hermitian matrices.

*Step 1: $G = GL(n, \mathbb{C})$.* A Hermitian matrix $X$ is $V\operatorname{diag}(a_1, \dots, a_n)V^{-1}$ with $V$ unitary and $a_i$ real. So $e^X$ is positive definite, and each positive definite $P$ is $e^X$ for exactly one Hermitian $X$. The differential of $X \mapsto e^X$ at $X$ takes $Y$ to
$$ \int_0^1 e^{uX} \, Y \, e^{(1-u)X} \, du , $$
as we see by integrating the derivative of $e^{(1-u)X}e^{u(X + sY)}$ over $u$, dividing by $s$ and letting $s \to 0$. In the basis of the columns of $V$, it multiplies the entry $Y_{ij}$ by $\int_0^1 e^{ua_i + (1-u)a_j} \, du > 0$. So it is injective. Hence $X \mapsto e^X$ is a diffeomorphism from $\operatorname{Herm}(n)$ onto the open set of the positive definite matrices in $\operatorname{Herm}(n)$. The map $(U, X) \mapsto Ue^X$ is a bijection $U(n) \times \operatorname{Herm}(n) \to GL(n, \mathbb{C})$ by @thm:spec-polar. Its inverse is smooth: from $A = Ue^X$ we get $A^*A = e^{2X}$, so $X$ is a smooth function of $A$, and $U = Ae^{-X}$.

*Step 2: $e^{2X} \in G$ implies $e^{sX} \in G$ for all real $s$.* Let $X$ be Hermitian, with $V$ and $a_i$ as above. For $p \in S$ the entries of $e^{2sX} = V\operatorname{diag}(e^{2sa_i})V^{-1}$ are linear combinations of the $e^{2sa_i}$, and so
$$ p(e^{2sX}) = \sum_j c_j e^{b_js} $$ {#eq:gsub-exp-poly}
with different real numbers $b_1 > b_2 > \cdots$ and real $c_j$. If $e^{2X} \in G$, then $e^{2sX} \in G$ for $s = 1, 2, 3, \dots$, and the sum is $0$ for these $s$. Divide by $e^{b_1s}$ and let $s \to \infty$ in the integers: $c_1 = 0$. In the same way all $c_j$ are $0$. So $p(e^{2sX}) = 0$ for all real $s$.

*Step 3: the restriction to $G$.* Let $A = Ue^X \in G$ with $U$ unitary and $X$ Hermitian. Then $e^{2X} = A^*A \in G$. By Step 2, $e^{sX} \in G$ for all $s$. So $X \in \mathfrak{g}$, hence $X \in \mathfrak{p}$, and $U = Ae^{-X} \in K$. Therefore the diffeomorphism of Step 1 takes the closed submanifold $K \times \mathfrak{p}$ onto the closed submanifold $G$. It is smooth in both directions as a map between them (@thm:sie-immersed-smooth). This is part 1.

*Step 4: part 2.* $K$ is closed and bounded, so it is compact. Its Lie algebra is $\mathfrak{g} \cap \mathfrak{u}(n)$. The space $\mathfrak{g}$ is closed under $X \mapsto X^*$, because $e^{tX^*} = (e^{tX})^*$. So $X = \frac12(X - X^*) + \frac12(X + X^*)$ gives $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$. Let $L \supseteq K$ be a compact subgroup of $G$ and $ke^X \in L$ with $k \in K$, $X \in \mathfrak{p}$. Then $e^X \in L$, and $e^{mX} \in L$ for all integers $m$. If $X$ had an eigenvalue $a \ne 0$, then the eigenvalues $e^{ma}$ would be unbounded. So $X = 0$, and $L = K$.
:::

We call $A = ke^X$ the **polar decomposition of a matrix group**. The group $K$ is a maximal compact subgroup. The space $\mathfrak{p}$ is a vector space, so it can be shrunk to $0$. By @thm:fgrp-homotopy-invariance the groups $G$ and $K$ have the same components and the same fundamental group.

**The hypotheses.** For $GL(n, \mathbb{C})$ take $S = \emptyset$. The condition $\det A \ne 0$ is not a polynomial equation, but the theorem tests the polynomials only on invertible matrices. For $GL(n, \mathbb{R})$ the set $S$ contains the imaginary parts of the entries. If $A^{\mathsf{T}}I_{p,q}A = I_{p,q}$, then taking inverses gives $AI_{p,q}A^{\mathsf{T}} = I_{p,q}$. So $O(p, q)$ is closed under $A \mapsto A^{\mathsf{T}}$. For $Sp(2n, \mathbb{R})$ the same works with $J_n^{-1} = -J_n$.

::: example ex:gsub-polar-hypotheses (Groups for which the conclusion fails)
The group $\{ 2^mI : m \in \mathbb{Z} \}$ is closed and stable under $A \mapsto A^*$. It is not given by polynomial equations. Here $K = \{I\}$ and $\mathfrak{p} = 0$, so $K \times \mathfrak{p}$ is one point and the conclusion fails.

The group of the matrices $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$ with $x \in \mathbb{R}$ is given by polynomial equations, but it is not stable under $A \mapsto A^*$. Again $K = \{I\}$ and $\mathfrak{p} = 0$.

The conditions are sufficient, not necessary. The group of the matrices $\operatorname{diag}(e^t, e^{\sqrt 2 t})$ satisfies the conclusion with $K = \{I\}$. But a polynomial that vanishes on it is a sum @eq:gsub-exp-poly with exponents $a + \sqrt 2 \, b$ for different pairs of integers $(a, b)$, so it vanishes on all real diagonal matrices.
:::

| $G$ | $K$ | $\dim \mathfrak{p}$ |
| --- | --- | --- |
| $GL(n, \mathbb{C})$ | $U(n)$ | $n^2$ |
| $SL(n, \mathbb{C})$ | $SU(n)$ | $n^2 - 1$ |
| $GL(n, \mathbb{R})$ | $O(n)$ | $n(n + 1)/2$ |
| $SL(n, \mathbb{R})$ | $SO(n)$ | $n(n + 1)/2 - 1$ |
| $O(p, q)$ | $O(p) \times O(q)$ | $pq$ |

::: corollary cor:gsub-components (Components and fundamental groups)
1. Let $p, q \ge 1$. Then $O(p, q)$ has $4$ components and $SO(p, q)$ has $2$.
2. $SL(2, \mathbb{R})$ is diffeomorphic to $S^1 \times \mathbb{R}^2$, and $\pi_1(SL(2, \mathbb{R})) \cong \mathbb{Z}$.
:::

::: proof
1\. Let $A \in O(p, q) \cap O(p + q)$. From $A^{\mathsf{T}}I_{p,q}A = I_{p,q}$ and $A^{\mathsf{T}} = A^{-1}$ we get $I_{p,q}A = AI_{p,q}$. So $A = \operatorname{diag}(B, C)$ with $B \in O(p)$ and $C \in O(q)$, and each such matrix is in $K$. $O(p)$ and $O(q)$ have two components each, given by the determinant. So $O(p) \times O(q)$ has four, and the subgroup with $\det B\det C = 1$ has two.

2\. $K = SO(2)$ is a circle, and $\mathfrak{p}$ is the space of the symmetric $2 \times 2$ matrices of trace $0$, which has the dimension $2$ (@fig:gsub-polar).
:::

::: figure fig:gsub-polar {fig=g12-gsub-polar width=1.0}
$SL(2, \mathbb{R})$ as a circle times a disc. (a) The matrix $R(\theta)e^X$ is the point with the angle $\theta$ and with $X \in \mathfrak{p}$ drawn in the disc. The plane $\mathfrak{p}$ is shrunk to an open disc, so the boundary is not in the group. The middle circle is $K = SO(2)$. (b) One disc: $\mathfrak{p}$ with the coordinates $x, y$ of $X = \begin{pmatrix} x & y \\ y & -x \end{pmatrix}$, and the curves $\operatorname{tr} e^X = 2\cosh\sqrt{x^2 + y^2} = 3$, $6$ and $12$.
:::

::: example ex:gsub-lorentz (The Lorentz group)
$SO(1, 3)$ has $2$ components. Its maximal compact subgroup is $S(O(1) \times O(3))$, the group of the matrices $\operatorname{diag}(\varepsilon, B)$ with $B \in O(3)$ and $\varepsilon = \det B = \pm 1$. So $B \mapsto \operatorname{diag}(\det B, B)$ is an isomorphism from $O(3)$ onto it. For $B = -I$ the element is $-I$, which reverses time and space. The identity component of $SO(1, 3)$ has the fundamental group of $SO(3)$, which is $\mathbb{Z}/2$. The space $\mathfrak{p}$ has the dimension $3$. It consists of the generators of the boosts, one for each direction.
:::

::: check chk:gsub-polar
1. Find the polar decomposition of $\begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}$ in $GL(2, \mathbb{R})$.
2. Show that $SL(n, \mathbb{C})$ is simply connected.
3. Which compact group has the same fundamental group as $U(1, 1)$? Find $\pi_1(U(1, 1))$.
:::
