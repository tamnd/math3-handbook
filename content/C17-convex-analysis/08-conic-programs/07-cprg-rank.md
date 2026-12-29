---
title: Low rank
---

The set of $X \succeq 0$ in $\mathbb{S}^2$ with $\operatorname{tr} X = 2$ contains $I$, of rank 2. Write $I = V V^{\mathsf T}$ with $V = I$, and move along $Z = \operatorname{diag}(1, -1)$, which has trace 0. Then $X(t) = I - t Z = \operatorname{diag}(1 - t, 1 + t)$ keeps the trace 2 and stays $\succeq 0$ for $0 \le t \le 1$. At $t = 1$ we get $\operatorname{diag}(0, 2)$, of rank 1. One equation leaves room for a matrix of rank 1.

## The theorem of Barvinok and Pataki

::: theorem thm:cprg-barvinok-pataki (Barvinok and Pataki) {lean="none: Mathlib has no semidefinite programs"}
Let $A_1, \dots, A_m, C \in \mathbb{S}^n$ and $b \in \mathbb{R}^m$, and let $F = \{ X \in \mathbb{S}^n_+ : \langle A_i, X \rangle = b_i , \ i = 1, \dots, m \}$.

1. If $F \ne \emptyset$, then $F$ contains a matrix of rank $r$ with $r (r + 1)/2 \le m$.
2. If $\langle C, X \rangle$ attains its minimum on $F$, then a minimizer has a rank $r$ with $r (r + 1)/2 \le m$.
:::

::: proof
Let $X \in F$ have rank $r$ with $r (r + 1)/2 > m$. We find $X' \in F$ of smaller rank with $\langle C, X' \rangle = \langle C, X \rangle$ when $X$ is a minimizer. Since the rank cannot drop forever, repeating the step proves both parts.

By @thm:spectral-real, $X = V V^{\mathsf T}$ with $V$ of size $n \times r$ and rank $r$: take the eigenvectors of the positive eigenvalues $\lambda_j$, scaled by $\sqrt{\lambda_j}$. The linear map $Z \mapsto (\langle V^{\mathsf T} A_i V, Z \rangle)_{i=1}^m$ goes from $\mathbb{S}^r$, of dimension $r (r + 1)/2$, to $\mathbb{R}^m$. So it has a kernel element $Z \ne 0$. Replacing $Z$ by $-Z$ if needed, $Z$ has a largest eigenvalue $\lambda > 0$. Put
$$ X(t) = V (I - t Z) V^{\mathsf T} . $$
Since $\langle A_i, V M V^{\mathsf T} \rangle = \langle V^{\mathsf T} A_i V, M \rangle$, we get $\langle A_i, X(t) \rangle = \langle A_i, X \rangle - t \cdot 0 = b_i$ for all $t$. For $\lvert t \rvert < 1/\lVert Z \rVert$ and for $0 \le t \le 1/\lambda$ the matrix $I - t Z$ is $\succeq 0$, so $X(t) \in F$. At $t^* = 1/\lambda$ the matrix $I - t^* Z$ is singular, and $X' = X(t^*)$ has rank at most $\operatorname{rank}(I - t^* Z) < r$.

If $X$ is a minimizer, then $t \mapsto \langle C, X(t) \rangle = \langle C, X \rangle - t \langle V^{\mathsf T} C V, Z \rangle$ is affine, and it has a minimum at the inner point $t = 0$ of an interval of feasible $t$. So it is constant, and $X'$ is a minimizer too.
:::

The theorem asks for no boundedness of $F$: the step uses only the largest eigenvalue of $Z$. For $m \le 2$ it gives $r \le 1$, and for $m \le 5$ it gives $r \le 2$. The bound is about one element: the opening example shows that $F$ also contains matrices of higher rank. The function `ReduceRank` of the program repeats the step. Its test starts from 50 random systems with $3 \le n \le 8$ and a matrix of full rank, and each time it ends with $r (r + 1)/2 \le m$ and every $\langle A_i, X \rangle$ unchanged up to $10^{-7}$.

## The elliptope

The *elliptope* is the set of $3 \times 3$ correlation matrices,
$$ \mathcal E = \Big\{ (a, b, c) : X = \begin{pmatrix} 1 & a & b \\ a & 1 & c \\ b & c & 1 \end{pmatrix} \succeq 0 \Big\} . $$
It is the case $n = 3$, $m = 3$, with the equations $X_{ii} = 1$. A matrix $x x^{\mathsf T}$ with $x \in \{ \pm 1 \}^3$ gives $(a, b, c) = (x_1 x_2, x_1 x_3, x_2 x_3)$, with product $abc = 1$. These are the four points $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$ and $(-1, -1, 1)$. Every point of rank 1 is of this form, since $X_{ii} = x_i^2 = 1$. The segment between two of them lies in the boundary: for instance, $\det X = 1 - 1 - 2 t^2 + 2 t^2 = 0$ at $(1, t, t)$ (@fig:cprg-elliptope).

::: figure fig:cprg-elliptope (The elliptope) {fig=c17-cprg-elliptope}
The set of $(a, b, c)$ that make the $3 \times 3$ correlation matrix positive semidefinite. Its four corners are the matrices of rank 1, and the six segments between them lie in the boundary. The dot is the minimizer $(-\frac12, -\frac12, -\frac12)$ of $a + b + c$, of rank 2.
:::

The bound $r \le 2$ of @thm:cprg-barvinok-pataki cannot be improved for minimizers. Minimize $a + b + c$ over $\mathcal E$. For $X \succeq 0$ we have $0 \le \mathbf 1^{\mathsf T} X \mathbf 1 = 3 + 2 (a + b + c)$, so $a + b + c \ge -\frac32$. Equality needs $\mathbf 1^{\mathsf T} X \mathbf 1 = 0$, so $X \mathbf 1 = 0$ by @thm:spec-square-root, which forces $a = b = c = -\frac12$. The only minimizer is $X = \frac32 I - \frac12 \mathbf 1 \mathbf 1^{\mathsf T}$, with eigenvalues $\frac32, \frac32, 0$ and rank 2. The four points of rank 1 give $a + b + c = 3$ or $-1$.

## Relaxations of quadratic problems

A quadratic problem is $\min \{ f_0(x) : f_i(x) = 0 , \ i = 1, \dots, k \}$ with quadratic functions $f_i$. With the matrices $M_{f_i}$ of @eq:cprg-homogenize and $Y = (x, 1)(x, 1)^{\mathsf T}$ we have $f_i(x) = \langle M_{f_i}, Y \rangle$. The *relaxation of Shor* drops the condition that $Y$ has rank 1:
$$ \min \{ \langle M_{f_0}, Y \rangle : \langle M_{f_i}, Y \rangle = 0 , \ i = 1, \dots, k , \ Y_{n+1, n+1} = 1 , \ Y \succeq 0 \} . $$ {#eq:cprg-shor}
Each feasible $x$ gives a feasible $Y$ with the same cost, so the relaxation has a value at most that of the problem. If it has a minimizer $y y^{\mathsf T}$ of rank 1, then $y_{n+1}^2 = 1$, and $x = y_{n+1} (y_1, \dots, y_n)$ solves the problem.

For $k = 1$ the relaxation has $m = 2$ equations. If it attains its minimum, then @thm:cprg-barvinok-pataki gives a minimizer of rank 1, and the relaxation is exact. For $f_1(x) = 1 - \lVert x \rVert^2$ the feasible set of @eq:cprg-shor has trace 2, so it is compact and the minimum exists. So the minimum of any quadratic function on the unit sphere equals the value of a semidefinite program.

::: remark rem:cprg-s-lemma-again (The S-lemma again)
The S-lemma has a second proof along these lines. Assume that the relaxation of $\min \{ f(x) : g(x) \ge 0 \}$ has a minimizer. The step of the proof keeps $\langle M_g, Y \rangle \ge 0$ for small $t$, and it either lowers the rank or makes the inequality an equation, after which part 2 applies with $m = 2$. So there is a minimizer of rank 1, and the value of the relaxation is $\min f \ge 0$. The certificate $\lambda$ then comes from an optimal solution of the dual program with the same value. That needs strong duality for semidefinite programs, the subject of Chapter 9, so we only sketch this route.
:::

## A cut problem

A cut of a graph with vertices $1, \dots, n$ and edge set $E$ is given by signs $x \in \{ \pm 1 \}^n$. Its size is the number of edges $ij$ with $x_i \ne x_j$, that is $\sum_{ij \in E} \frac12 (1 - x_i x_j) = \frac14 x^{\mathsf T} L x$. Here $L$ is the [[graph-laplacian|Laplacian matrix]], with $x^{\mathsf T} L x = \sum_{ij \in E} (x_i - x_j)^2$. The maximum cut problem maximizes this over $x$. Its relaxation and the dual are
$$ p = \max \{ \tfrac14 \langle L, X \rangle : X_{ii} = 1 , \ X \succeq 0 \} , \qquad d = \min \Big\{ \sum_i y_i : \operatorname{Diag}(y) - \tfrac14 L \succeq 0 \Big\} . $$ {#eq:cprg-cut}
Here $\sum_i y_i - \frac14 \langle L, X \rangle = \langle \operatorname{Diag}(y) - \frac14 L, X \rangle \ge 0$ because $\mathbb{S}^n_+$ is self-dual (@prop:cvxs-self-dual). Since $x x^{\mathsf T}$ is feasible for $p$, every cut is at most $p \le d$. The minimum in $d$ is attained, since the feasible set is closed and each feasible $y$ has $y_i \ge \frac14 L_{ii}$.

Take the cycle $C_5$, with the edges $\{ i, i + 1 \}$ modulo 5. Its largest cut is 4: going around the cycle, the sign changes an even number of times, so at most 4 of the 5 edges are cut, and $x = (1, -1, 1, -1, 1)$ cuts 4. The eigenvalues of $L$ are $2 - 2 \cos (2 \pi k/5)$, $k = 0, \dots, 4$, and the largest is $\lambda_1(L) = 2 - 2 \cos \frac{4 \pi}{5} = \frac{5 + \sqrt 5}{2}$.

- The dual point $y = \frac14 \lambda_1(L) \mathbf 1$ is feasible, since $\operatorname{Diag}(y) - \frac14 L = \frac14 (\lambda_1(L) I - L) \succeq 0$. Its value is $\frac54 \lambda_1(L) = \frac{5 (5 + \sqrt 5)}{8} \approx 4.5225$.
- The primal point $X_{ij} = \cos \frac{4 \pi (i - j)}{5}$ is $X = W W^{\mathsf T}$, where row $i$ of $W$ is $(\cos \frac{4 \pi i}{5}, \sin \frac{4 \pi i}{5})$. So $X \succeq 0$, $X_{ii} = 1$, and $X$ has rank 2. Each of the 5 edges adds $X_{ii} + X_{jj} - 2 X_{ij} = 2 - 2 \cos \frac{4 \pi}{5}$ to $\langle L, X \rangle$, so $\frac14 \langle L, X \rangle = \frac{5 (5 + \sqrt 5)}{8}$.

The two values agree, so $p = d = \frac{5 (5 + \sqrt 5)}{8}$, and both points are optimal. The bound exceeds the largest cut 4 by about $0.52$. The optimal $X$ has rank 2, as @thm:cprg-barvinok-pataki allows for $m = 5$. The test of the program checks the cut, $\lambda_1(L)$ and both values to $10^{-12}$.

::: check chk:cprg-rank
(a) What rank does @thm:cprg-barvinok-pataki guarantee for $\{ X \in \mathbb{S}^4_+ : \operatorname{tr} X = 1 , \ X_{12} = 0 , \ X_{34} = 0 \}$? Give such an element. (b) Show that $X = \frac12 \mathbf 1 \mathbf 1^{\mathsf T} + \frac12 I$ lies in the elliptope, and find its rank. (c) For the cycle $C_3$, find the largest cut and the bound $d$ of @eq:cprg-cut with $y = \frac14 \lambda_1(L) \mathbf 1$.
:::
