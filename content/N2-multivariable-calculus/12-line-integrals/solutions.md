---
title: Solutions
---

## Check yourself

::: answer chk:li-fields
1. The arrows are horizontal. Above the $x$-axis they point to the right, below it to the left, and on the axis they are $\mathbf{0}$. Their length is $|y|$. The flow lines solve $x' = y$ and $y' = 0$, so $y = y_0$ and $x = x_0 + y_0 t$. Each horizontal line is run with the speed $|y_0|$, and each point of the $x$-axis is a constant flow line.
2. $\boldsymbol{\gamma}'(t) = (e^t, 2e^{2t}) = (x, 2y)$ at $\boldsymbol{\gamma}(t)$. Since $e^{2t} = (e^t)^2$, the trace lies on the parabola $y = x^2$, and it is the half with $x > 0$.
3. The constant field $(1, \frac12)$ is the gradient of $x + \frac{y}{2}$, and the radial field is the gradient of $\frac12(x^2 + y^2)$. The field $(x, -y)$ is the gradient of $\frac12(x^2 - y^2)$. The rotation field is not a gradient (@ex:li-test).
:::

::: answer chk:li-integrals
1. $\boldsymbol{\gamma}(t) = (3t, 4t)$ for $0 \le t \le 1$ has the speed 5, so the integral is $\int_0^1 3t \cdot 5 \, dt = \frac{15}{2}$.
2. With $(\cos t, \sin t)$ the integrand is $\sin t \cdot (-\sin t) - \cos t \cdot \cos t = -1$, so the integral is $-2\pi$.
3. $\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = (\cos t, \sin t, t) \cdot (-\sin t, \cos t, 1) = t$, so the work is $\int_0^{2\pi} t \, dt = 2\pi^2$.
:::

::: answer chk:li-reparametrization
1. The segment from $(1, 1)$ to $(0, 0)$ is the reversed curve, so the integral is $-\frac56$.
2. Yes. A line integral with respect to arc length does not depend on the direction (part 3 of @thm:line-integral-reparametrization). Both are $\int_0^1 (1 - t)^2 \sqrt2 \, dt = \frac{\sqrt2}{3}$.
3. Let $\boldsymbol{\gamma}$ be defined on $[a, b]$ and start again at $\boldsymbol{\gamma}(c)$. The new curve runs along $\boldsymbol{\gamma}$ on $[c, b]$ and then along $\boldsymbol{\gamma}$ on $[a, c]$. By @prop:li-rules its integral is the sum of the same two pieces in the other order.
:::

::: answer chk:li-gradient
1. $y \, dx + x \, dy$ is $\nabla(xy) \cdot d\mathbf{r}$, so the integral is $3 \cdot 4 - 1 \cdot 2 = 10$.
2. The circle is closed, so the work is 0.
3. $\partial P / \partial y = c$ and $\partial Q / \partial x = 1$, so a gradient field needs $c = 1$. For $c = 1$ the function $\frac{x^3}{3} + xy$ is a potential.
:::

::: answer chk:li-conservative
1. $\partial P / \partial y = e^y = \partial Q / \partial x$, so the field is closed. The plane is star-shaped, so the field is conservative by @thm:poincare-lemma. Integrate $e^y$ in $x$ to get $x e^y + g(y)$, and compare $\partial / \partial y$ with $x e^y + 1$: $g' = 1$. So $f(x, y) = x e^y + y$.
2. No. $\partial P / \partial y = x^2$ and $\partial Q / \partial x = y^2$ differ, so the field is not closed, and by @prop:li-conservative-closed it is not conservative.
3. It is convex, so it is star-shaped. If $y_1 > x_1^2$, $y_2 > x_2^2$ and $0 \le t \le 1$, then $(1 - t)y_1 + t y_2 > (1 - t)x_1^2 + t x_2^2 \ge \big( (1 - t)x_1 + t x_2 \big)^2$, because $x^2$ is a convex function.
:::

::: answer chk:li-winding
1. $\mathbf{A}(\boldsymbol{\gamma}(t)) = (\sin 3t, \cos 3t)$ and $\boldsymbol{\gamma}'(t) = (-3\sin 3t, -3\cos 3t)$, so the integrand is $-3$ and the winding number is $\frac{-6\pi}{2\pi} = -3$. The curve goes three times around the origin clockwise.
2. It is 0, by part 2 of @prop:li-winding-rules: the square lies in the half plane $x > \frac12$, which does not contain the origin.
3. Yes. The right half plane is convex and does not contain the origin, so @thm:poincare-lemma applies. A potential is $\arctan(y / x)$, which is the angle $\theta$ there.
:::

## Exercises

::: solution exr:li-scalar-practice
1. $\boldsymbol{\gamma}(t) = (1 - t, t)$ has the speed $\sqrt2$, and $x + y = 1$ on it. The integral is $\sqrt2$.
2. The speed is $\lVert (-\sin t, \cos t, 1) \rVert = \sqrt2$, so the integral is $\int_0^{2\pi} t \sqrt2 \, dt = 2\sqrt2\,\pi^2$.
3. $\boldsymbol{\gamma}(t) = (t, t^2)$ has the speed $\sqrt{1 + 4t^2}$, so the integral is $\int_0^1 t\sqrt{1 + 4t^2} \, dt = \Big[ \frac{1}{12} (1 + 4t^2)^{3/2} \Big]_0^1 = \frac{5\sqrt5 - 1}{12} \approx 0.85$.
:::

::: solution exr:li-vector-practice
1. On $(t, t)$ the integrand is $t^2 + t^2$, and the integral is $\frac23$.
2. On $(t, t^2)$, $dx = dt$ and $dy = 2t \, dt$, so the integrand is $t^2 + t^3 \cdot 2t$, and the integral is $\frac13 + \frac25 = \frac{11}{15}$.
3. On the $x$-axis, $(t, 0)$, the integrand is $t^2$, which gives $\frac13$. On the vertical side, $(1, t)$, it is $xy \cdot 1 = t$, which gives $\frac12$. The sum is $\frac56$.

The three values differ, so the field is not conservative. The test agrees: $\partial P / \partial y = 0$ but $\partial Q / \partial x = y$.
:::

::: solution exr:li-work-helix
$\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = (-\sin t, \cos t, t) \cdot (-\sin t, \cos t, 1) = 1 + t$, so the work is $2\pi + 2\pi^2$. Along the reversed helix it is $-(2\pi + 2\pi^2)$, by @thm:line-integral-reparametrization.
:::

::: solution exr:li-closed-practice
1. Closed, since $\partial P / \partial y = 1 = \partial Q / \partial x$. A potential is $x^2 + xy + y^2$.
2. Closed, since both derivatives are $2y$. A potential is $xy^2 + y$.
3. Not closed: $\partial P / \partial y = x$ and $\partial Q / \partial x = y$.
4. Closed, since both derivatives are $-e^x \sin y$. A potential is $e^x \cos y$.

In each closed case the plane is star-shaped, so a potential exists by @thm:poincare-lemma.
:::

::: solution exr:li-potential-space
1. $\partial P / \partial y = 1 = \partial Q / \partial x$, $\partial P / \partial z = 2x = \partial R / \partial x$ and $\partial Q / \partial z = 0 = \partial R / \partial y$. Integrate $P$ in $x$: $f = x^2 z + xy + g(y, z)$. Then $\partial f / \partial y = x + \partial g / \partial y = x$, so $g = k(z)$. Then $\partial f / \partial z = x^2 + k'(z) = x^2 + 1$, so $k(z) = z$. A potential is $f(x, y, z) = x^2 z + xy + z$.
2. $\mathbf{F}(t\mathbf{x}) \cdot \mathbf{x} = (2t^2 xz + ty)x + tx \cdot y + (t^2 x^2 + 1)z = 3t^2 x^2 z + 2t xy + z$. The integral over $0 \le t \le 1$ is $x^2 z + xy + z$, the same potential.
3. The curve runs from $(0, 0, 0)$ to $(1, 2, 3)$, so the work is $f(1, 2, 3) - f(0, 0, 0) = 3 + 2 + 3 = 8$.
:::

::: solution exr:li-central-work
1. Here $g(r) = 1/r^2$, with the antiderivative $h(r) = -1/r$. So $f(\mathbf{x}) = -1/\lVert \mathbf{x} \rVert$ is a potential.
2. $\lVert (0, 3, 4) \rVert = 5$, so the work is $-\frac15 - (-1) = \frac45$.
3. The work is $1 - \frac1R$, and its limit is 1. The repulsion pushes the charge away and gives it a finite amount of energy, even on an infinite path.
:::

::: solution exr:li-ellipse-circulation
1. $\oint x \, dy = \int_0^{2\pi} a\cos t \cdot b\cos t \, dt = \pi ab$, and $\oint -y \, dx = \int_0^{2\pi} (-b\sin t)(-a\sin t) \, dt = \pi ab$.
2. $\frac12 (\pi ab + \pi ab) = \pi ab$, which is the area of the ellipse. Chapter 13 shows that $\frac12 \oint x \, dy - y \, dx$ is the area of the region inside each closed curve of this kind.
3. $x \, dx = \nabla \big( \frac{x^2}{2} \big) \cdot d\mathbf{r}$, and the curve is closed, so the integral is 0.
:::

::: solution exr:li-estimate
1. $\lVert \mathbf{F} \rVert^2 = \sin^2(xy) + \cos^2(x + y) \le 2$, so $M = \sqrt2$, and the length of the circle is $2\pi$.
2. The constant field $(1, 0)$ and the segment from $(0, 0)$ to $(1, 0)$: the integral is 1, $M = 1$ and $L = 1$. In general there is equality when $\mathbf{F}$ has the length $M$ and points along $\boldsymbol{\gamma}'$ at each point of the curve.
3. $\mathbf{F}$ is continuous on a closed disc about $\mathbf{p}$, so it is bounded there by some $M$, by @thm:extreme-value-rn. For large $n$ the circle lies in this disc, and the bound gives $|\oint_{\boldsymbol{\gamma}_n} \mathbf{F} \cdot d\mathbf{r}| \le M \cdot 2\pi / n \to 0$. The angle field is not defined at $\mathbf{0}$, and on the circle of radius $1/n$ its length is $n$. The bound is then $n \cdot 2\pi/n = 2\pi$, and the integral is $2\pi$ for each $n$.
:::

::: solution exr:li-wire-helix
1. $\mathbf{B}(\boldsymbol{\gamma}(t)) = (-\sin t, \cos t, 0)$ and $\boldsymbol{\gamma}'(t) = (-\sin t, \cos t, 1)$, so the integrand is 1, and the integral is $4\pi$.
2. A point $(x, y, z)$ is in $V$ exactly when $(x, y)$ is in the set $U$ of @prop:li-angle-potential. So $V$ is open, and $f(x, y, z) = \theta(x, y)$ is of class $C^1$ on $V$, with $\nabla f = (\partial\theta / \partial x, \partial\theta / \partial y, 0) = \mathbf{B}$.
3. The helix meets the half plane at $t = \pi$ and $t = 3\pi$, at the points $(-1, 0, \pi)$ and $(-1, 0, 3\pi)$. So it is not a curve in $V$, and the theorem does not apply. Along the helix the angle grows by $4\pi$, but $\theta$ jumps back by $2\pi$ each time the helix crosses the half plane.
:::

::: solution exr:li-compute
The file `examples/N2/lineint/lineint_test.go` does the three parts:

```go file=examples/N2/lineint/lineint_test.go region=samples
rot := func(p Vec) Vec { return Vec{-p.Y, p.X} }
for _, m := range []int{10, 100, 1000} {
    s := Polyline(rot, circle(m))
    fmt.Printf("m=%-5d estimate %.8f  error %.1e\n", m, s, s-2*math.Pi)
}
// The limacon r = 1/2 + cos t and three points.
m := 2000
p := make([]Vec, m+1)
for k := range p {
    t := 2 * math.Pi * float64(k) / float64(m)
    r := 0.5 + math.Cos(t)
    p[k] = Vec{r * math.Cos(t), r * math.Sin(t)}
}
for _, c := range []Vec{{0.25, 0}, {1, 0}, {-0.6, 0}} {
    w := Winding(p, c)
    fmt.Printf("around (%5.2f, %4.2f): estimate %+.6f  rounded %d\n", c.X, c.Y, w, int(math.Round(w)))
}
```
Its output:
```text
m=10    estimate 5.87785252  error -4.1e-01
m=100   estimate 6.27905195  error -4.1e-03
m=1000  estimate 6.28314397  error -4.1e-05
around ( 0.25, 0.00): estimate +2.000007  rounded 2
around ( 1.00, 0.00): estimate +1.000002  rounded 1
around (-0.60, 0.00): estimate -0.000000  rounded 0
```
1. For a chord from $\mathbf{p}_k$ to $\mathbf{p}_{k+1}$ with the midpoint $\mathbf{m}$, the term is $(-m_2, m_1) \cdot (\mathbf{p}_{k+1} - \mathbf{p}_k) = \det(\mathbf{m}, \mathbf{p}_{k+1} - \mathbf{p}_k)$. With $\mathbf{m} = \frac12(\mathbf{p}_k + \mathbf{p}_{k+1})$ this is $\det(\mathbf{p}_k, \mathbf{p}_{k+1}) = \sin(2\pi/m)$, the same for each chord. So the sum is $m \sin(2\pi/m)$. With $h = 2\pi/m$ and $\sin h = h - h^3/6 + \dots$, it is $2\pi - (2\pi)^3/(6m^2) + \dots$, and $(2\pi)^3/600 \approx 0.41$, as in the output.
2. The rounded values 2, 1 and 0 are the winding numbers of @fig:li-winding-number.
3. If a midpoint is exactly $\mathbf{p}$, then `Angle` divides 0 by 0, which gives the floating point value NaN (not a number). Go does not stop on this, and the sum is NaN. If $\mathbf{p}$ lies on the curve but is not a midpoint, the program returns a number. By @pit:li-winding-on-curve this number means nothing, because the winding number is not defined for points on the curve.
:::

::: solution exr:li-flow-no-cycle
1. By the chain rule, $\frac{d}{dt} f(\boldsymbol{\gamma}(t)) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$, and $\boldsymbol{\gamma}'(t) = \nabla f(\boldsymbol{\gamma}(t))$.
2. The curve is of class $C^1$, since $\boldsymbol{\gamma}' = \nabla f(\boldsymbol{\gamma})$ is continuous. By @thm:gradient-theorem and part 1,
$$ 0 = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) = \int_a^b \lVert \nabla f(\boldsymbol{\gamma}(t)) \rVert^2 \, dt . $$
The integrand is continuous and not negative, so it is 0 at each $t \in [a, b]$: if it were positive at one point, it would be positive on a small interval, and the integral would be positive. So $\boldsymbol{\gamma}'(t) = \mathbf{0}$ for all $t \in [a, b]$, and $\boldsymbol{\gamma}$ is constant on $[a, b]$ by the mean value theorem on each coordinate.
3. The circles are closed flow lines that are not constant. So the rotation field is not a gradient on any open set that contains such a circle. This agrees with @ex:li-test.
:::

::: solution exr:li-winding-constant
1. Expand the square of the norm:
$$ \Big\lVert \frac{\mathbf{u}}{\lVert \mathbf{u} \rVert^2} - \frac{\mathbf{v}}{\lVert \mathbf{v} \rVert^2} \Big\rVert^2 = \frac{1}{\lVert \mathbf{u} \rVert^2} - \frac{2 \, \mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2} + \frac{1}{\lVert \mathbf{v} \rVert^2} = \frac{\lVert \mathbf{v} \rVert^2 - 2\,\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{u} \rVert^2}{\lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2} = \frac{\lVert \mathbf{u} - \mathbf{v} \rVert^2}{\lVert \mathbf{u} \rVert^2 \lVert \mathbf{v} \rVert^2} . $$
The angle field is $\mathbf{A}(\mathbf{u}) = J(\mathbf{u} / \lVert \mathbf{u} \rVert^2)$ with the rotation $J(x, y) = (-y, x)$, which keeps lengths. So the same bound holds for $\mathbf{A}$.
2. The trace $K$ is closed and bounded, as the image of $[a, b]$ under a continuous map. The distance to $\mathbf{p}_0$ is continuous, so it has a minimum $d$ on $K$ by @thm:extreme-value-rn, and $d > 0$ since $\mathbf{p}_0 \notin K$. For $\mathbf{x} \in K$ and $\lVert \mathbf{p} - \mathbf{p}_0 \rVert < d/2$ we have $\lVert \mathbf{x} - \mathbf{p}_0 \rVert \ge d$ and $\lVert \mathbf{x} - \mathbf{p} \rVert > d/2$. By part 1, with $\mathbf{u} = \mathbf{x} - \mathbf{p}$ and $\mathbf{v} = \mathbf{x} - \mathbf{p}_0$,
$$ \lVert \mathbf{A}_{\mathbf{p}}(\mathbf{x}) - \mathbf{A}_{\mathbf{p}_0}(\mathbf{x}) \rVert \le \frac{\lVert \mathbf{p} - \mathbf{p}_0 \rVert}{(d/2) \, d} . $$
By parts 1 and 3 of @prop:li-rules, $2\pi |w(\boldsymbol{\gamma}, \mathbf{p}) - w(\boldsymbol{\gamma}, \mathbf{p}_0)| \le 2 L \lVert \mathbf{p} - \mathbf{p}_0 \rVert / d^2$. Divide by $2\pi$.
3. Let $\mathbf{p}$ and $\mathbf{q}$ be points of such a set $S$, and let $\boldsymbol{\sigma} \colon [0, 1] \to S$ be a path from $\mathbf{p}$ to $\mathbf{q}$. By part 2 the function $s \mapsto w(\boldsymbol{\gamma}, \boldsymbol{\sigma}(s))$ is continuous, and by @thm:winding-integer its values are integers. If it took two different values, it would take each number between them by the intermediate value theorem (@thm:intermediate-value), and some of these are not integers. So it is constant, and $w(\boldsymbol{\gamma}, \mathbf{p}) = w(\boldsymbol{\gamma}, \mathbf{q})$.
4. Let $\mathbf{q}$ be a point outside the disc that a path outside $K$ joins to $\mathbf{p}$. By part 3 of @prop:li-winding-rules, $w(\boldsymbol{\gamma}, \mathbf{q}) = 0$. The trace of the path is path-connected and does not meet $K$, so by part 3, $w(\boldsymbol{\gamma}, \mathbf{p}) = w(\boldsymbol{\gamma}, \mathbf{q}) = 0$.
:::

::: solution exr:li-dog-leash
For $0 \le s \le 1$ let $\boldsymbol{\gamma}_s = \boldsymbol{\delta} + s(\boldsymbol{\gamma} - \boldsymbol{\delta})$. Each $\boldsymbol{\gamma}_s$ is a closed piecewise smooth curve with the same partition, and it does not pass through the origin:
$$ \lVert \boldsymbol{\gamma}_s(t) \rVert \ge \lVert \boldsymbol{\delta}(t) \rVert - s \lVert \boldsymbol{\gamma}(t) - \boldsymbol{\delta}(t) \rVert > 0 . $$
Let $W(s) = w(\boldsymbol{\gamma}_s, \mathbf{0})$. On each piece $[t_{i-1}, t_i]$ the integrand
$$ \phi(s, t) = \mathbf{A}\big( \boldsymbol{\delta}(t) + s(\boldsymbol{\gamma}(t) - \boldsymbol{\delta}(t)) \big) \cdot \big( \boldsymbol{\delta}'(t) + s(\boldsymbol{\gamma}'(t) - \boldsymbol{\delta}'(t)) \big) $$
is continuous on the closed and bounded set $[0, 1] \times [t_{i-1}, t_i]$, so it is uniformly continuous there by @thm:uniform-continuity-rn. For $\varepsilon > 0$ there is $\eta > 0$ with $|\phi(s, t) - \phi(s_0, t)| < \varepsilon$ for all $t$ when $|s - s_0| < \eta$. Then the integrals over the piece differ by at most $\varepsilon (t_i - t_{i-1})$. So $W$ is continuous on $[0, 1]$. Its values are integers by @thm:winding-integer, so $W$ is constant, by the argument of part 3 of @exr:li-winding-constant. Thus $w(\boldsymbol{\delta}, \mathbf{0}) = W(0) = W(1) = w(\boldsymbol{\gamma}, \mathbf{0})$.
:::

::: solution exr:li-punctured-plane
Let $\mathbf{G} = \mathbf{F} - c\mathbf{A}$. It is closed, as a sum of closed fields, and $\oint_C \mathbf{G} \cdot d\mathbf{r} = 2\pi c - c \cdot 2\pi = 0$ by @eq:li-angle-circle.

Let $U_1$ be the plane without the half line $\{(x, 0) : x \le 0\}$ and $U_2$ the plane without $\{(x, 0) : x \ge 0\}$. They are open and star-shaped with respect to $(1, 0)$ and $(-1, 0)$, so by @thm:poincare-lemma there are potentials $g_1$ of $\mathbf{G}$ on $U_1$ and $g_2$ on $U_2$. Their intersection is the union of the open upper half plane $H_+$ and the open lower half plane $H_-$. On it $\nabla(g_1 - g_2) = \mathbf{0}$. Each half plane is convex, so by @thm:gradient-theorem along segments, $g_1 - g_2$ is a constant $k_+$ on $H_+$ and a constant $k_-$ on $H_-$.

Run the unit circle from $(0, -1)$, by the answer to @chk:li-reparametrization. The right half $C_r$, from $(0, -1)$ through $(1, 0)$ to $(0, 1)$, lies in $U_1$. The left half $C_l$, from $(0, 1)$ through $(-1, 0)$ to $(0, -1)$, lies in $U_2$. So
$$ 0 = \oint_C \mathbf{G} \cdot d\mathbf{r} = \big( g_1(0, 1) - g_1(0, -1) \big) + \big( g_2(0, -1) - g_2(0, 1) \big) = k_+ - k_- . $$
Now let $g = g_1$ on $U_1$ and $g = g_2 + k_+$ on $U_2$. On the intersection the two formulas agree, since $k_+ = k_-$. The union of $U_1$ and $U_2$ is $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. Near each point, $g$ is equal to $g_1$ or to $g_2 + k_+$, so it is of class $C^1$ with $\nabla g = \mathbf{G}$.
:::

::: solution exr:li-gradient-lean
The proof is the proof of @thm:gradient-theorem. The chain rule `HasFDerivAt.comp_hasDerivAt` gives the derivative of $t \mapsto f(\boldsymbol{\gamma}(t))$, and `integral_eq_sub_of_hasDerivAt` is the second fundamental theorem. It also needs the integrand to be integrable, which follows from its continuity. In this version of Mathlib, `ContDiff.differentiable` and `ContDiff.continuous_fderiv` take the fact `1 ≠ 0` as an argument. This file compiles with Mathlib:
```lean
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open intervalIntegral

/-- The gradient theorem: the line integral of the derivative of `f` along `γ`
is the change of `f` between the ends of the curve. -/
theorem gradient_theorem (f : ℝ × ℝ → ℝ) (γ : ℝ → ℝ × ℝ) (hf : ContDiff ℝ 1 f)
    (hγ : ContDiff ℝ 1 γ) (a b : ℝ) :
    ∫ t in a..b, fderiv ℝ f (γ t) (deriv γ t) = f (γ b) - f (γ a) := by
  apply integral_eq_sub_of_hasDerivAt
  · intro t _
    have h1 : HasFDerivAt f (fderiv ℝ f (γ t)) (γ t) :=
      (hf.differentiable one_ne_zero (γ t)).hasFDerivAt
    have h2 : HasDerivAt γ (deriv γ t) t := (hγ.differentiable one_ne_zero t).hasDerivAt
    exact h1.comp_hasDerivAt t h2
  · apply Continuous.intervalIntegrable
    have h1 : Continuous fun t => fderiv ℝ f (γ t) :=
      (hf.continuous_fderiv one_ne_zero).comp hγ.continuous
    have h2 : Continuous fun t => deriv γ t := hγ.continuous_deriv_one
    exact h1.clm_apply h2
```
:::

::: solution exr:li-fta
1. $\boldsymbol{\gamma}_0(t) = p(0) = a_0$ for all $t$. Its velocity is $\mathbf{0}$, so its line integral is 0.
2. Let $R > 0$. The function $(\rho, t) \mapsto \mathbf{A}(p(\rho e^{it})) \cdot \frac{\partial}{\partial t} p(\rho e^{it})$ is continuous on $[0, R] \times [0, 2\pi]$. Here $\mathbf{A}$ is defined, since $p$ has no root, and $\frac{\partial}{\partial t} p(\rho e^{it}) = p'(\rho e^{it}) \, i\rho e^{it}$ is continuous. As in the solution of @exr:li-dog-leash, uniform continuity shows that $\rho \mapsto w(\boldsymbol{\gamma}_\rho, \mathbf{0})$ is continuous on $[0, R]$. Its values are integers, so it is constant on $[0, R]$, for each $R$, and so on $[0, \infty)$.
3. Let $z = \rho e^{it}$ and $S = |a_0| + \dots + |a_{n-1}|$. Since $\rho > 1$, $\rho^k \le \rho^{n-1}$ for $k \le n - 1$, and
$$ |p(z) - z^n| \le |a_{n-1}| \rho^{n-1} + \dots + |a_0| \le S \rho^{n-1} < \rho \cdot \rho^{n-1} = \rho^n = |z^n| . $$
So $\boldsymbol{\gamma}_\rho$ and $\boldsymbol{\delta}(t) = z^n = \rho^n e^{int}$ satisfy the condition of @exr:li-dog-leash. The curve $\boldsymbol{\delta}(t) = (\rho^n \cos nt, \rho^n \sin nt)$ runs $n$ times counterclockwise around the circle of radius $\rho^n$: the integrand $\mathbf{A}(\boldsymbol{\delta}) \cdot \boldsymbol{\delta}'$ is $n$, and $w(\boldsymbol{\delta}, \mathbf{0}) = n$. So $w(\boldsymbol{\gamma}_\rho, \mathbf{0}) = n$.
4. By parts 1 and 2 the winding number is 0 for all $\rho$, and by part 3 it is $n \ge 1$ for large $\rho$. This contradiction shows that $p$ has a root.
:::

::: hint exr:li-flow-no-cycle
In part 2, use @thm:gradient-theorem for the closed curve, and the fact that a continuous function that is not negative and has the integral 0 is 0.
:::

::: hint exr:li-winding-constant
In part 2, find the distance from $\mathbf{p}$ to the points of $K$, and use the bound $ML$ of @prop:li-rules. In part 3, a continuous function with integer values on an interval is constant.
:::

::: hint exr:li-dog-leash
Move the dog to the man along the leash: look at the curves $\boldsymbol{\delta} + s(\boldsymbol{\gamma} - \boldsymbol{\delta})$ for $0 \le s \le 1$. None of them passes through the tree, and their winding numbers depend continuously on $s$.
:::

::: hint exr:li-punctured-plane
The field $\mathbf{F} - c\mathbf{A}$ has potentials on the plane without the negative $x$-axis and on the plane without the positive $x$-axis. Compare them on the upper and the lower half plane, and use the integral around the circle.
:::

::: hint exr:li-gradient-lean
Use `intervalIntegral.integral_eq_sub_of_hasDerivAt`. For the derivative, combine `HasFDerivAt` for $f$ with `HasDerivAt` for $\boldsymbol{\gamma}$. For the integrability, show that the integrand is continuous, with `continuous_fderiv` and `continuous_deriv_one`.
:::

::: hint exr:li-fta
For large $\rho$, compare $p(\rho e^{it})$ with $\rho^n e^{int}$ by @exr:li-dog-leash. For the continuity in $\rho$, use the uniform continuity of the integrand on $[0, R] \times [0, 2\pi]$.
:::
