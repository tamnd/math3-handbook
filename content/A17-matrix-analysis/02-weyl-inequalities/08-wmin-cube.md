---
title: Sensitive corners of a cube
---

The vertices of the $n$-cube $Q_n$ are the $2^n$ vectors in $\{0, 1\}^n$, and two vertices are neighbors when they differ in one coordinate. Call a vertex even when it has an even number of entries $1$. Two neighbors are never both even, so the $2^{n - 1}$ even vertices form a set in which no vertex has a neighbor. One more vertex changes this sharply.

::: theorem thm:wmin-cube (Huang's theorem on the cube) {lean="none: Mathlib has it only in its Archive, as huang_degree_theorem in Archive/Sensitivity.lean"}
Let $n \ge 1$, and let $H$ be a set of $2^{n - 1} + 1$ vertices of $Q_n$. Then some vertex of $H$ has at least $\sqrt{n}$ neighbors in $H$.
:::

The proof uses a matrix with entries $0$, $1$ and $-1$. Put
$$ A_1 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad A_n = \begin{pmatrix} A_{n - 1} & I \\ I & -A_{n - 1} \end{pmatrix} , $$ {#eq:wmin-signed-cube}
with blocks of size $2^{n - 1}$. Number the vertex $x$ by $\sum_k x_k 2^{k - 1}$. The first block of rows of $A_n$ holds the vertices with $x_n = 0$, and the second block those with $x_n = 1$. By induction on $n$, each entry of $A_n$ is $\pm 1$ at the pairs of neighbors and $0$ elsewhere. So the matrix of the absolute values of the entries is the [[adjacency-matrix|adjacency matrix]] of $Q_n$.

::: lemma lem:wmin-signed-cube (The square of the signed matrix) {lean="none: Mathlib has it only in its Archive Archive/Sensitivity.lean"}
$A_n^2 = nI$, and $A_n$ has the eigenvalues $\sqrt{n}$ and $-\sqrt{n}$, each $2^{n - 1}$ times.
:::

::: proof
For $n = 1$ we have $A_1^2 = I$. If $A_{n - 1}^2 = (n - 1)I$, then
$$ A_n^2 = \begin{pmatrix} A_{n - 1}^2 + I & A_{n - 1} - A_{n - 1} \\ A_{n - 1} - A_{n - 1} & I + A_{n - 1}^2 \end{pmatrix} = nI . $$
The matrix $A_n$ is real and symmetric, and each eigenvalue $t$ has $t^2 = n$. The trace of $A_n$ is $\operatorname{tr} A_{n - 1} - \operatorname{tr} A_{n - 1} = 0$, so the two signs occur equally often.
:::

::: proof (of @thm:wmin-cube)
Let $B$ be the principal submatrix of $A_n$ with the rows and columns in $H$. It is the compression $V^*A_nV$ for the matrix $V$ whose columns are the standard basis vectors $e_h$ with $h \in H$. With $m = 2^{n - 1} + 1$ rows, @thm:wmin-interlacing gives
$$ \lambda_1(B) \ge \lambda_{1 + 2^n - m}(A_n) = \lambda_{2^{n - 1}}(A_n) = \sqrt{n} , $$
by @lem:wmin-signed-cube. Now let $Bx = \lambda_1(B)x$ with $x \ne 0$, and choose $h$ with the largest $|x_h|$. Then
$$ \lambda_1(B)|x_h| = \Big| \sum_{g \in H} B_{hg}x_g \Big| \le \sum_{g \in H} |B_{hg}| \, |x_g| \le d \, |x_h| , $$
where $d$ is the number of neighbors of $h$ in $H$, since $|B_{hg}|$ is $1$ for those $g$ and $0$ for the others. So $d \ge \lambda_1(B) \ge \sqrt{n}$.
:::

The even vertices show that the size $2^{n - 1} + 1$ cannot be smaller. The bound $\sqrt{n}$ cannot be raised when $n$ is a perfect square. In 1988 F. Chung, Z. Füredi, R. Graham and P. Seymour gave a set of $2^{n - 1} + 1$ vertices in which no vertex has more than $\lceil \sqrt{n} \, \rceil$ neighbors in the set [@chungetal1988].

::: example
Take $n = 4$. The $8$ even vertices are $0000$, $1100$, $1010$, $1001$, $0110$, $0101$, $0011$ and $1111$, and no two of them are neighbors. Add the vertex $1000$. All four of its neighbors $0000$, $1100$, $1010$ and $1001$ are in the set, and $4 \ge \sqrt{4}$.
:::

@fig:wmin-cube shows $A_3$ on the cube. Around each square face the product of the four signs is $-1$, and so the entries off the diagonal of $A_n^2$ cancel.

::: figure fig:wmin-cube {fig=a17-wmin-cube width=0.6}
The signed cube $A_3$. The labels are $x_1x_2x_3$. A solid edge has the sign $+1$ and a dashed edge the sign $-1$. Each face has one or three dashed edges.
:::

@thm:wmin-cube is the main step of Huang's proof of the sensitivity conjecture for Boolean functions, and D9 proves the whole theorem. The step here needs only interlacing and the square $nI$.

::: check chk:wmin-cube
1. Write $A_2$, and check that $A_2^2 = 2I$.
2. For $n = 2$, find a set of $3$ vertices and the vertex in it with at least $\sqrt{2}$ neighbors in the set.
3. Why does a vertex with $d$ neighbors in $H$ give $d \ge \lambda_1(B)$ only at the largest entry of $x$?
:::
