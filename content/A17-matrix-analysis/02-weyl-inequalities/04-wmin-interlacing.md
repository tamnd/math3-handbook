---
title: Compressions and interlacing
---

A principal submatrix of $A$ keeps some rows and the same columns. It is the matrix of the form $x^*Ax$ on the subspace of the vectors that vanish outside the kept indices. The same can be done for any subspace.

::: definition def:wmin-compression (Compression) {lean="none: Mathlib has the product of matrices, but no name for this construction"}
Let $A \in H_n$, $1 \le m \le n$, and let $V$ be an $n \times m$ matrix with $V^*V = I_m$. The $m \times m$ matrix $V^*AV$ is the **compression** of $A$ to the column space of $V$.
:::

The compression is Hermitian. For a unitary $m \times m$ matrix $W$, the matrix $VW$ has the same column space, and $(VW)^*A(VW) = W^*(V^*AV)W$ has the same eigenvalues. So the eigenvalues depend on the subspace only. For the columns $e_{j_1}, \dots, e_{j_m}$ the compression is a principal submatrix, and for $j_i = i$ it is the leading $m \times m$ corner.

::: theorem thm:wmin-interlacing (Interlacing for compressions) {lean="none: Mathlib has no interlacing theorem"}
Let $A \in H_n$ and let $V$ be an $n \times m$ matrix with $V^*V = I_m$. Then for $i = 1, \dots, m$,
$$ \lambda_i(A) \ge \lambda_i(V^*AV) \ge \lambda_{i + n - m}(A) . $$ {#eq:wmin-interlacing}
:::

::: proof
Put $B = V^*AV$. For $y \in \mathbb{C}^m$ we have $\lVert Vy \rVert^2 = y^*V^*Vy = \lVert y \rVert^2$ and $(Vy)^*A(Vy) = y^*By$. The map $y \mapsto Vy$ is linear and one to one, so it maps each subspace $T$ of $\mathbb{C}^m$ to a subspace $VT$ of $\mathbb{C}^n$ of the same dimension. By @eq:wmin-courant-fischer for $B$,
$$ \lambda_i(B) = \max_{\dim T = i} \; \min_{y \in T, \, \lVert y \rVert = 1} y^*By = \max_{\dim T = i} \; \min_{x \in VT, \, \lVert x \rVert = 1} x^*Ax \le \lambda_i(A) , $$
since the subspaces $VT$ are some of the subspaces of dimension $i$ in $\mathbb{C}^n$. In the same way, the second form of @eq:wmin-courant-fischer for $B$ takes the subspaces $T$ of dimension $m - i + 1$, and
$$ \lambda_i(B) = \min_{\dim T = m - i + 1} \; \max_{x \in VT, \, \lVert x \rVert = 1} x^*Ax \ge \min_{\dim S = m - i + 1} \; \max_{x \in S, \, \lVert x \rVert = 1} x^*Ax = \lambda_{n - (m - i + 1) + 1}(A) . $$
The index on the right is $i + n - m$.
:::

For $m = n - 1$ the theorem gives the chain $\lambda_1(A) \ge \lambda_1(B) \ge \lambda_2(A) \ge \dots \ge \lambda_{n - 1}(B) \ge \lambda_n(A)$. For a principal submatrix this is @cor:man-interlacing of A2. Two lists that satisfy this chain are said to interlace.

::: example
The path with four vertices $1, 2, 3, 4$ and the edges $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$ has the adjacency matrix $P_4$ with $1$ in the places $(i, i + 1)$ and $(i + 1, i)$. Its eigenvalues are $2\cos(k\pi/5)$ for $k = 1, 2, 3, 4$: about $1.618$, $0.618$, $-0.618$ and $-1.618$. Delete the vertex $4$. The principal submatrix is the matrix $P_3$ of the path with three vertices, with the eigenvalues $\sqrt{2}$, $0$ and $-\sqrt{2}$. The chain
$$ 1.618 \ge 1.414 \ge 0.618 \ge 0 \ge -0.618 \ge -1.414 \ge -1.618 $$
is the interlacing of @eq:wmin-interlacing. @fig:wmin-interlacing draws the two lists.
:::

::: figure fig:wmin-interlacing {fig=a17-wmin-interlacing width=0.9}
The eigenvalues of the path $P_4$ (upper row) and of its subgraph $P_3$ (lower row). The shaded intervals run from $\lambda_{i + 1}(P_4)$ to $\lambda_i(P_4)$, and each holds one eigenvalue of $P_3$.
:::

## Two interlacing lists come from a matrix

Each pair of lists that interlace occurs for a matrix and its corner. The construction of such a matrix is the problem of **inverse interlacing**. We take a matrix with the diagonal corner $D = \operatorname{diag}(\mu_1, \dots, \mu_{n - 1})$, a last column $b$ and a last diagonal entry $a$:
$$ A = \begin{pmatrix} D & b \\ b^* & a \end{pmatrix} . $$ {#eq:wmin-bordered}
Its characteristic polynomial has a short form.

::: lemma lem:wmin-bordered (A bordered diagonal matrix) {lean="none: Mathlib has the determinant of a block matrix, but not this formula"}
For the matrix @eq:wmin-bordered with $b \in \mathbb{C}^{n - 1}$ and $a \in \mathbb{R}$,
$$ \det(xI - A) = (x - a)\prod_{l = 1}^{n - 1} (x - \mu_l) - \sum_{i = 1}^{n - 1} |b_i|^2 \prod_{l \ne i} (x - \mu_l) . $$ {#eq:wmin-bordered-det}
:::

::: proof
Let $x$ differ from each $\mu_l$. In $xI - A$, the row $i \le n - 1$ is $(x - \mu_i)e_i^*$ followed by the entry $-b_i$, and the last row is $-b^*$ followed by $x - a$. Add $\bar b_i/(x - \mu_i)$ times the row $i$ to the last row, for each $i \le n - 1$. This keeps the determinant. The last row becomes $0$ in the first $n - 1$ places and $x - a - \sum_i |b_i|^2/(x - \mu_i)$ in the last place. The new matrix is upper triangular, so
$$ \det(xI - A) = \prod_l (x - \mu_l) \Big( x - a - \sum_i \frac{|b_i|^2}{x - \mu_i} \Big) , $$
which is the right side of @eq:wmin-bordered-det. Both sides are polynomials in $x$ and agree at all but finitely many points, so they are equal.
:::

::: theorem thm:wmin-inverse-interlacing (Inverse interlacing) {lean="none: Mathlib has no interlacing theorem"}
Let $n \ge 2$, and let $\lambda_1 \ge \mu_1 \ge \lambda_2 \ge \mu_2 \ge \dots \ge \mu_{n - 1} \ge \lambda_n$ be real numbers. Then there is a real symmetric $n \times n$ matrix with the eigenvalues $\lambda_1, \dots, \lambda_n$ whose leading $(n - 1) \times (n - 1)$ corner has the eigenvalues $\mu_1, \dots, \mu_{n - 1}$. It can be taken of the form @eq:wmin-bordered with real $b$.
:::

::: proof
Put $f(x) = \prod_k (x - \lambda_k)$ and $g(x) = \prod_l (x - \mu_l)$. We use induction on $n$, in two cases.

Case 1: the chain is strict, $\lambda_1 > \mu_1 > \lambda_2 > \dots > \mu_{n - 1} > \lambda_n$. Then the $\mu_l$ are distinct. Put $a = \sum_k \lambda_k - \sum_l \mu_l$ and $h(x) = (x - a)g(x) - f(x)$. In $h$ the terms $x^n$ cancel, and the coefficient of $x^{n - 1}$ is $-a - \sum_l \mu_l + \sum_k \lambda_k = 0$. So $h$ has degree at most $n - 2$. Put
$$ c_i = \frac{h(\mu_i)}{g'(\mu_i)} = -\frac{f(\mu_i)}{g'(\mu_i)}, \qquad q(x) = \sum_{i = 1}^{n - 1} c_i \prod_{l \ne i} (x - \mu_l) . $$
At $x = \mu_i$ only the term $i$ of $q$ is not zero, and it is $c_i g'(\mu_i) = h(\mu_i)$, since $g'(\mu_i) = \prod_{l \ne i}(\mu_i - \mu_l)$. So $q - h$ has degree at most $n - 2$ and $n - 1$ zeros, and $q = h$. Now we find the sign of $c_i$. In $g'(\mu_i)$ the factors with $l < i$ are negative and the others are positive, so the sign is $(-1)^{i - 1}$. In $f(\mu_i) = \prod_k (\mu_i - \lambda_k)$ the factors with $k \le i$ are negative and the others are positive, so the sign is $(-1)^i$. Hence $c_i > 0$. Take $b_i = \sqrt{c_i}$. By @lem:wmin-bordered,
$$ \det(xI - A) = (x - a)g(x) - q(x) = (x - a)g(x) - h(x) = f(x) . $$
So $A$ has the eigenvalues $\lambda_k$, and its corner $D$ has the eigenvalues $\mu_l$.

Case 2: the chain is not strict. Then $\mu_i = \lambda_i$ or $\mu_i = \lambda_{i + 1}$ for some $i$. Put $c = \mu_i$, and delete $\mu_i$ from the second list and one copy of $c$ from the first list. The two new lists interlace. For $\mu_i = \lambda_i$, the new gap needs $\mu_{i - 1} \ge \lambda_{i + 1}$, which holds, and the other case is the same. If $n = 2$, the matrix $\operatorname{diag}(c, \lambda')$ with the other number $\lambda'$ of the first list does it. If $n \ge 3$, the induction hypothesis gives a matrix $A'$ of size $n - 1$ of the form @eq:wmin-bordered for the new lists. Insert a new row and column at the place $i$ with the diagonal entry $c$ and zeros elsewhere. The new matrix has the form @eq:wmin-bordered with $c$ in its diagonal corner and $b_i = 0$. It equals $A' \oplus (c)$ after a permutation of the basis, so its eigenvalues are those of $A'$ together with $c$. Its corner has the eigenvalues of the corner of $A'$ together with $c$.
:::

::: example
Take the lists $3, 1, 0$ and $2, 1/2$, which interlace strictly. Then $a = 4 - 5/2 = 3/2$, $f(x) = x(x - 1)(x - 3)$ and $g(x) = (x - 2)(x - 1/2)$. The proof gives
$$ b_1^2 = -\frac{f(2)}{g'(2)} = -\frac{-2}{3/2} = \frac{4}{3}, \qquad b_2^2 = -\frac{f(1/2)}{g'(1/2)} = -\frac{5/8}{-3/2} = \frac{5}{12} . $$
So the matrix
$$ A = \begin{pmatrix} 2 & 0 & 2/\sqrt{3} \\ 0 & 1/2 & \sqrt{15}/6 \\ 2/\sqrt{3} & \sqrt{15}/6 & 3/2 \end{pmatrix} $$
has the eigenvalues $3$, $1$ and $0$, and its corner has the eigenvalues $2$ and $1/2$. Two tests: $\det A = 2(3/4 - 5/12) - (2/\sqrt{3})(1/\sqrt{3}) = 0$, and $\operatorname{tr}(A^2) = 4 + 1/4 + 9/4 + 2(4/3 + 5/12) = 10 = 3^2 + 1^2 + 0^2$.
:::

The converse of @thm:wmin-interlacing for $m < n - 1$ holds too: if $\lambda_i \ge \mu_i \ge \lambda_{i + n - m}$ for each $i$, then some compression to a subspace of dimension $m$ has the eigenvalues $\mu_i$. @exr:wmin-converse-compression guides you through a proof by steps of one dimension.

::: check chk:wmin-interlacing
1. A Hermitian $5 \times 5$ matrix has the eigenvalues $5, 4, 3, 2, 1$. Where can the eigenvalues of a $3 \times 3$ principal submatrix lie?
2. Can a real symmetric $3 \times 3$ matrix with the eigenvalues $2, 1, 0$ have a $2 \times 2$ corner with the eigenvalues $2$ and $2$?
3. Find a real symmetric $2 \times 2$ matrix with the eigenvalues $3$ and $-1$ and the entry $1$ in the place $(1, 1)$.
:::
