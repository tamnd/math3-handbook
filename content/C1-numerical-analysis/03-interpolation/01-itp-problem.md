---
title: The interpolation problem
---

A table gives $\sin x$ at $x = 0, 0.5, 1, 1.5$, and we want $\sin 0.7$. The cubic through the four points gives $0.64329$ against $\sin 0.7 = 0.64422$. Tables of this kind were the first use of interpolation. Today it is the base of quadrature (Chapter 6), of methods for differential equations (Chapter 11) and of the representation of functions in a computer.

## The Vandermonde system

Let $x_0, \dots, x_n$ be distinct real numbers, the nodes, and let $f_0, \dots, f_n$ be values. We look for a polynomial $p$ of degree at most $n$ with
$$ p(x_i) = f_i \qquad (i = 0, \dots, n) . $$ {#eq:itp-problem}
By S17 this interpolating polynomial exists and is unique (@thm:rft-interpolation). Write $\mathcal{P}_n$ for the polynomials of degree at most $n$. With $p(x) = a_0 + a_1 x + \dots + a_n x^n$ the conditions @eq:itp-problem are a linear system for the coefficients.

::: definition def:itp-vandermonde (Vandermonde matrix)
The **Vandermonde matrix** of the nodes $x_0, \dots, x_n$ is the $(n + 1) \times (n + 1)$ matrix $V$ with the entries $V_{ij} = x_i^{j}$, $i, j = 0, \dots, n$:
$$ V = \begin{pmatrix} 1 & x_0 & x_0^2 & \cdots & x_0^n \\ \vdots & \vdots & \vdots & & \vdots \\ 1 & x_n & x_n^2 & \cdots & x_n^n \end{pmatrix} , \qquad V \mathbf{a} = \mathbf{f} . $$ {#eq:itp-vandermonde}
:::

::: lean def:itp-vandermonde
:::

::: proposition prop:itp-vandermonde-det (The Vandermonde determinant)
$$ \det V = \prod_{0 \le i < j \le n} (x_j - x_i) . $$
So $V$ is invertible exactly when the nodes are distinct, and then @eq:itp-problem has exactly one solution in $\mathcal{P}_n$.
:::

::: proof
By induction on $n$; for $n = 0$ both sides are $1$. Replace $x_n$ by a variable $t$ in the last row. Expansion along this row shows that $D(t) = \det V$ is a polynomial in $t$ of degree at most $n$, and its coefficient of $t^n$ is the Vandermonde determinant of $x_0, \dots, x_{n - 1}$. For $t = x_i$, $i < n$, two rows are equal, so $D(x_i) = 0$. Hence $D(t) = c \prod_{i < n} (t - x_i)$ with $c$ the coefficient of $t^n$, and the induction hypothesis gives $c = \prod_{0 \le i < j \le n - 1} (x_j - x_i)$. Put $t = x_n$.
:::

::: lean prop:itp-vandermonde-det
:::

::: example ex:itp-four-points (A cubic from the Vandermonde system)
For the nodes $-1, 0, 1, 2$ and the values $2, 1, 2, 7$ the system is
$$ \begin{pmatrix} 1 & -1 & 1 & -1 \\ 1 & 0 & 0 & 0 \\ 1 & 1 & 1 & 1 \\ 1 & 2 & 4 & 8 \end{pmatrix} \mathbf{a} = \begin{pmatrix} 2 \\ 1 \\ 2 \\ 7 \end{pmatrix} . $$
The second row gives $a_0 = 1$. The first and third give $a_2 = 1$ and $a_1 + a_3 = 0$, and the last gives $2 a_1 + 8 a_3 = 2$. So $a_3 = 1/3$, $a_1 = -1/3$ and $p(x) = 1 - x/3 + x^2 + x^3/3$. The determinant is $1 \cdot 2 \cdot 3 \cdot 1 \cdot 2 \cdot 1 = 12$.
:::

A non-example: with five data points and a cubic, the system @eq:itp-vandermonde has five rows and four columns. It has no solution in general, and the best fit in the sense of least squares (A1) does not pass through the points. Interpolation asks for as many coefficients as conditions.

## The Lagrange basis

The [[lagrange-basis|Lagrange basis]] of A2 solves @eq:itp-problem without a system. For the nodes $x_0, \dots, x_n$ let
$$ \ell_j(x) = \prod_{k \ne j} \frac{x - x_k}{x_j - x_k} \qquad (j = 0, \dots, n) . $$ {#eq:itp-lagrange}
Then $\ell_j(x_i) = 1$ if $i = j$ and $0$ otherwise, so
$$ p(x) = \sum_{j = 0}^{n} f_j \, \ell_j(x) $$ {#eq:itp-lagrange-form}
solves the problem. In this basis the matrix of @eq:itp-problem is the identity. @fig:itp-lagrange-basis shows the six basis polynomials of the nodes $0, 1, \dots, 5$.

::: figure fig:itp-lagrange-basis {fig=c1-itp-lagrange-basis width=0.9}
The Lagrange basis polynomials $\ell_0, \dots, \ell_5$ of the nodes $0, 1, \dots, 5$, with $\ell_2$ in the accent colour. Each is $1$ at its own node and $0$ at the others. Near the ends of the interval they swing from $-0.86$ to $1.26$; @sec:itp-runge measures this swing.
:::

Applied to $f = 1$, @eq:itp-lagrange-form gives $\sum_j \ell_j(x) = 1$ for every $x$, since the constant $1$ is its own interpolant. @sec:itp-barycentric uses this identity.

## The monomial basis is badly conditioned

Uniqueness says that the three ways describe one polynomial. They are not equal in a computer. The columns $x^{j}$ of @eq:itp-vandermonde look more and more alike on $[0, 1]$ as $j$ grows, so the matrix is close to a singular one. @fig:itp-vandermonde shows its condition number $\kappa_2(V)$, which grows geometrically with $n$.

::: figure fig:itp-vandermonde {fig=c1-itp-vandermonde width=0.9}
The condition number $\kappa_2(V)$ of the Vandermonde matrix against $n$, on a scale of powers of ten, for $n + 1$ equally spaced nodes of $[0, 1]$, of $[-1, 1]$ (dashed) and for the Chebyshev points of @sec:itp-runge (accent). Each curve grows geometrically. The curve of $[0, 1]$ passes $10^{14}$ at $n = 17$.
:::

By A1, a backward stable solver of $V \mathbf{a} = \mathbf{f}$ loses about $\log_{10} \kappa_2(V)$ digits in $\mathbf{a}$. With $u = 2^{-53}$ (Chapter 1) and 20 equally spaced nodes in $[0, 1]$, nothing is left. Interpolation itself is not ill conditioned: @sec:itp-runge shows that on good points the values of $p$ depend well on the data. The fault is the basis.

::: pitfall pit:itp-monomial
Do not compute an interpolating polynomial by solving the Vandermonde system and then evaluating $\sum a_j x^{j}$. Use the barycentric formula or Newton's form of the next two sections.
:::

::: check chk:itp-problem
1. Compute $\det V$ for the nodes $0, 1, 3$.
2. Write $\ell_1$ for the nodes $0, 1, 3$, and check that $\ell_1(0) = \ell_1(3) = 0$.
3. Why is the interpolating polynomial of degree at most $n$ through $n + 1$ points of the graph of a polynomial $q \in \mathcal{P}_n$ equal to $q$?
:::
