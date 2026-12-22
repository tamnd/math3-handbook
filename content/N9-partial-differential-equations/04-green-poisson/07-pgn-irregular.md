---
title: When there is no solution
---

## A single point

Some bounded open sets have boundary points that are not regular. The simplest example is a ball without its center.

::: example ex:pgn-punctured-ball (The punctured ball)
Let $U = \{ x \in \mathbb{R}^3 : 0 < |x| < 1 \}$. Its boundary is the unit sphere together with the point $0$. Let $g = 0$ on the sphere and $g(0) = 1$. This $g$ is continuous on $\partial U$, since $0$ is an isolated point of $\partial U$. We compute the Perron solution. The constant $0$ belongs to $S_g$, so $u_g \ge 0$.

Let $v \in S_g$ and $\varepsilon > 0$. The function $q(x) = \varepsilon \big( \frac{1}{|x|} - 1 \big)$ is harmonic on $U$ and $0$ on the sphere. For $|x| = s$ with $s \le \frac{\varepsilon}{1 + \varepsilon}$ it is at least $1$. Since $v \le 1$, the comparison on the shell $s < |x| < 1$ gives $v \le q$ there. This holds for all small $s$, so $v \le q$ on $U$. Let $\varepsilon \to 0$. Then $v \le 0$.

So $u_g = 0$, and $u_g(x)$ does not tend to $g(0) = 1$. The point $0$ is not regular. By @thm:pgn-perron the Dirichlet problem for this $g$ has no solution.
:::

In physical terms one cannot hold a single point at the temperature $1$ and warm the ball with it. The heat that a tiny warm ball gives off tends to $0$ with its radius. The value at $0$ is not seen by the solution. The same proof works in each dimension $n \ge 2$ with $\Phi$ in place of $\frac{1}{|x|}$, and @exr:pgn-punctured-disc treats $n = 2$.

## A thin spine

One may think that the trouble comes from the isolated point. But a set can be irregular at the end of a thin needle that points into it. Lebesgue found such a region in space [@lebesgue1912].

::: example ex:pgn-spine (Lebesgue's spine)
Put charges on the segment from $0$ to $e_1$ in $\mathbb{R}^3$, with a density that is $0$ at the point $0$:
$$ w(x) = \int_0^1 \frac{t \, dt}{|x - t e_1|} . $$ {#eq:pgn-spine}
This function is harmonic and positive outside the segment. At the points $t e_1$ with $0 < t < 1$ it tends to $\infty$, since the density is positive there. What happens near $0$? On the other side, at $x = -s e_1$ with $s > 0$, the value is $\int_0^1 \frac{t}{t + s} \, dt < 1$, and it tends to $1$ as $s \to 0$. The infinite values and the value $1$ meet at $0$, and all values between them occur near $0$.

Let $U$ be the set of the $x$ with $|x| < \frac12$ that are not on the segment and have $w(x) < 2$. We have removed from the ball a closed spine with its tip at $0$ (@fig:pgn-spine). At the height $x_1 > 0$ the radius of the spine is about $2\sqrt{x_1(1 - x_1)} \, e^{-(1 + 2x_1)/(2x_1)}$. For $x_1 = 0.3$ this is $0.064$, and for $x_1 = 0.1$ it is $0.0015$.

Let $g = w$ on $\partial U$ away from $0$, and $g(0) = 2$. On the surface of the spine $w = 2$, so $g$ is continuous. Suppose that $u$ solves the Dirichlet problem for $U$ and $g$. Then $u - w$ is harmonic and bounded on $U$, and it tends to $0$ at all boundary points except $0$. For $\varepsilon > 0$ the functions $\pm(u - w) - \frac{\varepsilon}{|x|}$ have limits at most $0$ at these points, and they tend to $-\infty$ at $0$. The maximum principle shows that they are at most $0$. Let $\varepsilon \to 0$. Then $u = w$. But $w \to 1$ on the negative axis, and $g(0) = 2$. So there is no solution.
:::

::: figure fig:pgn-spine {fig=n9-pgn-spine width=0.75}
A cut through the axis of the ball of radius $\frac12$ with the spine $w \ge 2$ removed. The curves $w = 0.8, 1, 1.2, 1.5$ are drawn. The level sets between $1$ and $2$ all end at the tip of the spine, so $w$ has no limit there.
:::

If the spine is replaced by a cone with its tip at $0$, the point becomes regular. The spine is too thin to hold the temperature at its tip. In the plane a spine does no harm, as @exr:pgn-exterior-cone shows.

## Wiener's criterion

How thin is too thin? Wiener answered this in 1924 [@wiener1924]. Let $n \ge 3$, and let $E$ be a compact set. The *capacity* $\operatorname{cap}(E)$ is the largest total charge on $E$ whose potential is at most $1$ everywhere. For a ball of radius $\rho$ the charge sits on the sphere, and $\operatorname{cap}(\bar B(0, \rho)) = n(n - 2)\omega_n \rho^{n-2}$, which is $4\pi\rho$ in $\mathbb{R}^3$. A point has the capacity $0$.

::: remark rem:pgn-wiener (Wiener's criterion)
Let $U \subset \mathbb{R}^n$ be bounded and open, $n \ge 3$ and $x_0 \in \partial U$. Let $E_j$ be the set of the points $y \notin U$ with $|y - x_0| \le 2^{-j}$. Then $x_0$ is a regular boundary point if and only if
$$ \sum_{j=1}^\infty 2^{j(n-2)} \operatorname{cap}(E_j) = \infty . $$ {#eq:pgn-wiener}
We state this without proof. [@gilbargtrudinger2001, Section 2.9] discusses it, with capacity defined by an energy. No later result of this book uses it.
:::

If $U$ has an exterior ball at $x_0$, then $E_j$ contains a ball of radius $c \, 2^{-j}$ for a constant $c > 0$. So all terms of the series are at least a positive constant, and the series diverges. The same holds for an exterior cone. For an isolated boundary point all late terms are $0$. For the spine, $E_j$ is a needle of length $\ell = 2^{-j}$ and a radius near $e^{-1/(2\ell)}$. The capacity of a thin needle is about $\ell$ divided by the logarithm of length over radius, up to a constant factor. Here this is about $\ell^2$. So the terms are about $2^j \cdot 4^{-j}$, and the series converges.

::: check chk:pgn-irregular
1. In @ex:pgn-punctured-ball let $g(0) = -1$. Find the Perron solution.
2. Is $S_g$ in @ex:pgn-punctured-ball a family with a largest member?
3. Remove from the unit ball of $\mathbb{R}^3$ the segment from $0$ to $e_1$. Can the points of the segment be regular, if a segment has the capacity $0$?
:::
