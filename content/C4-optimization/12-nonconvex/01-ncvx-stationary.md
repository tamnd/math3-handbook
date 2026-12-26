---
title: Stationary points
---

For a convex function, a point where the gradient vanishes is a global minimizer (@prop:cvxf-minimizers). Without convexity this link breaks, and this section asks what gradient descent can still promise.

## Critical points that are not minima

Fermat's rule says that at a local minimizer $x^*$ of a differentiable function, $\nabla f(x^*) = 0$ (@thm:fermat-rn). A point with $\nabla f(x) = 0$ is a [[critical-point-rn|critical point]]. The converse of Fermat's rule fails in two ways, which @fig:ncvx-cubic shows.

The function $f(x) = x^3$ has $f'(0) = 0$, but $x^3 < 0$ for $x < 0$ and $x^3 > 0$ for $x > 0$. So $0$ is a critical point that is neither a minimum nor a maximum. The function $f(x) = x^4 - x^2$ has $f'(x) = 2x(2x^2 - 1)$, with three critical points. The point $0$ is a local maximum, and $\pm 1/\sqrt2$ are the global minimizers. A method that starts at $0$ and follows the gradient never moves.

::: figure fig:ncvx-cubic {fig=c4-ncvx-cubic width=1}
Critical points that are not minima. (a) $f(x) = x^3$ has $f'(0) = 0$ and changes sign at $0$, so $0$ is not a local extremum. (b) $f(x) = x^4 - x^2$ has the critical points $0$, a local maximum, and $\pm 1/\sqrt2$, the two global minimizers with the value $-\frac14$.
:::

In more variables there is a third kind of critical point, the [[saddle-point|saddle point]], where $f$ goes up in some directions and down in others (@sec:ncvx-saddles). Here we ask for less than a minimum.

::: definition def:ncvx-eps-stationary (ε-stationary point)
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be differentiable and let $\varepsilon > 0$. A point $x$ is an **ε-stationary point** of $f$ if $\lVert \nabla f(x) \rVert \le \varepsilon$.
:::

::: lean def:ncvx-eps-stationary
:::

An ε-stationary point need not lie near a critical point. The function $f(x) = \arctan x$ is bounded below by $-\pi/2$ and has $f'(x) = 1/(1 + x^2) > 0$, so it has no critical point. Yet every $x$ with $\lvert x \rvert \ge \sqrt{1/\varepsilon - 1}$ is ε-stationary.

## Gradient descent finds an ε-stationary point

We restate @thm:gdes-nonconvex-rate for every step $t \in (0, 2/L)$ and turn it into a count of steps, with $f_{\inf} = \inf f$.

::: theorem thm:ncvx-gd-stationary (Gradient descent finds ε-stationary points)
Let $f$ be L-smooth (@def:cvxf-l-smooth) and bounded below. Let $x_{k+1} = x_k - t \nabla f(x_k)$ with a fixed step $0 < t < 2/L$. Then for each $k \ge 1$
$$ \min_{0 \le j < k} \lVert \nabla f(x_j) \rVert^2 \le \frac{f(x_0) - f_{\inf}}{k \, t (1 - L t/2)} . $$ {#eq:ncvx-gd-stationary}
With $t = 1/L$, the right side is $2L(f(x_0) - f_{\inf})/k$. Then for each $\varepsilon > 0$ some index $j \le 2L(f(x_0) - f_{\inf})/\varepsilon^2$ has $\lVert \nabla f(x_j) \rVert \le \varepsilon$.
:::

::: lean thm:ncvx-gd-stationary
:::

The plan of the proof is that of @thm:gdes-nonconvex-rate, and @exr:ncvx-gd-stationary-proof asks for the details.

1. By the one-step bound @eq:gdes-one-step with $g = \nabla f(x_j)$, each step lowers $f$ by at least $t(1 - Lt/2) \lVert \nabla f(x_j) \rVert^2$.
2. Add these bounds for $j = 0, \dots, k - 1$. The values telescope, and $f(x_k) \ge f_{\inf}$.
3. The minimum of $k$ numbers is at most their mean. For the count, take the least integer $k > 2L(f(x_0) - f_{\inf})/\varepsilon^2$.

The factor $t(1 - Lt/2)$ is largest at $t = 1/L$, where it is $1/(2L)$. The theorem says nothing about the point $x_j$ apart from its gradient.

The method stops at the first ε-stationary iterate:

::: algorithm alg:ncvx-gd-stationary (Gradient descent to an ε-stationary point) {lean="none: the routine works with floating point numbers and a tolerance, and Mathlib has no specification for its output"}
Input: the gradient $\nabla f$, a start $x_0$, a step $t > 0$ and a tolerance $\varepsilon > 0$.
1. for $k = 0, 1, 2, \dots$:
2. | set $g = \nabla f(x_k)$
3. | if $\lVert g \rVert \le \varepsilon$, return $x_k$
4. | set $x_{k+1} = x_k - t g$
:::

The function `GD` carries out lines 2 to 4:

```go file=examples/C4/nonconvex/nonconvex.go region=gd-stationary
g := grad(x)
if Norm(g) <= eps {
    return x, k
}
for i := range x {
    x[i] -= t * g[i]
}
```

Take the function $f(x, y) = \frac12 x^2 - \frac12 y^2 + \frac14 y^4$ of @sec:ncvx-saddles, with $L = 8$ on the region that the iterates visit (@prop:ncvx-saddle-example), and $f_{\inf} = -\frac14$. From $(1, \frac12)$, where $f = 0.390625$, the bound is $2 \cdot 8 \cdot 0.640625 / \varepsilon^2 = 10.25/\varepsilon^2$. The function `GD` with $t = \frac18$ stops after $18$, $35$ and $52$ steps for $\varepsilon = 10^{-1}$, $10^{-2}$ and $10^{-3}$, against the bounds $1025$, $102500$ and $1.025 \times 10^7$ (`TestGDStationary`). Near the minimizer $(0, 1)$ the Hessian is positive definite and the convergence is linear, about $17$ steps per digit, which the bound cannot see.

## The bound cannot be improved

On an unlucky function and for small $\varepsilon$, the order $1/\varepsilon^2$ is the best possible for every method that uses only values and gradients. Y. Carmon, J. C. Duchi, O. Hinder and A. Sidford proved in 2020 that for each such method there is an L-smooth function with $f(x_0) - f_{\inf} \le \Delta$ in a space of high dimension. On it the method needs at least $c L \Delta / \varepsilon^2$ gradients to reach an ε-stationary point [@carmon2020]. Here $c > 0$ is an absolute constant, and the result also holds for methods that make random choices. So among first-order methods, gradient descent is optimal for this goal up to a constant factor.

## Limit points

The proof of @thm:ncvx-gd-stationary shows that the series $\sum_j \lVert \nabla f(x_j) \rVert^2$ converges, so $\nabla f(x_k) \to 0$.

::: proposition prop:ncvx-limit-points (Limit points are critical)
Let $f$ be L-smooth and bounded below, and let $0 < t < 2/L$. Every limit point of the iterates of gradient descent with the step $t$ is a critical point of $f$.
:::

::: proof
Let $x_{k_i} \to \bar x$ along a subsequence. Since $\nabla f(x_k) \to 0$ and $\nabla f$ is continuous, $\nabla f(\bar x) = \lim_i \nabla f(x_{k_i}) = 0$.
:::

::: lean prop:ncvx-limit-points
:::

The proposition does not say that the iterates converge. They may have no limit point, as on $\arctan x$. They may also have many. P.-A. Absil, R. Mahony and B. Andrews describe a smooth function, shaped like a hat, that is positive inside the unit disc and zero outside it [@absil2005]. On it the iterates of a descent method spiral toward the unit circle, and every point of the circle is a limit point. @sec:ncvx-pl gives a condition under which the iterates do converge, and @sec:ncvx-saddles asks which critical points they find.

::: check chk:ncvx-stationary
Let $f(x) = \arctan x$. Show that $f$ is L-smooth with $L = 3\sqrt3/8$. Run gradient descent with $t = 1$ from $x_0 = 0$. Why do the iterates decrease, and why do they have no limit point? What does @eq:ncvx-gd-stationary give after $k$ steps?
:::
