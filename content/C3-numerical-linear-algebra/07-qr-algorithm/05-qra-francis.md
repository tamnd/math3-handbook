---
title: The Francis double shift
---

A real matrix may have complex eigenvalues. The Wilkinson shift of a real $2 \times 2$ block is then complex, and a single shifted step would need complex arithmetic. Francis found a way to take two conjugate shifts at once in real arithmetic [@francis1962].

## Two shifts in one step

Let $\sigma_1$ and $\sigma_2$ be the eigenvalues of the trailing $2 \times 2$ block of $H$, and let
$$ s = \sigma_1 + \sigma_2 = h_{n - 1, n - 1} + h_{nn} , \qquad t = \sigma_1 \sigma_2 = h_{n - 1, n - 1} h_{nn} - h_{n - 1, n} h_{n, n - 1} . $$ {#eq:qra-double-shift}
Both are real, whether the shifts are real or a conjugate pair.

::: proposition prop:qra-double-shift-real (Two shifts in real arithmetic)
Let $H$ be real upper Hessenberg, and let $s$ and $t$ be real. The matrix $M = H^{2} - s H + t I = (H - \sigma_1 I)(H - \sigma_2 I)$ is real, and its first column is
$$ M e_1 = \bigl( h_{11}^{2} + h_{12} h_{21} - s h_{11} + t , \; h_{21} (h_{11} + h_{22} - s) , \; h_{21} h_{32} , \; 0 , \dots , 0 \bigr)^{\mathsf T} . $$ {#eq:qra-first-column}
If neither shift is an eigenvalue of $H$, two QR steps with the shifts $\sigma_1$ and $\sigma_2$ give $Q^{\mathsf T} H Q$, where $M = Q R$ is a real QR factorization.
:::

::: proof
$M$ is real since $s$ and $t$ are. Its first column is $H (H e_1) - s H e_1 + t e_1$, with $H e_1 = (h_{11}, h_{21}, 0, \dots, 0)^{\mathsf T}$. Then $H (H e_1)$ has the entries $h_{11}^{2} + h_{12} h_{21}$, $h_{21} h_{11} + h_{22} h_{21}$ and $h_{32} h_{21}$, and zeros below. This gives @eq:qra-first-column.

Let $H - \sigma_1 I = Q_1 R_1$, $H_1 = R_1 Q_1 + \sigma_1 I = Q_1^{*} H Q_1$, and $H_1 - \sigma_2 I = Q_2 R_2$. Then
$$ Q_1 Q_2 R_2 R_1 = Q_1 (H_1 - \sigma_2 I) R_1 = (H - \sigma_2 I) Q_1 R_1 = (H - \sigma_2 I)(H - \sigma_1 I) = M . $$
So $Q_1 Q_2$ times $R_2 R_1$ is a QR factorization of $M$, which is invertible. The QR factorization of an invertible matrix is unique up to a unitary diagonal factor. So $Q = Q_1 Q_2$ equals the real $Q$ of $M$ up to a unitary diagonal factor, and exactly if $R_1$, $R_2$ and $R$ have positive diagonals. The second step gives $Q^{*} H Q$.
:::

::: lean prop:qra-double-shift-real
:::

Forming $M$ costs of order $n^{3}$ flops. The implicit Q theorem avoids it: only $Q e_1$, a multiple of $M e_1$, is needed.

::: definition def:qra-francis-step (Francis double shift step) {lean="none: a definition of an algorithm by reflections in pseudocode, and Mathlib has no Householder reflections in given coordinates"}
Let $H$ be real unreduced upper Hessenberg, and $s$ and $t$ real. A **Francis double shift step** finds a reflection $P_1$ in the coordinates $1, 2, 3$ that maps $M e_1$ of @eq:qra-first-column to a multiple of $e_1$, and forms $P_1 H P_1$. It then applies reflections $P_2, \dots, P_{n - 2}$, with $P_k$ in the coordinates $k, k + 1, k + 2$, and a reflection $P_{n - 1}$ in the coordinates $n - 1, n$. Each $P_k$ zeroes the entries of column $k - 1$ below the subdiagonal. The result is $H'' = Z^{\mathsf T} H Z$ with $Z = P_1 \cdots P_{n - 1}$.
:::

The [[francis-double-shift|Francis double shift]] step has $Z e_1 = P_1 e_1$, a multiple of $M e_1$, since $P_2, \dots, P_{n - 1}$ do not touch the first coordinate. By @thm:qra-implicit-q the step equals the two shifted steps of @prop:qra-double-shift-real up to signs, as long as the result is unreduced.

## The bulge

The similarity by $P_1$ fills the entries $(3, 1)$, $(4, 1)$ and $(4, 2)$, a triangle below the subdiagonal called the **bulge**. The reflection $P_2$ zeroes $(3, 1)$ and $(4, 1)$ from the left. From the right it fills $(5, 2)$ and $(5, 3)$, so the bulge has moved one place down and to the right.

@fig:qra-bulge shows the chase. This [[bulge-chasing|bulge chasing]] is the whole step: the shifts enter only through the first column. A reflection of order 3 changes three rows and three columns, so the step costs about $10 n^{2}$ flops, and $10 n^{2}$ more to update $Z$.

::: figure fig:qra-bulge {fig=c3-qra-bulge width=1.0}
One Francis step on a $6 \times 6$ Hessenberg matrix. After each reflection $P_1, \dots, P_4$ of order 3 the bulge (accent) sits one place lower; after $P_4$ only the entry $(6, 4)$ is left, and $P_5$ of order 2 removes it.
:::

## Deflation

As the iteration runs, subdiagonal entries become negligible, first at the bottom. We set them to zero and split the matrix.

::: proposition prop:qra-deflation (Deflation) {lean="none: the bound needs the 2-norm of a matrix with one nonzero entry and the bound of each entry by the 2-norm, and Mathlib has the matrix 2-norm only as a scoped instance without these facts"}
Let $H$ be upper Hessenberg with
$$ \lvert h_{k + 1, k} \rvert \le u \bigl( \lvert h_{kk} \rvert + \lvert h_{k + 1, k + 1} \rvert \bigr) . $$ {#eq:qra-deflation-test}
Let $\hat H$ be $H$ with $h_{k + 1, k}$ replaced by zero. Then $\hat H = H + E$ with $\lVert E \rVert_2 \le 2 u \lVert H \rVert_2$, and the eigenvalues of $\hat H$ are those of its diagonal blocks of orders $k$ and $n - k$.
:::

::: proof
$E = -h_{k + 1, k} e_{k + 1} e_k^{\mathsf T}$ has the norm $\lvert h_{k + 1, k} \rvert$, and each diagonal entry is at most $\lVert H \rVert_2$ in size. The matrix $\hat H$ is block upper triangular, so its characteristic polynomial is the product of those of the two blocks.
:::

The [[matrix-deflation|deflation]] costs a backward error of the size of one rounding. Comparing with the neighbours, and not with $\lVert H \rVert$, keeps small eigenvalues of graded matrices accurate. The programs in `examples/C3/hqr/` use $2^{-52} = 2 u$ in place of $u$ in this test, which doubles the bound on $E$. @fig:qra-deflation shows a split.

::: figure fig:qra-deflation {fig=c3-qra-deflation width=0.8}
A Hessenberg matrix of order 8 whose entry $h_{54} = 10^{-17}$ passes @eq:qra-deflation-test. Setting it to zero leaves two diagonal blocks of order 4 (light accent). Their eigenvalues agree with those of $H$ to $10^{-15}$.
:::

After a split the algorithm works on the lowest block that is not yet triangular. A block of order 1 is an eigenvalue. A block of order 2 holds a real pair or a complex pair (@sec:qra-schur).

## Exceptional shifts

The shifts can cycle. The cyclic shift matrix, with ones on the subdiagonal and in the corner $(1, n)$, has the trailing block with rows $(0, 0)$ and $(1, 0)$. So $s = t = 0$, and $M = H^{2}$ is orthogonal. The step returns $H$ itself.

If no entry has deflated after 10 or 20 steps on the current block, the **exceptional shift** breaks the cycle. With $w = \lvert h_{m, m - 1} \rvert + \lvert h_{m - 1, m - 2} \rvert$ and $h = h_{mm} + 0.75 w$, it takes
$$ s = 2 h , \qquad t = h^{2} + 0.4375 \, w^{2} , $$ {#eq:qra-exceptional}
the trace and the determinant of the matrix with rows $(h, -0.4375 w)$ and $(w, h)$. The constants come from EISPACK and rest on experience. No proof of convergence is known even with them, but failures are rare.

## The algorithm

`Francis` in `examples/C3/hqr/` follows @alg:qra-francis on the window of rows and columns $l, \dots, m$.

::: algorithm alg:qra-francis (Francis double shift QR)
1. reduce $A$ to $H = Z^{\mathsf T} A Z$ by @alg:qra-hessenberg; $m \leftarrow n$
2. while $m \ge 1$:
3. $\quad$ find the largest $l \le m$ with $l = 1$ or $h_{l, l - 1}$ negligible by @eq:qra-deflation-test, and set $h_{l, l - 1} \leftarrow 0$
4. $\quad$ if $l = m$: accept $h_{mm}$, $m \leftarrow m - 1$, and go to step 2
5. $\quad$ if $l = m - 1$: accept the $2 \times 2$ block, $m \leftarrow m - 2$, and go to step 2
6. $\quad$ take $s$ and $t$ by @eq:qra-exceptional at the 10th and 20th step on this block, and by @eq:qra-double-shift otherwise
7. $\quad$ do a Francis step on rows and columns $l, \dots, m$, applying each $P_k$ to all of $H$ and to $Z$
8. $\quad$ stop with a failure after $30 n$ steps
9. return $T = H$ and $Z$
:::

The whole algorithm costs about $10 n^{3}$ flops for the eigenvalues, and about $25 n^{3}$ with $Z$ [@golubvanloan2013, Section 7.5]. On the Laplacian of order 100 the program takes 137 steps, fewer than 1.4 for each eigenvalue.

For large matrices LAPACK chases many small bulges at once. It also uses aggressive early deflation [@bramanbyersmathias2002], which computes the Schur form of a trailing window and finds eigenvalues that can be split off before any subdiagonal entry is small. This saves most of the steps for large $n$.

::: check chk:qra-francis
1. Find $M e_1$ for the matrix with rows $(1, 2, 0)$, $(3, 4, 5)$ and $(0, 6, 7)$ with $s = t = 0$.
2. Where is the bulge of a Francis step on an $8 \times 8$ matrix after $P_3$?
3. Why does @eq:qra-deflation-test compare $h_{k + 1, k}$ with its neighbours and not with $\lVert H \rVert$?
:::
