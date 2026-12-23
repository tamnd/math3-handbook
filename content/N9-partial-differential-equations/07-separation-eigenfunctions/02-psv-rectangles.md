---
title: Rectangles
---

## Products of sines

Let $Q = (0, a_1) \times \dots \times (0, a_n)$ be a box in $\mathbb{R}^n$. A product $X_1(x_1) \cdots X_n(x_n)$ solves $-\Delta u = \lambda u$ if $-X_i'' = \lambda_i X_i$ and $\lambda = \lambda_1 + \dots + \lambda_n$. With the value $0$ on the sides this gives, for $m = (m_1, \dots, m_n)$ with integers $m_i \ge 1$,
$$ s_m(x) = \prod_{i=1}^n \sin \frac{m_i \pi x_i}{a_i} , \qquad \lambda_m = \pi^2 \sum_{i=1}^n \frac{m_i^2}{a_i^2} . $$ {#eq:psv-box}
Are there enough of them? @sec:psv-weyl needs cosines too, so we prove a little more. In each variable we choose one of two lists: all $\sin \frac{m_i \pi x_i}{a_i}$ with $m_i \ge 1$, or all $\cos \frac{m_i \pi x_i}{a_i}$ with $m_i \ge 0$.

::: proposition prop:psv-rectangle (Products on a box) {lean="none: Mathlib has no completeness of products of sine functions in L2 of a box"}
Choose one of the two lists for each variable $x_i$. The products of one function from each list are orthogonal in $L^2(Q)$, and none of them is $0$. If $f \in L^2(Q)$ is orthogonal to all of them, then $f = 0$ almost everywhere. So after division by their norms they form a complete orthonormal system of $L^2(Q)$. Each product satisfies $-\Delta u = \lambda_m u$ with the $\lambda_m$ of @eq:psv-box.
:::

::: proof
The integral of a product of two of these functions is a product of $n$ integrals over the intervals $(0, a_i)$. Different sines are orthogonal there, and so are different cosines.

*One variable.* Let $f \in L^2(0, a)$ be orthogonal to all sines. Its odd extension to $(-a, a)$ is orthogonal to all cosines because it is odd, and to all sines by assumption. So all its Fourier coefficients are $0$, and $f = 0$ almost everywhere by @thm:hilb-trig-complete, scaled from $[-\pi, \pi]$ to $[-a, a]$. For the cosines use the even extension.

*From $n - 1$ to $n$ variables.* Write $x = (x', x_n)$. Let $f$ be orthogonal to all products $p(x') q(x_n)$. For each $p$ let $F_p(x_n) = \int f(x', x_n) p(x') \, dx'$. By Fubini's theorem and the Cauchy-Schwarz inequality, $F_p$ is defined for almost every $x_n$ and lies in $L^2(0, a_n)$. It is orthogonal to all $q$, so $F_p = 0$ almost everywhere by the case of one variable. There are only countably many $p$. So for almost every $x_n$ all numbers $F_p(x_n)$ are $0$ and $f(\cdot, x_n)$ is square integrable. By the case of $n - 1$ variables $f(\cdot, x_n) = 0$ almost everywhere. Hence $f = 0$ almost everywhere on $Q$.
:::

With sines in all variables every product vanishes on $\partial Q$. With cosines in all variables the derivative in the direction of the normal is $0$ on each side.

::: example ex:psv-square (The square membrane)
Let $Q = (0, \pi)^2$. The eigenvalues are $m^2 + k^2$, in order $2, 5, 5, 8, 10, 10, 13, 13, \dots$. The value $5$ is double: $\sin x \sin 2y$ and $\sin 2x \sin y$ are solutions, and so is every combination. Since $\sin 2x = 2 \sin x \cos x$,
$$ \cos\alpha \, \sin x \sin 2y + \sin\alpha \, \sin 2x \sin y = 2 \sin x \sin y \, ( \cos\alpha \cos y + \sin\alpha \cos x ) . $$ {#eq:psv-five}
The first two factors are positive inside. So the membrane rests where $\cos\alpha \cos y = -\sin\alpha \cos x$. This is the line $y = \frac\pi2$ for $\alpha = 0$, the diagonal $x + y = \pi$ for $\alpha = \frac\pi4$, the diagonal $y = x$ for $\alpha = \frac{3\pi}{4}$, and a curve for other angles.
:::

::: definition def:psv-nodal (Nodal set)
The **nodal set** of a continuous function $u$ on an open set $U$ is the set of the points $x \in U$ with $u(x) = 0$.
:::

::: lean def:psv-nodal
:::

@fig:psv-square-modes shows four members of the family. All of them sound the same tone, so the tone does not determine the nodal set. Sand on a vibrating plate collects on such lines.

::: figure fig:psv-square-modes {fig=n9-psv-square-modes width=0.95}
Nodal sets on the square $(0, \pi)^2$ for the eigenvalue $5$: the function @eq:psv-five with $\alpha = 0$, $\frac\pi8$, $\frac\pi4$ and $\frac{3\pi}{4}$. It is positive on the dark part and negative on the light part.
:::

## A plate with one warm side

Let $Q = (0, a) \times (0, b)$. We look for $u$ with $\Delta u = 0$ on $Q$, with the given values $g(x)$ on the side $y = b$ and $0$ on the other three sides. Let $g$ be of class $C^1$ on $[0, a]$ with $g(0) = g(a) = 0$, and let $b_k$ be its sine coefficients. The products of @sec:psv-rod that vanish for $x = 0$, $x = a$ and $y = 0$ give
$$ u(x, y) = \sum_{k=1}^\infty b_k \, \frac{\sinh(k\pi y/a)}{\sinh(k\pi b/a)} \, \sin \frac{k\pi x}{a} . $$ {#eq:psv-plate}
The quotient lies between $0$ and $1$ for $0 \le y \le b$. The derivative $g'$ has the cosine coefficients $\frac{k\pi}{a} b_k$, and the sum of their squares is finite. By the Cauchy-Schwarz inequality with $\sum k^{-2}$, $\sum |b_k|$ is finite. So the series converges uniformly on $\overline Q$, the sum is continuous there, and it has the right values on all four sides. For $y \le b - \delta$ the quotient is at most $2 e^{-k\pi\delta/a}$ for all large $k$. So derivatives may be taken term by term, and $u$ is harmonic. For data on all four sides that vanish at the corners, add four such solutions.

The constant $g = 1$ does not vanish at the corners. Its coefficients are $\frac{4}{k\pi}$ for odd $k$, and the series still converges for $y < b$. In the center of a square it gives
$$ \sum_{k \ \text{odd}} \frac{4}{k\pi} \, (-1)^{(k-1)/2} \, \frac{1}{2 \cosh(k\pi/2)} = 0.253716 - 0.003812 + 0.000099 - \cdots = 0.2500 . $$
Chapter 3 found the exact value $\frac14$ by turning the square (@ex:plp-hot-side).

::: check chk:psv-rectangles
1. Which is the smallest eigenvalue of the square $(0, \pi)^2$ with three independent eigenfunctions?
2. Find $\lambda_1$, $\lambda_2$ and $\lambda_3$ for the rectangle $(0, 2) \times (0, 1)$ with the value $0$ on the sides.
3. Where does the proof of @prop:psv-rectangle use that the products $p$ form a countable set?
:::
