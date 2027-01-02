---
title: Block matrices
---

Split a Hermitian matrix into blocks,
$$ M = \begin{pmatrix} A & B \\ B^* & C \end{pmatrix} , \qquad A \in H_p , \quad C \in H_q , \quad B \in M_{p, q} . $$ {#eq:psdm-block}
When is $M$ positive semidefinite? The corners $A$ and $C$ must be positive semidefinite by @lem:psdm-basics, but this is not enough: the block $B$ must be small compared with $A$ and $C$. This section makes "small" exact.

## The Schur complement

Let $A$ be invertible. The matrix
$$ S = C - B^*A^{-1}B $$ {#eq:psdm-schur-complement}
is called the Schur complement of $A$ in $M$. Put
$$ L = \begin{pmatrix} I & A^{-1}B \\ 0 & I \end{pmatrix} , \qquad \text{then} \qquad M = L^* \begin{pmatrix} A & 0 \\ 0 & S \end{pmatrix} L . $$ {#eq:psdm-factor}
To check this, multiply in two steps. Since $A \cdot A^{-1}B = B$, the first product is
$$ \begin{pmatrix} A & 0 \\ 0 & S \end{pmatrix} L = \begin{pmatrix} A & B \\ 0 & S \end{pmatrix} . $$
The matrix $L^*$ has the blocks $I$, $0$, $B^*A^{-1}$ and $I$, and
$$ L^* \begin{pmatrix} A & B \\ 0 & S \end{pmatrix} = \begin{pmatrix} A & B \\ B^* & B^*A^{-1}B + S \end{pmatrix} = M . $$
The matrix $L$ is invertible with determinant $1$. So @lem:inv-block-det gives $\det M = \det A \det S$. By Sylvester's law of inertia (@thm:form-hermitian-inertia), $M$ has as many positive eigenvalues as $A$ and $S$ together, and the same holds for the negative eigenvalues. The factorization also completes a square. For $x \in \mathbb{C}^p$ and $y \in \mathbb{C}^q$,
$$ \begin{pmatrix} x \\ y \end{pmatrix}^* M \begin{pmatrix} x \\ y \end{pmatrix} = (x + A^{-1}By)^*A(x + A^{-1}By) + y^*Sy . $$ {#eq:psdm-complete-square}
For $A \succ 0$ the first term is at least $0$, and it is $0$ for $x = -A^{-1}By$. So $y^*Sy$ is the least value of the form of $M$ on the vectors with the second part $y$.

::: example ex:psdm-elimination (A Schur complement by elimination)
Let
$$ M = \begin{pmatrix} 4 & 2 & -2 \\ 2 & 5 & 1 \\ -2 & 1 & 3 \end{pmatrix} , \qquad A = (4) , \quad B = (2 \;\; -2) . $$
Then $B^*A^{-1}B = \frac14\begin{pmatrix} 4 & -4 \\ -4 & 4 \end{pmatrix}$, and
$$ S = \begin{pmatrix} 5 & 1 \\ 1 & 3 \end{pmatrix} - \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} 4 & 2 \\ 2 & 2 \end{pmatrix} . $$
This is the matrix that remains in the rows $2$ and $3$ after the first step of Gaussian elimination. We subtract $\frac12$ of row $1$ from row $2$ and add $\frac12$ of row $1$ to row $3$. The Schur complement of the entry $4$ in $S$ is $2 - 2 \cdot 2/4 = 1$. So the pivots of the elimination are $4$, $4$ and $1$. They are positive, and @thm:psdm-block below, used twice, shows $M \succ 0$. Also $\det M = 4 \det S = 4 \cdot 4 = 16$, and the Cholesky factor of @thm:cholesky has the diagonal entries $\sqrt 4$, $\sqrt 4$ and $\sqrt 1$. @fig:psdm-schur shows the blocks.
:::

::: figure fig:psdm-schur {fig=a17-psdm-schur width=0.9}
The matrix $M$ of @ex:psdm-elimination with the corner $A = (4)$, the block $B$ and the corner $C$. One step of elimination replaces $C$ by the Schur complement $S = C - B^*A^{-1}B$. The pivots on the diagonal are $4$, $4$ and $1$.
:::

## The block theorem

::: theorem thm:psdm-block (Positive semidefinite block matrices) {lean="none: Mathlib has the case of a positive definite corner as Matrix.PosSemidef.fromBlocks₁₁, but not the form with a contraction"}
Let $M$ be the Hermitian matrix @eq:psdm-block.

1. If $A \succ 0$, then $M \succeq 0$ if and only if $C \succeq B^*A^{-1}B$, and $M \succ 0$ if and only if $C \succ B^*A^{-1}B$. If $C \succ 0$, then $M \succeq 0$ if and only if $A \succeq BC^{-1}B^*$.
2. $M \succeq 0$ if and only if $A \succeq 0$, $C \succeq 0$ and $B = A^{1/2}KC^{1/2}$ for some $K \in M_{p, q}$ with $\lVert K \rVert \le 1$.
:::

::: proof
Part 1. In @eq:psdm-factor the matrix $L$ is invertible. By part 2 of @lem:psdm-basics, applied with $X = L$ and with $X = L^{-1}$, $M \succeq 0$ if and only if $A \oplus S \succeq 0$. Since $A \succ 0$, this holds if and only if $S \succeq 0$. The same argument with the definite case of @lem:psdm-basics gives the second claim. For the third claim, let $P$ be the permutation matrix that exchanges the two groups of coordinates. Then $P^*MP = \begin{pmatrix} C & B^* \\ B & A \end{pmatrix}$, and $P^*MP \succeq 0$ if and only if $M \succeq 0$. Apply the first claim to $P^*MP$.

Part 2. First let $A$, $C$ and $K$ be as stated. Put $D = A^{1/2} \oplus C^{1/2}$. Then
$$ M = D \begin{pmatrix} I & K \\ K^* & I \end{pmatrix} D . $$
The middle matrix is positive semidefinite by part 1, since $I - K^*K \succeq 0$ by part 6 of @lem:psdm-basics. So $M \succeq 0$.

Conversely, let $M \succeq 0$. The corners $A$ and $C$ are positive semidefinite by @lem:psdm-basics. For $\varepsilon > 0$ put $A_\varepsilon = A + \varepsilon I$ and $C_\varepsilon = C + \varepsilon I$. These are positive definite, and $M + \varepsilon I$ has the corners $A_\varepsilon$, $C_\varepsilon$ and the block $B$. Put $K_\varepsilon = A_\varepsilon^{-1/2}BC_\varepsilon^{-1/2}$ and $D_\varepsilon = A_\varepsilon^{-1/2} \oplus C_\varepsilon^{-1/2}$. Then
$$ D_\varepsilon (M + \varepsilon I) D_\varepsilon = \begin{pmatrix} I & K_\varepsilon \\ K_\varepsilon^* & I \end{pmatrix} \succeq 0 . $$
By part 1, $I - K_\varepsilon^*K_\varepsilon \succeq 0$, so $\lVert K_\varepsilon \rVert \le 1$. Each entry of $K_\varepsilon$ is $e_i^*K_\varepsilon e_j$, so its absolute value is at most $1$. Take $\varepsilon = 1/k$ for $k = 1, 2, \dots$. Apply @thm:bolzano-weierstrass to the real part and the imaginary part of each entry, one after the other, and pass to a subsequence each time. We get $\varepsilon_j \to 0$ with $K_{\varepsilon_j} \to K$ for some $K \in M_{p, q}$. The limit of $I - K_{\varepsilon_j}^*K_{\varepsilon_j}$ is $I - K^*K$, so $I - K^*K \succeq 0$ by @prop:psdm-cone and $\lVert K \rVert \le 1$.

It remains to show $A_\varepsilon^{1/2} \to A^{1/2}$ as $\varepsilon \to 0$. Write $A = \sum_i \lambda_iu_iu_i^*$ with an orthonormal basis of eigenvectors. Then $A_\varepsilon$ has the same eigenvectors with the eigenvalues $\lambda_i + \varepsilon$. So $A_\varepsilon^{1/2} = \sum_i (\lambda_i + \varepsilon)^{1/2}u_iu_i^*$, and this tends to $\sum_i \lambda_i^{1/2}u_iu_i^* = A^{1/2}$. The same holds for $C$. Now $B = A_{\varepsilon_j}^{1/2}K_{\varepsilon_j}C_{\varepsilon_j}^{1/2}$ for every $j$, and the right side tends to $A^{1/2}KC^{1/2}$. So $B = A^{1/2}KC^{1/2}$.
:::

The contraction $K$ need not be unique. For $M = \operatorname{diag}(0, 1)$ we have $A = 0$ and $B = 0$, and every $K$ with $|K| \le 1$ works. When $A$ and $C$ are positive definite, $K = A^{-1/2}BC^{-1/2}$ is the only choice.

For $p = q = 1$ part 1 is a familiar test: if $a > 0$, then $\begin{pmatrix} a & b \\ \bar b & c \end{pmatrix} \succeq 0$ if and only if $c \ge |b|^2/a$. Part 2 adds the case $a = 0$, in which $b$ must be $0$. The next corollary is a form of the inequality of Cauchy and Schwarz for blocks.

::: corollary cor:psdm-block-cs (Cauchy-Schwarz for a block matrix) {lean="none: Mathlib does not state this inequality for blocks"}
Let the matrix $M$ of @eq:psdm-block be positive semidefinite.

1. For $x \in \mathbb{C}^p$ and $y \in \mathbb{C}^q$, $|x^*By|^2 \le (x^*Ax)(y^*Cy)$.
2. If $Ax = 0$, then $B^*x = 0$. If $Cy = 0$, then $By = 0$.
:::

::: proof
Part 1. Let $X$ be the $(p + q) \times 2$ matrix with the columns $(x, 0)$ and $(0, y)$. By @lem:psdm-basics the matrix
$$ X^*MX = \begin{pmatrix} x^*Ax & x^*By \\ y^*B^*x & y^*Cy \end{pmatrix} $$
is positive semidefinite, and part 3 of the same lemma gives the inequality. Part 2. Let $Ax = 0$ and take $y = B^*x$ in part 1. Then $\lvert B^*x \rvert^4 = |x^*BB^*x|^2 \le 0$, so $B^*x = 0$. The second claim is the same argument with the roles exchanged.
:::

## The Schur complement as an extreme value

::: proposition prop:psdm-schur-variational (The Schur complement is the largest subtraction) {lean="none: Mathlib does not state this extremal property"}
Let $M$ be the Hermitian matrix @eq:psdm-block with $A \succ 0$, and let $S$ be its Schur complement @eq:psdm-schur-complement.

1. $M - (0 \oplus S) \succeq 0$. If $X \in H_q$ and $M - (0 \oplus X) \succeq 0$, then $X \preceq S$.
2. Let $M' \in H_{p + q}$ have the blocks $A'$, $B'$ and $C'$. If $M \preceq M'$, then $A' \succ 0$, and the Schur complement $S'$ of $A'$ in $M'$ satisfies $S \preceq S'$.
3. Let $M'$ be as in part 2 with $A' \succ 0$ and the Schur complement $S'$, and let $0 \le t \le 1$. Then the corner of $tM + (1 - t)M'$ is positive definite, and its Schur complement in $tM + (1 - t)M'$ is $\succeq tS + (1 - t)S'$.
:::

::: proof
Part 1. The matrix $M - (0 \oplus X)$ has the blocks $A$, $B$ and $C - X$. By part 1 of @thm:psdm-block, it is positive semidefinite if and only if $C - X \succeq B^*A^{-1}B$, that is, $X \preceq S$. For $X = S$ this holds.

Part 2. The corner $A' - A$ of $M' - M$ is positive semidefinite, so $A' \succeq A \succ 0$. Then $M' - (0 \oplus S) = (M' - M) + (M - (0 \oplus S)) \succeq 0$, and part 1 for $M'$ gives $S \preceq S'$.

Part 3. The corner $tA + (1 - t)A'$ is positive definite. Put $N = tM + (1 - t)M'$. Then
$$ N - \bigl(0 \oplus (tS + (1 - t)S')\bigr) = t\bigl(M - (0 \oplus S)\bigr) + (1 - t)\bigl(M' - (0 \oplus S')\bigr) \succeq 0 , $$
and part 1 for $N$ gives the claim.
:::

So $M \mapsto S$ is monotone and concave on the Hermitian matrices with a positive definite corner $A$. Section 7.7 uses this for the parallel sum, and Chapter 8 uses it again.

::: check chk:psdm-blocks
1. For which real $t$ is $\begin{pmatrix} 1 & t \\ t & 4 \end{pmatrix}$ positive semidefinite? Answer with part 1 of @thm:psdm-block.
2. Find a contraction $K$ with $B = A^{1/2}KC^{1/2}$ for the matrix $A$ of @eq:psdm-pair, split into $1 \times 1$ blocks.
3. Compute $\det M$ for the matrix of @ex:psdm-elimination with the factorization @eq:psdm-factor, and compare with the product of the pivots.
:::
