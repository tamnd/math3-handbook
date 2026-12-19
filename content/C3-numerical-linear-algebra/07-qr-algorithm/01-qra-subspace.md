---
title: From power iteration to QR
---

The **QR algorithm** computes all the eigenvalues of a dense matrix. Every library calls it when asked for the eigenvalues of a general matrix. This section builds it from the power method of A1 and its analysis in C1.

## Power and inverse iteration

The [[power-method|power method]] of A1 (@alg:power-method) multiplies a vector by $A$ again and again and scales it. If $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$, the angle to the dominant eigenvector falls by the factor $\lvert \lambda_2 / \lambda_1 \rvert$ at each step, as C1 proved (@thm:evc-power-rate).

[[inverse-iteration|Inverse iteration]] runs the power method on $(A - \sigma I)^{-1}$. Its rate is $\lvert \lambda_j - \sigma \rvert / \lvert \lambda_k - \sigma \rvert$, where $\lambda_j$ is the eigenvalue nearest to $\sigma$ and $\lambda_k$ the next nearest (@prop:evc-inverse-rate). A shift close to an eigenvalue makes this ratio small, and a shift that improves at each step makes it tend to zero.

## Simultaneous iteration

[[simultaneous-iteration|Simultaneous iteration]] runs the power method on $p$ vectors at once (@def:evc-simultaneous). It multiplies an $n \times p$ matrix $\hat Q_{k - 1}$ with orthonormal columns by $A$ and factors the product:
$$ Z_k = A \hat Q_{k - 1} , \qquad Z_k = \hat Q_k \hat R_k . $$ {#eq:qra-simultaneous}
Since $\hat R_k$ is upper triangular, the first $j$ columns of $\hat Q_k$ span $A^{k}$ applied to the span of the first $j$ columns of $\hat Q_0$. The QR factorization changes the basis but not this subspace. So each leading block of columns runs the power method on a subspace.

Order the eigenvalues by size, $\lvert \lambda_1 \rvert \ge \lvert \lambda_2 \rvert \ge \dots \ge \lvert \lambda_n \rvert$. If $\lvert \lambda_j \rvert > \lvert \lambda_{j + 1} \rvert$, the span of the first $j$ columns converges to the invariant subspace of $\lambda_1, \dots, \lambda_j$. Its angle falls by the factor $\lvert \lambda_{j + 1} / \lambda_j \rvert$ per step [@golubvanloan2013, Section 7.3]. The rate belongs to the subspace, not to one vector.

@fig:qra-subspace shows the two speeds. The plane of $q_1$ and $q_2$ reaches the plane of $e_1$ and $e_2$ at the rate $\lambda_3 / \lambda_2 = 0.25$. Inside that plane $q_1$ turns toward $e_1$ at the rate $\lambda_2 / \lambda_1 = 2/3$, as in the power method.

::: figure fig:qra-subspace {fig=c3-qra-subspace width=0.9}
Simultaneous iteration with $A = \operatorname{diag}(3, 2, 0.5)$ and two start vectors (grey). The dotted paths follow the tips for $k = 1, 2, 3$. Their plane approaches the plane of $e_1$ and $e_2$ (grey square). The sine of the angle between the planes is 0.817, 0.329, 0.086 and 0.022, falling by the factor $0.5 / 2 = 0.25$. The first vector turns toward $e_1$ at the slower rate $2 / 3$.
:::

## The QR algorithm

Take $p = n$ and $\hat Q_0 = I$. The QR algorithm sets $A_0 = A$ and, for $k = 1, 2, \dots$,
$$ A_{k - 1} = Q_k R_k , \qquad A_k = R_k Q_k . $$ {#eq:qra-unshifted}
Since $R_k = Q_k^{\mathsf T} A_{k - 1}$, each $A_k = Q_k^{\mathsf T} A_{k - 1} Q_k$ is orthogonally similar to $A$. For invertible $A$, with each $R_k$ taken with positive diagonal, C1 proved that $A^{k} = \bar Q_k \bar R_k$ and $A_k = \bar Q_k^{\mathsf T} A \bar Q_k$, where $\bar Q_k = Q_1 \cdots Q_k$ (@thm:evc-qr-simultaneous). So $\bar Q_k$ is the matrix $\hat Q_k$ of simultaneous iteration, and $A_k$ is $A$ written in its columns.

Let the first $j$ columns of $\bar Q_k$ be close to an invariant subspace. Then $A$ maps them nearly into their own span, and the block of $A_k$ in rows $j + 1, \dots, n$ and columns $1, \dots, j$ is small. When the moduli of the eigenvalues are distinct, every such block tends to zero. Then $A_k$ tends to an upper triangular matrix with the eigenvalues on its diagonal, a Schur form of $A$.

The same factorization runs inverse iteration. From $A^{k} = \bar Q_k \bar R_k$ we get $(A^{\mathsf T})^{-k} = \bar Q_k \bar R_k^{-\mathsf T}$. The matrix $\bar R_k^{-\mathsf T}$ is lower triangular, so the last column of $\bar Q_k$ is a multiple of $(A^{\mathsf T})^{-k} e_n$. The last row of $A_k$ thus comes from inverse iteration with $A^{\mathsf T}$, and its entries before the diagonal fall at the rate $\lvert \lambda_n / \lambda_{n - 1} \rvert$.

## Shifts

The rates $\lvert \lambda_{j + 1} / \lambda_j \rvert$ may be close to 1. A shifted step with the shift $s_k$ factors $A_{k - 1} - s_k I = Q_k R_k$ and sets
$$ A_k = R_k Q_k + s_k I = Q_k^{\mathsf T} A_{k - 1} Q_k . $$ {#eq:qra-shifted}
Applied to $A - s I$, the argument above makes the last row run inverse iteration with the shift $s$. The entry $a_{n, n - 1}$ then falls by the factor $\lvert \lambda_n - s \rvert / \lvert \lambda_{n - 1} - s \rvert$, where $\lambda_n$ is now the eigenvalue nearest to $s$.

@fig:qra-opening shows the effect on the discrete Laplacian of order 6. It has 2 on the diagonal, $-1$ beside it, and the eigenvalues $2 - 2 \cos(j \pi / 7)$. Without a shift $\lvert a_{65} \rvert$ falls by the ratio $0.198 / 0.753 = 0.263$ of the two smallest eigenvalues. It reaches $1.1 \cdot 10^{-7}$ after 12 steps.

The Rayleigh shift $s = a_{66}$ is the Rayleigh quotient of $e_6$. Here it fails: the shift stays at 2, the centre of the spectrum, and $\lvert a_{65} \rvert$ stalls at 0.45. The Wilkinson shift gives 0.50, $2.6 \cdot 10^{-2}$, $3.7 \cdot 10^{-6}$ and $4.6 \cdot 10^{-17}$ in four steps. Four steps of a well chosen shift beat twelve steps without one.

These are the three ideas of the chapter. The step is cheap on a Hessenberg matrix (@sec:qra-hessenberg, @sec:qra-step). The shift makes it converge fast (@sec:qra-shifts). Two shifts at once keep a real matrix real (@sec:qra-francis). The last two sections read the eigenvalues and eigenvectors off the result and treat the symmetric case.

::: check chk:qra-subspace
1. Run the QR algorithm without a shift on $\operatorname{diag}(3, 2, 0.5)$ plus small off-diagonal entries. By what factor per step does the entry $(3, 2)$ fall, and the entry $(2, 1)$?
2. Why is $A_k$ of @eq:qra-shifted similar to $A$, and which orthogonal matrix relates $A_k$ to $A$?
3. Check that $(2 - 2 \cos(\pi / 7)) / (2 - 2 \cos(2 \pi / 7)) = 0.263$.
:::
