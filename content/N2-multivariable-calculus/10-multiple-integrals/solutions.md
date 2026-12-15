---
title: Solutions
---

## Check yourself

::: answer chk:mult-boxes
1. The four sub-boxes are $[0, \tfrac12] \times [0, 1]$, $[\tfrac12, 1] \times [0, 1]$, $[0, \tfrac12] \times [1, 2]$ and $[\tfrac12, 1] \times [1, 2]$, each with the area $\tfrac12$. The function grows in $x$ and in $y$, so its smallest value on a sub-box is at the lower left corner and its largest value is at the upper right corner. The smallest values are $0, \tfrac12, 1, \tfrac32$, so $L(f, P) = \tfrac12 \cdot 3 = \tfrac32$. The largest values are $\tfrac32, 2, \tfrac52, 3$, so $U(f, P) = \tfrac12 \cdot 9 = \tfrac92$. The integral, 3, lies between them.
2. For each partition $P$ of $Q$, each $m_R$ and each $M_R$ is $c$, so $L(c, P) = U(c, P) = c \sum_R v(R) = c \, v(Q)$ by @lem:mult-volume-sum. So the lower and the upper integral are both $c \, v(Q)$.
:::

::: answer chk:mult-continuous
1. Let $\eta = f(\mathbf{a})/2 > 0$. By continuity there is a box $R \subseteq Q$ with $v(R) > 0$ that contains $\mathbf{a}$, on which $f \ge \eta$. Take a partition $P$ of $Q$ that has $R$ as one of its sub-boxes. Then $\int_Q f \ge L(f, P) \ge \eta \, v(R) > 0$, because $f \ge 0$ on the other sub-boxes.
2. On a sub-box of diameter $\delta$, the largest and the smallest value of $f$ differ by at most $2\sqrt2 \, \delta$. So $U(f, P) - L(f, P) \le 2\sqrt2 \, \delta \, v(Q) = 2\sqrt2 \, \delta$, and $\delta \le 0.01/(2\sqrt2) \approx 0.0035$ is enough. For squares of side $h$ the diameter is $h\sqrt2$, so $h \le 0.0025$ is enough, which means 400 intervals on each side.
:::

::: answer chk:mult-content
1. The boundary is the union of three line segments. Each segment is the graph of a continuous function on an interval, $y = 0$ and $y = 1 - x$ for $x \in [0, 1]$, or $x = 0$ for $y \in [0, 1]$. By @prop:content-zero-graph each has content zero, and a union of three sets of content zero has content zero.
2. The function is bounded, and it is continuous except on the circle, which has content zero. So by @thm:mult-integrable-content-zero it is integrable on $D$. The function $f - 1$ is zero off the circle, so its integral is 0, and $\int_D f = \int_D 1 = v(D)$. The value 5 does not change the integral, which is the area $\pi$ of the disc.
:::

::: answer chk:mult-fubini
1. With $y$ inside: $\int_0^1 \int_1^2 (x^2 + y) \, dy \, dx = \int_0^1 (x^2 + \tfrac32) \, dx = \tfrac13 + \tfrac32 = \tfrac{11}{6}$. With $x$ inside: $\int_1^2 \int_0^1 (x^2 + y) \, dx \, dy = \int_1^2 (\tfrac13 + y) \, dy = \tfrac13 + \tfrac32 = \tfrac{11}{6}$.
2. By @ex:mult-product, $\iiint_{[0,1]^3} xyz \, dV = (\tfrac12)^3 = \tfrac18$. Next, $\iiint x \, dV = \tfrac12$ and $\iiint yz \, dV = \tfrac14$, so the second integral is $\tfrac34$.
:::

::: answer chk:mult-regions
1. The curves meet at $x = 0$ and $x = 1$, and $x^2 \le x$ between them. As a region of the first type, the area is $\int_0^1 (x - x^2) \, dx = \tfrac12 - \tfrac13 = \tfrac16$. As a region of the second type, $y \le x \le \sqrt y$ for $0 \le y \le 1$, and the area is $\int_0^1 (\sqrt y - y) \, dy = \tfrac23 - \tfrac12 = \tfrac16$.
2. The region is the triangle $0 \le y \le x \le 1$. In the other order,
$$ \int_0^1 \int_0^x \sin(x^2) \, dy \, dx = \int_0^1 x \sin(x^2) \, dx = \Big[ -\tfrac12 \cos(x^2) \Big]_0^1 = \frac{1 - \cos 1}{2} \approx 0.2298 . $$
:::

::: answer chk:mult-mass
1. The area is $\tfrac12$, and $\iint x \, dA = \int_0^1 x (1 - x) \, dx = \tfrac16$. So $\bar x = \tfrac13$, and by the symmetry $x \leftrightarrow y$ also $\bar y = \tfrac13$. The centroid is $(\tfrac13, \tfrac13)$, the average of the three corners.
2. The mass is $\iint (x + y) \, dA = \tfrac12 + \tfrac12 = 1$. Next, $\iint x (x + y) \, dA = \tfrac13 + \tfrac14 = \tfrac{7}{12}$, so $\bar x = \tfrac{7}{12}$, and by symmetry $\bar y = \tfrac{7}{12}$. The centre of mass moves from $(\tfrac12, \tfrac12)$ toward the heavy corner $(1, 1)$.
:::

::: answer chk:mult-cubature
1. With $k = 1$ the only point is $(\tfrac12, \tfrac12)$, and the rule gives $\tfrac12$, with the error $\tfrac23 - \tfrac12 = \tfrac16$. With $k = 2$ the points are $(\tfrac14, \tfrac14)$, $(\tfrac34, \tfrac14)$, $(\tfrac14, \tfrac34)$ and $(\tfrac34, \tfrac34)$, with the values $\tfrac18, \tfrac58, \tfrac58, \tfrac98$. Their average is $\tfrac58 = 0.625$, with the error $\tfrac{1}{24}$. Halving the sides divided the error by 4, as @prop:mult-midpoint-error predicts.
2. The rule uses $2^{20} = 1\,048\,576$ points. Monte Carlo has the standard error $\sigma \, v(Q)/\sqrt N = 1/\sqrt N$, which is $0.01$ for $N = 10^4$, in each dimension.
:::

::: answer chk:mult-improper
1. On the square $Q_a$, @ex:mult-product gives $\int_{-a}^a e^{-x^2} \, dx \cdot \int_{-a}^a e^{-4y^2} \, dy$. With $u = 2y$ the second factor is $\tfrac12 \int_{-2a}^{2a} e^{-u^2} \, du$. As $a \to \infty$ the product tends to $\sqrt\pi \cdot \tfrac12 \sqrt\pi = \tfrac{\pi}{2}$.
2. On $[1, a]^2$ the integral is $\big( \int_1^a x^{-2} \, dx \big)^2 = (1 - 1/a)^2$, which grows to 1. So the integral is finite and equal to 1.
:::

## Exercises

::: solution exr:mult-box-practice
1. $\int_0^2 \int_0^1 (x^2 y + 3y^2) \, dy \, dx = \int_0^2 (\tfrac12 x^2 + 1) \, dx = \tfrac43 + 2 = \tfrac{10}{3}$.
2. By @ex:mult-product the integral is $\int_0^\pi \sin x \, dx \cdot \int_0^{\pi/2} \cos y \, dy = 2 \cdot 1 = 2$.
3. The volume of the box is 6, and $\iiint x \, dV = 6 \cdot \tfrac12$, $\iiint y \, dV = 6 \cdot 1$, $\iiint z \, dV = 6 \cdot \tfrac32$. So the integral is $3 + 6 + 9 = 18$.
:::

::: solution exr:mult-region-practice
1. The triangle is $0 \le x \le 2$, $0 \le y \le 2 - x$. By the symmetry $x \leftrightarrow y$, the integral is $2 \iint_D x \, dA = 2 \int_0^2 x (2 - x) \, dx = 2 \cdot \tfrac43 = \tfrac83$.
2. $\int_0^4 \int_0^{\sqrt x} y \, dy \, dx = \int_0^4 \tfrac12 x \, dx = 4$.
3. The parabolas meet where $x^2 = 2 - x^2$, at $x = \pm 1$. The area is $\int_{-1}^1 (2 - 2x^2) \, dx = 4 - \tfrac43 = \tfrac83$.
:::

::: solution exr:mult-sums-practice
1. The function grows in both variables, so on each unit square it is smallest at the lower left corner and largest at the upper right corner. On the squares $[0,1] \times [0,1]$, $[1,2] \times [0,1]$, $[0,1] \times [1,2]$ and $[1,2] \times [1,2]$ the smallest values are $0, 1, 2, 3$ and the largest values are $3, 4, 5, 6$. Each square has the area 1, so $L(f, P) = 6$ and $U(f, P) = 18$.
2. The centres are $(\tfrac12, \tfrac12)$, $(\tfrac32, \tfrac12)$, $(\tfrac12, \tfrac32)$ and $(\tfrac32, \tfrac32)$, with the values $\tfrac32, \tfrac52, \tfrac72, \tfrac92$. The midpoint sum is $12$.
3. $\int_0^2 \int_0^2 (x + 2y) \, dy \, dx = \int_0^2 (2x + 4) \, dx = 4 + 8 = 12$, and $6 \le 12 \le 18$. The function has degree 1, so $f(\mathbf{c} + \mathbf{v}) - f(\mathbf{c}) = -\big( f(\mathbf{c} - \mathbf{v}) - f(\mathbf{c}) \big)$ for the centre $\mathbf{c}$ of a square. The points $\mathbf{c} + \mathbf{v}$ and $\mathbf{c} - \mathbf{v}$ are both in the square, so the integral over the square is its area times $f(\mathbf{c})$. This is also @prop:mult-midpoint-error with $M = 0$.
:::

::: solution exr:mult-mass-practice
1. $m = \int_0^1 \int_0^1 (1 + x) \, dy \, dx = 1 + \tfrac12 = \tfrac32$.
2. $\iint x (1 + x) \, dA = \tfrac12 + \tfrac13 = \tfrac56$, so $\bar x = \tfrac56 / \tfrac32 = \tfrac59$. By @ex:mult-product, $\iint y (1 + x) \, dA = \tfrac12 \cdot \tfrac32 = \tfrac34$, so $\bar y = \tfrac12$. The centre of mass $(\tfrac59, \tfrac12)$ is to the right of the centre $(\tfrac12, \tfrac12)$ of the square, because the density grows with $x$, so the right half is heavier. The density does not depend on $y$, so $\bar y$ is the centre in that direction.
3. The square of the distance to the $z$-axis is $x^2 + y^2$. So
$$ I = \iint (x^2 + y^2)(1 + x) \, dA = \int_0^1 (x^2 + x^3) \, dx + \int_0^1 (1 + x) \, dx \int_0^1 y^2 \, dy = \frac{7}{12} + \frac32 \cdot \frac13 = \frac{13}{12} . $$
:::

::: solution exr:mult-order-practice
1. The region is $0 \le y \le 1$, $\sqrt y \le x \le 1$, which is also $0 \le x \le 1$, $0 \le y \le x^2$. So the integral is $\int_0^1 x^2 \sqrt{1 + x^3} \, dx = \big[ \tfrac29 (1 + x^3)^{3/2} \big]_0^1 = \tfrac29 (2\sqrt2 - 1) \approx 0.4063$.
2. The region is $0 \le x \le 1$, $0 \le y \le 2x$. So the integral is $\int_0^1 2x \, e^{x^2} \, dx = e - 1$.
3. The region is $0 \le x \le y \le 1$. So the integral is $\int_0^1 \frac{\sin y}{y} \cdot y \, dy = 1 - \cos 1 \approx 0.4597$. The function $\frac{\sin y}{y}$ has no elementary antiderivative, so the first order cannot be done by hand.
:::

::: solution exr:mult-cone
1. $\int_0^1 \int_0^{1-x} \int_0^{1-x-y} dz \, dy \, dx = \int_0^1 \int_0^{1-x} (1 - x - y) \, dy \, dx = \int_0^1 \tfrac12 (1 - x)^2 \, dx = \tfrac16$, as in @ex:mult-tetrahedron with $a = b = c = 1$.
2. Put the apex at the origin and the axis on the $z$-axis. The slice at the height $z$ is a disc of radius $rz/h$, with the area $\pi r^2 z^2/h^2$. By @eq:mult-slices the volume is $\int_0^h \pi r^2 z^2/h^2 \, dz = \tfrac13 \pi r^2 h$.
3. The slice at the height $z$ is a square of side $sz/h$, so the volume is $\int_0^h s^2 z^2/h^2 \, dz = \tfrac13 s^2 h$. In both cases the volume is one third of the base times the height.
:::

::: solution exr:mult-centroid
1. The area is $\int_0^\pi \sin x \, dx = 2$. The region is symmetric about the line $x = \pi/2$, so $\bar x = \pi/2$. Next,
$$ \iint_D y \, dA = \int_0^\pi \int_0^{\sin x} y \, dy \, dx = \int_0^\pi \tfrac12 \sin^2 x \, dx = \frac{\pi}{4} , $$
so $\bar y = \pi/8 \approx 0.39$.
2. By symmetry $\bar x = \bar y = 0$. The slice at the height $z$ is a disc of radius $\sqrt{1 - z^2}$, so
$$ \iiint z \, dV = \int_0^1 z \, \pi (1 - z^2) \, dz = \pi \Big( \frac12 - \frac14 \Big) = \frac{\pi}{4} , $$
and $\bar z = \frac{\pi/4}{2\pi/3} = \frac38$.
:::

::: solution exr:mult-parallel-axis
1. The distance from $\mathbf{x} = (x, y, z)$ to $L_0$ is $\sqrt{x^2 + y^2}$, and to $L$ it is $\sqrt{(x - s)^2 + y^2}$. So
$$ I_L = \int_D \big( (x - s)^2 + y^2 \big) \rho = \int_D (x^2 + y^2) \rho - 2s \int_D x \rho + s^2 \int_D \rho = I_{L_0} - 0 + m s^2 , $$
because $\int_D x \rho = m \bar x = 0$ when the centre of mass is on the $z$-axis.
2. About the edge, $I = \iiint (x^2 + y^2) \, dV = \tfrac13 + \tfrac13 = \tfrac23$. About the parallel axis through the centre, $I_0 = \iiint \big( (x - \tfrac12)^2 + (y - \tfrac12)^2 \big) dV = \tfrac{1}{12} + \tfrac{1}{12} = \tfrac16$. The two axes are at the distance $s = \sqrt2/2$, and $\tfrac16 + 1 \cdot \tfrac12 = \tfrac23$, as part 1 says.
:::

::: solution exr:mult-improper-practice
1. By @ex:mult-product, $\iint_{[1,a]^2} (xy)^{-p} \, dA = \big( \int_1^a x^{-p} \, dx \big)^2$. For $p > 1$ the inner integral is $\frac{1 - a^{1-p}}{p - 1} \to \frac{1}{p - 1}$, so the integral is $\frac{1}{(p - 1)^2}$. For $p = 1$ it is $(\ln a)^2$, and for $p < 1$ it is $\big( \frac{a^{1-p} - 1}{1 - p} \big)^2$. Both tend to infinity.
2. Let $p > 2$. For fixed $x$,
$$ \int_1^a (x + y)^{-p} \, dy = \frac{(x + 1)^{1-p} - (x + a)^{1-p}}{p - 1} . $$
The integral of the second term over $1 \le x \le a$ is at most $(a - 1)(a + 1)^{1-p}$, which tends to 0 because $p > 2$. So
$$ \iint_{[1,\infty)^2} (x + y)^{-p} \, dA = \frac{1}{p - 1} \int_1^\infty (x + 1)^{1-p} \, dx = \frac{2^{2-p}}{(p - 1)(p - 2)} . $$
For $p = 3$ this is $\frac{1/2}{2 \cdot 1} = \frac14$.
3. For $p = 2$ the inner integral is $\frac{1}{x + 1} - \frac{1}{x + a}$, and
$$ \int_1^a \Big( \frac{1}{x + 1} - \frac{1}{x + a} \Big) dx = \ln \frac{a + 1}{2} - \ln \frac{2a}{a + 1} = \ln \frac{(a + 1)^2}{4a} \to \infty . $$
For $p < 2$ we have $(x + y)^{-p} \ge (x + y)^{-2}$, because $x + y \ge 2 > 1$, so the integrals are larger and tend to infinity too. For the comparison, $xy + 1 - x - y = (x - 1)(y - 1) \ge 0$ and $1 \le xy$ on the region, so $x + y \le 2xy$ and $(x + y)^{-p} \ge 2^{-p} (xy)^{-p}$. The integrand of part 2 is the larger one, up to the factor $2^{-p}$, so it needs a larger power to have a finite integral. In a picture: $x + y$ is about the larger of the two coordinates, while $xy$ is large as soon as both coordinates are moderately large. On the square $[1, a]^2$ the function $(x + y)^{-p}$ is at least $(2a)^{-p}$ on the whole area $(a - 1)^2$.
:::

::: solution exr:mult-differentiate-under
The function $\partial f/\partial x$ is continuous on a compact box, so it is uniformly continuous (@thm:uniform-continuity-rn). Let $\varepsilon > 0$, and take $\delta$ with $|\partial_x f(s, y) - \partial_x f(t, y)| < \varepsilon$ when $|s - t| < \delta$. Then $|G(s) - G(t)| \le \varepsilon (d - c)$ when $|s - t| < \delta$, so $G$ is continuous.

Fix $x$ in $[a, b]$. The function $\partial_x f$ is continuous on $[a, x] \times [c, d]$, so by @thm:fubini-box we may change the order:
$$ \int_a^x G(t) \, dt = \int_c^d \int_a^x \frac{\partial f}{\partial x}(t, y) \, dt \, dy = \int_c^d \big( f(x, y) - f(a, y) \big) \, dy = F(x) - F(a) . $$
The middle step is the fundamental theorem of calculus (@thm:ftc-second) for the function $t \mapsto f(t, y)$. So $F(x) = F(a) + \int_a^x G(t) \, dt$. Since $G$ is continuous, the first form of the fundamental theorem (@thm:ftc-first) says that $F$ is differentiable with $F' = G$.

This is the result of @lem:tech-differentiate-under. The proof here replaces the estimate with the mean value theorem by one change of order.
:::

::: solution exr:mult-graph-content-zero
1. Let $\varepsilon > 0$ and take a partition $P$ of $[a, b]$ with $U(f, P) - L(f, P) < \varepsilon$. Over the interval $[x_{i-1}, x_i]$, the graph lies in the rectangle $[x_{i-1}, x_i] \times [m_i, M_i]$, whose area is $(M_i - m_i)(x_i - x_{i-1})$. The sum of these areas is $U(f, P) - L(f, P) < \varepsilon$. (A rectangle with $m_i = M_i$ is flat; enlarge it a little.) So the graph has content zero.
2. Cut $[0, 1]$ into the $k$ intervals $[\frac{j-1}{k}, \frac{j}{k}]$. For $t$ in the $j$-th interval, $\lVert \boldsymbol{\gamma}(t) - \boldsymbol{\gamma}(\tfrac{j}{k}) \rVert \le K/k$, so the image of the interval lies in the square of side $2K/k$ centred at $\boldsymbol{\gamma}(\tfrac jk)$. The $k$ squares have the total area $k \cdot 4K^2/k^2 = 4K^2/k$, which is less than $\varepsilon$ for $k$ large.
3. Both sets are bounded. We show that $\partial (D_1 \cap D_2) \subseteq \partial D_1 \cup \partial D_2$. Let $\mathbf{x}$ be in neither $\partial D_1$ nor $\partial D_2$. Then $\mathbf{x}$ is an interior point or an exterior point of each $D_i$. If it is interior to both, a small ball about $\mathbf{x}$ lies in $D_1 \cap D_2$. If it is exterior to one, a small ball about $\mathbf{x}$ misses $D_1 \cap D_2$. In both cases $\mathbf{x}$ is not a boundary point of $D_1 \cap D_2$. A subset of the union of two sets of content zero has content zero, so $D_1 \cap D_2$ is Jordan measurable. For $D_1 \setminus D_2 = D_1 \cap (\mathbb{R}^n \setminus D_2)$, use the same argument with the fact that $\mathbb{R}^n \setminus D_2$ has the same boundary as $D_2$.
:::

::: solution exr:mult-iterated-differ
1. By the quotient rule,
$$ \frac{\partial}{\partial y} \frac{y}{(x + y)^2} = \frac{(x + y) - 2y}{(x + y)^3} = \frac{x - y}{(x + y)^3} . $$
For $x > 0$, $\int_0^1 f(x, y) \, dy = \frac{1}{(x + 1)^2}$, and $\int_0^1 \frac{dx}{(1 + x)^2} = 1 - \frac12 = \frac12$.
2. Since $f(y, x) = -f(x, y)$, the other order gives $-\frac12$. There is no contradiction. The function is not bounded near the origin: $f(x, 0) = 1/x^2$. So it is not integrable on $[0, 1]^2$ in the sense of this chapter, and @thm:fubini-box does not apply.
3. The square $[\delta, 1]^2$ does not change under the reflection $(x, y) \mapsto (y, x)$, and $f$ changes its sign under it. So the contributions of a point and of its mirror point cancel, and the integral is 0. The squares $[\delta, 1]^2$ and the two iterated integrals give three different answers. This is @pit:mult-improper-sign at work: $\iint |f| = \infty$ near the origin.
:::

::: solution exr:mult-cubature-compute
The file `examples/N2/cubature/exercise_test.go` computes both parts. Its outputs are pasted below.

1. The columns are $N$, the error of the midpoint rule, the error of Monte Carlo, and the standard error of Monte Carlo. The exact value is $\pi(1 - e^{-1}) \approx 1.98587$.
```text
N=100      +0.02273  +0.04705  0.12548
N=900      +0.01498  +0.06236  0.04192
N=10000    +0.00089  +0.00793  0.01217
N=90000    +0.00004  -0.00251  0.00407
N=1000000  +0.00009  +0.00084  0.00122
```
In the plane the midpoint rule wins at each $N$. Its errors are not regular, because the function jumps on the circle, but they are much smaller than those of Monte Carlo. The Monte Carlo errors stay within about two standard errors, which fall like $1/\sqrt N$.

2. The columns are $k$, $N = k^6$, the relative error of the midpoint rule, the relative error of Monte Carlo, and its relative standard error.
```text
k=2  N=64      -0.0605  -0.0735  0.0820
k=3  N=729     -0.0274  +0.0181  0.0291
k=4  N=4096    -0.0155  +0.0000  0.0119
k=5  N=15625   -0.0099  -0.0013  0.0061
k=6  N=46656   -0.0069  +0.0024  0.0036
```
From $N = 64$ to $N = 46\,656$, a factor of $729 = 3^6$, the midpoint error falls by the factor $8.8$, so the slope is $\ln 8.8/\ln 729 \approx 0.33$. This is the rate $k^{-2} = N^{-2/6} = N^{-1/3}$ of @prop:mult-midpoint-error. The standard error falls by the factor $23$, a slope of about $0.48$, close to $\frac12$. The standard error of Monte Carlo is below the midpoint error from about $N = 4000$ on. In dimension 6 Monte Carlo is already the better method, and the gap grows with the dimension.
:::

::: solution exr:mult-fubini-lean
```lean
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.MeasureTheory.Function.LocallyIntegrable

open MeasureTheory

example (f : ℝ × ℝ → ℝ) (hf : Continuous f) (a b c d : ℝ) :
    ∫ p in Set.Icc a b ×ˢ Set.Icc c d, f p
      = ∫ x in Set.Icc a b, ∫ y in Set.Icc c d, f (x, y) := by
  have hi : IntegrableOn f (Set.Icc a b ×ˢ Set.Icc c d) (volume.prod volume) :=
    hf.continuousOn.integrableOn_compact (isCompact_Icc.prod isCompact_Icc)
  exact setIntegral_prod f hi

example (f : ℝ × ℝ → ℝ) (hf : Continuous f) (a b c d : ℝ) :
    ∫ x in Set.Icc a b, ∫ y in Set.Icc c d, f (x, y)
      = ∫ y in Set.Icc c d, ∫ x in Set.Icc a b, f (x, y) := by
  have hi : IntegrableOn f (Set.Icc a b ×ˢ Set.Icc c d) (volume.prod volume) :=
    hf.continuousOn.integrableOn_compact (isCompact_Icc.prod isCompact_Icc)
  rw [IntegrableOn, ← Measure.prod_restrict] at hi
  exact integral_integral_swap hi
```
In both proofs the first step is integrability: a continuous function on a compact set is integrable. The lemma `Measure.prod_restrict` rewrites the measure on the rectangle as the product of the measures on the two sides, which is the form that `integral_integral_swap` needs.
:::

::: solution exr:mult-basel
1. For $0 \le x, y \le a$ we have $0 \le xy \le a^2 < 1$, so $\frac{1}{1 - xy} = \sum_{n \ge 1} (xy)^{n-1}$, and the series converges uniformly on $[0, a]^2$. So we may integrate term by term, and by @ex:mult-product
$$ \iint_{[0,a]^2} (xy)^{n-1} \, dA = \Big( \frac{a^n}{n} \Big)^2 = \frac{a^{2n}}{n^2} . $$
As $a \to 1$, the left side grows to the improper integral, because the integrand is positive. Each term $a^{2n}/n^2$ grows to $1/n^2$ and is at most $1/n^2$, so the sum tends to $\sum 1/n^2$. (Fix $N$: the sum is at least $\sum_{n \le N} a^{2n}/n^2$, which tends to $\sum_{n \le N} 1/n^2$, and it is at most $\sum 1/n^2$.)
2. In the same way $\frac{1}{1 - x^2 y^2} = \sum_{k \ge 0} (xy)^{2k}$, and $\iint_{[0,a]^2} (xy)^{2k} \, dA = \frac{a^{4k+2}}{(2k + 1)^2}$.
3. Let $S = \sum 1/n^2$ and let $O$ be the sum over the odd $n$. The sum over the even $n = 2m$ is $\sum 1/(4m^2) = S/4$. So $S = O + S/4$ and $S = \frac43 O$.
4. Let $(u, v)$ be in $T$. Then $0 < v < \frac{\pi}{2} - u$, so $\cos v > \cos(\frac{\pi}{2} - u) = \sin u > 0$, and $0 < x < 1$. In the same way $0 < y < 1$. To invert $\Phi$, square $x \cos v = \sin u$ and $y \cos u = \sin v$. With $p = \sin^2 u$ and $q = \sin^2 v$ this gives $x^2 (1 - q) = p$ and $y^2 (1 - p) = q$, so
$$ p = \frac{x^2 (1 - y^2)}{1 - x^2 y^2} , \qquad q = \frac{y^2 (1 - x^2)}{1 - x^2 y^2} . $$
Both lie in $(0, 1)$, and they fix $u$ and $v$ in $(0, \frac{\pi}{2})$. So $\Phi$ is one to one. For $(x, y)$ in $(0, 1)^2$ these $u$ and $v$ satisfy $\cos v = \sin u / x > \sin u$, so $u + v < \frac{\pi}{2}$, and $\Phi$ maps $T$ onto the square. The Jacobian matrix is
$$ \begin{pmatrix} \frac{\cos u}{\cos v} & \frac{\sin u \sin v}{\cos^2 v} \\[2pt] \frac{\sin u \sin v}{\cos^2 u} & \frac{\cos v}{\cos u} \end{pmatrix} , $$
with the determinant $1 - \frac{\sin^2 u \sin^2 v}{\cos^2 u \cos^2 v} = 1 - x^2 y^2$. By @thm:change-of-variables on the compact parts of $T$ that $\Phi$ maps onto the squares $[0, a]^2$, and the limit $a \to 1$,
$$ \iint_{[0,1]^2} \frac{dA}{1 - x^2 y^2} = \iint_T \frac{1 - x^2 y^2}{1 - x^2 y^2} \, du \, dv = v(T) = \frac12 \Big( \frac{\pi}{2} \Big)^2 = \frac{\pi^2}{8} . $$
5. By parts 2 and 4, $O = \pi^2/8$, and by part 3, $S = \frac43 \cdot \frac{\pi^2}{8} = \frac{\pi^2}{6}$.
:::

::: hint exr:mult-differentiate-under
Write $f(x, y) - f(a, y)$ as an integral of $\partial f/\partial x$ in the first variable, and then change the order.
:::

::: hint exr:mult-graph-content-zero
In part 1, the area of the rectangle over one interval of $P$ is the contribution of that interval to $U - L$. In part 3, a point that is interior or exterior to both sets cannot be a boundary point of their intersection.
:::

::: hint exr:mult-iterated-differ
The function changes its sign when $x$ and $y$ change places.
:::

::: hint exr:mult-basel
In part 4, the inequality $\cos v > \sin u$ is the same as $v < \frac{\pi}{2} - u$ for angles in $(0, \frac{\pi}{2})$. For the determinant, write the off diagonal entries with $x$ and $y$: the product of the two is $x^2 y^2$ times $\frac{\cos u \cos v}{\cos u \cos v}$.
:::
