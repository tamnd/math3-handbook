---
title: Linear equations and the Neumann series
---

Let $V$ be a Banach space and let $T \in L(V)$ be a bounded linear map. We want to solve the equation
$$ x - Tx = y $$ {#eq:cmap-linear}
for a given $y \in V$. Written as $x = Tx + y$, it asks for a fixed point of the map $F(x) = Tx + y$. Since $F(x) - F(x') = T(x - x')$, the map $F$ is a Lipschitz map with the constant $\lVert T \rVert$. So if $\lVert T \rVert < 1$, then @thm:cmap-banach gives exactly one solution, for each $y$.

The iterates of $F$ from $x_0 = 0$ are $x_1 = y$, $x_2 = Ty + y$, and in general
$$ x_n = y + Ty + T^2 y + \cdots + T^{n-1} y . $$
So the solution is the sum of the series $\sum_k T^k y$. The next proposition sums the series of operators itself, in the Banach space $L(V)$, and finds the inverse of $I - T$, where $I$ is the identity map of $V$.

::: proposition prop:cmap-neumann (The Neumann series)
Let $V$ be a Banach space and let $T \in L(V)$ with $\sum_{k \ge 0} \lVert T^k \rVert < \infty$. This holds when $\lVert T \rVert < 1$. Then $I - T$ is a bijection of $V$, its inverse is bounded, and
$$ (I - T)^{-1} = \sum_{k = 0}^\infty T^k \quad \text{in } L(V) . $$
If $\lVert T \rVert < 1$, then $\lVert (I - T)^{-1} \rVert \le 1/(1 - \lVert T \rVert)$.
:::

::: proof
If $\lVert T \rVert < 1$, then $\lVert T^k \rVert \le \lVert T \rVert^k$ by @thm:nsp-bounded-continuous, so the series of norms converges by comparison with a geometric series. The space $L(V)$ is a Banach space by the same theorem. So by @thm:nsp-absolute-series the series $\sum_k T^k$ converges in $L(V)$ to an operator $S$, with $\lVert S \rVert \le \sum_k \lVert T^k \rVert$. For $\lVert T \rVert < 1$ this is at most $\sum_k \lVert T \rVert^k = 1/(1 - \lVert T \rVert)$.

Let $S_n = \sum_{k=0}^{n} T^k$. The sum telescopes:
$$ (I - T) S_n = S_n (I - T) = I - T^{n+1} . $$
The terms of a convergent series tend to $0$, so $\lVert T^{n+1} \rVert \to 0$. Multiplication by the fixed operator $I - T$ is a bounded linear map of $L(V)$, so it is continuous, and $(I - T) S_n \to (I - T) S$. In the limit, $(I - T) S = S (I - T) = I$. So $I - T$ is a bijection with the inverse $S$.
:::

::: lean prop:cmap-neumann
:::

The series $\sum_k T^k$ is the **Neumann series** of $T$. It is the geometric series $1/(1 - t) = \sum t^k$, with an operator in place of the number $t$. Its partial sums are the iterates above, so @prop:cmap-a-posteriori gives an error bound for them. The condition $\sum \lVert T^k \rVert < \infty$ is weaker than $\lVert T \rVert < 1$. @sec:cmap-integral-equations uses it for operators whose powers shrink fast while the operator itself is not small.

The proposition also shows that a bounded operator close to an invertible one is invertible. This fact returns in Chapter 11, in the proof of the inverse function theorem.

::: corollary cor:cmap-invertible-open (Small changes keep an inverse)
Let $V$ be a Banach space, and let $A \in L(V)$ have a bounded inverse. If $B \in L(V)$ satisfies $\lVert B - A \rVert < 1/\lVert A^{-1} \rVert$, then $B$ has a bounded inverse too.
:::

::: proof
Write $B = A(I - T)$ with $T = A^{-1}(A - B)$. Then $\lVert T \rVert \le \lVert A^{-1} \rVert \, \lVert A - B \rVert < 1$, so $I - T$ has a bounded inverse by @prop:cmap-neumann. So $B$ has the bounded inverse $(I - T)^{-1} A^{-1}$.
:::

::: lean cor:cmap-invertible-open
:::

## The Jacobi iteration

Let $A$ be an $n \times n$ matrix with the entries $a_{ij}$, and let $b \in \mathbb{R}^n$. The system $Ax = b$ can be solved for the unknowns on the diagonal. If all $a_{ii} \ne 0$, then the $i$-th equation is
$$ x_i = \frac{1}{a_{ii}} \Big( b_i - \sum_{j \ne i} a_{ij} x_j \Big) . $$
The [Jacobi iteration]{.idx} puts the old values of all unknowns into the right side and computes new values. In matrix form, write $A = D + R$, where $D$ is the diagonal part of $A$. Then the step is $x \mapsto Tx + D^{-1} b$, with $T = -D^{-1} R$. The matrix $T$ has the entries $-a_{ij}/a_{ii}$ off the diagonal and $0$ on it.

The matrix $A$ is strictly diagonally dominant by rows if $|a_{ii}| > \sum_{j \ne i} |a_{ij}|$ for each $i$. For the max norm on $\mathbb{R}^n$ the norm of a matrix is its largest row sum (@ex:nsp-operators). So
$$ \lVert T \rVert_\infty = \max_i \frac{1}{|a_{ii}|} \sum_{j \ne i} |a_{ij}| < 1 , $$
and @thm:cmap-banach gives the following. If $A$ is strictly diagonally dominant by rows, then $Ax = b$ has exactly one solution, and the Jacobi iterates converge to it from each start, with the constant $L = \lVert T \rVert_\infty$ in the error bounds.

::: example ex:cmap-jacobi (A Jacobi iteration)
Take the system $4x + y = 9$, $2x + 5y = 9$, with the solution $(2, 1)$. The matrix is strictly diagonally dominant by rows, with $L = \max(\tfrac14, \tfrac25) = \tfrac25$. The step is
$$ (x, y) \mapsto \big( \tfrac14 (9 - y), \ \tfrac15 (9 - 2x) \big) . $$
From $(0, 0)$ the iterates are $(2.25, 1.8)$, $(1.8, 0.9)$, $(2.025, 1.08)$, $(1.98, 0.99)$ and $(2.0025, 1.008)$. @fig:cmap-jacobi shows them. The last step has the size $0.0225$, so the a posteriori bound is $\tfrac{0.4}{0.6} \cdot 0.0225 = 0.015$. The true error is $0.008$.
:::

::: figure fig:cmap-jacobi {fig=n3-cmap-jacobi width=0.6}
The Jacobi iterates of the system $4x + y = 9$, $2x + 5y = 9$ from the origin. The two lines are the solution sets of the two equations, and they meet at $(2, 1)$. The iterates jump to alternate sides of the solution, and the distance to it shrinks by a factor of at most $\tfrac25$ at each step.
:::

Each step of the iteration needs one product of $R$ with a vector. For a large system with few nonzero entries in each row, a step is cheap, much cheaper than Gaussian elimination. The method of Gauss and Seidel uses each new value as soon as it is known. It also converges for strictly diagonally dominant matrices (@exr:cmap-jacobi-practice).

::: check chk:cmap-linear
1. Find the Neumann series of the matrix $T$ with the rows $(0, a)$ and $(0, 0)$, and the inverse of $I - T$. For which $a$ does the series converge?
2. Is the matrix with the rows $(3, 1, 1)$, $(1, 3, 1)$ and $(1, 1, 3)$ strictly diagonally dominant by rows? Find $L$ for its Jacobi iteration.
3. Let $\lVert T \rVert = \tfrac12$. Bound $\lVert (I - T)^{-1} - (I + T) \rVert$.
:::
