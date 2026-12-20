---
title: The volume of the ball in n dimensions
---

The unit ball in $\mathbb{R}^n$ is the set of points at distance at most 1 from the origin. For $n = 1, 2, 3$ its volume is 2, $\pi$ and $\frac43 \pi$. What comes next? This section finds all of these numbers with one recursion. The answer holds a surprise: the volume grows up to the dimension 5 and then falls to 0.

## A recursion

Write $B_n(R)$ for the closed ball of radius $R$ about the origin of $\mathbb{R}^n$, and let $\omega_n = v(B_n(1))$ be the **volume of the unit ball**. The ball is Jordan measurable, because its boundary, the sphere, is the union of the graphs of the two continuous functions $\pm \sqrt{1 - x_1^2 - \dots - x_{n-1}^2}$ (@prop:content-zero-graph). The map $\mathbf{x} \mapsto R\mathbf{x}$ has the matrix $RI$ with the determinant $R^n$, and it maps $B_n(1)$ onto $B_n(R)$. So by @thm:linear-change-volume
$$ v\big( B_n(R) \big) = \omega_n R^n . $$ {#eq:cov-ball-scaling}

::: theorem thm:volume-ball (The volume of the ball)
The volumes $\omega_n$ satisfy $\omega_1 = 2$, $\omega_2 = \pi$, and
$$ \omega_n = \frac{2\pi}{n} \, \omega_{n-2} \qquad \text{for } n \ge 3 . $$ {#eq:cov-ball-recursion}
Hence, for $k \ge 1$,
$$ \omega_{2k} = \frac{\pi^k}{k!} , \qquad \omega_{2k+1} = \frac{2^{k+1} \pi^k}{1 \cdot 3 \cdot 5 \cdots (2k+1)} . $$
:::

::: proof
The values $\omega_1 = 2$ and $\omega_2 = \pi$ are the length of $[-1, 1]$ and the area of the unit disc. Let $n \ge 3$, and write a point of $\mathbb{R}^n$ as $(\mathbf{y}, \mathbf{z})$ with $\mathbf{y}$ in $\mathbb{R}^{n-2}$ and $\mathbf{z}$ in $\mathbb{R}^2$. The point lies in the unit ball when $\lVert \mathbf{y} \rVert^2 \le 1 - \lVert \mathbf{z} \rVert^2$. So for a fixed $\mathbf{z}$ in the unit disc $D$, the slice of the ball is the ball $B_{n-2}\big( \sqrt{1 - \lVert \mathbf{z} \rVert^2} \big)$ in $\mathbb{R}^{n-2}$, whose volume is $\omega_{n-2} (1 - \lVert \mathbf{z} \rVert^2)^{(n-2)/2}$ by @eq:cov-ball-scaling. For $\mathbf{z}$ outside $D$ the slice is empty. By Fubini's theorem (@thm:fubini-box) for the function that is 1 on the ball and 0 elsewhere, with $\mathbf{z}$ as the outer variable,
$$ \omega_n = \iint_D \omega_{n-2} \big( 1 - \lVert \mathbf{z} \rVert^2 \big)^{(n-2)/2} \, dA . $$
In polar coordinates (@thm:polar-integral) with $\lVert \mathbf{z} \rVert = r$,
$$ \omega_n = \omega_{n-2} \int_0^{2\pi} \int_0^1 (1 - r^2)^{(n-2)/2} \, r \, dr \, d\theta = \omega_{n-2} \cdot 2\pi \Big[ -\frac{(1 - r^2)^{n/2}}{n} \Big]_0^1 = \frac{2\pi}{n} \, \omega_{n-2} . $$
For even $n = 2k$, apply the recursion $k - 1$ times, down to $\omega_2 = \pi$: $\omega_{2k} = \frac{2\pi}{2k} \cdot \frac{2\pi}{2k - 2} \cdots \frac{2\pi}{4} \cdot \pi = \frac{\pi^k}{k!}$. For odd $n = 2k + 1$, go down to $\omega_1 = 2$: $\omega_{2k+1} = \frac{2\pi}{2k+1} \cdots \frac{2\pi}{3} \cdot 2 = \frac{2^{k+1} \pi^k}{3 \cdot 5 \cdots (2k+1)}$.
:::

::: lean thm:volume-ball
:::

For $n = 3$ the recursion gives $\omega_3 = \frac{2\pi}{3} \cdot 2 = \frac43 \pi$, the value of @ex:cov-ball-volume. The two formulas are one formula with the gamma function of N1 (@def:gamma-function): $\omega_n = \pi^{n/2} / \Gamma\big( \frac{n}{2} + 1 \big)$ for all $n$, because $\Gamma(k + 1) = k!$ and $\Gamma(\frac12) = \sqrt\pi$. @exr:cov-ball-recursion asks you to check this.

## Large dimensions

The table lists the first values.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\omega_n$ | 2 | 3.1416 | 4.1888 | 4.9348 | 5.2638 | 5.1677 | 4.7248 | 4.0587 | 2.5502 | 1.3353 | 0.0258 |

By @eq:cov-ball-recursion, $\omega_n > \omega_{n-2}$ when $2\pi/n > 1$, that is, for $n \le 6$, and $\omega_n < \omega_{n-2}$ for $n \ge 7$. The largest value is $\omega_5 \approx 5.264$. For large $n$ the factors $2\pi/n$ are small, and $\omega_n \to 0$ faster than any power: $\omega_{2k} = \pi^k / k!$ is a term of the series of $e^\pi$. @fig:cov-ball-volumes shows the values.

::: figure fig:cov-ball-volumes {fig=n2-ball-volumes width=0.75}
The volume $\omega_n$ of the unit ball in $\mathbb{R}^n$ for $n = 1, \dots, 20$ (dots), and the share $\omega_n / 2^n$ of the cube $[-1, 1]^n$ that the ball fills (squares, on a logarithmic scale on the right). The volume is largest at $n = 5$. The share falls from 1 at $n = 1$ to $0.0025$ at $n = 10$ and to $2.5 \cdot 10^{-8}$ at $n = 20$.
:::

The unit ball lies in the cube $[-1, 1]^n$ of volume $2^n$, and the cube grows while the ball shrinks. In dimension 10 the ball fills only a quarter of one per cent of the cube. The corners take the rest: the corner $(1, \dots, 1)$ has distance $\sqrt{n}$ from the centre, while each point of the ball has distance at most 1. This matters for Monte Carlo methods that throw random points into a cube to estimate the volume of a ball (@exr:cov-ball-monte-carlo): in high dimension almost all points miss.

A second surprise is where the volume of a ball lies. The shell of the points with $1 - \varepsilon \le \lVert \mathbf{x} \rVert \le 1$ has the volume $\omega_n \big( 1 - (1 - \varepsilon)^n \big)$ by @eq:cov-ball-scaling, so it holds the share $1 - (1 - \varepsilon)^n$ of the ball. For $n = 100$ and $\varepsilon = 0.05$ this is $1 - 0.95^{100} \approx 0.994$. In high dimension almost all of the volume of a ball lies near its surface.

::: remark rem:cov-sphere-area (The area of the sphere)
The volume of the shell between the radii $R$ and $R + \Delta R$ is $\omega_n \big( (R + \Delta R)^n - R^n \big) \approx n \omega_n R^{n-1} \Delta R$. So the sphere of radius $R$ in $\mathbb{R}^n$ has the area $n \omega_n R^{n-1}$, the derivative of the volume with respect to the radius. For $n = 2$ this is the length $2\pi R$ of the circle, and for $n = 3$ the area $4\pi R^2$ of the sphere. Chapter 14 defines the area of a surface and proves the case $n = 3$.
:::

::: check chk:cov-ball
1. Compute $\omega_4$ and $\omega_5$ from @eq:cov-ball-recursion.
2. What share of the volume of the unit ball in $\mathbb{R}^{10}$ lies within the distance $\frac12$ of the centre?
:::
