---
title: Exercises
---

::: exercise exr:li-scalar-practice {level=1}
Compute the line integrals with respect to arc length.

1. $\int_{\boldsymbol{\gamma}} (x + y) \, ds$, where $\boldsymbol{\gamma}$ is the segment from $(1, 0)$ to $(0, 1)$.
2. $\int_{\boldsymbol{\gamma}} z \, ds$, where $\boldsymbol{\gamma}(t) = (\cos t, \sin t, t)$ for $0 \le t \le 2\pi$. This is the mass of a wire along the helix with the density $z$.
3. $\int_{\boldsymbol{\gamma}} x \, ds$, where $\boldsymbol{\gamma}$ is the graph of $y = x^2$ from $(0, 0)$ to $(1, 1)$.
:::

::: exercise exr:li-vector-practice {level=1}
Compute $\int_{\boldsymbol{\gamma}} x^2 \, dx + xy \, dy$ from $(0, 0)$ to $(1, 1)$ along the three curves below. Is the field $(x^2, xy)$ conservative?

1. The segment $(t, t)$, $0 \le t \le 1$.
2. The parabola $(t, t^2)$, $0 \le t \le 1$.
3. The path along the $x$-axis to $(1, 0)$, and then up to $(1, 1)$.
:::

::: exercise exr:li-work-helix {level=1}
Compute the work of the force $\mathbf{F}(x, y, z) = (-y, x, z)$ along the helix $(\cos t, \sin t, t)$ for $0 \le t \le 2\pi$. Then compute the work along the same helix, run from $t = 2\pi$ back to $t = 0$.
:::

::: exercise exr:li-closed-practice {level=1}
Decide which fields are closed on $\mathbb{R}^2$. For each closed field, find a potential.

1. $(2x + y, \, x + 2y)$.
2. $(y^2, \, 2xy + 1)$.
3. $(xy, \, xy)$.
4. $(e^x \cos y, \, -e^x \sin y)$.
:::

::: exercise exr:li-potential-space {level=2}
Let $\mathbf{F}(x, y, z) = (2xz + y, \, x, \, x^2 + 1)$.

1. Show that $\mathbf{F}$ is closed on $\mathbb{R}^3$, and find a potential by integrating one coordinate at a time.
2. Find the potential again with @eq:li-poincare and $\mathbf{c} = \mathbf{0}$.
3. Compute the work of $\mathbf{F}$ along the curve $(t, 2t^2, 3t^3)$, $0 \le t \le 1$.
:::

::: exercise exr:li-central-work {level=2}
Let $\mathbf{F}(\mathbf{x}) = \mathbf{x} / \lVert \mathbf{x} \rVert^3$ on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$. This is the force of repulsion between two electric charges of the same sign, in suitable units.

1. Find a potential with @prop:li-central.
2. Compute the work of $\mathbf{F}$ along a curve from $(1, 0, 0)$ to $(0, 3, 4)$ that does not pass through the origin.
3. A charge moves from the distance 1 to the distance $R$ from the origin. Find the work, and its limit as $R \to \infty$.
:::

::: exercise exr:li-ellipse-circulation {level=2}
Let $\boldsymbol{\gamma}(t) = (a\cos t, b\sin t)$, $0 \le t \le 2\pi$, with $a, b > 0$, run once around the ellipse.

1. Compute $\oint_{\boldsymbol{\gamma}} x \, dy$ and $\oint_{\boldsymbol{\gamma}} -y \, dx$.
2. Compute $\frac12 \oint_{\boldsymbol{\gamma}} x \, dy - y \, dx$ and compare it with the area of the ellipse.
3. What is $\oint_{\boldsymbol{\gamma}} x \, dx$? Explain the answer with @thm:gradient-theorem.
:::

::: exercise exr:li-estimate {level=2}
1. Let $\mathbf{F}(x, y) = (\sin(xy), \, \cos(x + y))$ and let $C$ be the unit circle. Show that $\big| \oint_C \mathbf{F} \cdot d\mathbf{r} \big| \le 2\sqrt2\,\pi$ with @prop:li-rules.
2. Give a field and a curve for which the bound $ML$ of @prop:li-rules is an equality.
3. Let $\boldsymbol{\gamma}_n$ be the circle of radius $1/n$ about a point $\mathbf{p}$, and let $\mathbf{F}$ be continuous near $\mathbf{p}$. Show that $\oint_{\boldsymbol{\gamma}_n} \mathbf{F} \cdot d\mathbf{r} \to 0$ as $n \to \infty$. Why does this fail for the angle field and $\mathbf{p} = \mathbf{0}$?
:::

::: exercise exr:li-wire-helix {level=2}
Let $\mathbf{B}$ be the field of @rem:li-wire.

1. Compute the line integral of $\mathbf{B}$ along the helix $(\cos t, \sin t, t)$, $0 \le t \le 4\pi$.
2. Let $V$ be $\mathbb{R}^3$ without the half plane $\{(x, 0, z) : x \le 0\}$. Show that $\mathbf{B}$ is conservative on $V$, with the angle $\theta(x, y)$ of @prop:li-angle-potential as a potential.
3. The helix of part 1 starts at $(1, 0, 0)$ and ends at $(1, 0, 4\pi)$, and $\theta$ has the value 0 at both points. Why does this not contradict @thm:gradient-theorem?
:::

::: exercise exr:li-compute {level=2 compute=true}
Use the function `Polyline` of `examples/N2/lineint`, which computes @eq:li-polyline, and the function `Winding`, which applies it to the angle field $\mathbf{A}_{\mathbf{p}}$ and divides by $2\pi$.

1. For the rotation field $(-y, x)$ and the closed polygon through $m$ equally spaced points of the unit circle, compute the estimate for $m = 10, 100, 1000$. Show that the exact value of the sum is $m \sin(2\pi/m)$, and that the error is close to $-(2\pi)^3 / (6m^2)$.
2. Take 2000 points on the limaçon of @fig:li-winding-number and compute the winding numbers around $\mathbf{p}_1 = (0.25, 0)$, $\mathbf{p}_2 = (1, 0)$ and $\mathbf{p}_3 = (-0.6, 0)$.
3. The limaçon passes through the origin. What does the program return if the midpoint of a chord is exactly the point $\mathbf{p}$? What does @pit:li-winding-on-curve say about it?
:::

::: exercise exr:li-flow-no-cycle {level=3}
Let $U \subseteq \mathbb{R}^n$ be open, let $f \colon U \to \mathbb{R}$ be of class $C^1$, and let $\boldsymbol{\gamma} \colon I \to U$ be a flow line of $\nabla f$ on an open interval $I$.

1. Show that $\frac{d}{dt} f(\boldsymbol{\gamma}(t)) = \lVert \nabla f(\boldsymbol{\gamma}(t)) \rVert^2$. So $f$ grows along each flow line of its gradient.
2. Suppose that $\boldsymbol{\gamma}(a) = \boldsymbol{\gamma}(b)$ for two points $a < b$ of $I$. Show that $\boldsymbol{\gamma}$ is constant on $[a, b]$.
3. The rotation field has closed flow lines, the circles about the origin. What does part 2 say about this field?
:::

::: exercise exr:li-winding-constant {level=3}
Let $\boldsymbol{\gamma}$ be a closed piecewise smooth curve in $\mathbb{R}^2$ with the trace $K$ and the length $L$.

1. Show that $\lVert \mathbf{u} / \lVert \mathbf{u} \rVert^2 - \mathbf{v} / \lVert \mathbf{v} \rVert^2 \rVert = \lVert \mathbf{u} - \mathbf{v} \rVert / (\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert)$ for nonzero $\mathbf{u}, \mathbf{v} \in \mathbb{R}^2$, and deduce the same bound for $\lVert \mathbf{A}(\mathbf{u}) - \mathbf{A}(\mathbf{v}) \rVert$.
2. Let $\mathbf{p}_0 \notin K$ and let $d > 0$ be the distance from $\mathbf{p}_0$ to $K$. Show that $|w(\boldsymbol{\gamma}, \mathbf{p}) - w(\boldsymbol{\gamma}, \mathbf{p}_0)| \le L \lVert \mathbf{p} - \mathbf{p}_0 \rVert / (\pi d^2)$ for $\lVert \mathbf{p} - \mathbf{p}_0 \rVert < d/2$.
3. Deduce that $w(\boldsymbol{\gamma}, \mathbf{p})$ is the same for all points $\mathbf{p}$ of a path-connected set that does not meet $K$.
4. Let $K$ lie in the disc $B(\mathbf{0}, \rho)$. Show that $w(\boldsymbol{\gamma}, \mathbf{p}) = 0$ for each point $\mathbf{p}$ that a path outside $K$ joins to a point outside the disc.
:::

::: exercise exr:li-dog-leash {level=3}
A man walks around a tree along the closed curve $\boldsymbol{\delta} \colon [a, b] \to \mathbb{R}^2$, and his dog walks along the closed curve $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^2$. The tree is at the origin, and the leash is shorter than the distance from the man to the tree:
$$ \lVert \boldsymbol{\gamma}(t) - \boldsymbol{\delta}(t) \rVert < \lVert \boldsymbol{\delta}(t) \rVert \quad \text{for all } t . $$
Both curves are piecewise smooth with the same partition. Prove that $w(\boldsymbol{\gamma}, \mathbf{0}) = w(\boldsymbol{\delta}, \mathbf{0})$: the dog goes around the tree as many times as the man.
:::

::: exercise exr:li-punctured-plane {level=3}
Let $\mathbf{F}$ be a closed field on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, and let $c = \frac{1}{2\pi} \oint_C \mathbf{F} \cdot d\mathbf{r}$, where $C$ is the unit circle run counterclockwise. Prove that $\mathbf{F} - c\mathbf{A}$ is conservative on $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. So, up to a gradient, each closed field on the plane without a point is a multiple of the angle field.
:::

::: exercise exr:li-gradient-lean {level=3 lean=true}
In Mathlib, `fderiv ℝ f x` is the total derivative of $f$ at $x$ as a linear map, `deriv γ t` is the velocity of a curve, and `integral_eq_sub_of_hasDerivAt` is the second fundamental theorem. Prove @thm:gradient-theorem in Lean for a curve of class $C^1$ in the plane:
```lean
theorem gradient_theorem (f : ℝ × ℝ → ℝ) (γ : ℝ → ℝ × ℝ) (hf : ContDiff ℝ 1 f)
    (hγ : ContDiff ℝ 1 γ) (a b : ℝ) :
    ∫ t in a..b, fderiv ℝ f (γ t) (deriv γ t) = f (γ b) - f (γ a)
```
The integrand `fderiv ℝ f (γ t) (deriv γ t)` is $\nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$.
:::

::: lean exr:li-gradient-lean
:::

::: exercise exr:li-fta {level=4 source=gauss1799}
This exercise proves the fundamental theorem of algebra with winding numbers. Gauss gave the first proof of this theorem that was accepted for a long time, in his doctoral thesis of 1799 [@gauss1799]. He followed the two curves in the plane on which the real part and the imaginary part of the polynomial are 0, and showed that they must meet. The proof below uses the same idea of a curve that goes around a point, in the language of this chapter.

Identify $\mathbb{C}$ with $\mathbb{R}^2$. Let $p(z) = z^n + a_{n-1} z^{n-1} + \dots + a_1 z + a_0$ with complex coefficients and $n \ge 1$, and suppose that $p(z) \ne 0$ for all $z$. For $\rho \ge 0$ let $\boldsymbol{\gamma}_\rho(t) = p(\rho e^{it})$, $0 \le t \le 2\pi$, a closed curve of class $C^1$ that does not pass through $\mathbf{0}$.

1. Show that $w(\boldsymbol{\gamma}_0, \mathbf{0}) = 0$.
2. Show that $\rho \mapsto w(\boldsymbol{\gamma}_\rho, \mathbf{0})$ is continuous on $[0, \infty)$, and so it is constant.
3. Let $\rho > 1 + |a_0| + \dots + |a_{n-1}|$ and $\boldsymbol{\delta}(t) = \rho^n e^{int}$. Show that $|p(\rho e^{it}) - \rho^n e^{int}| < \rho^n$, and use @exr:li-dog-leash to show that $w(\boldsymbol{\gamma}_\rho, \mathbf{0}) = n$.
4. Conclude that $p$ has a root.
:::

## Talk about it

- In @ex:li-two-paths two paths with the same ends give different line integrals, but for a gradient field all paths give the same value. Talk about a physical example of each kind, such as walking up a hill and pushing a box across a rough floor.
- A field can be closed on a set and still fail to be conservative there. Discuss with a friend which property of the set is to blame, and why a ring and a plane without a point have it but a star does not.
- The winding number is an integral, but it is always an integer. Find an everyday quantity that is defined as a sum or a limit but can take only whole values, and compare.
- Teach the gradient theorem to someone who knows the fundamental theorem of calculus, with the picture of a hiker on a map with contour lines, as in @fig:li-gradient-contours.
- A small project: draw a closed curve by hand on a tablet or with a mouse, save the points, and compute its winding number around several points with `Winding`. Mark the points with their winding numbers, as in @fig:li-winding-number.
