---
title: Exercises
---

::: exercise exr:mult-box-practice {level=1}
Compute by iterated integrals.

1. $\iint_{[0,2] \times [0,1]} (x^2 y + 3y^2) \, dA$.
2. $\iint_{[0,\pi] \times [0,\pi/2]} \sin x \cos y \, dA$.
3. $\iiint_{[0,1] \times [0,2] \times [0,3]} (x + y + z) \, dV$.
:::

::: exercise exr:mult-region-practice {level=1}
Draw the region and compute the integral.

1. $\iint_D (x + y) \, dA$, where $D$ is the triangle with corners $(0, 0)$, $(2, 0)$ and $(0, 2)$.
2. $\iint_D y \, dA$, where $D$ is bounded by $y = \sqrt{x}$, $y = 0$ and $x = 4$.
3. The area of the region between the parabolas $y = x^2$ and $y = 2 - x^2$.
:::

::: exercise exr:mult-sums-practice {level=1}
Let $f(x, y) = x + 2y$ on the square $Q = [0, 2] \times [0, 2]$, and let $P$ be the partition of $Q$ into four unit squares.

1. Compute the lower sum $L(f, P)$ and the upper sum $U(f, P)$.
2. Compute the midpoint sum, the Riemann sum with the centre of each square as its point.
3. Compute $\iint_Q f \, dA$ by @thm:fubini-box. Check that it lies between $L(f, P)$ and $U(f, P)$, and explain why the midpoint sum gives it exactly.
:::

::: exercise exr:mult-mass-practice {level=1}
A thin plate fills the square $[0, 1]^2$ and has the density $\rho(x, y) = 1 + x$.

1. Find the mass of the plate.
2. Find its centre of mass (@def:centre-of-mass). Is it to the left or to the right of the centre of the square, and why?
3. Find its moment of inertia about the $z$-axis, the axis through the origin that is perpendicular to the plate (@def:moment-of-inertia).
:::

::: exercise exr:mult-order-practice {level=2}
Change the order of integration, and then compute.

1. $\int_0^1 \int_{\sqrt y}^1 \sqrt{1 + x^3} \, dx \, dy$.
2. $\int_0^2 \int_{y/2}^1 e^{x^2} \, dx \, dy$.
3. $\int_0^1 \int_x^1 \frac{\sin y}{y} \, dy \, dx$.
:::

::: exercise exr:mult-cone {level=2}
1. Compute the volume of the tetrahedron with corners $(0, 0, 0)$, $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$ as an iterated triple integral, in the order $dz \, dy \, dx$.
2. A cone has the height $h$ and a disc of radius $r$ as its base. Use slices parallel to the base and @eq:mult-slices to show that its volume is $\frac13 \pi r^2 h$. You may use that a disc of radius $\rho$ has the area $\pi \rho^2$.
3. In the same way, find the volume of a pyramid of height $h$ whose base is a square of side $s$.
:::

::: exercise exr:mult-centroid {level=2}
1. Find the centroid of the region under one arch of $y = \sin x$, for $0 \le x \le \pi$.
2. Find the centroid of the solid half ball $x^2 + y^2 + z^2 \le 1$, $z \ge 0$. Use slices at height $z$, and the volume $\frac23 \pi$ of the half ball.
:::

::: exercise exr:mult-parallel-axis {level=2}
Let $D$ be a body with mass $m$ and centre of mass $\bar{\mathbf{x}}$. Let $L$ be an axis and let $L_0$ be the axis parallel to $L$ through $\bar{\mathbf{x}}$, at the distance $s$ from $L$.

1. Prove the theorem of the parallel axis: $I_L = I_{L_0} + m s^2$. Put $L_0$ on the $z$-axis and $L$ through the point $(s, 0, 0)$, and use $\int_D x \rho = 0$.
2. For the cube $[0, 1]^3$ with the density 1, compute the moment of inertia about the edge on the $z$-axis and about the parallel axis through its centre, and check part 1.
:::

::: exercise exr:mult-improper-practice {level=2}
As in @chk:mult-improper, the integral of a continuous function $f \ge 0$ over $[1, \infty)^2$ is the limit of its integrals over the squares $[1, a]^2$ as $a \to \infty$, when this limit is finite. Let $p > 0$.

1. Show that $\iint_{[1,\infty)^2} (xy)^{-p} \, dA$ is finite exactly when $p > 1$, and find its value then.
2. Show that $\iint_{[1,\infty)^2} (x + y)^{-p} \, dA$ is finite when $p > 2$, and that it is $\frac14$ for $p = 3$.
3. Show that the integral in part 2 is infinite for $p = 2$, and so for all $p \le 2$. Use the inequality $x + y \le xy + 1 \le 2xy$ on the region to explain why the integral in part 2 needs a larger power than the integral in part 1.
:::

::: exercise exr:mult-differentiate-under {level=3}
Let $f$ and $\partial f/\partial x$ be continuous on $[a, b] \times [c, d]$, and let $F(x) = \int_c^d f(x, y) \, dy$. Prove that $F$ is differentiable and that
$$ F'(x) = \int_c^d \frac{\partial f}{\partial x}(x, y) \, dy . $$
Let $G$ be the right side. Show that $G$ is continuous, compute $\int_a^x G(t) \, dt$ by @thm:fubini-box and the fundamental theorem of calculus, and differentiate. Compare with @lem:tech-differentiate-under.
:::

::: exercise exr:mult-graph-content-zero {level=3}
1. Let $f \colon [a, b] \to \mathbb{R}$ be integrable in the sense of N1. Prove that the graph of $f$ has content zero in $\mathbb{R}^2$. Use a partition with $U(f, P) - L(f, P) < \varepsilon$, as in @fig:mult-content-zero.
2. Let $\boldsymbol{\gamma} \colon [0, 1] \to \mathbb{R}^2$ satisfy $\lVert \boldsymbol{\gamma}(s) - \boldsymbol{\gamma}(t) \rVert \le K |s - t|$. Prove that the image of $\boldsymbol{\gamma}$ has content zero. Cut $[0, 1]$ into $k$ equal pieces and cover the image of each piece by a square.
3. Let $D_1$ and $D_2$ be Jordan measurable. Prove that $D_1 \cap D_2$ and $D_1 \setminus D_2$ are Jordan measurable.
:::

::: exercise exr:mult-iterated-differ {level=3}
Let $f(x, y) = \dfrac{x - y}{(x + y)^3}$ for $(x, y)$ in $[0, 1]^2$ other than the origin.

1. Show that $\frac{\partial}{\partial y} \frac{y}{(x + y)^2} = f(x, y)$, and compute $\int_0^1 \big( \int_0^1 f(x, y) \, dy \big) dx$.
2. Compute the integral in the other order. Why does this not contradict @thm:fubini-box?
3. Show that $\iint_{[\delta, 1]^2} f \, dA = 0$ for each $\delta$ in $(0, 1)$. So the limit over the squares $[\delta, 1]^2$ is 0, a third answer.
:::

::: exercise exr:mult-cubature-compute {level=2 compute=true}
Use the functions `Product`, `MidpointRule` and `MonteCarlo` of `examples/N2/cubature`.

1. Estimate $\iint_D e^{-(x^2 + y^2)} \, dA$ over the unit disc $D$, whose exact value is $\pi(1 - e^{-1})$ by Chapter 11. Extend the function by 0 to $[-1, 1]^2$. Tabulate the errors of the midpoint rule and of Monte Carlo for $N = k^2$ points with $k = 10, 30, 100, 300, 1000$.
2. Estimate $\int_{[0,1]^6} e^{x_1 + \dots + x_6} \, d\mathbf{x} = (e - 1)^6$ with the midpoint rule for $k = 2, \dots, 6$, so $N = k^6$, and with Monte Carlo for the same $N$. Plot the relative errors against $N$ on a logarithmic scale, and estimate the slopes. Which method wins, and from which $N$ on?
:::

::: exercise exr:mult-fubini-lean {level=2 lean=true}
In Mathlib the integral is the integral of Lebesgue (@rem:mult-lebesgue), and the rectangle $[a, b] \times [c, d]$ is `Set.Icc a b ×ˢ Set.Icc c d`. Let `f : ℝ × ℝ → ℝ` be continuous. Prove in Lean that the integral of `f` over the rectangle equals the iterated integral, with `MeasureTheory.setIntegral_prod`. Then prove that the two iterated integrals are equal, with `MeasureTheory.integral_integral_swap`. In both cases, first show that `f` is integrable on the rectangle, because it is continuous on a compact set.
:::

::: lean exr:mult-fubini-lean
:::

::: exercise exr:mult-basel {level=4 source=beukers1993}
This exercise proves that $\sum_{n=1}^\infty \frac{1}{n^2} = \frac{\pi^2}{6}$ with a double integral, after Beukers, Calabi and Kolk. It uses the change of variables theorem of Chapter 11 (@thm:change-of-variables) in part 4.

1. Let $0 < a < 1$. Expand $\frac{1}{1 - xy}$ as a geometric series and prove that $\iint_{[0,a]^2} \frac{dA}{1 - xy} = \sum_{n=1}^\infty \frac{a^{2n}}{n^2}$. Let $a \to 1$ to get $\iint_{[0,1]^2} \frac{dA}{1 - xy} = \sum_{n \ge 1} \frac{1}{n^2}$ as an improper integral.
2. In the same way show that $\iint_{[0,1]^2} \frac{dA}{1 - x^2 y^2} = \sum_{k \ge 0} \frac{1}{(2k + 1)^2}$.
3. Show that $\sum_{n \ge 1} \frac{1}{n^2} = \frac43 \sum_{k \ge 0} \frac{1}{(2k + 1)^2}$.
4. Let $T$ be the open triangle $u > 0$, $v > 0$, $u + v < \pi/2$. Show that $\Phi(u, v) = \big( \frac{\sin u}{\cos v}, \frac{\sin v}{\cos u} \big)$ maps $T$ one to one onto the open square $(0, 1)^2$, and that its Jacobian determinant is $1 - x^2 y^2$ at the image point $(x, y)$. Conclude that $\iint_{[0,1]^2} \frac{dA}{1 - x^2 y^2}$ is the area of $T$, which is $\pi^2/8$.
5. Conclude that $\sum_{n \ge 1} \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

## Talk about it

- In @exr:mult-iterated-differ the two iterated integrals of the same function are different. Which hypothesis of @thm:fubini-box fails? Talk about how a program that computes only iterated integrals could give a wrong answer with no warning.
- The set of the points of the square with both coordinates rational has no area in the sense of this chapter (@pit:mult-not-jordan), but it is a countable set. Discuss whether it should have the area 0, and what @rem:mult-lebesgue says about this.
- The product midpoint rule needs $k^n$ points in dimension $n$, and Monte Carlo needs about $\sigma^2 / \varepsilon^2$ points for the standard error $\varepsilon$, in each dimension. Talk about the dimension where Monte Carlo starts to win.
- Teach a friend how to change the order of integration in @ex:mult-order-swap. Draw the region, slice it first with vertical lines and then with horizontal lines, and read the new bounds from the drawing.
- A small project: write a program that covers a region of the plane with a grid of small squares and adds the areas of the squares whose centres lie in the region. Use it to estimate the area of the unit disc and of the region between $y = x^2$ and $y = 2 - x^2$, and show how the error falls when the squares get smaller.
