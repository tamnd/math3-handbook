---
title: The SVD under perturbation
---

Let $A$ be a real $m \times n$ matrix with $m \ge n$ and singular values $\sigma_1 \ge \dots \ge \sigma_n \ge 0$, and write $\sigma_i(A)$ when the matrix matters. The SVD exists (@thm:svd), with $A v_i = \sigma_i u_i$ and $A^{\mathsf T} u_i = \sigma_i v_i$. The norms are $\lVert A \rVert_2 = \sigma_1$ and $\lVert A \rVert_F^{2} = \sum \sigma_i^{2}$ (@thm:norm-sigma). The truncated sum $A_k$ is the best approximation of rank $k$ (@thm:eckart-young). Weyl's inequality @lem:weyl-singular bounds $\sigma_{i + j - 1}(X + Y)$ by $\sigma_i(X) + \sigma_j(Y)$.

## A symmetric matrix with the singular values as eigenvalues

::: proposition prop:svdc-jordan-wielandt (Jordan-Wielandt matrix)
The symmetric matrix of order $m + n$
$$ J(A) = \begin{pmatrix} 0 & A \\ A^{\mathsf T} & 0 \end{pmatrix} $$ {#eq:svdc-jw}
has the eigenvalues $\pm \sigma_1, \dots, \pm \sigma_n$ and $m - n$ zeros. The eigenvectors for $\pm \sigma_i$ are $(u_i, \pm v_i)/\sqrt{2}$, and those for the zeros are $(u_j, 0)$ for $j > n$, with $u_j$ from the full SVD.
:::

::: lean prop:svdc-jordan-wielandt
:::

The proof multiplies out (@exr:svdc-jordan-wielandt). The proposition turns questions about singular values into questions about eigenvalues of symmetric matrices, where A2 and C1 have answers.

## Singular values are well conditioned

::: theorem thm:svdc-perturbation (Perturbation of singular values) {lean="none: Mathlib has no singular values of a rectangular matrix in decreasing order, and the proof uses the minimax characterization, which Mathlib does not have"}
Let $A$ and $E$ be real $m \times n$ matrices. For $i = 1, \dots, \min(m, n)$,
$$ \lvert \sigma_i(A + E) - \sigma_i(A) \rvert \le \lVert E \rVert_2 . $$ {#eq:svdc-weyl}
:::

::: proof
Let $m \ge n$; otherwise transpose. The map $J$ of @eq:svdc-jw is linear, so $J(A + E) = J(A) + J(E)$. By @prop:svdc-jordan-wielandt the eigenvalues of $J(A)$ in decreasing order start with $\sigma_1(A) \ge \dots \ge \sigma_n(A) \ge 0$, and all the others are at most 0. So the $i$-th largest eigenvalue of $J(A)$ is $\sigma_i(A)$ for $i \le n$, and the same holds for $A + E$. Also $\lVert J(E) \rVert_2 = \sigma_1(E) = \lVert E \rVert_2$, since the eigenvalues of $J(E)$ are $\pm \sigma_i(E)$ and zeros. Weyl's theorem (@cor:man-weyl) for the symmetric matrices $J(A)$ and $J(E)$ gives the claim.
:::

The bound is absolute: it allows every singular value to move by the same amount. Large singular values are determined to high relative accuracy, and a singular value below $\lVert E \rVert_2$ may be zero. A backward stable SVD computes the exact SVD of $A + E$ with $\lVert E \rVert_2$ a modest multiple of $u \lVert A \rVert_2$. So it finds each $\sigma_i$ with an error of about $u \sigma_1$, and this is the level where the values in @fig:svdc-opening flatten out.

@fig:svdc-perturbation shows a typical case: the bound holds with room to spare.

::: figure fig:svdc-perturbation {fig=c3-svdc-perturbation width=0.9}
The singular values of an $8 \times 6$ matrix $A$ with $\sigma(A) = (4, 3.2, 3, 1.5, 0.8, 0.3)$ (black dots) and of $A + E$ with a random $E$ of norm $\lVert E \rVert_2 = 0.25$ (accent dots). Each $\sigma_i(A + E)$ lies in the interval $\sigma_i(A) \pm 0.25$ (grey) of @thm:svdc-perturbation. The largest change is 0.095.
:::

For many purposes a bound on all the changes together is better. Recall that a norm is [[unitarily-invariant-norm|unitarily invariant]] when $\lVert Q A Z \rVert = \lVert A \rVert$ for all orthogonal $Q$ and $Z$.

::: theorem thm:svdc-mirsky (Mirsky) {lean="none: the statement is for every unitarily invariant norm and rests on symmetric gauge functions, and Mathlib has neither these nor ordered singular values"}
Let $\Sigma(A)$ be the $m \times n$ matrix with $\sigma_1(A), \dots, \sigma_p(A)$ on the diagonal, $p = \min(m, n)$. For every unitarily invariant norm, $\lVert \Sigma(A + E) - \Sigma(A) \rVert \le \lVert E \rVert$. In the Frobenius norm,
$$ \sum_{i = 1}^{p} \bigl( \sigma_i(A + E) - \sigma_i(A) \bigr)^{2} \le \lVert E \rVert_F^{2} . $$ {#eq:svdc-mirsky}
:::

Mirsky proved it in 1960 [@mirsky1960]. Chapter 6 derives the Frobenius case from the Hoffman-Wielandt theorem for symmetric matrices, applied to @eq:svdc-jw. In @fig:svdc-perturbation the left side of @eq:svdc-mirsky is below $0.16^{2}$, while $\lVert E \rVert_F \approx 0.40$.

## Singular vectors depend on the gap

In @fig:svdc-perturbation the values $\sigma_2 = 3.2$ and $\sigma_3 = 3$ are only 0.2 apart, less than $\lVert E \rVert_2$. The vectors $v_2$ and $v_3$ of $A + E$ make angles of 16 to 18 degrees with those of $A$, while the other $v_i$ turn by less than 6 degrees. What the perturbation keeps is the plane of $v_2$ and $v_3$: the span of $v_1, v_2, v_3$ turns by only 2.5 degrees.

Wedin's theorem [@wedin1972] makes this precise. Let $V_k$ and $\tilde V_k$ hold the first $k$ right singular vectors of $A$ and of $A + E$, and $U_k$, $\tilde U_k$ the left ones. If $\delta = \sigma_k(A + E) - \sigma_{k + 1}(A) > 0$, then the sines of the angles between the spans of $V_k$ and $\tilde V_k$, and of $U_k$ and $\tilde U_k$, are at most $\lVert E \rVert_2 / \delta$. For $k = 3$ in the figure the bound is $0.25 / (\sigma_3(A + E) - 1.5) = 0.25 / 1.496 < 0.17$. A single $v_i$ is as well determined as the gap around $\sigma_i$ allows, and a cluster of close values determines only its subspace.

::: check chk:svdc-perturbation
1. A matrix has $\sigma_n = 10^{-10}$, and a backward stable program computes its SVD with $\lVert E \rVert_2 \le 10^{-15}$. How many correct digits does the computed $\sigma_n$ have, at least?
2. What are the eigenvalues of $J(A)$ for $A = \begin{pmatrix} 3 & 0 \\ 4 & 5 \end{pmatrix}$?
3. Why can $v_2$ turn by a large angle while $\sigma_2$ hardly moves?
:::
