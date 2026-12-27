---
title: Zeros
---

## Real, simple and interlaced

@fig:opol-interlacing shows the zeros of the first eight Legendre polynomials. All of them are real and different, and they lie inside $(-1, 1)$. The zeros in one row separate the zeros in the next row. This holds for all measures.

::: figure fig:opol-interlacing {fig=n23-opol-interlacing width=0.9}
The zeros of $p_1, \dots, p_8$ for the Legendre weight, one row for each degree. Between two dots of a row next to each other there is exactly one dot of the row before.
:::

Let $I$ be the smallest closed interval that contains the support of $\mu$. It can be bounded, a half-line or $\mathbb{R}$. The support is infinite, so $I$ has interior points.

::: theorem thm:opol-zeros (Zeros of orthonormal polynomials) {lean="none: Mathlib has no orthogonal polynomials of a measure"}
Let $n \ge 1$.

1. The polynomial $p_n$ has $n$ different real zeros. All of them are simple and lie in the interior of $I$.
2. Between two zeros of $p_{n+1}$ next to each other there is exactly one zero of $p_n$.
:::

::: proof
*Part 1.* Let $y_1 < \dots < y_m$ be the points in the interior of $I$ at which $p_n$ changes its sign. Suppose that $m < n$. Let $q(x) = (x - y_1) \cdots (x - y_m)$, with $q = 1$ for $m = 0$. Then $p_n q$ does not change its sign in the interior of $I$, and by continuity not in $I$. As $q$ has a degree less than $n$, $\int p_n q \, d\mu = 0$. So $p_n q = 0$ almost everywhere for $\mu$ (@prop:lint-zero-ae), and as in @sec:opol-recurrence $p_n q$ vanishes on the support. This is an infinite set, so $p_n q = 0$, and this is false. So $m \ge n$. A polynomial of degree $n$ has at most $n$ zeros, so $m = n$ and all zeros are simple.

*Part 2.* By @eq:opol-cd-diagonal and $p_0^2 > 0$, for all real $x$
$$ p_{n+1}'(x) \, p_n(x) - p_n'(x) \, p_{n+1}(x) > 0 . $$ {#eq:opol-wronskian}
At a zero of $p_{n+1}$ this gives $p_{n+1}' \, p_n > 0$. Let $x < x'$ be two zeros of $p_{n+1}$ next to each other. The zeros are simple, so $p_{n+1}'(x)$ and $p_{n+1}'(x')$ have different signs. So $p_n(x)$ and $p_n(x')$ have different signs too, and $p_n$ has a zero in $(x, x')$. There are $n$ such intervals, and $p_n$ has $n$ zeros. So each interval has exactly one.
:::

If the support has a gap, the zeros almost avoid it.

::: example ex:opol-gap (A measure with a gap)
Let $\mu((c, d)) = 0$. Then $p_n$ has at most one zero in $(c, d)$. For let $x_1 < x_2$ be two zeros in $(c, d)$, and let $q = p_n/((x - x_1)(x - x_2))$. This is a polynomial of degree $n - 2$, so
$$ 0 = \int p_n \, q \, d\mu = \int (x - x_1)(x - x_2) \, q(x)^2 \, d\mu(x) . $$
But $(x - x_1)(x - x_2) > 0$ for all $x$ outside $(c, d)$, so the integral is positive. This is a contradiction.

Now let $\mu$ be $dx$ on $[-2, -1] \cup [1, 2]$. The measure is symmetric. So the zeros of $p_n$ are symmetric (@exr:opol-symmetric), and $p_n$ has the zero 0 for odd $n$ and no zero in the gap for even $n$. The zeros of $p_4$ are $\pm 1.24815$ and $\pm 1.81870$, and the zeros of $p_5$ are $0$, $\pm 1.31058$ and $\pm 1.84886$. The numbers of the recurrence are $b_n = 0$ and
$$ a_1, \dots, a_6 = 1.52753, \; 0.56904, \; 1.48607, \; 0.51995, \; 1.49503, \; 0.50846 . $$
They do not tend to one limit, as they do for the Legendre weight. The numbers with odd $n$ approach $\frac32$ and the others approach $\frac12$. The period 2 is the trace of the gap.
:::

## The Jacobi matrix

The recurrence for $n = 0, 1, 2, \dots$ is a system of linear equations. Its matrix is symmetric and has three diagonals. For $n \ge 1$ the $n \times n$ **Jacobi matrix** of $\mu$ is
$$ J_n = \begin{pmatrix} b_0 & a_1 & & & \\ a_1 & b_1 & a_2 & & \\ & a_2 & b_2 & \ddots & \\ & & \ddots & \ddots & a_{n-1} \\ & & & a_{n-1} & b_{n-1} \end{pmatrix} . $$ {#eq:opol-jacobi-matrix}
This is not the matrix of partial derivatives, which has the same name. All places without a number are 0. @fig:opol-matrix shows how the matrices lie in each other: the first $n$ rows and columns of $J_{n+1}$ are $J_n$.

::: figure fig:opol-matrix {fig=n23-opol-matrix width=0.55}
The Jacobi matrix $J_5$. The blocks $J_2$, $J_3$ and $J_4$ stand in its upper left corner. All places outside the three diagonals are 0.
:::

::: proposition prop:opol-jacobi-matrix (Zeros are eigenvalues) {lean="none: Mathlib has no orthogonal polynomials of a measure"}
Let $n \ge 1$ and $v(x) = (p_0(x), p_1(x), \dots, p_{n-1}(x))^T$. Let $e_n$ be the last vector of the standard basis.

1. For all complex $x$, $J_n v(x) = x \, v(x) - a_n \, p_n(x) \, e_n$.
2. The eigenvalues of $J_n$ are the $n$ zeros of $p_n$. The eigenspace of the zero $x_k$ has the dimension 1, and $v(x_k)$ spans it. Its length satisfies $|v(x_k)|^2 = K_n(x_k, x_k) = 1/\lambda_n(x_k)$.
3. $p_n(x) = \kappa_n \det(x I - J_n)$.
:::

::: proof
Row number $j + 1$ of the vector $J_n v(x)$ is $a_j \, p_{j-1} + b_j \, p_j + a_{j+1} \, p_{j+1}$ for $j < n - 1$, and this is $x \, p_j$. In the last row the term $a_n \, p_n$ is missing. This is part 1. If $p_n(x_k) = 0$, then $J_n v(x_k) = x_k \, v(x_k)$, and $v(x_k) \ne 0$ because its first entry is $p_0 > 0$. So the $n$ different zeros are eigenvalues. An $n \times n$ matrix has at most $n$ eigenvalues, so these are all, and each eigenspace has the dimension 1 (@cor:distinct-eigenvalues). The length is the definition of $K_n$. In part 3 both $p_n/\kappa_n$ and $\det(x I - J_n)$ are polynomials of degree $n$ with the first coefficient 1 and with the same $n$ zeros (@thm:eigenvalue-root).
:::

::: example ex:opol-three-nodes (Three nodes)
For the Legendre weight and $n = 3$, @eq:opol-legendre-ab gives
$$ J_3 = \begin{pmatrix} 0 & 0.5773502692 & 0 \\ 0.5773502692 & 0 & 0.5163977795 \\ 0 & 0.5163977795 & 0 \end{pmatrix} . $$
Its characteristic polynomial is $x^3 - (a_1^2 + a_2^2) \, x = x^3 - \big( \frac13 + \frac{4}{15} \big) x = x^3 - \frac35 x$. This is the polynomial $q$ of @sec:opol-opening, and the eigenvalues are $0$ and $\pm 0.7745966692$. An eigenvector for the eigenvalue 0 is $(1, 0, -\frac{a_1}{a_2})^T$ with the squared length $1 + \frac{5}{4} = \frac94$. For $\pm 0.7745966692$ we find $(1, \pm\frac{3}{\sqrt5}, \frac{2}{\sqrt5})^T$ with the squared length $1 + \frac95 + \frac45 = \frac{18}{5}$. We come back to these squared lengths: twice their inverses are the weights $\frac89$ and $\frac59$.
:::

The numbers $a_n$ and $b_n$ say more than the polynomials seem to say. The vectors $p_0, p_1, p_2, \dots$ are an orthonormal system in $L^2(\mu)$, and the infinite matrix with the blocks $J_n$ is the matrix of the map $f \mapsto x f$. In @sec:opol-favard we go back from the matrix to the measure.

## How dense the zeros are

In @fig:opol-interlacing the zeros crowd near the ends. In the angle $\theta$ with $x = \cos\theta$ they are almost equally spaced. The comparison theorem of Sturm proves one half of this.

::: proposition prop:opol-legendre-spacing (Spacing of the zeros of $P_n$) {lean="none: Mathlib has no comparison theorem of Sturm"}
Let $n \ge 2$, and let $0 < \theta_1 < \dots < \theta_n < \pi$ be the angles with $P_n(\cos\theta_k) = 0$. Then
$$ \theta_{k+1} - \theta_k < \frac{\pi}{n + \frac12} \qquad (1 \le k \le n - 1) . $$ {#eq:opol-spacing}
:::

::: proof
Let $y(\theta) = P_n(\cos\theta)$. The equation $((1 - x^2) P_n')' + n(n+1) P_n = 0$ of @eq:frob-legendre-selfadjoint becomes $y'' + \cot\theta \; y' + n(n+1) \, y = 0$. To remove the first derivative we put $u(\theta) = \sqrt{\sin\theta} \; y(\theta)$. A computation gives
$$ u'' + \Big( \big( n + \tfrac12 \big)^2 + \frac{1}{4 \sin^2\theta} \Big) u = 0 \qquad (0 < \theta < \pi) . $$ {#eq:opol-legendre-angle}
The zeros of $u$ in $(0, \pi)$ are the angles $\theta_k$. Let $N = n + \frac12$. The function $\sin(N(\theta - \theta_k))$ solves $v'' + N^2 v = 0$, and its zeros $\theta_k$ and $\theta_k + \frac\pi N$ are consecutive.

Suppose that $\theta_{k+1} - \theta_k \ge \frac\pi N$. Then both zeros lie in $(0, \pi)$. The coefficient in @eq:opol-legendre-angle is larger than $N^2$ everywhere. By @thm:strm-comparison the function $u$ has a zero in the open interval $(\theta_k, \theta_k + \frac\pi N)$. This interval is contained in $(\theta_k, \theta_{k+1})$, where $u$ has no zero. This is a contradiction.
:::

For $n = 8$ the bound is $\frac{\pi}{8.5} = 0.369599$. The distances of the angles are between $0.366280$ at the ends and $0.368958$ in the middle, so the bound is almost reached. In $x$ the distances are then about $\frac{\pi}{n} \sqrt{1 - x^2}$. The function $\pi \sqrt{1 - x^2}$ is also the limit of $n \, \lambda_n(x)$ in @fig:opol-christoffel, and @sec:opol-quadrature explains why.

::: check chk:opol-zeros
1. Which number is the zero of $p_1$? Which numbers are the zeros of $p_2$ if $b_0 = b_1 = 0$?
2. Can $p_n$ and $p_{n+1}$ have a common zero?
3. Let the support of $\mu$ be the set $\{1, \frac12, \frac13, \dots\} \cup \{0\}$. Where are the zeros of $p_n$? Can two of them lie between $\frac13$ and $\frac12$?
:::
