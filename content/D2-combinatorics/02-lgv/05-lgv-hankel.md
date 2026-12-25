---
title: Hankel determinants
---

The matrices so far had binomial coefficients as entries. This section takes a sequence of numbers, puts it into a matrix that is constant along the antidiagonals, and computes the determinant with paths. For the Catalan numbers of @def:catalan-number all these determinants are 1.

## The Hankel matrix of a sequence

::: definition def:lgv-hankel-determinant (Hankel determinant)
Let $\mu_0, \mu_1, \mu_2, \dots$ be a sequence of numbers, and let $n \ge 1$ and $s \ge 0$. The Hankel matrix of order $n$ and shift $s$ is the $n \times n$ matrix $(\mu_{i+j+s})_{i,j=0}^{n-1}$. Its determinant is a **Hankel determinant** of the sequence. We write $H_n = \det(\mu_{i+j})_{i,j=0}^{n-1}$ for the shift 0.
:::

::: lean def:lgv-hankel-determinant
:::

We number the rows and the columns from 0 here, so that the entry in the corner is $\mu_0$. For the Catalan numbers $1, 1, 2, 5, 14, 42, \dots$ the first three Hankel determinants of shift 0 are
$$ \det(1) = 1 , \qquad \det \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix} = 1 , \qquad \det \begin{pmatrix} 1 & 1 & 2 \\ 1 & 2 & 5 \\ 2 & 5 & 14 \end{pmatrix} = 1 . $$

## Catalan numbers

Take the graph of @def:invol-dyck-path: the points $(x, y)$ with $y \ge 0$ and $x + y$ even, and the steps $U = (1, 1)$ and $D = (1, -1)$. Each step raises $x$ by 1, so the graph is acyclic. Put $A_i = (-2i, 0)$ and $B_j = (2j, 0)$ for $i, j = 0, \dots, n - 1$. A path from $A_i$ to $B_j$ is a Dyck path of semilength $i + j$, moved to the left by $2i$. So by @prop:gf-dyck-count there are $C_{i+j}$ of them, and the path matrix is the Hankel matrix of the Catalan numbers.

::: theorem thm:lgv-catalan-hankel (Hankel determinants of the Catalan numbers) {lean="none: this library has only the cases n = 1, 2, 3, not a general n"}
For all $n \ge 1$,
$$ \det(C_{i+j})_{i,j=0}^{n-1} = 1 \qquad \text{and} \qquad \det(C_{i+j+1})_{i,j=0}^{n-1} = 1 . $$
:::

::: proof
We prove the first equation with the graph above and @thm:lgv-lemma. The second is @exr:lgv-hankel-shifted. Let $(\sigma, \mathbf{P})$ be a nonintersecting family. Each path $P_i$ goes from $x = -2i \le 0$ to $x = 2\sigma(i) \ge 0$, so it has exactly one point on the line $x = 0$. Call its height $y_i$. The height is even, since $x + y$ is even. A path that rises from $A_i$ for $2i$ steps reaches at most the height $2i$, and in the same way it must fall to $B_{\sigma(i)}$ in $2\sigma(i)$ steps. So $y_i \le 2 \min(i, \sigma(i))$.

The paths do not meet, so the $n$ heights $y_0, \dots, y_{n-1}$ are distinct even numbers in $\{0, 2, \dots, 2n - 2\}$. There are $n$ such numbers, so each of them occurs once. Only a path with $\min(i, \sigma(i)) = n - 1$ can reach the height $2n - 2$, so $\sigma(n - 1) = n - 1$ and $y_{n-1} = 2n - 2$. Then the height $2n - 4$ needs $\min(i, \sigma(i)) \ge n - 2$ with $i \ne n - 1$, so $\sigma(n - 2) = n - 2$ and $y_{n-2} = 2n - 4$. Going down in this way gives $\sigma = \mathrm{id}$ and $y_i = 2i$ for all $i$.

A path from $(-2i, 0)$ to $(0, 2i)$ in $2i$ steps must use only steps $U$, and a path from $(0, 2i)$ to $(2i, 0)$ only steps $D$. So $P_i$ is the tent $U^{2i} D^{2i}$. The tents do not meet, since $P_i$ is at the height $2i - \lvert x \rvert$ on the line $x$. So there is exactly one nonintersecting family, with sign $+1$ and weight 1, and the determinant is 1.
:::

@fig:lgv-hankel-dyck shows the family of tents for $n = 4$. The steps here are not the steps E and N, so @lem:lgv-crossing does not apply. The count of the heights on the line $x = 0$ takes its place: it gives $\sigma = \mathrm{id}$ and the family in one argument.

::: figure fig:lgv-hankel-dyck {fig=d2-lgv-hankel-dyck width=1.0}
The only nonintersecting family for $\det(C_{i+j})_{i,j=0}^{3}$. Path $P_i$ is the tent from $A_i = (-2i, 0)$ to $B_i = (2i, 0)$, coloured by $i$; $P_0$ is the single point at the origin. On the line $x = 0$ the tents have the heights 0, 2, 4 and 6.
:::

For the shift 2 the answer is not 1: the test `TestHankel` finds $\det(C_{i+j+2})_{i,j=0}^{n-1} = n + 1$ for $n \le 10$.

## Motzkin paths and weights

A [Motzkin path]{.idx} of length $m$ uses the steps $U$, $D$ and the level step $H = (1, 0)$, from $(0, 0)$ to $(m, 0)$, and never goes below the axis. The Motzkin numbers $M_m$ count these paths: $1, 1, 2, 4, 9, 21, 51, \dots$ Put $A_i = (-i, 0)$ and $B_j = (j, 0)$. The proof of @thm:lgv-catalan-hankel goes through with the heights $y_i \le \min(i, \sigma(i))$ on the line $x = 0$, and gives $\det(M_{i+j})_{i,j=0}^{n-1} = 1$. The only family is again the family of tents $U^i D^i$. The shift 1 is different, and @exr:lgv-motzkin-hankel computes it.

Now give each step $D$ that ends at the height $k - 1$ the weight $\lambda_k$, and each step $H$ at the height $k$ the weight $b_k$. Let $\mu_m$ be the sum of the weights of the Motzkin paths of length $m$. The same family of tents is the only nonintersecting family, and the tent $P_i$ has the steps $D$ that end at the heights $i - 1, \dots, 0$. So
$$ \det(\mu_{i+j})_{i,j=0}^{n-1} = \prod_{i=1}^{n-1} \lambda_1 \lambda_2 \cdots \lambda_i = \lambda_1^{n-1} \lambda_2^{n-2} \cdots \lambda_{n-1} . $$ {#eq:lgv-weighted-hankel}
The weights $b_k$ do not occur. Viennot [@viennot1985] used these weighted paths for a combinatorial theory of [orthogonal polynomials]{.idx}. In this theory the $\mu_m$ are the moments of a measure, and the $\lambda_k$ and $b_k$ are the numbers in the three-term recurrence of its polynomials.

## What the determinants determine

A Hankel determinant is a polynomial in the terms of the sequence, and the last term enters in a simple way. In $H_n$ the term $\mu_{2n-2}$ occurs only in the corner entry at $(n - 1, n - 1)$. Expand along the last row: $H_n = H_{n-1} \mu_{2n-2} + R$, where $R$ depends only on $\mu_0, \dots, \mu_{2n-3}$. The same holds for the shift 1, with $\mu_{2n-1}$ in the corner.

So if all the Hankel determinants of shifts 0 and 1 are not zero, they determine the sequence, one term at a time. For the Catalan numbers they are all 1, and the Catalan numbers are the only sequence with this property. For example, $\mu_0 = H_1 = 1$ and $\mu_1 = 1$, and then $\mu_0 \mu_2 - \mu_1^2 = 1$ gives $\mu_2 = 2$, and $\mu_1 \mu_3 - \mu_2^2 = 1$ gives $\mu_3 = 5$.

::: check chk:lgv-hankel
1. Compute $\det(C_{i+j+1})_{i,j=0}^{1}$ and $\det(C_{i+j+2})_{i,j=0}^{1}$ from the matrices.
2. Use the Motzkin numbers $1, 1, 2, 4, 9$ to compute $\det(M_{i+j})_{i,j=0}^{2}$.
:::
