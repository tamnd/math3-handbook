---
title: A matrix whose eigenvalues move far
---

Let $J$ be the Jordan block of order 16 with the eigenvalue 0, and let $E$ have the single entry $10^{-16}$ in the corner $(16, 1)$, about one unit roundoff ($u = 2^{-53} \approx 1.1 \cdot 10^{-16}$). Expanding along the first column,
$$ \det(z I - J - E) = z^{16} - 10^{-16} . $$ {#eq:ept-corner}
Its roots are the 16 points $0.1 \, e^{2 \pi i k / 16}$ of @fig:ept-opening. A change of $10^{-16}$ has moved the eigenvalue by $0.1$.

C1 proved that every eigenvalue $\mu$ of $J_n(\lambda) + E$ satisfies $\lvert \mu - \lambda \rvert \le (n \lVert E \rVert_2)^{1/n}$ when $\lVert E \rVert_2 \le 1/n$ (@prop:evc-jordan-perturbation). Here the bound is $(1.6 \cdot 10^{-15})^{1/16} = 0.119$. An eigenvalue with one Jordan block of size $n$ moves like the $n$-th root of the perturbation, so its condition number is infinite.

## The same change in a symmetric matrix

Let $T$ be the symmetric tridiagonal matrix of order 16 with 2 on the diagonal and $-1$ beside it, and add the same corner entry. By the Bauer-Fike theorem (@prop:man-bauer-fike) the eigenvalues move by at most $10^{-16}$. The computed eigenvalues of $T + E$ and $T$ agree to $10^{-14}$, the level of rounding.

The difference lies in the eigenvectors: $T$ has an orthonormal basis of them, and $J$ has only one eigenvector, up to scaling.

## What a computed eigenvalue means

The QR algorithm of C1 computes the exact eigenvalues of some $A + E$ with $\lVert E \rVert_2$ a modest multiple of $u \lVert A \rVert_2$. So the question is: for which $z$ is there an $E$ of that size with $z$ an eigenvalue of $A + E$?

For the Jordan block the answer is the disc of radius about 0.1. At $z = 0.1$ the smallest singular value of $z I - J$ is $0.99 \cdot 10^{-16}$. Any point of the disc is as good an answer as 0, because the data do not determine the eigenvalue more closely.

@sec:ept-left-right and @sec:ept-normality measure the sensitivity of eigenvalues, @sec:ept-hermitian and @sec:ept-subspaces treat Hermitian matrices, @sec:ept-pseudospectra draws discs like this one, and @sec:ept-field turns to $\lVert A^k \rVert$ and $\lVert e^{tA} \rVert$.

::: check chk:ept-opening
1. Find the eigenvalues of $J_n + \varepsilon e_n e_1^{\mathsf T}$ for $n = 8$ and $\varepsilon = 10^{-16}$. What is their modulus?
2. Why does the Bauer-Fike theorem give the bound $\lVert E \rVert_2$ for the matrix $T$?
3. A program returns the eigenvalue $0.05$ for a matrix within $10^{-16}$ of $J_{16}$. Can you say that the program is wrong?
:::
