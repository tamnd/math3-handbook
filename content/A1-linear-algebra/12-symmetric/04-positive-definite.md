---
title: Positive definite matrices
---

The bowl of @fig:quadratic-surfaces rises in every direction from its lowest point at $\mathbf{0}$. Its energy is positive at every point other than $\mathbf{0}$. Such matrices come up whenever a problem asks for a minimum.

::: definition def:positive-definite (Positive definite matrix)
A symmetric matrix $A$ is **positive definite** when $\mathbf{x}^{\mathsf T}A\mathbf{x} > 0$ for every vector $\mathbf{x} \neq \mathbf{0}$.
:::

::: lean def:positive-definite
:::

::: definition def:positive-semidefinite (Positive semidefinite matrix)
A symmetric matrix $A$ is **positive semidefinite** when $\mathbf{x}^{\mathsf T}A\mathbf{x} \ge 0$ for every vector $\mathbf{x}$.
:::

::: lean def:positive-semidefinite
:::

The words negative definite and negative semidefinite mean the same with the inequalities reversed, that is, $-A$ is positive definite or semidefinite. A symmetric matrix whose energy takes both signs is [indefinite]{.idx}. For example, $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ is positive definite: $2x^2 + 2xy + 2y^2 = x^2 + y^2 + (x + y)^2$ is positive unless $x = y = 0$. The matrix $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ is positive semidefinite but not definite, since $(x + y)^2$ is 0 at $(1, -1)$. The matrix $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ is indefinite: its energy is 6 at $(1, 1)$ and $-2$ at $(1, -1)$. Positive entries do not make a matrix positive definite.

## Five tests

The definition asks about infinitely many vectors $\mathbf{x}$. The next theorem replaces it by tests with a finite amount of work. For a matrix $A$ of size $n$, let $A_k$ be its upper left $k \times k$ corner, the matrix of the first $k$ rows and columns. The determinants $\det A_1, \dots, \det A_n$ are the [leading principal minors]{.idx} of $A$.

::: theorem thm:positive-definite-tests (Tests for a positive definite matrix)
For a real symmetric $n \times n$ matrix $A$ the following are equivalent.

1. Energy: $\mathbf{x}^{\mathsf T}A\mathbf{x} > 0$ for every $\mathbf{x} \neq \mathbf{0}$.
2. Eigenvalues: all the eigenvalues of $A$ are positive.
3. Factors: $A = R^{\mathsf T}R$ for some matrix $R$, possibly rectangular, with independent columns.
4. Minors: $\det A_k > 0$ for $k = 1, \dots, n$.
5. Pivots: elimination without row exchanges reaches $n$ pivots, and all of them are positive.
:::

::: proof
We prove $1 \Rightarrow 2 \Rightarrow 3 \Rightarrow 1$, and then $1 \Rightarrow 4 \Rightarrow 5 \Rightarrow 1$.

$1 \Rightarrow 2$. Let $A\mathbf{q} = \lambda\mathbf{q}$ with a real unit vector $\mathbf{q}$ (@thm:symmetric-real-eigenvalues). Then $0 < \mathbf{q}^{\mathsf T}A\mathbf{q} = \lambda\, \mathbf{q}^{\mathsf T}\mathbf{q} = \lambda$.

$2 \Rightarrow 3$. Let $A = Q\Lambda Q^{\mathsf T}$, and let $\sqrt\Lambda$ be the diagonal matrix with the entries $\sqrt{\lambda_k}$, which exist since $\lambda_k > 0$. Put $R = \sqrt\Lambda\, Q^{\mathsf T}$. Then $R^{\mathsf T}R = Q\sqrt\Lambda\sqrt\Lambda Q^{\mathsf T} = A$. The matrix $R$ is a product of two invertible matrices, so its columns are independent.

$3 \Rightarrow 1$. By @eq:transpose-dot, $\mathbf{x}^{\mathsf T}R^{\mathsf T}R\mathbf{x} = (R\mathbf{x}) \cdot (R\mathbf{x}) = \|R\mathbf{x}\|^2$. For $\mathbf{x} \neq \mathbf{0}$ the vector $R\mathbf{x}$ is a combination of the independent columns of $R$ with coefficients not all zero, so $R\mathbf{x} \neq \mathbf{0}$ and $\|R\mathbf{x}\|^2 > 0$.

$1 \Rightarrow 4$. Let $\mathbf{z} \in \mathbb{R}^k$ be nonzero, and let $\mathbf{x} \in \mathbb{R}^n$ be $\mathbf{z}$ followed by $n - k$ zeros. Then $\mathbf{z}^{\mathsf T}A_k\mathbf{z} = \mathbf{x}^{\mathsf T}A\mathbf{x} > 0$. So $A_k$ satisfies test 1, and so test 2: its eigenvalues are positive. With its own spectral decomposition $A_k = Q\Lambda Q^{\mathsf T}$, the product rule gives $\det A_k = \det\Lambda$, the product of the eigenvalues of $A_k$, which is positive.

$4 \Rightarrow 5$. Suppose that elimination without exchanges has found the pivots $d_1, \dots, d_{k-1}$, all nonzero. These steps used only multiples of rows $1, \dots, k - 1$ added to lower rows, so the first $k$ rows and columns of the current matrix are what the same steps produce from $A_k$. That $k \times k$ corner is upper triangular, with diagonal $d_1, \dots, d_k$, and adding multiples of rows does not change determinants (@thm:det-elimination). So $\det A_k = d_1d_2\cdots d_k$, and
$$ d_k = \frac{\det A_k}{\det A_{k-1}} , $$ {#eq:pivot-minors}
with $\det A_0 = 1$. If all $\det A_k > 0$, each $d_k$ is positive, and by induction on $k$ elimination never needs an exchange.

$5 \Rightarrow 1$. Elimination without exchanges gives $A = LU$ with $L$ lower triangular with ones on its diagonal and $U$ upper triangular with the pivots $d_k$ on its diagonal (@thm:lu). Let $D$ be the diagonal matrix of the pivots and $U = DM$, where $M$ is upper triangular with ones on its diagonal. Then $A = LDM$ and, since $A = A^{\mathsf T}$, also $A = M^{\mathsf T}DL^{\mathsf T}$. From $LDM = M^{\mathsf T}DL^{\mathsf T}$ we get $(M^{\mathsf T})^{-1}LD = DL^{\mathsf T}M^{-1}$. The left side is lower triangular and the right side is upper triangular, so both are diagonal. The diagonal of the left side is $D$, so $(M^{\mathsf T})^{-1}LD = D$, which gives $L = M^{\mathsf T}$ because $D$ is invertible. So
$$ A = LDL^{\mathsf T} , \qquad \mathbf{x}^{\mathsf T}A\mathbf{x} = (L^{\mathsf T}\mathbf{x})^{\mathsf T}D(L^{\mathsf T}\mathbf{x}) = \sum_{k=1}^n d_k\, (L^{\mathsf T}\mathbf{x})_k^2 . $$ {#eq:ldlt}
For $\mathbf{x} \neq \mathbf{0}$ the vector $L^{\mathsf T}\mathbf{x}$ is not zero, since $L^{\mathsf T}$ is invertible, and every $d_k > 0$. So the sum is positive.
:::

::: lean thm:positive-definite-tests
:::

The factorization @eq:ldlt is worth keeping. For a symmetric matrix that needs no row exchanges, the multipliers of elimination already give the upper factor: $U = DL^{\mathsf T}$. Formula @eq:ldlt also writes the energy as a sum of squares with the pivots as coefficients, and this is what [completing the square]{.idx} does by hand. For example, $2x^2 + 2xy + 2y^2 = 2(x + \tfrac12 y)^2 + \tfrac32 y^2$ has the pivots 2 and $\tfrac32$ and the multiplier $\tfrac12$.

::: example ex:sym-second-difference (The second difference matrix)
The matrix $K = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$ of @eq:det-second-difference passes all five tests.

1. Energy: $\mathbf{x}^{\mathsf T}K\mathbf{x} = 2x_1^2 + 2x_2^2 + 2x_3^2 - 2x_1x_2 - 2x_2x_3 = x_1^2 + (x_2 - x_1)^2 + (x_3 - x_2)^2 + x_3^2$. This is 0 only when $x_1 = 0$, $x_2 = x_1$, $x_3 = x_2$, that is, for $\mathbf{x} = \mathbf{0}$.
2. Eigenvalues: $2 - \sqrt2$, $2$ and $2 + \sqrt2$, with the eigenvectors $(1, \sqrt2, 1)$, $(1, 0, -1)$ and $(1, -\sqrt2, 1)$.
3. Factors: the sum of squares in test 1 is $\|R\mathbf{x}\|^2$ for the $4 \times 3$ difference matrix $R$ with the rows $(1, 0, 0)$, $(-1, 1, 0)$, $(0, -1, 1)$ and $(0, 0, -1)$. Its columns are independent, and $R^{\mathsf T}R = K$.
4. Minors: $\det K_1 = 2$, $\det K_2 = 3$, $\det K_3 = 4$.
5. Pivots: $2$, $\tfrac32$, $\tfrac43$, the quotients $\tfrac21$, $\tfrac32$, $\tfrac43$ of @eq:pivot-minors.
:::

Which test should you use? For a $2 \times 2$ matrix $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ the minors are fastest: $a > 0$ and $ac - b^2 > 0$. For a large matrix, test 5 in the form of the Cholesky factorization of @sec:cholesky is the method that programs use, at a cost of about $n^3/3$ operations. Test 3 is the one for proofs: a matrix of the form $R^{\mathsf T}R$, such as the matrix $A^{\mathsf T}A$ of @ex:gram, is positive semidefinite, and positive definite when the columns of $R$ are independent (@exr:sym-ata). Test 1 is the definition, and it is useful to show that a sum of positive definite matrices is positive definite (@exr:sym-sum-pd).

For a semidefinite matrix, tests 1, 2 and 3 hold with "$\ge 0$" in place of "$> 0$" and with any $R$ in test 3, by the same proofs. Test 4 does not carry over: the matrix $\begin{bmatrix} 0 & 0 \\ 0 & -1 \end{bmatrix}$ has the leading minors 0 and 0, and its energy $-y^2$ is negative. @exr:sym-sylvester-semidefinite gives the right test.

::: pitfall pit:sym-minors-negative
For a negative definite matrix the leading minors are not all negative. They alternate in sign: $\det A_k$ has the sign of $(-1)^k$, since $\det(-B_k) = (-1)^k\det B_k$ for the positive definite $B = -A$. For example $-I$ of size 2 has the minors $-1$ and $1$.
:::

## The bowl

A positive definite matrix gives a minimum problem with exactly one solution. Let $A$ be positive definite, and let
$$ f(\mathbf{x}) = \tfrac12\mathbf{x}^{\mathsf T}A\mathbf{x} - \mathbf{b}^{\mathsf T}\mathbf{x} . $$
Then $A$ is invertible (its eigenvalues are not zero), and with $\mathbf{x}^* = A^{-1}\mathbf{b}$ a short computation with $A^{\mathsf T} = A$ gives
$$ f(\mathbf{x}) - f(\mathbf{x}^*) = \tfrac12(\mathbf{x} - \mathbf{x}^*)^{\mathsf T}A(\mathbf{x} - \mathbf{x}^*) . $$
The right side is positive unless $\mathbf{x} = \mathbf{x}^*$. So the solution of $A\mathbf{x} = \mathbf{b}$ is the lowest point of a bowl, and the level curves of $f$ are the ellipses of @cor:principal-axes moved to the centre $\mathbf{x}^*$. For a function of several variables, the matrix of the second derivatives at a point where the first derivatives vanish plays the part of $A$. When it is positive definite, the point is a local minimum. This is the second derivative test of calculus in several variables.

The shape of the bowl matters when a program looks for its lowest point step by step. The method of [steepest descent]{.idx} goes from $\mathbf{x}$ in the direction in which $f$ falls fastest, the direction of $\mathbf{b} - A\mathbf{x}$, as far as $f$ keeps falling. Each step ends where the line touches a level curve, so the next step is at a right angle to it. @fig:energy-bowl shows the result. When $\lambda_{\max}/\lambda_{\min}$ is close to 1, the level curves are nearly circles and a few steps reach the bottom. When the ratio is large, the bowl is a long valley and the steps zigzag across it. Chapter 13 gives this ratio a name: the condition number.

::: figure fig:energy-bowl {fig=a1-energy-bowl width=0.95}
Steepest descent on $f(\mathbf{x}) = \tfrac12\mathbf{x}^{\mathsf T}A\mathbf{x}$ from $(10, 1)$, with the level curves through the first points. (a) $A = \operatorname{diag}(1, 2)$: $f$ falls below $10^{-6}$ of its first value after 4 steps. (b) $A = \operatorname{diag}(1, 10)$: the steps zigzag down a long valley and need 35 steps.
:::

::: check chk:sym-tests
1. For which numbers $b$ is $\begin{bmatrix} 4 & b \\ b & 9 \end{bmatrix}$ positive definite?
2. Find the pivots of $\begin{bmatrix} 1 & 2 & 0 \\ 2 & 5 & 3 \\ 0 & 3 & 10 \end{bmatrix}$ and decide whether it is positive definite. Write its energy as a sum of squares.
3. Is $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ positive definite, semidefinite or indefinite? Give a vector with energy 0.
:::
