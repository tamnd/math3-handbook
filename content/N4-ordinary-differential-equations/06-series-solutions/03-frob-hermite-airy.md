---
title: Hermite's and Airy's equations
---

Two more equations with polynomial coefficients show the two things a series solution can do. In Hermite's equation the series terminates for special values of a parameter, as for Legendre's equation. In Airy's equation it never terminates, and the solutions change their character at $t = 0$.

## Hermite's equation

The equation
$$ y'' - 2t y' + 2\mu y = 0 $$ {#eq:frob-hermite}
with a real parameter $\mu$ is **Hermite's equation**. Its coefficients are polynomials, so by @thm:frob-analytic every solution is the sum of its Taylor series on all of $\mathbb{R}$. The terms contribute $(k + 2)(k + 1) a_{k+2}$, $-2k a_k$ and $2\mu a_k$ at $t^k$, so
$$ a_{k+2} = \frac{2(k - \mu)}{(k + 2)(k + 1)} \, a_k . $$ {#eq:frob-hermite-recurrence}
Again there is an even and an odd solution. If $\mu = n$ is a nonnegative integer, the series of the parity of $n$ stops at the degree $n$. The polynomial solution with the leading coefficient $2^n$ is the Hermite polynomial $H_n$:
$$ H_0 = 1 , \quad H_1 = 2t , \quad H_2 = 4t^2 - 2 , \quad H_3 = 8t^3 - 12 t , \quad H_4 = 16 t^4 - 48 t^2 + 12 . $$
They have a formula of Rodrigues' type, $H_n(t) = (-1)^n e^{t^2} \frac{d^n}{dt^n} e^{-t^2}$, and they are orthogonal for the weight $e^{-t^2}$ on $\mathbb{R}$, which @exr:frob-hermite-recurrence and @exr:frob-hermite-orthogonal prove.

Hermite's equation comes from the harmonic oscillator of quantum mechanics. Put $u = e^{-t^2/2} y$. Then $u' = e^{-t^2/2} (y' - t y)$ and $u'' = e^{-t^2/2} (y'' - 2t y' + (t^2 - 1) y)$, so @eq:frob-hermite becomes
$$ -u'' + t^2 u = (2\mu + 1) \, u . $$ {#eq:frob-oscillator}
In the units of physics, $-u'' + t^2 u$ is the energy of a particle in the potential $t^2$, and a state is a solution $u$ with $\int u^2 < \infty$. The functions $H_n e^{-t^2/2}$ are such states, with the energies $2n + 1$. @fig:frob-hermite shows the first four.

::: figure fig:frob-hermite {fig=n4-frob-hermite width=0.9}
The functions $H_n(t) \, e^{-t^2/2}$ for $n = 0, 1, 2, 3$, divided by $\sqrt{2^n n!}$ so that all have the same integral of the square. The $n$-th function has $n$ zeros. All decay like $e^{-t^2/2}$ for large $|t|$.
:::

For other $\mu$ neither series terminates. The ratio $a_{k+2}/a_k$ in @eq:frob-hermite-recurrence is then close to $2/k$ for large $k$. This is the ratio of the coefficients of $t^k$ in $e^{t^2} = \sum_m t^{2m}/m!$, which suggests that the solutions grow like $e^{t^2}$ and that $u$ grows like $e^{t^2/2}$. One can make this precise. The polynomials are then the only solutions that give states, and the energies of the oscillator are the odd numbers.

## Airy's equation

**Airy's equation** $y'' = t y$ is the simplest equation whose solutions oscillate on one side of a point and grow or decay on the other. It describes light near a caustic, for example near the bright edge of a rainbow, and it is the model for each equation $y'' = Q(t) y$ near a simple zero of $Q$. Section 1 found its two series @eq:frob-airy-series, $y_1$ with $y_1(0) = 1$, $y_1'(0) = 0$, and $y_2$ with $y_2(0) = 0$, $y_2'(0) = 1$.

The solutions used in practice are other combinations. Let
$$ c_1 = \frac{3^{-2/3}}{\Gamma(\frac23)} = 0.355028\ldots , \qquad c_2 = \frac{3^{-1/3}}{\Gamma(\frac13)} = 0.258819\ldots , $$
with the [[gamma-function]] of N1. The Airy functions are
$$ \mathrm{Ai} = c_1 y_1 - c_2 y_2 , \qquad \mathrm{Bi} = \sqrt{3} \, ( c_1 y_1 + c_2 y_2 ) . $$ {#eq:frob-ai-bi}
Their Wronskian is $W(\mathrm{Ai}, \mathrm{Bi}) = 2\sqrt{3} \, c_1 c_2 = 1/\pi$, by the reflection formula $\Gamma(\frac13) \Gamma(\frac23) = 2\pi/\sqrt{3}$. The factors are chosen for the behaviour at $+\infty$: $\mathrm{Ai}$ is the solution that decays there, up to a factor. $\mathrm{Bi}$ is a growing solution that has the same size as $\mathrm{Ai}$ on the side $t < 0$.

The two regimes can be read off the equation. For $t > 0$ the coefficient is positive, and where a solution is positive it is convex. A solution that is positive and increasing at some $t_0 > 0$ stays so and grows. For $t < 0$ the equation is $y'' + |t| y = 0$, an oscillator whose frequency $\sqrt{|t|}$ grows to the left. The zeros come closer, and the amplitude decreases.

The precise forms come from the theory of asymptotic expansions, which N23 develops. With $\zeta = \frac23 t^{3/2}$, for $t \to +\infty$,
$$ \mathrm{Ai}(t) \sim \frac{e^{-\zeta}}{2 \sqrt{\pi} \, t^{1/4}} , \qquad \mathrm{Bi}(t) \sim \frac{e^{\zeta}}{\sqrt{\pi} \, t^{1/4}} , $$ {#eq:frob-airy-plus}
and
$$ \mathrm{Ai}(-t) \sim \frac{\cos(\zeta - \frac{\pi}{4})}{\sqrt{\pi} \, t^{1/4}} , \qquad \mathrm{Bi}(-t) \sim -\frac{\sin(\zeta - \frac{\pi}{4})}{\sqrt{\pi} \, t^{1/4}} , $$ {#eq:frob-airy-minus}
where $f \sim g$ means $f/g \to 1$, and for the oscillating functions that the difference is small compared with $t^{-1/4}$ [@olver2026, 9.7]. The exponent $\zeta$ is $\int_0^t \sqrt{s} \, ds$: the equation $y'' = t y$ behaves near each point like $y'' = t_0 y$ with the rate $\sqrt{t_0}$, and the rates add up along the way. @fig:frob-airy compares the functions with these forms.

::: figure fig:frob-airy {fig=n4-frob-airy width=0.9}
$\mathrm{Ai}$ (solid) and $\mathrm{Bi}$ (dashed) for $-12 \le t \le 2.5$, with the envelope $\pm 1/(\sqrt{\pi} \, |t|^{1/4})$ of @eq:frob-airy-minus for $t < 0$ (thin). Both functions oscillate inside the envelope and touch it in turn. For $t > 0$ the dotted curves are the forms @eq:frob-airy-plus, whose ratio to the functions tends to 1 as $t$ grows; at $t = 2.5$ the forms are within 4 percent.
:::

::: example ex:frob-airy-ratio (How large is the growth)
At $t = 2$ the forms of @eq:frob-airy-plus give $\mathrm{Ai}(2) \approx 0.0360$ and $\mathrm{Bi}(2) \approx 3.13$, against the true values $0.0349$ and $3.30$. At $t = 10$ the ratio $\mathrm{Bi}/\mathrm{Ai}$ is about $2 e^{2\zeta} = 2 e^{42.2}$, about $4 \cdot 10^{18}$. A program that integrates $y'' = t y$ from $0$ to $10$ with the initial values of $\mathrm{Ai}$ makes an error of size $10^{-16}$ in the initial values, and the error grows like $\mathrm{Bi}$. The computed solution is then dominated by the growing part. To compute $\mathrm{Ai}$ for large $t$ one integrates from right to left, where $\mathrm{Ai}$ is the growing solution, or uses @eq:frob-airy-plus with more terms.
:::

::: check chk:frob-hermite-airy
1. Find $H_4$ from @eq:frob-hermite-recurrence and check its leading coefficient.
2. Check that $u = e^{-t^2/2}$ solves @eq:frob-oscillator, and find its energy.
3. Find the first zero of $\mathrm{Ai}(-t)$ predicted by @eq:frob-airy-minus, and compare with $2.33811$.
:::
