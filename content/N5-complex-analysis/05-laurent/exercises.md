---
title: Exercises
---

::: exercise exr:laur-annuli {level=1}
1. Find the Laurent series of $\frac{1}{(z - 1)(z - 2)}$ on $|z| < 1$, on $1 < |z| < 2$ and on $|z| > 2$.
2. Find the Laurent series of $\frac{1}{z^2 (1 - z)}$ on $0 < |z| < 1$.
:::

::: exercise exr:laur-types {level=1}
Classify the singularity, and give the value of the extension when it is removable.

1. $\frac{z^2 - 1}{z - 1}$ at $1$, and $\frac{\sin z}{z^2}$ at $0$.
2. $z^2 \sin \frac1z$ and $\cos \frac1z$ at $0$.
3. $\frac{1}{e^z - 1} - \frac{1}{z}$ at $0$.
:::

::: exercise exr:laur-pole-orders {level=1}
Find the order of each pole.

1. $\frac{1}{(z^2 + 1)^2}$ at $i$, and $\frac{z}{\sin^2 z}$ at $0$.
2. $\frac{1}{z (e^z - 1)}$ at $0$, and $\frac{z - \pi}{\sin^2 z}$ at $\pi$.
:::

::: exercise exr:laur-principal-parts {level=1}
Find the principal part of $\frac{e^z}{(z - 1)^2}$ at $1$, of $\frac{1}{z \sin z}$ at $0$, and of $\cot z$ at $k\pi$ for an integer $k$.
:::

::: exercise exr:laur-integrals {level=1}
Use Laurent series and @eq:laur-coefficients with $n = -1$ to compute the integrals.

1. $\oint_{C(0, 1)} z^k e^{1/z} \, dz$ for each integer $k$.
2. $\oint_{C(0, 2)} \frac{dz}{z (z - 1)}$ and $\oint_{C(0, 1)} \cot z \, dz$.
:::

::: exercise exr:laur-bessel {level=2}
1. Show that $e^{z + 1/z} = \sum_{n \in \mathbb{Z}} c_n z^n$ on $z \ne 0$, with $c_{-n} = c_n = \sum_{k \ge 0} \frac{1}{k! \, (n + k)!}$ for $n \ge 0$.
2. Show that $c_n = \frac{1}{\pi} \int_0^{\pi} e^{2 \cos t} \cos nt \, dt$.
3. Compute $c_0$ and $c_1$ to six decimals.
:::

::: exercise exr:laur-bernoulli-numbers {level=2}
1. Compute $B_6$ and $B_8$ from part 2 of @prop:laur-bernoulli.
2. Show that $\tan z = \cot z - 2 \cot 2z$, and deduce that $\tan z = z + \frac{z^3}{3} + \frac{2 z^5}{15} + \cdots$ for $|z| < \pi/2$.
3. What is the radius of convergence of the series of $\tan z$ about $0$?
:::

::: exercise exr:laur-tan-cot {level=2}
1. Show that the singularities of $\cot z$ are simple poles at the points $k\pi$, with $c_{-1} = 1$.
2. Show that the singularities of $\tan z$ are simple poles at the points $\frac{\pi}{2} + k\pi$, with $c_{-1} = -1$.
3. Show that $\pi \cot \pi z$ has a simple pole with $c_{-1} = 1$ at each integer, and that $\pi/\sin \pi z$ has $c_{-1} = (-1)^n$ at $n$.
:::

::: exercise exr:laur-infinity-types {level=2}
1. Classify the singularity at $\infty$ of $\sin z$, of $\frac{z}{z^2 + 1}$ and of $P(1/z)$ for a polynomial $P$.
2. Let $f$ be holomorphic on $\mathbb{C} \setminus \{0\}$, with removable singularities at $0$ and at $\infty$. Show that $f$ is constant.
3. Let $f$ be holomorphic on $\mathbb{C} \setminus \{0\}$, with poles at $0$ and at $\infty$. Show that $f(z) = \sum_{n = -m}^{M} c_n z^n$ for some $m$ and $M$.
:::

::: exercise exr:laur-laurent-proof {level=3}
This exercise proves @thm:laur-laurent by splitting $f$ into two parts. Let $f$ be holomorphic on $A(a; r, R)$.

1. For $|z - a| < \rho < R$ put $f_1(z) = \frac{1}{2\pi i} \oint_{C(a, \rho)} \frac{f(\zeta)}{\zeta - z} \, d\zeta$. Show that the value does not depend on $\rho$, and that $f_1$ is holomorphic on $D(a, R)$.
2. For $r < \rho < |z - a|$ put $f_2(z) = -\frac{1}{2\pi i} \oint_{C(a, \rho)} \frac{f(\zeta)}{\zeta - z} \, d\zeta$. Show that $f_2$ is holomorphic on $|z - a| > r$ and tends to $0$ as $z \to \infty$.
3. Show that $f = f_1 + f_2$ on the annulus, and that there is only one such pair of functions.
4. Expand $f_1$ in powers of $z - a$ and $f_2$ in powers of $1/(z - a)$.
:::

::: exercise exr:laur-riemann-proof {level=3}
Let $a$ be an isolated singularity of $f$ with $(z - a) f(z) \to 0$ as $z \to a$.

1. Put $h(z) = (z - a)^2 f(z)$ for $z \ne a$ and $h(a) = 0$. Show that $h$ is complex differentiable at $a$ with $h'(a) = 0$.
2. Deduce @thm:laur-riemann-removable from the Taylor series of $h$, without Laurent series.
3. Show by an example that the hypothesis cannot be weakened to "$(z - a) f(z)$ is bounded near $a$".
:::

::: exercise exr:laur-cw-proof {level=3}
Let $f$ have an essential singularity at $a$.

1. Show that for each $w \in \mathbb{C}$ there are points $z_n \to a$ with $f(z_n) \to w$.
2. Let $f$ be entire and not a polynomial. Show that for each $w \in \mathbb{C}$ there are points $z_n$ with $|z_n| \to \infty$ and $f(z_n) \to w$.
3. Show that $f^2$ has an essential singularity at $a$. Use the description of the three types by the behaviour of $|f|$.
:::

::: exercise exr:laur-rational-proof {level=3}
1. Give a second proof of @thm:laur-rational. Let $a_j$ be the poles of $f$ in $\mathbb{C}$ with orders $m_j$, and put $Q(z) = \prod_j (z - a_j)^{m_j}$. Show that $Qf$ is a polynomial, with @thm:laur-entire-polynomial.
2. Say that $f$ has a zero of order $m$ at $\infty$ when $f(1/w)$ has a zero of order $m$ at $0$. Let $f$ be rational and not constant. Show that $f$ has as many zeros as poles on $\hat{\mathbb{C}}$, counted with their orders.
3. Deduce that $f$ takes each value $w \in \hat{\mathbb{C}}$ the same number of times, counted with order.
:::

::: exercise exr:laur-little-picard {level=4 source=picard1879}
Chapter 11 proves the following fact: an entire function of finite order without zeros is $e^{p(z)}$ for a polynomial $p$. Use it to prove Picard's little theorem for entire functions $f$ of finite order. If $f$ omits two distinct values $a$ and $b$, then $f$ is constant.
:::

::: exercise exr:laur-largest-annulus {level=4 source=laurent1843}
Let $f$ be holomorphic on $A(a; r, R)$ with Laurent coefficients $c_n$. Let $A(a; r^*, R^*)$ be the largest annulus about $a$ to which $f$ extends holomorphically.

1. Show that $1/R^* = \limsup_{n \to \infty} |c_n|^{1/n}$ and $r^* = \limsup_{n \to \infty} |c_{-n}|^{1/n}$.
2. Deduce that for each $\rho_1$ and $\rho_2$ with $r^* < \rho_1 < \rho_2 < R^*$ there is $C$ with $|c_n| \le C \rho_2^{-n}$ and $|c_{-n}| \le C \rho_1^{n}$ for $n \ge 0$.
3. Find $r^*$ and $R^*$ for $1/\sin z$ on $0 < |z| < \pi$.
:::

::: exercise exr:laur-compute {level=2 compute=true}
1. With `examples/N5/laurent` or your own program, compute $c_{-3}, \dots, c_3$ for $e^{z + 1/z}$ on the circle $|z| = 1$ with $N = 32$. Compare with @exr:laur-bessel.
2. For $f(z) = 1/(z(z - 1))$ on the circle $|z| = 0.9$, compute $\tilde c_0$ with $N = 8$, $16$ and $32$. Explain the errors with @eq:laur-aliasing.
:::

::: exercise exr:laur-lean {level=2 lean=true}
In Mathlib, `Complex.differentiableOn_update_limUnder_of_bddAbove` is Riemann's theorem. If $f$ is complex differentiable on $s \setminus \{c\}$, $s$ is a neighbourhood of $c$ and $\|f\|$ is bounded there, then $f$, given its limit as the value at $c$, is complex differentiable on $s$. Use it, with the bound `Complex.sin_bound`, to show that $\sin z / z$ with this value at $0$ is complex differentiable on the unit disc.
:::

::: lean exr:laur-lean
:::
