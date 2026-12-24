---
title: Exercises
---

::: exercise exr:fpde-gaussian {level=1}
Solve $u_t = u_{xx}$ on $\mathbb{R}$ with $u(x, 0) = e^{-\pi x^2}$. Find the height and the area of $u(\cdot, t)$.
:::

::: exercise exr:fpde-standing {level=1}
Use d'Alembert's formula for $f(x) = \sin x$ and $g = 0$. Write the solution as a product, and find the points that never move.
:::

::: exercise exr:fpde-hyperbolic {level=1}
Find the multiplier of $\frac{\partial^2}{\partial x^2} - \frac{\partial^2}{\partial y^2}$ on $\mathbb{R}^2$. Where does it vanish?
:::

::: exercise exr:fpde-moments {level=2}
Show that $\int x_j K_t(x) \, dx = 0$ and $\int |x|^2 K_t(x) \, dx = 2nt$ on $\mathbb{R}^n$. How far has heat from the origin spread at the time $t$?
:::

::: exercise exr:fpde-one-wave {level=2}
Let $n = 1$, let $f \in \mathcal{S}(\mathbb{R})$ be real and $g = f'$. Show that the solution of the wave equation is one wave that moves to the left. Compare the two parts of its energy.
:::

::: exercise exr:fpde-plane-box {level=2}
Let $f = \mathbf{1}_{[-1, 1]}$ and $u(x, y) = (P_y * f)(x)$.

1. Express $u$ by the arctangent, and find $u(0, 1)$.
2. Find the limit of $u(1, y)$ as $y \to 0$.
:::

::: exercise exr:fpde-double-pole {level=2}
Solve $-u'' + u = e^{-|x|}$ in $\mathcal{S}'(\mathbb{R})$. How often is $u$ continuously differentiable?
:::

::: exercise exr:fpde-multiplier-norm {level=2}
Let $m$ be bounded and measurable. Show that the norm of $T_m$ on $L^2(\mathbb{R}^n)$ is $\lVert m \rVert_\infty$. When is $T_m$ unitary?
:::

::: exercise exr:fpde-backward {level=2}
Let $f_k(x) = e^{-k} \cos(2\pi k x)$ for $k = 1, 2, \dots$. Find the bounded solution $u_k$ of $u_t = u_{xx}$ for $-1 \le t \le 0$ with $u_k(x, 0) = f_k(x)$. Show that $f_k$ and all its derivatives tend to $0$ uniformly, while $\sup_x |u_k(x, t)| \to \infty$ for each $t < 0$.
:::

::: exercise exr:fpde-large-time {level=3}
Let $f \in L^1(\mathbb{R}^n)$ and $M = \int f$. Show that $\lVert K_t * f - M K_t \rVert_1 \to 0$ as $t \to \infty$. In which sense does heat forget everything except its total amount?
:::

::: exercise exr:fpde-plane-growth {level=3}
Let $u$ be continuous for $y \ge 0$ and harmonic for $y > 0$, with $u(x, 0) = 0$. Suppose that $|u(x, y)| \le C (1 + |x| + y)^a$ with $a < 1$. Show that $u = 0$. So @thm:fpde-half-plane has a larger class of uniqueness.
:::

::: exercise exr:fpde-poisson-regularity {level=3}
Let $u \in L^2(\mathbb{R}^n)$ and $\Delta u \in H^s(\mathbb{R}^n)$ for some $s \in \mathbb{R}$. Show that $u \in H^{s + 2}(\mathbb{R}^n)$. Show by an example that $u \in \mathcal{S}'(\mathbb{R}^n)$ is not enough.
:::

::: exercise exr:fpde-decay {level=3}
Let $u$ be the solution of the free Schrödinger equation with the data $f$.

1. Let $f \in L^1 \cap L^2$ and $2 \le p \le \infty$. Show that $\lVert u(t) \rVert_p \le (4\pi|t|)^{-n(\frac12 - \frac1p)} \lVert f \rVert_1^{1 - \frac2p} \lVert f \rVert_2^{\frac2p}$.
2. Let $f \in L^2(\mathbb{R}^n)$ and $R > 0$. Show that $\int_{|x| \le R} |u(x, t)|^2 \, dx \to 0$ as $|t| \to \infty$.
:::

::: exercise exr:fpde-kirchhoff {level=3}
Let $f, g \in \mathcal{S}(\mathbb{R}^3)$ and $t > 0$. Show that the mean of $e^{2\pi i y \cdot \xi}$ over the sphere $|y| = t$ is $\frac{\sin(2\pi t|\xi|)}{2\pi t|\xi|}$. Deduce @eq:fpde-kirchhoff from @thm:fpde-wave.
:::

::: exercise exr:fpde-fourier-line {level=4 source=fourier1822}
Let $f$ be continuous on $\mathbb{R}$ with $|f(x)| \le A e^{ax^2}$ for some $A, a > 0$. Show that Fourier's integral
$$ u(x, t) = \frac{1}{\sqrt\pi} \int_{-\infty}^\infty f \big( x + 2\sqrt t \, q \big) \, e^{-q^2} \, dq $$
converges for $0 < t < \frac{1}{4a}$, that it solves $u_t = u_{xx}$ there, and that $u(x, t) \to f(x_0)$ as $(x, t) \to (x_0, 0)$. Show that the time $\frac{1}{4a}$ cannot be improved.
:::

::: exercise exr:fpde-tychonoff {level=4 source=tychonoff1935b}
Let $g(t) = e^{-1/t^2}$ for $t > 0$ and $g(t) = 0$ for $t \le 0$. Show that
$$ u(x, t) = \sum_{k=0}^\infty \frac{g^{(k)}(t)}{(2k)!} \, x^{2k} $$
has derivatives of all orders on $\mathbb{R}^2$, solves $u_t = u_{xx}$ and vanishes for $t \le 0$, but not for $t > 0$. Hint: use Cauchy's estimate on the circle of radius $\theta t$ about $t$, with a small fixed $\theta > 0$, to bound $g^{(k)}(t)$ by $\frac{k!}{(\theta t)^k} e^{-1/(2t^2)}$.
:::

::: exercise exr:fpde-heat-compute {level=2 compute=true}
Run @alg:fpde-heat for $f(x) = e^{-\pi x^2}$ and $t = 1$ with $L = 8$, $16$, $24$ and $N = 128$, $256$, $512$. Compare with the solution of @exr:fpde-gaussian. Explain the size of the largest error by the copies of $f$ at the distance $L$.
:::

::: exercise exr:fpde-lean {level=2 lean=true}
State in Lean that the Laplacian of a Schwartz function on $\mathbb{R}^n$ is $-(2\pi)^2$ times the operator with the multiplier $|\xi|^2$, applied to the function. Prove it from Mathlib.
:::

## Talk about it

- Explain to a friend why a drop of ink spreads out but a sound arrives, using only the two factors at a high frequency.
- Discuss with your group: the heat equation gives a nonzero temperature far away at once. Is this a fault of the model?
- Teach the main idea in your own words: why is an equation with constant coefficients one small equation for each frequency?
- Project: run the wave packet with $k = 0$, $1$ and $2$. Measure its center and width at several times, and compare them with @ex:fpde-packet.
