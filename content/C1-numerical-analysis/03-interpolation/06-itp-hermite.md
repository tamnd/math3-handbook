---
title: Hermite interpolation
---

A car passes two posts. At each post we know its position and its speed. A path that matches the positions but not the speeds would make the car jump in speed at the posts. With two values and two slopes we have four conditions, and a cubic has four coefficients. Interpolation of values and derivatives together is Hermite interpolation.

## The problem

::: definition def:itp-hermite (Hermite interpolation)
Let $x_0, \dots, x_n$ be distinct and let $f_j$ and $f'_j$ be given numbers. **Hermite interpolation** asks for $p \in \mathcal{P}_{2n + 1}$ with
$$ p(x_j) = f_j \quad \text{and} \quad p'(x_j) = f'_j , \qquad j = 0, \dots, n . $$ {#eq:itp-hermite}
:::

::: lean def:itp-hermite
:::

There are $2n + 2$ conditions and $\dim \mathcal{P}_{2n + 1} = 2n + 2$. The next theorem gives existence, uniqueness and the error together.

::: theorem thm:itp-hermite (Hermite interpolation) {lean="none: Mathlib has no Hermite interpolation, and the error formula needs Rolle's theorem 2n + 2 times"}
The problem @eq:itp-hermite has exactly one solution. If $f_j = f(x_j)$ and $f'_j = f'(x_j)$ with $f \in C^{2n + 2}[a, b]$, then for each $x \in [a, b]$ there is a $\xi$ in the least interval that holds $x$ and the nodes, with
$$ f(x) - p(x) = \frac{f^{(2n + 2)}(\xi)}{(2n + 2)!} \, \ell(x)^2 . $$ {#eq:itp-hermite-error}
:::

::: proof
The map $p \mapsto (p(x_0), p'(x_0), \dots, p(x_n), p'(x_n))$ is linear from $\mathcal{P}_{2n + 1}$ to $\mathbb{R}^{2n + 2}$. If $p$ is in its kernel, each $x_j$ is a double zero of $p$, so $\ell^2$ divides $p$. Since $\ell^2$ has degree $2n + 2$, $p = 0$. An injective linear map between spaces of the same finite dimension is onto, so the problem has one solution.

For the error, let $x$ be distinct from the nodes and choose $K$ with $g(t) = f(t) - p(t) - K \ell(t)^2$ zero at $t = x$. Then $g$ has the $n + 2$ distinct zeros $x_0, \dots, x_n, x$. By Rolle's theorem (@thm:rolle), $g'$ has $n + 1$ zeros strictly between them, and $g'$ also vanishes at the $n + 1$ nodes. These $2n + 2$ zeros of $g'$ are distinct. Applying Rolle's theorem $2n + 1$ more times gives a $\xi$ with $g^{(2n + 2)}(\xi) = 0$, that is $f^{(2n + 2)}(\xi) = K (2n + 2)!$.
:::

## Confluent tables

Newton's form works for Hermite data. List each node twice, $z_0 = z_1 = x_0$, $z_2 = z_3 = x_1$ and so on, and build the divided difference table with $f[x_j, x_j] = f'_j$ from @eq:itp-confluent. The polynomial
$$ p(x) = \sum_{k = 0}^{2n + 1} f[z_0, \dots, z_k] \prod_{i = 0}^{k - 1} (x - z_i) $$
solves @eq:itp-hermite: it is the limit of the interpolants at distinct nodes $z_i$ that come together in pairs, and those interpolants match $f$ and its divided differences.

::: example ex:itp-hermite-cubic (A cubic Hermite interpolant)
Take $p(0) = 0.2$, $p'(0) = 1.5$, $p(1) = 0.8$ and $p'(1) = -1$. The table on $z = 0, 0, 1, 1$ has the first column $f[0, 0] = 1.5$, $f[0, 1] = 0.6$, $f[1, 1] = -1$. The next column is $f[0, 0, 1] = 0.6 - 1.5 = -0.9$ and $f[0, 1, 1] = -1 - 0.6 = -1.6$, and the last entry is $f[0, 0, 1, 1] = -1.6 + 0.9 = -0.7$. So
$$ p(x) = 0.2 + 1.5 x - 0.9 x^2 - 0.7 x^2 (x - 1) , $$
and $p(1) = 0.8$, $p'(1) = 1.5 - 1.8 - 0.7 = -1$. @fig:itp-hermite shows this cubic.
:::

::: figure fig:itp-hermite {fig=c1-itp-hermite width=0.7}
The cubic Hermite interpolant of @ex:itp-hermite-cubic on $[0, 1]$. It starts at $0.2$ with slope $1.5$ and ends at $0.8$ with slope $-1$ (dashed tangents); its top is near $0.92$.
:::

On an interval of length $h$, @eq:itp-hermite-error with $n = 1$ gives the error bound $\lVert f^{(4)} \rVert_\infty h^4/384$, since $\lvert (x - x_0)(x - x_1) \rvert \le h^2/4$. Cubic Hermite pieces on a grid give a function with a continuous first derivative, and they need the slopes of $f$.

## Other data

A non-example: not every set of conditions on values and derivatives has a solution. Ask for $p \in \mathcal{P}_2$ with $p(-1) = f_0$, $p'(0) = d$ and $p(1) = f_1$. For $p(x) = c_0 + c_1 x + c_2 x^2$ the conditions read $c_0 - c_1 + c_2 = f_0$, $c_1 = d$, $c_0 + c_1 + c_2 = f_1$. The first and the last give $c_1 = (f_1 - f_0)/2$, so there is no solution unless $d = (f_1 - f_0)/2$, and then there are infinitely many. Such problems, with a derivative at a point where the value is not given, are called Birkhoff interpolation. Hermite data, where each derivative comes with all lower derivatives at the same point, is always solvable; the proof of @thm:itp-hermite extends to $p^{(i)}(x_j)$ for $i < m_j$.

::: pitfall pit:itp-hermite-slopes
The error @eq:itp-hermite-error assumes exact slopes. If the slopes come from finite differences of the data, their errors of order $h$ or $h^2$ enter the interpolant times $h$, and the order $h^4$ is lost. @sec:itp-splines avoids the slopes.
:::

::: check chk:itp-hermite
1. Write the Hermite interpolant of $f(x) = x^4$ at the nodes $0$ and $1$.
2. Find the error of the interpolant in question 1 at $x = \frac{1}{2}$, and compare it with @eq:itp-hermite-error.
3. How many conditions does the Hermite problem with values, first and second derivatives at $n + 1$ nodes have, and in which space does $p$ lie?
:::
