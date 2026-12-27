---
title: Hessenberg reduction
---

A QR step on a full $n \times n$ matrix costs a QR factorization and a product, of order $n^{3}$ flops. With $n$ or more steps the algorithm would cost of order $n^{4}$. The remedy is to bring the matrix first to a form that the step keeps and that makes the step cheap.

## The Hessenberg form

A2 defined an upper [[hessenberg-matrix|Hessenberg matrix]] by $h_{ij} = 0$ for $i > j + 1$ (@def:nla-hessenberg), and proved that every real square matrix is orthogonally similar to one (@thm:nla-hessenberg). A Hessenberg matrix is triangular except for one subdiagonal. It has about $n^{2} / 2$ entries that can be nonzero, against $n^{2}$ for a full matrix.

Why not go all the way to a triangular matrix? A reflection $P_1$ that zeroes column 1 below the diagonal acts on all rows. Multiplying by $P_1$ on the right then mixes column 1 with the others and fills it again. A triangular form would give the eigenvalues in a finite number of steps, which no algorithm can do for $n \ge 5$. By the theorem of Abel and Ruffini, no formula using a finite number of arithmetic operations and root extractions gives the roots of every polynomial of degree 5.

The reflection that acts on rows $2, \dots, n$ instead zeroes column 1 below row 2. Multiplying by it on the right changes columns $2, \dots, n$ and does not touch column 1. The zeros stay, and the same idea works for each later column.

## The reduction

The **Hessenberg reduction** applies this idea column by column.

::: theorem thm:qra-hessenberg-reduction (Hessenberg reduction) {lean="none: the statement is about a sequence of Householder reflections and counts flops and rounding errors, and the book has no model of the cost or of floating point in Lean"}
Let $A$ be a real $n \times n$ matrix. For $k = 1, \dots, n - 2$ let $P_k$ be the Householder reflection in the coordinates $k + 1, \dots, n$ that zeroes the entries $k + 2, \dots, n$ of column $k$ of $P_{k - 1} \cdots P_1 A P_1 \cdots P_{k - 1}$. Then
$$ H = Q^{\mathsf T} A Q , \qquad Q = P_1 P_2 \cdots P_{n - 2} , $$ {#eq:qra-hessenberg}
is upper Hessenberg. The reduction costs $10 n^{3} / 3 + O(n^{2})$ flops, and forming $Q$ costs $4 n^{3} / 3$ more. If $A$ is symmetric, $H$ is symmetric tridiagonal and the reduction costs $4 n^{3} / 3 + O(n^{2})$ flops. In floating point arithmetic the computed $\hat H$ satisfies $\hat H = Q_0^{\mathsf T} (A + E) Q_0$ for an exactly orthogonal $Q_0$ and $\lVert E \rVert_F \le c n^{2} u \lVert A \rVert_F$, with a modest constant $c$.
:::

::: proof
After $k - 1$ steps, columns $1, \dots, k - 1$ are in Hessenberg form. The reflection $P_k$ is the identity on the coordinates $1, \dots, k$. On the left it changes rows $k + 1, \dots, n$, where columns $1, \dots, k - 1$ are already zero, and it zeroes column $k$ below row $k + 1$. On the right it changes columns $k + 1, \dots, n$ and does not change columns $1, \dots, k$. So the zeros of the first $k$ columns survive, and after $n - 2$ steps the matrix is Hessenberg. Each step is an orthogonal similarity, which gives @eq:qra-hessenberg.

Let $m = n - k$ be the length of the reflection. Applying $I - \beta v v^{\mathsf T}$ to a matrix with $m$ rows and $r$ columns costs $4 m r$ flops: $2 m r$ for $v^{\mathsf T} B$ and $2 m r$ for the update. Step $k$ applies it on the left to about $m$ columns and on the right to all $n$ rows. The cost is about $4 m^{2} + 4 n m$, and
$$ \sum_{m = 1}^{n - 1} (4 m^{2} + 4 n m) = \frac{4 n^{3}}{3} + 2 n^{3} + O(n^{2}) = \frac{10 n^{3}}{3} + O(n^{2}) . $$
Accumulate $Q = P_1 \cdots P_{n - 2}$ backward, from $P_{n - 2}$ to $P_1$. When $P_k$ is applied, the product of the later reflections is the identity outside its trailing block. So $P_k$ changes only that block of order $m$, at a cost of $4 m^{2}$, and the total is $4 n^{3} / 3$. Forward accumulation would change $n$ rows at each step and cost $2 n^{3}$.

If $A$ is symmetric, so is $H = Q^{\mathsf T} A Q$, and a symmetric Hessenberg matrix is tridiagonal. The similarity then has the form $P A P = A - v w^{\mathsf T} - w v^{\mathsf T}$ with $p = \beta A v$ and $w = p - (\beta p^{\mathsf T} v / 2) v$. The product $A v$ costs $2 m^{2}$ flops and the update of one triangle $2 m^{2}$, so the total is $\sum 4 m^{2} = 4 n^{3} / 3 + O(n^{2})$.

For the errors, each of the $2 (n - 2)$ products by a computed reflection is the exact product by a nearby orthogonal reflection of a matrix perturbed by $\tilde\gamma_{cn}$ times its Frobenius norm. This is the column analysis behind @thm:qrl-householder-stable. The orthogonal factors do not change the Frobenius norm, so the perturbations add up to $2 (n - 2) \tilde\gamma_{cn} \lVert A \rVert_F$ [@higham2002, Section 19.3].
:::

The backward error bound is what the QR algorithm needs. Each later step is again an orthogonal similarity with the same kind of bound. So the computed eigenvalues are the exact eigenvalues of $A + E$ with $\lVert E \rVert$ a modest multiple of $u \lVert A \rVert$. How far they move is the question of Chapter 6.

@fig:qra-hessenberg-steps shows the four reflections for $n = 6$. After $P_k$ the accent region is rows $k + 1, \dots, n$ from the left and columns $k + 1, \dots, n$ from the right. It is a band along the bottom and right edges, and it shrinks at each step.

::: figure fig:qra-hessenberg-steps {fig=c3-qra-hessenberg-steps width=1.0}
The reduction of a $6 \times 6$ matrix. Each panel is one similarity by a reflection $P_k$. White cells are zero; accent cells mark the rows and columns the last reflection changed. After $P_4$ the matrix is upper Hessenberg.
:::

`Hessenberg` in `examples/C3/hqr/` follows the proof.

::: algorithm alg:qra-hessenberg (Hessenberg reduction)
1. for $k = 1, \dots, n - 2$:
2. $\quad$ find $v_k$ with first entry 1 and $\beta_k$ so that $(I - \beta_k v_k v_k^{\mathsf T}) A(k + 1 : n, k)$ is a multiple of $e_1$
3. $\quad A(k + 1 : n, k : n) \leftarrow (I - \beta_k v_k v_k^{\mathsf T}) A(k + 1 : n, k : n)$
4. $\quad A(1 : n, k + 1 : n) \leftarrow A(1 : n, k + 1 : n) (I - \beta_k v_k v_k^{\mathsf T})$
5. $Q \leftarrow I$
6. for $k = n - 2, \dots, 1$:
7. $\quad Q(k + 1 : n, k + 1 : n) \leftarrow (I - \beta_k v_k v_k^{\mathsf T}) Q(k + 1 : n, k + 1 : n)$
8. return $H = A$ and $Q$
:::

The tests check that $Q^{\mathsf T} A Q = H$ to $10^{-14}$, that $Q$ is orthogonal, and that the entries below the subdiagonal are exactly zero. For $n = 1000$ the reduction costs about $3.3 \cdot 10^{9}$ flops. The whole algorithm costs about $10 n^{3}$ flops (@sec:qra-francis), so the reduction is a third of the work.

::: check chk:qra-hessenberg
1. Why does $P_1$ act on rows $2, \dots, n$ and not on rows $1, \dots, n$?
2. How many flops does the reduction of a symmetric matrix of order 1000 cost?
3. Show that a symmetric upper Hessenberg matrix is tridiagonal.
:::
