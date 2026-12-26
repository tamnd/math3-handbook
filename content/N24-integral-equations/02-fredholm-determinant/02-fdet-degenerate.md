---
title: Degenerate kernels
---

Some integral equations are finite systems from the start. In the equation
$$ u(x) - \lambda \int_0^1 (xy + x^2 y^2) \, u(y) \, dy = 1 $$ {#eq:fdet-degenerate-example}
the integral is $c_1 x + c_2 x^2$ with the two numbers $c_1 = \int_0^1 y\,u(y)\,dy$ and $c_2 = \int_0^1 y^2 u(y)\,dy$. So we have only two unknowns.

::: definition def:fdet-degenerate (Degenerate kernels and characteristic values)
Let $[a, b]$ be an interval, and let $k$ be a continuous function on $[a, b]^2$ with the operator $(Ku)(x) = \int_a^b k(x, y) \, u(y) \, dy$.

1. The kernel $k$ is a [[degenerate-kernel]] if there are continuous functions $a_1, \dots, a_N$ and $b_1, \dots, b_N$ on $[a, b]$ with $k(x, y) = \sum_{i=1}^N a_i(x) \, b_i(y)$.
2. A number $\lambda \in \mathbb{C}$ is a [[characteristic-value|characteristic value]] of $k$ if there is a continuous $u \ne 0$ with $u = \lambda K u$.
:::

A characteristic value is never 0, and $\lambda$ is a characteristic value exactly when $\mu = \frac1\lambda$ is an eigenvalue of $K$. Fredholm's equation has the parameter in front of the integral, so his determinant sees $\lambda$ and not $\mu$.

::: proposition prop:fdet-degenerate (A degenerate kernel is a matrix) {lean="none: the library has the determinant identity for matrices but not integral operators with such kernels"}
Let $k(x, y) = \sum_{i=1}^N a_i(x) \, b_i(y)$ with continuous $a_i, b_i$ on $[a, b]$, let $g$ be continuous and $\lambda \in \mathbb{C}$. Put
$$ A = (A_{ij}) , \quad A_{ij} = \int_a^b b_i(y) \, a_j(y) \, dy , \qquad \beta_i = \int_a^b b_i(y) \, g(y) \, dy . $$

1. If $u$ is a continuous solution of $u - \lambda K u = g$, then the vector $c$ with $c_i = \int_a^b b_i u$ solves $(I - \lambda A) c = \beta$. If $c$ solves this system, then $u = g + \lambda \sum_j c_j a_j$ solves the integral equation. For $\lambda \neq 0$ these two maps between the solutions $u$ and the solutions $c$ are inverse to each other.
2. If $\det(I - \lambda A) \ne 0$, then the integral equation has exactly one continuous solution for each $g$.
3. If $\det(I - \lambda A) = 0$, then $\lambda$ is a characteristic value, and the solutions of $u = \lambda K u$ form a space of the dimension $\dim \ker (I - \lambda A)$.
:::

::: proof
For each continuous $u$ we have $Ku = \sum_j c_j a_j$ with $c_j = \int b_j u$. If $u = g + \lambda \sum_j c_j a_j$ with these $c_j$, multiply by $b_i$ and integrate. This gives $c_i = \beta_i + \lambda \sum_j A_{ij} c_j$, which is the system.

Conversely, let $c$ solve the system and define $u = g + \lambda \sum_j c_j a_j$. Then $\int b_i u = \beta_i + \lambda \sum_j A_{ij} c_j = c_i$. So $Ku = \sum_j c_j a_j$, and $u = g + \lambda K u$.

The last computation also shows that $c \mapsto u \mapsto \big(\int b_i u\big)$ is the identity. The first one shows that $u \mapsto c \mapsto g + \lambda \sum_j c_j a_j = u$ is the identity. This proves part 1. For $\lambda = 0$ both sides have exactly one solution. Parts 2 and 3 follow from linear algebra, part 3 with $g = 0$ and $\beta = 0$. Here the two maps are linear, so they keep the dimension, and $\lambda \ne 0$ since $\det I = 1$.
:::

The number $\det(I - \lambda A)$ is the first Fredholm determinant of this chapter. It is a polynomial in $\lambda$ of degree at most $N$ with the value 1 at $\lambda = 0$. The functions $a_i, b_i$ are not unique, but @sec:fdet-series shows that the polynomial depends only on $k$.

::: example ex:fdet-two-unknowns (Two unknowns)
For @eq:fdet-degenerate-example take $a_1 = x$, $a_2 = x^2$ and $b_1 = y$, $b_2 = y^2$. Then
$$ A = \begin{bmatrix} \frac13 & \frac14 \\ \frac14 & \frac15 \end{bmatrix} , \qquad \det(I - \lambda A) = 1 - \frac{8}{15} \lambda + \frac{1}{240} \lambda^2 . $$
The zeros are $\lambda = 64 \pm 4\sqrt{241}$, about $1.9033$ and $126.0967$. For $\lambda = 1$ the determinant is $\frac{113}{240}$. With $g = 1$ we have $\beta = (\frac12, \frac13)$, and the system has the solution $c = \big(\frac{116}{113}, \frac{250}{339}\big)$. So
$$ u(x) = 1 + \frac{116}{113}\,x + \frac{250}{339}\,x^2 . $$
:::

::: example ex:fdet-no-characteristic (No characteristic value at all)
Take $k(x, y) = \sin x \cos y$ on $[0, 2\pi]$. Here $N = 1$ and $A_{11} = \int_0^{2\pi} \cos y \sin y \, dy = 0$. So $\det(I - \lambda A) = 1$ for all $\lambda$, and $k$ has no characteristic value. The equation $u - \lambda K u = g$ has for each $\lambda$ the one solution $u(x) = g(x) + \lambda \sin x \int_0^{2\pi} g(y) \cos y \, dy$. A matrix behaves in the same way when all its eigenvalues are 0.
:::

::: figure fig:fdet-degenerate {fig=n24-fdet-degenerate width=0.82}
After the integral is replaced by a sum with $n$ nodes, a degenerate kernel is a product of a tall matrix with the columns $a_j(x_i)$ and a wide matrix with the rows $b_i(x_j)$. The product in the other order is a small matrix of size $N$, and it is close to $A$.
:::

@fig:fdet-degenerate shows the reason for the small system. For matrices the two orders of a product have the same determinant in the following sense. We use this identity often.

::: lemma lem:fdet-sylvester (Two orders of a product)
Let $P$ be an $n \times N$ matrix and $Q$ an $N \times n$ matrix with complex entries. Then $\det(I_n - PQ) = \det(I_N - QP)$.
:::

::: proof
Multiply the block matrix $M = \begin{bmatrix} I_n & P \\ Q & I_N \end{bmatrix}$ in two ways:
$$ M \begin{bmatrix} I_n & 0 \\ -Q & I_N \end{bmatrix} = \begin{bmatrix} I_n - PQ & P \\ 0 & I_N \end{bmatrix} , \qquad \begin{bmatrix} I_n & 0 \\ -Q & I_N \end{bmatrix} M = \begin{bmatrix} I_n & P \\ 0 & I_N - QP \end{bmatrix} . $$
The factor has the determinant 1. So $\det M$ equals both $\det(I_n - PQ)$ and $\det(I_N - QP)$.
:::

::: pitfall pit:fdet-lambda-side (Where the parameter stands)
Books on operators write $(\mu I - K) u = g$, and Fredholm's equation is $(I - \lambda K) u = g$. The two are the same for $\mu = \frac1\lambda$, up to a factor on the right side. A large $\lambda$ is a small $\mu$. The eigenvalues $\mu_j$ come close to 0, so the characteristic values $\lambda_j$ go to infinity, as the zeros of an entire function do.
:::

::: check chk:fdet-degenerate
1. Find the matrix $A$ and $\det(I - \lambda A)$ for $k(x, y) = 1 + xy$ on $[-1, 1]$.
2. Write $k(x, y) = \cos(x - y)$ on $[0, 2\pi]$ as a degenerate kernel, and find its characteristic values with the dimension of the spaces of solutions.
3. For the kernel $xy$ on $[0, 1]$ and $\lambda = 3$, find a continuous $g$ for which $u - \lambda K u = g$ has no solution.
:::
