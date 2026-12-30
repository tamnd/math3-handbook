---
title: A change of rank one
---

Let $A \in H_n$ and $v \in \mathbb{C}^n$. The matrix $vv^*$ is positive semidefinite of rank one (or zero, if $v = 0$), and $A + vv^*$ is a change of $A$ in one direction. The eigenvalues move up, and none moves past the old place of the eigenvalue above it.

::: theorem thm:wmin-rank-one (A change of rank one) {lean="none: Mathlib has no interlacing theorem"}
Let $A \in H_n$, $v \in \mathbb{C}^n$ and $B = A + vv^*$.

1. The eigenvalues interlace:
$$ \lambda_1(B) \ge \lambda_1(A) \ge \lambda_2(B) \ge \lambda_2(A) \ge \dots \ge \lambda_n(B) \ge \lambda_n(A) . $$ {#eq:wmin-rank-one}
2. Conversely, let $\beta_1 \ge \alpha_1 \ge \beta_2 \ge \alpha_2 \ge \dots \ge \beta_n \ge \alpha_n$ be real numbers. Then there is a real vector $v$ such that $\operatorname{diag}(\alpha_1, \dots, \alpha_n) + vv^*$ has the eigenvalues $\beta_1, \dots, \beta_n$.
:::

::: proof
Part 1. Since $vv^*$ is positive semidefinite, @cor:man-weyl gives $\lambda_k(B) \ge \lambda_k(A) + \lambda_n(vv^*) \ge \lambda_k(A)$. For the other inequalities let $1 \le k \le n - 1$, and let $N$ be the subspace of the $x$ with $v^*x = 0$. It has dimension at least $n - 1$, and $x^*Bx = x^*Ax + |v^*x|^2 = x^*Ax$ for $x \in N$. Let $T$ be a subspace of dimension $k + 1$. By @lem:wmin-meet, $T \cap N$ has dimension at least $k$, so it contains a subspace $T'$ of dimension $k$. Then
$$ \min_{x \in T, \, \lVert x \rVert = 1} x^*Bx \le \min_{x \in T', \, \lVert x \rVert = 1} x^*Bx = \min_{x \in T', \, \lVert x \rVert = 1} x^*Ax \le \lambda_k(A) , $$
by @eq:wmin-courant-fischer for $A$. The maximum over $T$ of the left side is $\lambda_{k + 1}(B)$, so $\lambda_{k + 1}(B) \le \lambda_k(A)$.

Part 2. We follow the proof of @thm:wmin-inverse-interlacing. Put $D = \operatorname{diag}(\alpha_1, \dots, \alpha_n)$, $f(x) = \prod_k (x - \beta_k)$ and $g(x) = \prod_l (x - \alpha_l)$. For $x$ different from each $\alpha_l$, the matrix $xI - D$ is invertible, and
$$ xI - D - vv^* = (xI - D)\big(I - (xI - D)^{-1}vv^*\big) . $$
For vectors $p$ and $q$, the matrix $pq^*$ has rank at most one, so $0$ is an eigenvalue of it at least $n - 1$ times, and the last eigenvalue is the trace $q^*p$. So $\det(I - pq^*) = 1 - q^*p$. With $p = (xI - D)^{-1}v$ and $q = v$ this gives
$$ \det(xI - D - vv^*) = g(x)\Big(1 - \sum_{i = 1}^n \frac{|v_i|^2}{x - \alpha_i}\Big) = g(x) - \sum_{i = 1}^n |v_i|^2 \prod_{l \ne i} (x - \alpha_l) , $$ {#eq:wmin-rank-one-det}
and both sides are polynomials, so the identity holds for all $x$. Suppose first that the chain is strict. Then the $\alpha_l$ are distinct, and $h = g - f$ has degree at most $n - 1$. As in the proof of @thm:wmin-inverse-interlacing, $h$ agrees at the $n$ points $\alpha_i$ with $\sum_i c_i \prod_{l \ne i} (x - \alpha_l)$ for
$$ c_i = -\frac{f(\alpha_i)}{g'(\alpha_i)} , $$ {#eq:wmin-rank-one-weights}
so the two are equal. The sign of $g'(\alpha_i)$ is $(-1)^{i - 1}$. In $f(\alpha_i)$ the factors with $k \le i$ are negative, so its sign is $(-1)^i$. So $c_i > 0$, and $v_i = \sqrt{c_i}$ gives $\det(xI - D - vv^*) = g - h = f$. If the chain is not strict, then $\alpha_i = \beta_i$ or $\alpha_i = \beta_{i + 1}$ for some $i$. Delete $\alpha_i$ and the equal $\beta$. The shorter lists interlace in the same pattern, as in Case 2 of @thm:wmin-inverse-interlacing. Take a vector $v'$ for them, by induction on $n$, and put $v_i = 0$. Then $D + vv^*$ is the matrix for the shorter lists with the entry $\alpha_i$ added on the diagonal and zeros elsewhere in its row and column. For $n = 1$ the vector $v = \sqrt{\beta_1 - \alpha_1}$ does it.
:::

The sum of the numbers $|v_i|^2$ follows from the traces only: $\operatorname{tr}(vv^*) = \lVert v \rVert^2$, so
$$ \lVert v \rVert^2 = \sum_k \lambda_k(B) - \sum_k \lambda_k(A) . $$
In particular $\lambda_1(B) - \lambda_1(A) \le \lVert v \rVert^2$, and the total motion of all eigenvalues is $\lVert v \rVert^2$.

::: example
Let $A = \operatorname{diag}(3, 1, 0)$ and $v = \sqrt{2}\, e_2$, an eigenvector of $A$. Then $A + vv^* = \operatorname{diag}(3, 3, 0)$. The eigenvalue $1$ moves to $3$, and the others stay. The chain @eq:wmin-rank-one reads $3 \ge 3 \ge 3 \ge 1 \ge 0 \ge 0$. In general, if $Av = \alpha v$, then $(A + vv^*)v = (\alpha + \lVert v \rVert^2)v$, and on the orthogonal complement of $v$ the two matrices agree. So a change of rank one along an eigenvector moves one eigenvalue only, and the move has the size $\lVert v \rVert^2$.
:::

## The secular function

Let $A = \operatorname{diag}(\alpha_1, \dots, \alpha_n)$ with $\alpha_1 > \dots > \alpha_n$, and let each $v_i$ be nonzero. In an eigenbasis each Hermitian matrix is diagonal, and the last paragraph of this section treats repeated eigenvalues and zero entries of $v$. By @eq:wmin-rank-one-det, the eigenvalues of $A + vv^*$ are the zeros of the rational function
$$ \varphi(x) = 1 + \sum_{i = 1}^n \frac{|v_i|^2}{\alpha_i - x} . $$ {#eq:wmin-secular}
It has a pole at each $\alpha_i$, and $\varphi'(x) = \sum_i |v_i|^2/(\alpha_i - x)^2 > 0$, so $\varphi$ increases on each interval between two poles. Near $\alpha_i$ the term $|v_i|^2/(\alpha_i - x)$ dominates. So $\varphi$ tends to $-\infty$ to the right of each pole and to $+\infty$ to the left. On the interval $(\alpha_{i + 1}, \alpha_i)$ it runs from $-\infty$ to $+\infty$ and has exactly one zero. To the right of $\alpha_1$ it runs from $-\infty$ up to the limit $1$ at $+\infty$, and has one zero. To the left of $\alpha_n$ every term is positive and $\varphi > 1$. These are $n$ zeros, one in each gap and one above $\alpha_1$, and they give the strict form of @eq:wmin-rank-one. @fig:wmin-secular shows the graph.

::: figure fig:wmin-secular {fig=a17-wmin-secular width=0.9}
The secular function $\varphi(x) = 1 + \sum_i |v_i|^2/(\alpha_i - x)$ for $\alpha = (3, 1, 0)$ and $|v_i|^2 = (5/24, 5/8, 7/6)$. The dashed lines are the poles $\alpha_i$. The function increases on each piece, and its zeros $1/2$, $2$ and $7/2$ are the eigenvalues of $\operatorname{diag}(\alpha) + vv^*$. The dotted line is the limit $1$.
:::

The equation $\varphi(x) = 0$ is called the secular equation. Each zero lies in a known interval where $\varphi$ increases, so it is easy to compute. C3 uses this in the divide and conquer method for tridiagonal matrices.

If some $v_i = 0$, then $\alpha_i$ stays an eigenvalue, with the eigenvector $e_i$. The other eigenvalues come from the matrix without row and column $i$. A repeated $\alpha_i$ reduces to this case by a unitary change of basis in its eigenspace that leaves at most one nonzero entry of $v$ there.

::: check chk:wmin-rank-one
1. Let $A = \operatorname{diag}(2, 0)$ and $v = (1, 1)$. Find the eigenvalues of $A + vv^*$ and check the chain @eq:wmin-rank-one.
2. Can $\operatorname{diag}(4, 2) + vv^*$ have the eigenvalues $5$ and $1$ for some $v$?
3. What is $\varphi(x)$ for $n = 1$, and what is its zero?
:::
