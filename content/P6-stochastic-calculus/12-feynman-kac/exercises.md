---
title: Exercises
---

::: exercise exr:fkac-interval-exit {level=1}
Let $B$ be a Brownian motion and $\tau$ its exit time of $(-1, 1)$. Use @thm:fkac-dirichlet to show $\mathbb{E}_x \tau = 1 - x^2$ for $\lvert x \rvert < 1$.
:::

::: exercise exr:fkac-hit-first {level=1}
In the setting of @exr:fkac-interval-exit, show that $\mathbb{P}_x(B_\tau = 1) = (1 + x)/2$.
:::

::: exercise exr:fkac-gbm-generator {level=1}
Let $dX = \mu X \, dt + \sigma X \, dB$ with $\sigma > 0$. Compute $\mathcal{L} f$ for $f(x) = x^p$, and find the two values of $p$ for which $\mathcal{L} f = 0$.
:::

::: exercise exr:fkac-ou-moments {level=1}
Let $dX = -X \, dt + dB$ with $X_0 = 1$. Use Itô's formula to show that $m(t) = \mathbb{E} X_t$ and $s(t) = \mathbb{E} X_t^2$ satisfy $m' = -m$ and $s' = 1 - 2s$. Solve, and find the mean $0.3679$ and the variance $0.4323$ at $t = 1$.
:::

::: exercise exr:fkac-exit-laplace {level=2}
Let $\lambda > 0$ and let $\tau$ be the exit time of $B$ from $(-1, 1)$. Show that $\mathbb{E}_x e^{-\lambda \tau} = \cosh(\sqrt{2\lambda} \, x) / \cosh \sqrt{2 \lambda}$, and so $\mathbb{E}_0 e^{-\lambda \tau} = 1/\cosh \sqrt{2\lambda}$.
:::

::: exercise exr:fkac-constant-potential {level=2}
Let $X = x + B$ in dimension one, $V = c$ a constant, and $f(y) = \cos(k y)$. Find a solution of @eq:fkac-fk-equation of the form $a(t) \cos(k x)$. Then compute the mean @eq:fkac-fk directly and compare.
:::

::: exercise exr:fkac-quadratic-lambda {level=2}
Let $\lambda > 0$, $\beta \ge 0$ and $\kappa = \sqrt{2\lambda}$. Repeat the Gaussian guess of @ex:fkac-quadratic with $f(y) = e^{-\beta y^2}$, and show that
$$ \begin{aligned} &\mathbb{E} \exp\Big( -\lambda \int_0^1 B_s^2 \, ds - \beta B_1^2 \Big) \\ &\qquad = \Big( \cosh \kappa + \frac{2\beta}{\kappa} \sinh \kappa \Big)^{-1/2} . \end{aligned} $$
For $\beta = 0$ this is @eq:fkac-quadratic.
:::

::: exercise exr:fkac-gibbs-1d {level=2}
Let $d = 1$ and $dX = -U'(X) \, dt + \sqrt 2 \, dB$ with $U$ as in @def:fkac-langevin. Find all $q \ge 0$ in $C^2$ with $\mathcal{L}^* q = 0$, and show that the only probability density among them is $e^{-U}/Z$.
:::

::: exercise exr:fkac-ou-fokker-planck {level=2}
Let $p(t, y)$ be the density of $N(m(t), v(t))$ with $m(t) = e^{-t} x$ and $v(t) = (1 - e^{-2t})/2$. Check that $\partial_t p = \partial_y (y p) + \frac12 \partial_{yy} p$, the forward equation of $dX = -X \, dt + dB$.
:::

::: exercise exr:fkac-ou-feller {level=2}
For $dX = -X \, dt + dB$, write $P_t f(x) = \mathbb{E} f(e^{-t} x + \sqrt{v(t)} \, N)$ with $N$ standard normal and $v$ as in @exr:fkac-ou-fokker-planck. Show from this formula, without @prop:fkac-feller, that $P_t$ maps $C_0$ to $C_0$ and that $\lVert P_t f - f \rVert \to 0$.
:::

::: exercise exr:fkac-arcsine-transform {level=2}
Let $A$ have the arcsine density $1/(\pi \sqrt{a (1 - a)})$ on $(0, 1)$, and let $A_t = t A$. Show that $\int_0^\infty e^{-\alpha t} \, \mathbb{E} e^{-\lambda A_t} \, dt = 1/\sqrt{\alpha (\alpha + \lambda)}$ for $\alpha, \lambda > 0$. This is the converse of the step from @prop:fkac-kac-transform to @thm:fkac-arcsine.
:::

::: exercise exr:fkac-ou-reversal {level=2}
Let $dX = -X \, dt + \sqrt 2 \, dB$ with $X_0$ of the law $N(0, 1)$, independent of $B$. Use @thm:fkac-time-reversal to show that $Y_s = X_{T - s}$ solves the same equation with another Brownian motion. Check the answer with the covariance $\mathbb{E} X_s X_t$.
:::

::: exercise exr:fkac-source {level=3}
Let $X = x + B$ in dimension one, $V = r > 0$, $f = 0$ and $g(y) = y^2$. Use @cor:fkac-source to find $v(t, x)$, and check that it solves $\partial_t v = \frac12 \partial_{xx} v - r v + x^2$ with $v(0, \cdot) = 0$. What is the limit as $t \to \infty$?
:::

::: exercise exr:fkac-drift-exit {level=3}
Let $X_t = x + B_t + \mu t$ with $\mu \neq 0$, and let $\tau$ be its exit time of $(0, a)$. Find $\mathbb{E}_x \tau$, and show that it tends to $x(a - x)$ as $\mu \to 0$.
:::

::: exercise exr:fkac-poisson-kernel {level=3}
Let $B$ be a planar Brownian motion from $x = (r \cos \theta, r \sin \theta)$ with $r < 1$, and $\tau$ its exit time of the unit disk. Show that $B_\tau = (\cos \Theta, \sin \Theta)$, where $\Theta$ has the density $\frac{1}{2\pi} (1 - r^2)/(1 - 2r \cos(t - \theta) + r^2)$ on $[0, 2\pi)$. Use the harmonic polynomials $\operatorname{Re} z^n$ and $\operatorname{Im} z^n$ and @cor:sw-trigonometric.
:::

::: exercise exr:fkac-reversal-score {level=4}
In @ex:fkac-reversal, check the formula for the score in $x$ and the hypotheses of @thm:fkac-time-reversal. Show that the law of $Y_s$ tends to the law with mass $\frac12$ at $-1$ and at $1$ as $s \uparrow T$. For fixed $y > 0$, find the limit of $v \cdot \partial_y \log p_t(y)$ as $t \downarrow 0$, and explain how the reversed drift pulls the particles to the two points.
:::

::: exercise exr:fkac-compute {level=2 compute=true}
With `FeynmanKacMC` and `Implicit` of `examples/P6/feynmankac`, compute $u(1, 0)$ for $\partial_t u = \frac12 u_{xx} - x^2 u$, $u(0) = 1$. Use the seed $122$ and $10000$ paths with $250$, $1000$ and $4000$ steps, and the implicit scheme with $500$, $2000$ and $8000$ time steps. Compare each value with $(\cosh \sqrt 2)^{-1/2} = 0.6776$. Which errors are bias and which are noise?
:::

::: exercise exr:fkac-lean {level=2 lean=true}
Prove in Lean with Mathlib that for $t > 0$ the kernel $p(t, x) = (2\pi t)^{-1/2} \exp(-x^2/(2t))$ satisfies $\partial_t p = \frac12 \partial_{xx} p$.
:::

## Talk about it

- The killing reading turns a potential into a rate of death. Which other equations of physics or finance read naturally as a mean over paths that may die?
- Kac solved an equation to find the law of a path functional. Girsanov's theorem of Chapter 7 found $(\cosh 1)^{-1/2}$ by a change of measure. Which method would you use for $\int_0^1 \lvert B_s \rvert \, ds$?
- The Dirichlet problem fails at irregular points, yet the mean over paths is always defined. Is the mean a better solution than the equation?
- Project: with `Reverse` of `examples/P6/feynmankac`, replace the exact score in $x$ by the score in $x$ of one Gaussian with the same mean and variance as $p_t$. What law do the particles reach?
