---
title: Exercises
---

::: exercise exr:pht-kernel-solves {level=1}
Let $n = 1$. Compute $\partial_t K_t(x)$ and $\partial_x^2 K_t(x)$ from @eq:pht-kernel, and check that they are equal. For which $x$ does the temperature at $x$ rise at the time $t$?
:::

::: exercise exr:pht-polynomial {level=1}
Find the solutions for $n = 1$ with the data $x^2$, $x^3$ and $x^4$ that are polynomials in $x$ and $t$. Why does @cor:pht-well-posed say that each of them equals @eq:pht-solution?
:::

::: exercise exr:pht-gaussian-width {level=1}
Let $g(x) = e^{-|x|^2}$ on $\mathbb{R}^3$. Find $u$ with @lem:pht-gaussian-data. At which time has the largest value fallen to $\frac18$? Check that the integral over $\mathbb{R}^3$ stays the same.
:::

::: exercise exr:pht-half-time {level=1}
In the hot layer @eq:pht-layer, find the time at which the temperature at the center is $\frac12$. Use $\operatorname{erf}(0.47694) = 0.5$. How does this time change if the layer is $|x| < b$?
:::

::: exercise exr:pht-semigroup {level=2}
Prove $K_s * K_t = K_{s+t}$ without the Fourier transform. Complete the square in $y$ in the exponent $-\frac{|x - y|^2}{4s} - \frac{|y|^2}{4t}$.
:::

::: exercise exr:pht-decay {level=2}
Prove @prop:pht-decay. For part 3 write $t^{n/2}(u - mK_t)$ as one integral over $y$, and use that $e^{-|z|^2/4}$ has a bounded gradient.
:::

::: exercise exr:pht-reaction {level=2}
Let $c$ be a real number.

1. Find the solution of $u_t = u_{xx} + cu$ on $\mathbb{R}$ with bounded continuous data $g$, by a factor that depends on $t$.
2. Bacteria grow at the rate $c > 0$ and spread with the diffusivity $1$ on an interval $0 < x < L$, and they die at the ends. For which $L$ does the population $e^{\mu t} \sin \frac{\pi x}{L}$ grow?
:::

::: exercise exr:pht-drift {level=2}
Solve $u_t = u_{xx} + bu_x$ on $\mathbb{R}$ with bounded continuous data by a moving frame, $u(x, t) = v(x + bt, t)$. Where is the largest value at the time $t$ if $g(x) = e^{-x^2}$?
:::

::: exercise exr:pht-odd {level=2}
Let $g$ be bounded and continuous on $\mathbb{R}$ and $u = K_t * g$.

1. Show that $u(\cdot, t)$ is odd if $g$ is odd, and even if $g$ is even.
2. Find a formula like @eq:pht-half-line for the half-line with an insulated end, $u_x(0, t) = 0$, and prove it.
3. A half-line $x > 0$ with an insulated end has the start $1$ for $x < 1$ and $0$ for $x > 1$. Find the temperature at the end.
:::

::: exercise exr:pht-explicit {level=3}
Prove @prop:pht-explicit.

1. Prove part 1. Then show for numbers $E_j^k$ with $E_0^k = E_N^k = 0$ and $E_j^{k+1} = \lambda E_{j-1}^k + (1 - 2\lambda)E_j^k + \lambda E_{j+1}^k + r_j^k$, $|r_j^k| \le r$, that $\max_j |E_j^k| \le \max_j |E_j^0| + kr$.
2. Put the exact solution into the scheme and bound the error of one step with Taylor's formula. Deduce part 2.
3. Prove part 3.
:::

::: exercise exr:pht-ancient {level=3}
Let $u$ be a bounded solution of $u_t = u_{xx}$ on $\mathbb{R} \times (-\infty, 0]$, with continuous derivatives $u_t, u_x, u_{xx}$.

1. Use @thm:pht-growth to write $u(\cdot, t)$ as $K_\tau * u(\cdot, t - \tau)$ for each $\tau > 0$.
2. Show that $u$ is constant.
3. Find a solution on $\mathbb{R} \times (-\infty, 0]$ that is positive and not constant.
:::

::: exercise exr:pht-periodic {level=3}
Let $g$ be continuous on $\mathbb{R}$ with the period $1$, let $m = \int_0^1 g \, dy$, and let $u = K_t * g$. Show that
$$ |u(x, t) - m| \le \frac{1}{\sqrt{\pi t}} \max |g| . $$
Write $u$ as an integral over one period with the kernel $\sum_{j \in \mathbb{Z}} K_t(x - y + j)$, and compare this sum with $\int_{\mathbb{R}} K_t = 1$. Is the bound sharp for large $t$?
:::

::: exercise exr:pht-mean-value {level=3}
Let $u$ be a smooth solution of $u_t = \Delta u$ near the origin of $\mathbb{R}^n \times \mathbb{R}$. For $s < 0$ let $k(y, s) = K_{-s}(y)$, and for small $r > 0$ let $E(r)$ be the set of all $(y, s)$ with $s < 0$ and $k(y, s) > r^{-n}$. Prove that
$$ u(0, 0) = \frac{1}{4r^n} \iint_{E(r)} u(y, s) \, \frac{|y|^2}{s^2} \, dy \, ds . $$ {#eq:pht-mean-value}

1. Describe $E(r)$, and show that it lies in $-\frac{r^2}{4\pi} < s < 0$.
2. Let $w = \log k$ and $\psi = w + n\log r$. Show that $w_s + \Delta w = -|\nabla w|^2$ and $|\nabla w|^2 = \frac{|y|^2}{4s^2}$.
3. Let $I(r) = \iint_{E(r)} u |\nabla w|^2 \, dy \, ds$. Integrate by parts, in $y$ and in $s$, to show that $I(r) = \iint_{E(r)} u \, \psi \, |\nabla w|^2 \, dy \, ds$.
4. Deduce that $I'(r) = \frac nr I(r)$, and finish the proof.
:::

::: exercise exr:pht-slow {level=3}
Let $g(x) = \cos \sqrt{\log(1 + x^2)}$ on $\mathbb{R}$ and $u = K_t * g$.

1. Show that $u(0, t) = \int_{\mathbb{R}} K_1(y) \, g(\sqrt t \, y) \, dy$.
2. Show that $u(0, t) - g(\sqrt t) \to 0$ as $t \to \infty$. Conclude that $u(0, t)$ has no limit.
3. Why does this not contradict @prop:pht-decay or @exr:pht-periodic?
:::

::: exercise exr:pht-widder {level=4 source=widder1944}
Widder's paper of 1944 shows that a temperature that is never negative is fixed by its start. Let $u \ge 0$ be continuous on $\mathbb{R} \times [0, T]$, with $u_t = u_{xx}$ and continuous derivatives $u_t, u_x, u_{xx}$ for $0 < t \le T$.

1. Let $0 \le t < t + s \le T$. Show that $\int_{\mathbb{R}} K_s(x - y) u(y, t) \, dy \le u(x, t + s)$. First cut $u(\cdot, t)$ off outside a large interval, and compare on a long cylinder.
2. Deduce that $u - K_t * u(\cdot, 0)$ is a solution $\ge 0$ with the start $0$. So it is enough to show: if $u(\cdot, 0) = 0$, then $u = 0$.
3. Let $u(\cdot, 0) = 0$ and $w(x, t) = \int_0^t u(x, s) \, ds$. Show that $w_t = w_{xx} = u$, so $w$ is convex in $x$.
4. Use part 1 for $w$ and the convexity to bound $w(x, t)$ by $Ce^{(|x| + 1)^2/(4s)}$ for $t \le T - s$. Conclude that $u = 0$.
5. Tychonoff's solution has the start $0$ and is not $0$. What does the theorem say about it?
:::

::: exercise exr:pht-tychonoff-1935 {level=4 source=tychonoff1935b}
Tychonoff's paper of 1935 looks for the largest class of functions in which the solution is unique. Let $p > 1$, $\varphi_p(t) = e^{-1/t^p}$ for $t > 0$ and $\varphi_p(t) = 0$ for $t \le 0$.

1. Show that there is a number $\theta \in (0, 1)$ with $|\varphi_p^{(k)}(t)| \le k! (\theta t)^{-k} e^{-1/(2t^p)}$ for all $k \ge 0$ and $t > 0$.
2. Show that @eq:pht-tychonoff with $\varphi_p$ is a solution on $\mathbb{R}^2$ with $|u(x, t)| \le \exp\big( C|x|^{2p/(p-1)} \big)$.
3. Let $\varepsilon > 0$. Show that uniqueness fails in the class of the solutions with $|u| \le Be^{b|x|^{2 + \varepsilon}}$.
4. The paper also treats the half-line. Let $u$ be a solution for $x > 0$, $0 < t \le T$ with $u_t$ and $u_{xx}$ continuous there, continuous for $x \ge 0$, $0 \le t \le T$, with $u(x, 0) = 0$, $u(0, t) = 0$ and $|u| \le Ae^{ax^2}$. Show that $u = 0$.
:::

::: exercise exr:pht-orders {level=2 compute=true}
Use @alg:pht-schemes on $(0, 1)$ with $N = 16, 32, 64, 128$ up to the time $t = \frac18$. The start $\sum_m b_m \sin m\pi x$ has the exact solution $\sum_m b_m e^{-m^2 \pi^2 t} \sin m\pi x$.

1. Take the start $x(1 - x)$. Find the order in $h$ of the explicit scheme with $\lambda = 0.4$ and $\lambda = \frac16$, and of the implicit scheme with $\lambda = 0.4$ and with $\tau = h$.
2. Take the start $1$ for $\frac14 \le x \le \frac34$ and $0$ elsewhere, first with the value $1$ at the two grid points at the jumps, and then with the value $\frac12$ there. What happens to the order for $\lambda = 0.4$ and $\lambda = \frac16$?
:::

::: exercise exr:pht-lean-mass {level=1 lean=true}
In Lean with Mathlib, prove that the heat kernel in one dimension has the integral $1$ for every $t > 0$. Use `integral_gaussian`.
:::

## Talk about it

- Kelvin's arithmetic was right, and his answer was wrong by a factor of nearly $50$. Which of his assumptions could one have tested in 1862? Which number of the example would you measure again first?
- Explain to a friend, with a pot on a stove, why twice the thickness of a wall needs four times the time. Then ask how long a large roast needs, if a small one with half the length in each direction needs an hour.
- Tychonoff's rod warms up with no cause. Is this a fact about heat, or about the equation? Which condition would you accept in a definition of "solution"?
- Project: measure the temperature in a pot with sand, at the surface and at two depths, while a lamp is on for ten minutes and off for ten minutes. Find the diffusivity of the sand from the damping, and again from the delay.
