---
title: The formula of Abel and Plana
---

## One integral in place of all corrections

The contours of the last section work also for a sum from 0 to infinity. The contour now has a side on the imaginary axis, and this side gives a new integral. It takes the place of all the corrections, and nothing diverges.

::: theorem thm:eums-abel-plana (The Abel-Plana formula) {lean="none: Mathlib has no Abel-Plana formula"}
Let $f$ be holomorphic in an open set that contains the closed half-plane $\operatorname{Re} z \ge 0$. Suppose that there are constants $C \ge 0$ and $\delta > 0$ with
$$ |f(z)| \le C \, (1 + |z|)^{-1-\delta} \, e^{2\pi |\operatorname{Im} z|} \qquad \text{for } \operatorname{Re} z \ge 0 . $$ {#eq:eums-abel-plana-growth}
Then
$$ \sum_{n=0}^{\infty} f(n) = \int_0^\infty f(x) \, dx + \frac{f(0)}{2} + i \int_0^\infty \frac{f(iy) - f(-iy)}{e^{2\pi y} - 1} \, dy , $$ {#eq:eums-abel-plana}
where the sum and both integrals converge absolutely.
:::

This is the **Abel-Plana formula**.

::: proof
The plan is to write the sum over $1, \dots, N$ as an integral over a rectangle with a small indent at 0. We treat the lower and the upper half as in @thm:eums-trapezoid-periodic. Then the indent shrinks, the horizontal sides go to infinity, and last the right side does the same.

*Convergence.* On the real axis $|f(x)| \le C (1 + x)^{-1-\delta}$, so the sum and the first integral converge absolutely. The difference $f(iy) - f(-iy)$ is $O(y)$ as $y \to 0$, and $e^{2\pi y} - 1 \ge 2\pi y$. So the last integrand is bounded near 0. For $y \ge 1$ it is at most a constant times $(1 + y)^{-1-\delta}$.

*The contour.* Let $N \ge 1$ be an integer, $Y > 0$ and $0 < \varepsilon < \min(1, Y)$. Let $R$ be the rectangle $0 \le \operatorname{Re} z \le N + \frac12$, $|\operatorname{Im} z| \le Y$ without the half-disc $|z| < \varepsilon$. The function $g(z) = \frac{1}{e^{2\pi i z} - 1}$ has the poles $1, \dots, N$ in $R$, with the residues $\frac{1}{2\pi i}$, and no pole on the boundary. So $\sum_{n=1}^{N} f(n)$ is the integral of $f g$ over $\partial R$. The points $\varepsilon$ and $N + \frac12$ divide $\partial R$ into a lower part $L_-$, from $\varepsilon$ to $N + \frac12$, and an upper part $L_+$, from $N + \frac12$ to $\varepsilon$. On $L_+$ we use $g(z) = -1 - \frac{1}{e^{-2\pi i z} - 1}$ from @eq:eums-two-sides. By Cauchy's theorem the integral of $-f$ over $L_+$ is $\int_\varepsilon^{N + 1/2} f(x) \, dx$. So
$$ \sum_{n=1}^{N} f(n) = \int_\varepsilon^{N + 1/2} f(x) \, dx + \int_{L_-} \frac{f(z)}{e^{2\pi i z} - 1} \, dz - \int_{L_+} \frac{f(z)}{e^{-2\pi i z} - 1} \, dz . $$ {#eq:eums-abel-plana-contour}

*The indent.* Near 0 the two quotients are $\frac{f(0)}{2\pi i z}$ and $-\frac{f(0)}{2\pi i z}$ plus bounded functions. Both quarter circles are described clockwise, so $\int \frac{dz}{z} = -\frac{\pi i}{2}$ on each. As $\varepsilon \to 0$ the lower one gives $-\frac14 f(0)$ in @eq:eums-abel-plana-contour. The upper one gives $-\big( +\frac14 f(0) \big)$. Together this is $-\frac12 f(0)$.

*The imaginary axis.* On $L_-$ we have $z = -iy$ and $dz = -i \, dy$, with $y$ from $\varepsilon$ to $Y$. On $L_+$ we have $z = iy$ and $dz = i \, dy$, with $y$ from $Y$ to $\varepsilon$. The denominator is $e^{2\pi y} - 1$ in both cases. So these sides contribute
$$ i \int_\varepsilon^Y \frac{f(iy) - f(-iy)}{e^{2\pi y} - 1} \, dy , $$
and for $\varepsilon \to 0$ and $Y \to \infty$ this tends to the last integral in @eq:eums-abel-plana.

*The horizontal sides.* On them the denominators are at least $e^{2\pi Y} - 1$ in absolute value, and $|f(z)| \le C (1 + Y)^{-1-\delta} e^{2\pi Y}$. The length is $N + \frac12$. So for fixed $N$ the integrals tend to 0 as $Y \to \infty$.

*The right side.* For $z = N + \frac12 \pm iy$ with $y \ge 0$, the denominator is $-e^{2\pi y} - 1$. By @eq:eums-abel-plana-growth the quotient is at most $C (1 + |z|)^{-1-\delta}$, and $|z| \ge \frac12 (N + y)$. So the two parts of this side give at most
$$ 2C \int_0^\infty \Big( 1 + \frac{N + y}{2} \Big)^{-1-\delta} dy = \frac{4C}{\delta} \Big( 1 + \frac N2 \Big)^{-\delta} . $$ {#eq:eums-abel-plana-right}
This tends to 0 as $N \to \infty$. We let first $\varepsilon \to 0$, then $Y \to \infty$, then $N \to \infty$ in @eq:eums-abel-plana-contour, and we add $f(0)$ on both sides.
:::

The condition $\delta > 0$ is used twice: for the convergence of the sum and of the integrals, and for the right side of the rectangle. @exr:eums-abel-plana-sharp shows that for $\delta = 0$ the formula can be false even if the sum and the integrals converge. The function there has the largest growth that @eq:eums-abel-plana-growth allows in the vertical direction, and the right side of the rectangle keeps a contribution for all $N$.

::: example ex:eums-abel-plana-zeta (The sum of all reciprocal squares)
Let $f(z) = \frac{1}{(1 + z)^2}$. For $\operatorname{Re} z \ge 0$ we have $|1 + z|^2 \ge 1 + |z|^2 \ge \frac12 (1 + |z|)^2$, so @eq:eums-abel-plana-growth holds with $C = 2$ and $\delta = 1$. The left side is $\zeta(2)$, the first integral is 1, and
$$ i \big( f(iy) - f(-iy) \big) = i \, \frac{(1 - iy)^2 - (1 + iy)^2}{(1 + y^2)^2} = \frac{4y}{(1 + y^2)^2} . $$
So
$$ \zeta(2) = \frac32 + \int_0^\infty \frac{4y}{(1 + y^2)^2 (e^{2\pi y} - 1)} \, dy . $$
A numerical integration gives $0.1449340668$ for the integral, and the sum is $\frac{\pi^2}{6} = 1.6449340668$.
:::

The same calculation with $f(z) = (1 + z)^{-s}$ and $\operatorname{Re} s > 1$ gives a formula of Hermite:
$$ \zeta(s) = \frac12 + \frac{1}{s - 1} + 2 \int_0^\infty \frac{\sin(s \arctan y)}{(1 + y^2)^{s/2} (e^{2\pi y} - 1)} \, dy . $$ {#eq:eums-hermite}
The integral converges for every complex $s$. As in the proof of @thm:eums-zeta it is an entire function of $s$, as a sum of integrals over unit intervals. So the formula holds for all $s \ne 1$. This is a third construction of the continuation, and it works in the whole plane at once. For $s = 0$ the integrand is 0, and $\zeta(0) = \frac12 - 1 = -\frac12$.

## How the corrections come back

The Taylor series of $f$ at 0 gives
$$ i \big( f(iy) - f(-iy) \big) = -2 \sum_{j=1}^{\infty} \frac{(-1)^{j-1} f^{(2j-1)}(0)}{(2j - 1)!} \, y^{2j-1} $$
for small $y$. The expansion $\frac{1}{e^{2\pi y} - 1} = \sum_{k \ge 1} e^{-2\pi k y}$ with @thm:fub-tonelli and @eq:eums-bernoulli-size gives
$$ \int_0^\infty \frac{y^{2j-1}}{e^{2\pi y} - 1} \, dy = \frac{(2j - 1)!}{(2\pi)^{2j}} \, \zeta(2j) = \frac{(-1)^{j-1} B_{2j}}{4j} , \qquad j \ge 1 . $$ {#eq:eums-bose-integral}
If we integrate the Taylor series term by term, the result is $-\sum_j \frac{B_{2j}}{(2j)!} f^{(2j-1)}(0)$. These are the corrections of @eq:eums-tail at the point 0. The step is not allowed in general, since the Taylor series converges only for small $y$, and so the series of corrections can diverge. The integral in the formula of Abel and Plana does not have this problem. It is the exact value that the corrections try to reach.

::: check chk:eums-abel-plana
1. Use @thm:eums-abel-plana for $f(z) = e^{-cz}$ with $c > 0$ to write $\frac{1}{1 - e^{-c}} - \frac1c - \frac12$ as an integral.
2. Why can the theorem not be used for $f(z) = \frac{1}{1 + z}$?
3. Find $\int_0^\infty \frac{y}{e^{2\pi y} - 1} \, dy$.
:::
