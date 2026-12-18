---
title: Three ways to compute QR
---

Let $A$ be an $m \times n$ matrix with $m \ge n$ and independent columns. A QR factorization writes $A = QR$ with $Q$ of size $m \times n$ with orthonormal columns and $R$ upper triangular. In exact arithmetic it is unique once the diagonal of $R$ is positive (@thm:qr). On a computer each method returns a $\hat{Q}$ and an $\hat{R}$ with rounding errors, and two questions arise. Is $\hat{Q} \hat{R}$ close to $A$? Are the columns of $\hat{Q}$ close to orthonormal? The second question is measured by the **loss of orthogonality** $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2$. It is 0 when the columns are orthonormal.

## The experiment

The function `WithCond` of the package `qr` builds $A = U \Sigma V^{\mathsf T}$ with random $U$ and $V$ with orthonormal columns. The diagonal of $\Sigma$ runs from 1 down to $1/\kappa$, evenly on a scale of powers of ten, so $\kappa_2(A) = \kappa$. The test `TestOpening` takes $m = 60$, $n = 12$ and $\kappa = 10^{6}$. It factors $A$ by four methods and prints the loss of orthogonality of each:

| Method | $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2$ | Prediction |
| --- | --- | --- |
| classical Gram-Schmidt | $1.0 \cdot 10^{-5}$ | $u \kappa^{2} = 1.1 \cdot 10^{-4}$ |
| modified Gram-Schmidt | $7.8 \cdot 10^{-11}$ | $u \kappa = 1.1 \cdot 10^{-10}$ |
| classical Gram-Schmidt run twice | $7.9 \cdot 10^{-16}$ | $u = 1.1 \cdot 10^{-16}$ |
| Householder QR | $9.5 \cdot 10^{-16}$ | $u = 1.1 \cdot 10^{-16}$ |

Here $u = 2^{-53}$ is the unit roundoff of double precision. The predictions are orders of magnitude, not bounds. The bounds have constants that depend on $m$ and $n$, and the computed values sit below the bounds by factors of 1 to 100. The pattern is the content of the chapter. The loss of classical Gram-Schmidt grows as the square of the condition number, that of modified Gram-Schmidt as the condition number, and the other two methods are orthogonal to working precision whatever the condition number.

## The two Gram-Schmidt methods

Both Gram-Schmidt methods make column $j$ of $A$ orthogonal to the columns $q_1, \dots, q_{j - 1}$ found before, and then scale it to length 1. They differ in one place. **Classical Gram-Schmidt** computes all the coefficients $r_{ij} = q_i^{\mathsf T} a_j$ from the original column $a_j$. **Modified Gram-Schmidt** subtracts the part along $q_1$ first, and computes the next coefficient from the column as updated so far:
$$ w \leftarrow a_j , \qquad r_{ij} \leftarrow q_i^{\mathsf T} w , \qquad w \leftarrow w - r_{ij} q_i \qquad (i = 1, \dots, j - 1) . $$
In exact arithmetic $q_i^{\mathsf T} w = q_i^{\mathsf T} a_j$, because the parts removed before are orthogonal to $q_i$. So the two methods give the same $Q$ and $R$ (@exr:qrl-cgs-mgs-same). In floating point the updated $w$ has lost the parts along $q_1, \dots, q_{i - 1}$, including most of their rounding errors, and this is what saves modified Gram-Schmidt a factor $\kappa$. @sec:qrl-gram-schmidt makes this precise.

## Where the loss comes from

Take the columns $a_1 = (1, 0)$ and $a_2 = (1, \varepsilon)$ with a small $\varepsilon > 0$. The angle between them is about $\varepsilon$, and the condition number of $A = [a_1 \; a_2]$ is about $2/\varepsilon$. Gram-Schmidt computes $w = a_2 - (q_1^{\mathsf T} a_2) q_1 = (0, \varepsilon)$, and this subtraction of two nearly equal vectors is exact here. In general the rounding error of the subtraction is of the size $u \lVert a_2 \rVert$, and the result has length about $\varepsilon \lVert a_2 \rVert$. After scaling, $q_2$ has an error of relative size $u/\varepsilon$ in a direction that is not controlled, and its component along $q_1$ is of that size. So the loss of orthogonality of a single step is of the order $u \kappa$. Classical Gram-Schmidt lets such errors interact over the steps and pays $u \kappa^{2}$. Householder QR never subtracts nearly equal vectors to form $Q$. Its $Q$ is a product of reflections, each orthogonal to working precision.

Classical Gram-Schmidt is still in use, because it computes all the coefficients of column $j$ by one product $Q^{\mathsf T} a_j$. That is one call of level 2 BLAS, and on a parallel computer one global reduction instead of $j - 1$. Run twice on each column, it is as accurate as Householder QR in this experiment, at twice the cost. Krylov methods such as the Arnoldi method of Chapter 10 often use it in that form.

::: check chk:qrl-opening
1. Why is $\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2 = 0$ exactly when the columns of $\hat{Q}$ are orthonormal?
2. In the table, by what factor does the loss of modified Gram-Schmidt exceed that of Householder QR, and how does this compare with $\kappa$?
3. In exact arithmetic, why does $q_i^{\mathsf T} w = q_i^{\mathsf T} a_j$ hold in modified Gram-Schmidt?
:::
