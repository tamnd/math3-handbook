---
title: Block triangular matrices
---

An invariant subspace shows in the matrix of $T$ as a block of zeros, when the basis starts with a basis of the subspace. In this section $V$ has dimension $n$, and $U$ is a subspace of dimension $m$ with $0 < m < n$. We take a basis $u_1, \dots, u_m$ of $U$ and extend it to a basis $\mathcal{B} = (u_1, \dots, u_m, w_1, \dots, w_{n-m})$ of $V$. Let $W = \operatorname{span}(w_1, \dots, w_{n-m})$, a complement of $U$.

::: theorem thm:inv-block-triangular (Invariant subspaces and blocks) {lean="none: Mathlib has block triangular matrices, but not the link between an invariant subspace and the blocks of the matrix in an adapted basis"}
1. $U$ is invariant under $T$ exactly when
$$ [T]_{\mathcal{B}} = \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} $$ {#eq:inv-block}
with $A$ of size $m \times m$, $D$ of size $(n - m) \times (n - m)$, and a zero block of size $(n - m) \times m$. Then $A$ is the matrix of $T|_U$ in the basis $u_1, \dots, u_m$.
2. $U$ and $W$ are both invariant under $T$ exactly when, in addition, $B = 0$. Then $D$ is the matrix of $T|_W$ in the basis $w_1, \dots, w_{n-m}$.
:::

::: proof
1. Column $j$ of $[T]_{\mathcal{B}}$ holds the coordinates of the image of the $j$-th basis vector (A1, @def:matrix-of-map). The coordinates in a basis are unique, so a vector is in $U$ exactly when its last $n - m$ coordinates are $0$. Thus the first $m$ columns have zeros in their last $n - m$ entries exactly when each $Tu_j$ is in $U$, and this holds exactly when $U$ is invariant. In that case $Tu_j = a_{1j} u_1 + \dots + a_{mj} u_m$, which says that column $j$ of $A$ holds the coordinates of $T|_U(u_j)$.

2. In the same way, the last $n - m$ columns have zeros in their first $m$ entries exactly when each $Tw_j$ is in $W$.
:::

@fig:inv-block-shape shows the shape. With several invariant subspaces and $V = V_1 \oplus \dots \oplus V_k$, the same proof gives a block diagonal matrix, with the matrix of $T|_{V_j}$ as the $j$-th block. The opening example is the case $\mathbb{R}^3 = (\text{plane}) \oplus (\text{line})$.

::: figure fig:inv-block-shape {fig=a2-inv-block-shape width=0.95}
(a) The matrix of $T$ in a basis that starts with a basis of $U$. The first $m$ columns are the images of $u_1, \dots, u_m$, so they have zeros below the block $A$. (b) In the plane, $U$ is a line of eigenvectors: $Tu$ stays on $U$, and $Tw = bu + dw$ leaves the line of $w$.
:::

::: pitfall pit:inv-basis-order (The order of the basis matters)
The zero block is in the lower left corner only when the basis of $U$ comes first. If it comes last, the zeros move to the upper right corner. And a zero block in the lower left says nothing about $W$: the complement $W$ is invariant only when also $B = 0$.
:::

The block $D$ also has a meaning: it is the matrix of an operator on the quotient space $V/U$ of Chapter 2. Recall that $V/U$ is the space of the cosets $v + U$, and that $v + U = v' + U$ exactly when $v - v'$ is in $U$.

::: definition def:inv-quotient-operator (Quotient operator)
Let $U$ be invariant under $T$. The **quotient operator** $T/U \colon V/U \to V/U$ is given by $(T/U)(v + U) = Tv + U$.
:::

::: lean def:inv-quotient-operator
:::

The formula does not depend on the choice of $v$ in its coset. If $v + U = v' + U$, then $v - v'$ is in $U$, so $Tv - Tv' = T(v - v')$ is in $U$, and $Tv + U = Tv' + U$. Here we use that $U$ is invariant. The operator $T/U$ is linear because $T$ is.

::: proposition prop:inv-quotient-block (The block of the quotient) {lean="none: Mathlib has the quotient of an operator by an invariant subspace, but not its matrix as a block of the matrix of T"}
Let $U$ be invariant under $T$, with @eq:inv-block. The cosets $w_1 + U, \dots, w_{n-m} + U$ are a basis of $V/U$, and $D$ is the matrix of $T/U$ in this basis.
:::

::: proof
Each $v$ is $u + c_1 w_1 + \dots + c_{n-m} w_{n-m}$ with $u$ in $U$, so $v + U = c_1(w_1 + U) + \dots + c_{n-m}(w_{n-m} + U)$, and the cosets span. If $c_1(w_1 + U) + \dots + c_{n-m}(w_{n-m} + U) = 0 + U$, then $c_1 w_1 + \dots + c_{n-m} w_{n-m}$ is in $U$, a combination of $u_1, \dots, u_m$. The basis $\mathcal{B}$ is independent, so all $c_l = 0$. Column $j$ of the matrix gives $Tw_j = \sum_i b_{ij} u_i + \sum_l d_{lj} w_l$, so $(T/U)(w_j + U) = \sum_l d_{lj} (w_l + U)$.
:::

Thus $A$ describes $T$ inside $U$, and $D$ describes what $T$ does to the rest, when we ignore the part in $U$. The determinant of the block matrix is the product of the two.

::: lemma lem:inv-block-det (Determinant of a block triangular matrix)
Let $A$ be $m \times m$ and $D$ be $k \times k$. Then
$$ \det \begin{bmatrix} A & B \\ 0 & D \end{bmatrix} = \det A \, \det D . $$
:::

::: proof
Induction on $m$. Call the block matrix $M$, and expand $\det M$ along its first column (A1, @prop:cofactor-expansion). Only the first $m$ entries $a_{11}, \dots, a_{m1}$ of this column can be nonzero. If we remove row $i \leq m$ and column $1$ of $M$, we get the block matrix with $A_{i1}$ in the place of $A$, where $A_{i1}$ is $A$ without row $i$ and column $1$. For $m = 1$ this is $D$, so $\det M = a_{11} \det D$. For $m > 1$ the induction gives $\det D \det A_{i1}$ for each $i$, and
$$ \det M = \sum_{i=1}^{m} (-1)^{i+1} a_{i1} \det A_{i1} \det D = \det A \, \det D . $$
The proof uses only sums and products of entries, so the lemma also holds when the entries are polynomials in $x$.
:::

::: lean lem:inv-block-det
:::

::: corollary cor:inv-charpoly-factors (The characteristic polynomial factors)
If $U$ is invariant under $T$, then the characteristic polynomial of $T$ is the product of the characteristic polynomials of $T|_U$ and of $T/U$.
:::

::: proof
With @eq:inv-block, $xI - [T]_{\mathcal{B}}$ is block triangular with diagonal blocks $xI - A$ and $xI - D$. Apply @lem:inv-block-det, and use @prop:inv-quotient-block for $D$.
:::

::: lean cor:inv-charpoly-factors
:::

So the eigenvalues of $T$, with their algebraic multiplicities, are those of $T|_U$ together with those of $T/U$. In the opening example, the plane $U$ gives $x^2 - 2x + 2$, and the quotient is the $1 \times 1$ matrix $[2]$.

::: example ex:inv-quotient-small (A quotient in the plane)
Let $T$ have the matrix $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ on $\mathbb{R}^2$, and let $U$ be the line of the eigenvector $u = (1, 1)$, with $Tu = 3u$. Take $w = (0, 1)$. Then $Tw = (1, 2) = u + w$, so in the basis $u, w$
$$ [T]_{\mathcal{B}} = \begin{bmatrix} 3 & 1 \\ 0 & 1 \end{bmatrix} . $$
The quotient operator multiplies the coset $w + U$ by $1$, and the characteristic polynomial is $(x - 3)(x - 1)$. The line of $w$ is not invariant, because $B = 1 \neq 0$. The line of $(1, -1)$ is an invariant complement.
:::

::: check chk:inv-block-triangular
Let $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 3 & 0 \\ 4 & 5 & 6 \end{bmatrix}$. Which of the planes $\operatorname{span}(e_1, e_2)$, $\operatorname{span}(e_1, e_3)$ and $\operatorname{span}(e_2, e_3)$ are invariant under $A$? Use the answer to find the eigenvalues of $A$.
:::
