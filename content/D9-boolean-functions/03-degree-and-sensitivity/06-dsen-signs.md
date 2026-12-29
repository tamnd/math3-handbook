---
title: A cube with signs
---

The adjacency matrix of $Q_n$ has the eigenvalues $n - 2k$ for $k = 0, \dots, n$, the value $n - 2k$ with multiplicity $\binom{n}{k}$ (@exr:dsen-adjacency). At least half of the eigenvalues, counted with multiplicity, are at most $0$, so the large ones are few. Huang's idea is to put a sign on each edge. With the right signs, the square of the matrix is $n$ times the identity, and then every eigenvalue is $\sqrt{n}$ or $-\sqrt{n}$. Half of them are $\sqrt{n}$, and this half is what @sec:dsen-huang needs.

## The matrix

We number the points of $\{-1, 1\}^n$. The point $x$ gets the number $u = \sum_{j=1}^n u_j 2^{j-1}$, where $u_j = 1$ if $x_j = -1$ and $u_j = 0$ if $x_j = 1$. So the numbers $0, \dots, 2^{n-1} - 1$ are the points with $x_n = 1$, in the same order as the points of $\{-1, 1\}^{n-1}$. The other half has $x_n = -1$. Rows and columns of the matrices below have these numbers.

Let $A_1$ be the matrix with the rows $(0, 1)$ and $(1, 0)$. For $n \ge 2$, let

$$ A_n = \begin{pmatrix} A_{n-1} & I \\ I & -A_{n-1} \end{pmatrix} , $$ {#eq:dsen-signed}

where $I$ is the identity matrix of size $2^{n-1}$.

::: lemma lem:dsen-signed-matrix (Huang's signed matrix) {lean="none: planned for Math3/D9/Ch03Sensitivity.lean, which is not written yet"}
Let $n \ge 1$. The matrix $A_n$ is symmetric. Its entry at $(u, v)$ is $0$ unless $u$ and $v$ are the numbers of two neighbours in $Q_n$. If they differ in the coordinate $i$, the entry is $(-1)^{u_{i+1} + \dots + u_n}$. Moreover $A_n^2 = nI$. So $A_n$ has the eigenvalue $\sqrt{n}$ with multiplicity $2^{n-1}$ and the eigenvalue $-\sqrt{n}$ with multiplicity $2^{n-1}$.
:::

::: proof
Plan: induction on $n$ through the blocks of @eq:dsen-signed proves the first three claims. Then the square fixes the eigenvalues, and the trace fixes how many there are of each.

For $n = 1$ all claims about the entries hold, and $A_1^2 = I$. Let $n \ge 2$ and assume the claims for $n - 1$. The transpose of @eq:dsen-signed has the blocks $A_{n-1}^{\mathsf{T}}$, $I$, $I$ and $-A_{n-1}^{\mathsf{T}}$, so $A_n$ is symmetric.

Now the entries. Write $u = u' + 2^{n-1} u_n$ with $u' < 2^{n-1}$, and the same for $v$.

- If $u_n = v_n = 0$, the entry is the entry of $A_{n-1}$ at $(u', v')$. Two points with $x_n = 1$ are neighbours in $Q_n$ exactly when their first $n - 1$ coordinates are neighbours in $Q_{n-1}$. If they differ in $i < n$, the sign $(-1)^{u_{i+1} + \dots + u_n}$ has $u_n = 0$, so it is the sign of $A_{n-1}$.
- If $u_n = v_n = 1$, the entry is minus the entry of $A_{n-1}$ at $(u', v')$. Now $u_n = 1$ adds $1$ to the exponent, and this changes the sign.
- If $u_n \ne v_n$, the entry is the entry of $I$ at $(u', v')$. It is $1$ when $u' = v'$, that is, when the points differ only in the coordinate $n$, and $0$ else. For $i = n$ the exponent is an empty sum, so the sign is $+1$.

The square is a product of blocks:

$$ A_n^2 = \begin{pmatrix} A_{n-1}^2 + I & A_{n-1} - A_{n-1} \\ A_{n-1} - A_{n-1} & I + A_{n-1}^2 \end{pmatrix} = \begin{pmatrix} nI & 0 \\ 0 & nI \end{pmatrix} , $$

by $A_{n-1}^2 = (n - 1) I$.

Last, the eigenvalues. The matrix $A_n$ is real and symmetric, so by @thm:spectral-real it has $2^n$ real eigenvalues, counted with multiplicity. If $A_n v = \lambda v$ with $v \ne 0$, then $n v = A_n^2 v = \lambda^2 v$, so $\lambda = \sqrt{n}$ or $\lambda = -\sqrt{n}$. Let $a$ and $b$ be their multiplicities, so $a + b = 2^n$. The diagonal of $A_n$ is $0$, so by @thm:trace-det-eigenvalues we get $0 = \operatorname{tr} A_n = (a - b) \sqrt{n}$. Since $n \ge 1$, this gives $a = b = 2^{n-1}$.
:::

## Signs on the squares

Each square of $Q_n$ has an odd number of edges with the sign $-1$. Take $u$ and $w$ at distance 2 in $Q_n$. There are two paths $u, v, w$ of length 2 between them, and the entry of $A_n^2$ at $(u, w)$ is the sum of the two products of signs along these paths. This entry is $0$, so the two products are $1$ and $-1$. The four signs of the square multiply to $-1$. @fig:dsen-signs shows this for $n = 3$.

::: figure fig:dsen-signs {fig=d9-dsen-signs width=0.55}
The cube $Q_3$ with the signs of $A_3$ on its edges. A solid edge has the sign $+1$, and a dashed edge has the sign $-1$. Each vertex has its number $u$. The face $x_3 = -1$ has three dashed edges, and each of the other five faces has one.
:::

::: example ex:dsen-a2-a3 (The matrices $A_2$ and $A_3$)
For $n = 2$ the points $0, 1, 2, 3$ are $(1, 1)$, $(-1, 1)$, $(1, -1)$ and $(-1, -1)$, and

$$ A_2 = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 0 & 0 & -1 \\ 0 & 1 & -1 & 0 \end{pmatrix} , \qquad A_2^2 = \begin{pmatrix} 2 & 0 & 0 & 0 \\ 0 & 2 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 2 \end{pmatrix} . $$

Check one entry of the square by hand. Row 1 and row 4 are $(0, 1, 1, 0)$ and $(0, 1, -1, 0)$, and their product is $1 - 1 = 0$. The square $0, 1, 3, 2$ has the signs $+1, +1, -1, +1$, one minus sign. Without the sign, the entry would be $2$, and this is why the usual adjacency matrix does not square to a multiple of $I$.

For $n = 3$ the blocks of @eq:dsen-signed give

$$ A_3 = \begin{pmatrix} 0 & 1 & 1 & 0 & 1 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 & 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & -1 & 0 & 0 & 1 & 0 \\ 0 & 1 & -1 & 0 & 0 & 0 & 0 & 1 \\ 1 & 0 & 0 & 0 & 0 & -1 & -1 & 0 \\ 0 & 1 & 0 & 0 & -1 & 0 & 0 & -1 \\ 0 & 0 & 1 & 0 & -1 & 0 & 0 & 1 \\ 0 & 0 & 0 & 1 & 0 & -1 & 1 & 0 \end{pmatrix} . $$

Each row has three nonzero entries, one for each neighbour. Two different rows share at most two columns with nonzero entries, and then the two products have opposite signs. For example rows 2 and 5 (the numbers $1$ and $4$) share the columns $0$ and $5$, with the products $1 \cdot 1 = 1$ and $1 \cdot (-1) = -1$. So $A_3^2 = 3I$, and $A_3$ has the eigenvalues $\sqrt{3}$ and $-\sqrt{3}$, four times each. The lemma predicts the sign of the edge from $4$ to $6$: they differ in the coordinate $2$, and $u_3 = 1$ for $u = 4$, so the sign is $-1$.
:::

::: check chk:dsen-signs

1. In $A_3$, find the sign of the edge between the numbers $5$ and $7$ by the formula of @lem:dsen-signed-matrix, and compare with the matrix.
2. What are the eigenvalues of $A_4$, and how many times does each appear?
3. Show that $(\sqrt{2}, 1, 1, 0)$ is an eigenvector of $A_2$, and that $(1 + \sqrt{2}, 1, 1, 0)$ is not.
:::
