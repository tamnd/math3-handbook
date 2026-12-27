---
title: From the program to numbers
---

## An answer that is nearly right

The optimal vectors of the cycle with five vertices have the coordinate $\cos 144^\circ = -\frac{1 + \sqrt5}{4}$. This is not a fraction. So for a program with whole numbers as input, no machine that computes with fractions can print an exact solution. A solver returns a matrix that is nearly right: its diagonal is only close to 1, its smallest eigenvalue can be a little below 0, and its value is a little below the best one.

How long does this take? We state the known result without proof. Let the weights be rational numbers $w \ge 0$ with the sum $W$, and let $\varepsilon > 0$ be rational. Then a symmetric matrix $\tilde X$ with rational entries and
$$ \lvert \tilde x_{ii} - 1 \rvert \le \varepsilon \text{ for all } i , \qquad \tilde X + \varepsilon I \succeq 0 , \qquad \sum_{ij} w_{ij} \frac{1 - \tilde x_{ij}}{2} \ge \operatorname{sdp}(G, w) - \varepsilon W $$ {#eq:sdpr-inexact}
can be computed in a time that is polynomial in the length of the input and in $\log\frac1\varepsilon$. The ellipsoid method does it [@grotschellovaszschrijver1981], and so do interior-point methods [@nesterov1994; @vandenberghe1996], which are the practical choice. Section 9.7 of the volume on convex optimization has the idea of these methods for cone programs.

Is the ratio lost if the matrix is not exactly right? We repair the matrix. First add $\varepsilon$ to the diagonal, which makes it positive semidefinite. Then scale the vectors to length 1.

::: proposition prop:sdpr-accuracy (A small error costs little) {lean="none: the statement is about the output of a numerical method"}
Let $w \ge 0$ with $W > 0$, let $0 < \varepsilon < \frac14$, and let $\tilde X$ be a symmetric matrix with @eq:sdpr-inexact. Put $e_i = \tilde x_{ii} + \varepsilon$ and
$$ X' = D^{-1/2} ( \tilde X + \varepsilon I ) D^{-1/2} \quad \text{with} \quad D = \operatorname{Diag}(e_1, \dots, e_n) . $$
Then $X'$ is feasible for @eq:sdpr-cut-program, and its value is at least $(1 - 4\varepsilon) \operatorname{sdp}(G, w)$. If its vectors are rounded by a random plane, the expected weight of the cut is at least $(1 - 4 \varepsilon) \, \alpha_{\mathrm{GW}} \operatorname{opt}$. For $\varepsilon = 10^{-4}$ this is more than $0.878 \operatorname{opt}$.
:::

::: proof
We have $1 \le e_i \le 1 + 2\varepsilon$, so the division is allowed. The matrix $X'$ has the diagonal entries $\frac{\tilde x_{ii} + \varepsilon}{e_i} = 1$. It is positive semidefinite, because $z^{\mathsf T} X' z$ is the quadratic form of $\tilde X + \varepsilon I$ at the vector $D^{-1/2} z$.

*The value.* Let $i \neq j$. The matrix $\tilde X + \varepsilon I$ is a table of inner products of vectors with the lengths $\sqrt{e_i}$. So $\lvert \tilde x_{ij} \rvert \le \sqrt{e_i e_j}$, and
$$ \lvert x'_{ij} - \tilde x_{ij} \rvert = \lvert \tilde x_{ij} \rvert \Bigl( 1 - \frac{1}{\sqrt{e_i e_j}} \Bigr) \le \sqrt{e_i e_j} - 1 \le 2 \varepsilon . $$
So the sum $\sum_{ij} w_{ij} \frac12 (1 - x_{ij})$ changes by at most $\sum_{ij} w_{ij} \cdot \frac12 \cdot 2\varepsilon = \varepsilon W$ when we go from $\tilde X$ to $X'$, and the value of $X'$ is at least $\operatorname{sdp}(G, w) - 2\varepsilon W$. A coin gives a cut with the expected weight $\frac12 W$, so $W \le 2 \operatorname{opt} \le 2 \operatorname{sdp}(G, w)$. This proves the first claim. The second claim is @thm:sdpr-goemans-williamson for the vectors of $X'$. For $\varepsilon = 10^{-4}$ the factor is larger than $0.9996 \cdot 0.87856 > 0.8782$.
:::

The square roots in $D^{-1/2}$ and the coordinates of the vectors are not rational either. A machine rounds them, and this is one more error of the same kind, which can be made as small as we like. The random plane needs only the directions of the vectors, so the program can skip the scaling.

The repair of the dual is even simpler. If $\operatorname{Diag}(y) - \frac14 L$ has a smallest eigenvalue a little below 0, add a small number to all $y_i$. The sum grows by $n$ times this number, and then it is a correct upper bound. Section 11.9 does this with exact fractions.

## Solutions with few dimensions

The vectors of @eq:sdpr-cut-program can have up to $n$ coordinates. The best vectors for the cycle with five vertices needed only two. This is no accident.

First an example. A graph has three vertices and only the edge 12, with the weight 1. The program wants $v_1 = -v_2$, and $v_3$ is free. Take $v_1 = (1, 0)$, $v_2 = (-1, 0)$ and $v_3 = (0, 1)$. Now turn $v_3$ slowly to $v_1$. The value stays 1, since no edge sees $v_3$. When $v_3$ arrives at $v_1$, all vectors are on one line. We have lost a dimension and nothing else. In the picture of the $3 \times 3$ matrices we walk along a segment of optimal solutions to its end, see @fig:sdpr-rank.

::: figure fig:sdpr-rank {fig=c7-sdpr-rank width=0.95}
(a) The $3 \times 3$ matrices again. For a graph with the single edge 12, all points of the thick segment with $x_{12} = -1$ are optimal. The point $X$ in the middle has rank 2, and the walk along the arrow ends at a corner of rank 1. (b) The largest rank $r$ with $r(r+1)/2 \le n$ (solid steps) stays below the dashed curve $\sqrt{2n}$. For the largest cut in a graph with $n$ vertices, this many dimensions are enough.
:::

::: theorem thm:sdpr-low-rank (An optimal solution of low rank) {lean="none: Mathlib has no semidefinite programs"}
Let $C, A_1, \dots, A_m$ be symmetric $n \times n$ matrices and $b \in \mathbb{R}^m$. Suppose that the program
$$ \max \, \langle C, X \rangle \quad \text{subject to} \quad \langle A_k, X \rangle = b_k \ \text{ for } k = 1, \dots, m , \quad X \succeq 0 $$ {#eq:sdpr-general}
has an optimal solution. Then it has an optimal solution whose rank $r$ satisfies $\frac{r(r+1)}{2} \le m$.
:::

::: proof
Take an optimal solution $X$ with the smallest rank $r$. Suppose that $\frac{r(r+1)}{2} > m$. By @prop:sdpr-gram we can write $X = V V^{\mathsf T}$ with an $n \times r$ matrix $V$, whose rows are the vectors.

*A direction.* We look for a symmetric $r \times r$ matrix $Z \neq 0$ with
$$ \langle V^{\mathsf T} A_k V , Z \rangle = 0 \quad \text{for } k = 1, \dots, m . $$
These are $m$ linear equations for the $\frac{r(r+1)}{2}$ free entries of $Z$. There are more unknowns than equations, so such a $Z$ exists. If needed, replace $Z$ by $-Z$, so that $Z$ has a negative eigenvalue.

*A walk.* Let $X(t) = V (I + tZ) V^{\mathsf T}$. For all real $t$ we have $\langle A_k, X(t) \rangle = \langle A_k, X \rangle + t \langle V^{\mathsf T} A_k V, Z \rangle = b_k$. For small $\lvert t \rvert$ the matrix $I + tZ$ is positive definite, so $X(t) \succeq 0$ is feasible for small positive and for small negative $t$. The value
$$ \langle C, X(t) \rangle = \langle C, X \rangle + t \, \langle V^{\mathsf T} C V, Z \rangle $$
is linear in $t$, and it is largest at $t = 0$ among all small $t$ of both signs. So the factor of $t$ is 0, and the value never changes.

*The end.* Let $\mu < 0$ be the smallest eigenvalue of $Z$. At $t = -\frac1\mu > 0$ the matrix $I + tZ$ has the smallest eigenvalue $1 + t\mu = 0$. It is still positive semidefinite, but its rank is less than $r$. So $X(t)$ is an optimal solution with a rank below $r$. This contradicts the choice of $X$.
:::

An optimal solution as in the theorem is a **low-rank solution**. The proof is also a method: walk until an eigenvalue is 0, and repeat. For the largest cut there is one equation $x_{ii} = 1$ for each vertex, so $m = n$. Then $r^2 < r(r + 1) \le 2n$, and vectors in fewer than $\sqrt{2n}$ dimensions are enough. For $n = 100$ this is $r \le 13$. For $n = 5$ it is $r \le 2$, which agrees with the vectors in the plane.

The rank 1 would be a cut, and the theorem does not promise it. If @eq:sdpr-cut-program had an optimal solution of rank 1 for each graph, a fast method would solve an NP-hard problem.

::: check chk:sdpr-solve
1. A solver returns numbers close to 1 on the diagonal, and its matrix has the smallest eigenvalue $-10^{-3}$. Its value is 50.02. Is 50.02 an upper bound for the largest cut?
2. How many dimensions does the theorem allow for the largest cut in graphs with 3 and with 10 vertices?
3. In the proof of @thm:sdpr-low-rank, where do we need that $X$ is optimal and not only feasible?
:::
