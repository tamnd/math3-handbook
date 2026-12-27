---
title: Exercises
---

::: exercise exr:sdpt-sine {level=1}
Find the first three terms of the expansion of $\int_0^{\pi/2} e^{-x \sin t} \, dt$ as $x \to \infty$. Test them at $x = 10$, where the integral is $0.1011264$.
:::

::: exercise exr:sdpt-beta {level=1}
For the integral $I_n$ of @eq:sdpt-peak show that
$$ I_n = \sqrt{\frac\pi n} \, \Big( 1 - \frac{3}{8n} + O \Big( \frac{1}{n^2} \Big) \Big) . $$
Compare with the table of @sec:sdpt-opening.
:::

::: exercise exr:sdpt-reciprocal {level=1}
1. Find the leading term and the first correction of $\int_0^\infty e^{-x(t + 1/t)} \, dt$ as $x \to \infty$.
2. At $x = 10$ the integral is $1.176612 \cdot 10^{-9}$. How large are the relative errors with and without the correction?
:::

::: exercise exr:sdpt-directions {level=1}
Let $f(z) = z - \frac{z^3}3$.

1. Find the saddle points, their values and the directions of steepest descent.
2. A path of steepest descent leaves the saddle point 1 to the left. Where does it end?
3. Find the paths of steepest descent from $-1$. In which sectors at infinity do they end?
:::

::: exercise exr:sdpt-gamma-forms {level=2}
1. Put $t = xe^w$ in Euler's integral, and show that for $x > 0$
$$ \Gamma(x + 1) = x^{x+1} \int_{-\infty}^\infty e^w e^{-x(e^w - w)} \, dw , \qquad \Gamma(x) = x^x \int_{-\infty}^\infty e^{-x(e^w - w)} \, dw . $$
2. Compute the number $A$ of @eq:sdpt-correction for both integrals. Compute it also for $\Gamma(x) = x^x \int_0^\infty \frac1s \, e^{-x(s - \ln s)} \, ds$.
3. Explain why the three numbers agree.
:::

::: exercise exr:sdpt-wallis {level=2}
Let $W_n = \int_0^{\pi/2} \sin^n \theta \, d\theta$.

1. Show that $W_n = \sqrt{\frac{\pi}{2n}} \, \big( 1 - \frac{1}{4n} + O(n^{-2}) \big)$.
2. Compare this with the exact formula $W_n W_{n-1} = \frac{\pi}{2n}$.
:::

::: exercise exr:sdpt-fresnel-tail {level=2}
1. Show for $x > 0$ that
$$ \int_x^\infty e^{it^2} \, dt = \frac{i}{2x} \, e^{ix^2} + R , \qquad |R| \le \frac{1}{2x^3} . $$
2. Compute $\int_0^5 \cos(t^2) \, dt$ in this way, and compare the error with the bound. The value is $0.6114667$.
:::

::: exercise exr:sdpt-cubic-phase {level=2}
Show that $\int_0^1 e^{ixt^3} \, dt = \Gamma \big( \frac43 \big) \, e^{i\pi/6} \, x^{-1/3} + O \big( \frac1x \big)$ as $x \to +\infty$. (Turn the half-line $[0, \infty)$ by an angle.)
:::

::: exercise exr:sdpt-middle-trinomial {level=2}
Let $T_n$ be the coefficient of $z^n$ in $(1 + z + z^2)^n$.

1. Show that $T_n = \frac{1}{2\pi} \int_{-\pi}^\pi (1 + 2 \cos\theta)^n \, d\theta$.
2. Show that $T_n = \frac{3^{n + 1/2}}{2\sqrt{\pi n}} \, \big( 1 - \frac{3}{16n} + O(n^{-2}) \big)$. The integrand has both signs for odd $n$. Why is this no problem?
:::

::: exercise exr:sdpt-legendre-large {level=2}
Let $a > 0$. Use @eq:sdpt-legendre-integral to show that, as $n \to \infty$,
$$ P_n(\cosh a) \sim \frac{e^{(n + 1/2) a}}{\sqrt{2\pi n \sinh a}} . $$
:::

::: exercise exr:sdpt-constant-phase {level=2}
Let $f$ be holomorphic on a region $D$ with $f' \ne 0$, and let $\gamma$ be a smooth path in $D$ with $|\gamma'(s)| = 1$.

1. Show that $\frac{d}{ds} \operatorname{Re} f(\gamma(s)) \ge -|f'(\gamma(s))|$. For which $\gamma'(s)$ is there equality?
2. Let there be equality for all $s$. Show that $\operatorname{Im} f$ is constant on $\gamma$.
3. Let $\operatorname{Im} f$ be constant on $\gamma$. Show that $\operatorname{Re} f$ falls as fast as possible, or it rises as fast as possible.
:::

::: exercise exr:sdpt-square {level=2}
Let $Q(x) = \int_0^1 \int_0^1 e^{-x(s + t + st)} \, ds \, dt$ for $x > 0$.

1. Why does @thm:sdpt-laplace-many not apply?
2. Show that $\big| Q(x) - \frac{1}{x^2} \, S \big( \frac1x \big) \big| \le \frac{e^{-x}}{x^2}$ with the function $S(y) = \int_0^\infty \frac{e^{-u}}{1 + yu} \, du$ of @sec:asxp-opening.
3. Find the expansion of $Q(x)$ as $x \to \infty$.
:::

::: exercise exr:sdpt-airy-fourier {level=2}
Let $x > 0$, and let $a$ be real.

1. Show that $\int_{-\infty}^\infty e^{ix(t^3/3 + at)} \, dt = 2\pi \, x^{-1/3} \, \mathrm{Ai}(a \, x^{2/3})$ as an improper integral.
2. Take $a = -1$. Add the terms of @eq:sdpt-stationary with $g = 1$ for both stationary points, and compare the sum with @eq:sdpt-airy-minus.
:::

::: exercise exr:sdpt-moving-minimum {level=3}
Let $G(x) = \int_0^\infty e^{-t - x/\sqrt t} \, dt$ for $x > 0$.

1. The factor $e^{-t}$ does not contain $x$. Show that Laplace's method with $\varphi(t) = \frac{1}{\sqrt t}$ and $g(t) = e^{-t}$ gives nothing. Where is the integrand largest?
2. Choose a variable $s$ with $t = x^k s$ for a good $k$, and show with $t_0 = (x/2)^{2/3}$ that, as $x \to \infty$,
$$ G(x) = 2 \sqrt{\frac{\pi t_0}{3}} \; e^{-3t_0} \Big( 1 + \frac{5}{36 \, t_0} + O \Big( \frac{1}{t_0^2} \Big) \Big) . $$
:::

::: exercise exr:sdpt-airy-zeros {level=3}
For $x > 0$ let $\zeta = \frac23 x^{3/2}$ and $W(\zeta) = \sqrt\pi \, x^{1/4} \, \mathrm{Ai}(-x)$. For $j \ge 0$ let $\zeta_j = \frac\pi4 + j\pi$.

1. Show that $\mathrm{Ai}$ has no real zero $\ge -1$, and that $W(\zeta) > 0$ for $0 < \zeta \le \zeta_0$.
2. Show that $W$ has the sign $(-1)^j$ at $\zeta_j$.
3. Show that $W'' = -\big( 1 + \frac{5}{36 \zeta^2} \big) W$. Compare $W$ with a sine, and show that two zeros of $W$ in $(\zeta_0, \infty)$ have a distance of at least $\frac{9\pi}{10}$.
4. Deduce that $\mathrm{Ai}$ has infinitely many real zeros $0 > a_1 > a_2 > \cdots$, that exactly one of them belongs to each interval $(\zeta_{k-1}, \zeta_k)$, and that
$$ a_k = - \Big( \frac{3\pi (4k - 1)}{8} \Big)^{2/3} \Big( 1 + O \Big( \frac{1}{k^2} \Big) \Big) \qquad (k \to \infty) . $$
:::

::: exercise exr:sdpt-debye-oscillating {level=3}
Let $0 < \beta < \frac\pi2$ be fixed. Show that, as $n \to \infty$ through the integers,
$$ J_n \Big( \frac{n}{\cos\beta} \Big) = \sqrt{\frac{2}{\pi n \tan\beta}} \; \Big( \cos \big( n(\tan\beta - \beta) - \tfrac\pi4 \big) + O \Big( \frac1n \Big) \Big) . $$
(Try the path $w = \delta \, (|v| - \beta) + iv$ with $-\pi \le v \le \pi$ and a small $\delta > 0$.)
:::

::: exercise exr:sdpt-coefficient-bound {level=3}
In @thm:sdpt-laplace let $\mu \ge 1$, and let $p(\tau) = \sum p_n \tau^n$ and $q(\tau) = \sum q_n \tau^n$ converge for $|\tau| \le r$, with $|p(\tau) - p_0| \le \frac{p_0}2$ and $|q(\tau)| \le M$ there.

1. Show that $|c_n| \le \frac M\mu \, r^{-n} \big( \frac{2}{p_0} \big)^{(n+\alpha)/\mu}$ for all $n$.
2. This gives a bound for the term with the number $n$ in @eq:sdpt-laplace. Show that the bounds decrease as long as $\frac{n + \alpha}{\mu} \le \frac12 \, p_0 \, r^\mu x$. So the number of useful terms grows at least like $x$.
:::

::: exercise exr:sdpt-transition {level=4 source=olver2026}
Let $a$ be real, and let $n$ be a positive integer.

1. Show that, uniformly for $a$ in each bounded interval,
$$ \Big( \frac n2 \Big)^{1/3} J_n \big( n + a n^{1/3} \big) \to \mathrm{Ai} \big( {-2^{1/3}} a \big) \qquad (n \to \infty) . $$
2. Let $j_n$ be the smallest positive zero of $J_n$, and let $a_1 = -2.338107$ be the largest zero of $\mathrm{Ai}$. Show that $J_n > 0$ on $(0, n]$, and that $j_n = n + 2^{-1/3} |a_1| \, n^{1/3} + o(n^{1/3})$. Test this with $j_{100} = 108.8362$.
:::

::: exercise exr:sdpt-airy-program {level=2 compute=true}
1. Write a program for @eq:sdpt-airy-rule with complex $x$. Compute $\mathrm{Ai}(2 + i)$ with $N = 5$, $10$ and $20$ and good steps $h$.
2. How can you see the accuracy without a table?
3. Compare with the leading term of @thm:sdpt-airy and with the sum of two terms.
:::

::: exercise exr:sdpt-lean {level=2 lean=true}
Integration by parts gives $(2n + 1) \, I_n = 2n \, I_{n-1}$ for the integral $I_n$ of @eq:sdpt-peak and $n \ge 1$. Prove this in Lean, in the form
$$ (2n + 3) \int_{-1}^1 (1 - t^2)^{n+1} \, dt = (2n + 2) \int_{-1}^1 (1 - t^2)^n \, dt \qquad (n \ge 0) . $$
Use the derivative of $t \, (1 - t^2)^{n+1}$ and `intervalIntegral.integral_eq_sub_of_hasDerivAt`.
:::

## Talk about it

- The integral $\int g \, e^{-x\varphi}$ for a large $x$ knows only a few derivatives at one point. What does this say about the inverse problem, to find $\varphi$ and $g$ from the integral?
- A path of steepest descent is the best path for the eye. When would you take a polygon or a circle in its place?
- In physics $\int e^{iS/\hbar}$ is a sum over all paths of a particle, and $S$ is the action. Which paths remain when $\hbar$ is small? What does this chapter prove about it, and what does it not prove?
