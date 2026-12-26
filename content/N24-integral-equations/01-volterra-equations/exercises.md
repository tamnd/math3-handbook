---
title: Exercises
---

::: exercise exr:volt-golden {level=1}
Let $k(t, s) = 1 + t - s$.

1. Find the resolvent kernel with the Laplace transform.
2. Solve $u(t) = 1 + \int_0^t (1 + t - s) u(s) \, ds$.
:::

::: exercise exr:volt-oscillator {level=1}
Let $f \in C[0, T]$, and let $u'' + u = f$ with $u(0) = u'(0) = 0$.

1. Write this problem as a Volterra equation for $u$.
2. Deduce $u(t) = \int_0^t \sin(t - s) f(s) \, ds$ from the resolvent kernel.
:::

::: exercise exr:volt-product-kernel {level=1}
Let $k(t, s) = ts$. Compute the iterated kernels and the resolvent kernel. Then solve $u(t) = t + \int_0^t t s \, u(s) \, ds$.
:::

::: exercise exr:volt-hyperbolic {level=1}
Solve $u(t) = t + \int_0^t (t - s) u(s) \, ds$ in two ways: with a differential equation, and with the iterated kernels.
:::

::: exercise exr:volt-mittag-integers {level=2}
1. Show that $E_2(z^2) = \cosh z$ for $z \in \mathbb{C}$. What is $E_2(-t^2)$ for real $t$?
2. Show that $E_\beta(\lambda t^\beta)$ solves @eq:volt-power-equation also for $\beta = 2$.
3. For which $t > 0$ is $E_2(-t) = 0$? For $0 < \beta \le 1$ there is no such $t$, by @exr:volt-mittag-positive.
:::

::: exercise exr:volt-rank-one {level=2}
Let $p, q \in C[0, T]$, and let $k(t, s) = p(t) q(s)$.

1. Find the iterated kernels and the resolvent kernel.
2. Solve $u(t) = 1 + \int_0^t \frac{1 + s}{1 + t} u(s) \, ds$, and check the solution.
:::

::: exercise exr:volt-bounded-data {level=2}
Let $g$ and $k$ be bounded and measurable on $[0, T]$ and $\Delta$, with $|g| \le G$ and $|k| \le M$.

1. Show that $u = g + Ku$ has exactly one bounded measurable solution, and that $|u(t)| \le G e^{Mt}$.
2. Show by an example that $u$ can have a jump although $g$ is continuous.
:::

::: exercise exr:volt-integro-differential {level=2}
Let $u'(t) = -u(t) + \int_0^t e^{-(t - s)} u(s) \, ds$ with $u(0) = 1$.

1. Write this as a Volterra equation $u = 1 + a * u$, and solve it.
2. Find $\lim_{t \to \infty} u(t)$. Compare with $\frac{1}{1 - \int_0^\infty a}$.
:::

::: exercise exr:volt-third-derivative {level=2}
Consider $\int_0^t \frac{(t - s)^2}{2} u(s) \, ds = f(t)$ on $[0, T]$.

1. For which $f$ is there a solution $u \in C[0, T]$? Find it.
2. Solve the equation for $f(t) = \sin t - t$. What happens for $f(t) = t^2$?
3. Find functions $u_n$ such that $\max |u_n| \to \infty$ and the data $f_n$ tend to 0 uniformly.
:::

::: exercise exr:volt-uniform-life {level=2}
Let $f = 1$ on $(0, 1)$ and $f = 0$ on $(1, \infty)$.

1. Show that the renewal density is $h(t) = e^t$ on $(0, 1)$ and $h(t) = e^t - t e^{t - 1}$ on $(1, 2)$.
2. How large is the jump of $h$ at $t = 1$? Explain it with the first bulb.
3. Find $\lim_{t \to \infty} h(t)$, and compare it with $h(2)$.
:::

::: exercise exr:volt-erfc-lambda {level=2}
Let $\lambda \in \mathbb{R}$, and let $u \in C[0, T]$ be the solution of $u(t) = 1 + \int_0^t \frac{\lambda}{\sqrt{\pi (t - s)}} u(s) \, ds$.

1. Put the equation into itself once, and find a differential equation for $u$ on $(0, T]$.
2. Solve it, and show that $u(t) = e^{\lambda^2 t} \operatorname{erfc}(-\lambda \sqrt t)$. Do not use @prop:volt-mittag-leffler.
3. How does $u$ behave as $t \to \infty$ for $\lambda > 0$?
:::

::: exercise exr:volt-nonlinear {level=3}
Let $g \in C[0, T]$ and $b > 0$. Let $D$ be the set of all $(t, s, x)$ with $0 \le s \le t \le T$, $x \in \mathbb{R}$ and $|x - g(s)| \le b$. Let $g$ be real, and let $k \colon D \to \mathbb{R}$ be continuous with $|k(t, s, x) - k(t, s, y)| \le L |x - y|$. Consider
$$ u(t) = g(t) + \int_0^t k(t, s, u(s)) \, ds . $$

1. Show that there is a $\tau \in (0, T]$ such that the equation has exactly one solution $u \in C[0, \tau]$ with $|u - g| \le b$. Use @thm:cmap-banach.
2. Let $k$ be defined for all $x \in \mathbb{R}$, with the same bound. Show that there is exactly one solution in $C[0, T]$.
3. Show that $u(t) = 1 + \int_0^t u(s)^2 \, ds$ has no solution in $C[0, 1]$.
:::

::: exercise exr:volt-small-kernel {level=3}
Let $a \in L^1(0, \infty)$ with $q = \int_0^\infty |a(t)| \, dt < 1$.

1. Show without @thm:volt-paley-wiener that $r \in L^1(0, \infty)$ and $\lVert r \rVert_1 \le \frac{q}{1 - q}$.
2. Show that $|u(t)| \le \frac{1}{1 - q} \sup |g|$ for almost every $t$, if $u = g + a * u$ and $g$ is bounded.
3. Show that the numbers $\frac{q}{1 - q}$ and $\frac{1}{1 - q}$ cannot be made smaller.
:::

::: exercise exr:volt-mass-one {level=3}
Let $a \ge 0$ and $\int_0^\infty a(t) \, dt = 1$.

1. Show without @thm:volt-paley-wiener that $r$ is not integrable on $(0, \infty)$.
2. Show that the solution of $u = 1 + a * u$ is increasing and tends to $\infty$.
3. Now let $1 < \int_0^\infty a(t) \, dt < \infty$. Show that there is exactly one $c > 0$ with $\int_0^\infty e^{-ct} a(t) \, dt = 1$, and that $e^{-ct} r(t)$ is not integrable.
:::

::: exercise exr:volt-mittag-positive {level=3}
Let $0 < \beta < 1$, and let $\zeta^\beta$ and $\zeta^{\beta - 1}$ be the principal powers on $\mathbb{C} \setminus (-\infty, 0]$.

1. Let $F(t) = E_\beta(-t^\beta)$. Show that $\hat F(z) = \Phi(z)$ for $\operatorname{Re} z > 1$, where $\Phi(z) = \frac{z^{\beta - 1}}{z^\beta + 1}$.
2. Use the formula of Cauchy on a contour around the slit to show for $z > 0$
$$ \Phi(z) = \frac{\sin \pi\beta}{\pi} \int_0^\infty \frac{1}{x + z} \cdot \frac{x^{\beta - 1}}{x^{2\beta} + 2 x^\beta \cos \pi\beta + 1} \, dx . $$
3. Deduce for $t > 0$
$$ E_\beta(-t^\beta) = \frac{\sin \pi\beta}{\pi} \int_0^\infty e^{-xt} \, \frac{x^{\beta - 1}}{x^{2\beta} + 2 x^\beta \cos \pi\beta + 1} \, dx . $$ {#eq:volt-mittag-integral}
Conclude that $E_\beta(-t) > 0$ for $t > 0$, and that $E_\beta(-t)$ decreases to 0 as $t \to \infty$.
:::

::: exercise exr:volt-limit {level=4}
Let $a \in L^1(0, \infty)$, and let $u = g + a * u$ with $g$ bounded and measurable.

1. Let $a$ satisfy @eq:volt-pw-condition, and let $g(t) \to g_\infty$ as $t \to \infty$. Show that
$$ g(t) + (r * g)(t) \to \frac{g_\infty}{1 - \int_0^\infty a(t) \, dt} . $$
2. Suppose that $u$ is bounded for each bounded continuous $g$ on $[0, \infty)$. Show that $a$ satisfies @eq:volt-pw-condition. Use the uniform boundedness principle (@thm:baire-uniform-boundedness).
:::

::: exercise exr:volt-normal-life {level=2 compute=true}
A bulb has a life with a normal law of mean 2 and standard deviation $\sigma$, cut at 0. So $f(t) = c \, e^{-(t - 2)^2 / (2\sigma^2)}$ for $t > 0$, and $c$ makes the integral 1.

1. For $\sigma = \frac12$ and $\sigma = 1$, compute $c \sigma \sqrt{2\pi}$ and the mean life $\mu$.
2. Compute $h(t)$ for $t = 1, 2, 3, 4, 6, 8, 10, 20$ with @alg:volt-trapezoid. Check the numbers with half the step.
3. Compare the values at $t = 20$ with $\frac1\mu$. Which of the two rates settles first, and why?
:::

::: exercise exr:volt-lean {level=2 lean=true}
Let $M, T \in \mathbb{R}$, and let $a_0, a_1, \dots$ be real numbers with $|a_n| \le \frac{M^{n+1} T^n}{n!}$. These are the bounds @eq:volt-iterated-bound for $a_n = k_{n+1}(t, s)$ and $t - s \le T$. Prove in Lean that $\sum a_n$ converges and that $\big| \sum_n a_n \big| \le M e^{MT}$.
:::

## Talk about it

1. In which of these cases would you use a Volterra equation, and what is the kernel: a savings account, the number of infected persons, the temperature of a house with thick walls?
2. A kernel $k(t, s)$ on $[0, T]$ always has a resolvent kernel. Why do we still need the theorem of Paley and Wiener?
3. The renewal theorem for a density uses that a certain function has no zero on a line. Which laws of a life have such a zero, and what do they look like in the real world?
