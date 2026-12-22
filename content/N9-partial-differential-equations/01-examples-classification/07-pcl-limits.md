---
title: What analytic data hide
---

The Cauchy-Kovalevskaya theorem has three hypotheses: the surface is not characteristic, the coefficients and data are analytic, and the solutions that it compares are analytic. This section looks at each of them.

## A characteristic surface

The line $t = 0$ is characteristic for the heat equation. The equation $u_t = u_{xx}$ gives all derivatives of $u$ in $t$ at $t = 0$, since $\partial_t^k u = \partial_x^{2k} u$. So there is one formal power series in $t$. Kovalevskaya showed that it can diverge [@kovalevskaya1875].

::: proposition prop:pcl-heat-diverges (Kovalevskaya's example)
Let $u_0(x) = \frac{1}{1 + x^2}$. The series
$$ \sum_{k=0}^{\infty} \frac{t^k}{k!} u_0^{(2k)}(x) $$ {#eq:pcl-heat-series}
diverges for each real $x$ and each $t \ne 0$. So there is no function $u$ that is real analytic near a point $(x, 0)$ and satisfies $u_t = u_{xx}$ there with $u(x, 0) = u_0(x)$.
:::

::: proof
We prove the divergence at $x = 0$; @exr:pcl-heat-diverges treats the other points. For $|x| < 1$ we have $u_0(x) = \sum_k (-1)^k x^{2k}$, so $u_0^{(2k)}(0) = (-1)^k (2k)!$. The terms of @eq:pcl-heat-series at $x = 0$ are $c_k = (-1)^k t^k \frac{(2k)!}{k!}$. The quotient of two consecutive terms has the absolute value
$$ \Big| \frac{c_{k+1}}{c_k} \Big| = |t| \frac{(2k + 2)(2k + 1)}{k + 1} = |t| (4k + 2) , $$
which tends to $\infty$. So $|c_k| \to \infty$, and the series diverges.

For the last claim, suppose that $u$ is real analytic near $(x, 0)$ and solves the problem. Differentiate the equation $k$ times. Then $\partial_t^k u = \partial_x^{2k} u$, so the Taylor series of $t \mapsto u(x, t)$ at $0$ is @eq:pcl-heat-series, and it converges for small $t$. This is a contradiction.
:::

The proof of @thm:pcl-kovalevskaya shows what goes wrong. The operator $L = \partial_x^2$ takes two derivatives, so $k$ uses of it cost up to $(2k)!$, and the division by $k!$ does not repay this. Chapter 5 solves the heat equation with these data for all $t > 0$, and the solution is of class $C^\infty$ up to $t = 0$. Its Taylor series in $t$ at $0$ exists and has the radius of convergence $0$.

## Data that are not analytic

Hadamard's problem @eq:pcl-hadamard-problem has a solution for all analytic $g$. By Weierstrass's theorem each continuous $g$ on a compact interval is a uniform limit of polynomials. It is tempting to pass to the limit in the solutions, but @prop:pcl-hadamard shows that they need not converge. So the theorem for analytic data does not give one for smooth data.

A linear ordinary equation $u' + b(x) u = f(x)$ has a solution for each continuous $f$. Hans Lewy found in 1957 that a linear equation with polynomial coefficients can fail to have any solution.

::: remark rem:pcl-lewy (Lewy's equation, stated)
There is a function $f \in C^\infty(\mathbb{R}^3)$ such that the equation
$$ -u_x - i u_y + 2i (x + iy) u_t = f(x, y, t) $$
has no solution of class $C^2$ on any nonempty open subset of $\mathbb{R}^3$ [@lewy1957]. If $f$ is real analytic, there is a solution near each point, by the Cauchy-Kovalevskaya theorem: the coefficient of $u_x$ is $-1$, so the surfaces $x = \text{const}$ are not characteristic.
:::

## Solutions that are not analytic

Part 2 of @thm:pcl-kovalevskaya compares $u$ only with other holomorphic solutions. Could there be a second solution with the same data that is only smooth? For a noncharacteristic surface the answer is no.

::: remark rem:pcl-holmgren (Holmgren's uniqueness theorem, stated)
Let $L$ be a linear operator of order $m$ with real analytic coefficients on an open set $U \subseteq \mathbb{R}^n$, and let $S \subset U$ be a surface of class $C^\infty$ that is not characteristic at a point $P$. Let $u$ be of class $C^m$ near $P$ with $Lu = 0$, and let $u$ and all its derivatives of order less than $m$ be $0$ on $S$. Then $u = 0$ near $P$. Holmgren proved this in 1901 [@holmgren1901]. Proofs are in [@john1982, Chapter 3] and [@hormander1983, Chapter VIII].
:::

So Hadamard's problem has at most one solution of class $C^2$, for any data. It has the second property of @def:pcl-well-posed and lacks the first and the third. For the heat equation Holmgren's theorem says nothing about the line $t = 0$, which is characteristic. Chapter 5 constructs a smooth solution of the heat equation on $\mathbb{R} \times \mathbb{R}$ that is $0$ for $t \le 0$ and is not $0$ for $t > 0$.

| Problem | Existence | Uniqueness | Continuous dependence |
| --- | --- | --- | --- |
| noncharacteristic, analytic coefficients and data | near the surface | yes | not given by the theorem |
| Laplace, Cauchy data in $C^\infty$ | can fail | yes, by Holmgren | fails |
| heat, bounded continuous data at $t = 0$ | for $t > 0$ | for bounded solutions | yes |

The last row is proved in Chapter 5. Measured data are never known to be analytic, so the later chapters treat each type with its own method.

::: check chk:pcl-limits
1. For $u_t = u_{xx}$ and $u_0(x) = e^{-x}$, does the series @eq:pcl-heat-series converge? What is its sum?
2. Which hypothesis of the Cauchy-Kovalevskaya theorem fails for $u_t = u_{xx}$ on the line $t = 0$?
3. Which hypothesis fails in Lewy's equation when it has no solution?
:::
