---
title: Modified Bessel functions
---

In a problem with waves the radial equation is $u'' + \frac1r u' + \big( 1 - \frac{\nu^2}{r^2} \big) u = 0$. For heat that leaks out of a rod, or for an electric field in salt water, the sign of the 1 is the other one. The solutions no longer oscillate: they grow or decay. They are Bessel functions of an imaginary argument, but it is good to have real functions for them.

## Definition

::: definition def:bsfn-modified (Modified Bessel functions) {lean="none: Mathlib has no modified Bessel function"}
Let $\nu \in \mathbb{C}$ and let $z$ be in the slit plane. The **modified Bessel function** of the first kind is
$$ I_\nu(z) = \sum_{m=0}^{\infty} \frac{1}{m! \, \Gamma(\nu + m + 1)} \Big( \frac z2 \Big)^{\nu + 2m} . $$ {#eq:bsfn-i-series}
The one of the second kind is
$$ K_\nu(z) = \frac\pi2 \, \frac{I_{-\nu}(z) - I_\nu(z)}{\sin \nu\pi} $$ {#eq:bsfn-k-definition}
if $\nu$ is no integer, and $K_n(z) = \lim_{\nu \to n} K_\nu(z)$ for an integer $n$.
:::

So $I_\nu(z) = \big( \frac z2 \big)^\nu G_\nu(-z^2)$, and all that we did in @sec:bsfn-second-solution works with $-z^2$ in place of $z^2$. The numerator of @eq:bsfn-k-definition is entire in $\nu$, and it is 0 at the integers because $I_{-n} = I_n$. So the limits exist, $K_\nu(z)$ is entire in $\nu$, and $K_{-\nu} = K_\nu$. Both functions solve the *modified Bessel equation*
$$ z^2 w'' + z w' - (z^2 + \nu^2) w = 0 . $$ {#eq:bsfn-modified-equation}
The Wronskian of $I_\nu$ and $I_{-\nu}$ comes from the first terms, as in @prop:bsfn-wronskian, and is again $-\frac{2 \sin \nu\pi}{\pi z}$. Hence
$$ W(I_\nu, K_\nu)(z) = - \frac1z , $$ {#eq:bsfn-modified-wronskian}
and the two functions give all solutions. The recurrences are
$$ I_{\nu-1} - I_{\nu+1} = \frac{2\nu}{z} I_\nu , \qquad I_{\nu-1} + I_{\nu+1} = 2 I_\nu' , $$
$$ K_{\nu-1} - K_{\nu+1} = - \frac{2\nu}{z} K_\nu , \qquad K_{\nu-1} + K_{\nu+1} = - 2 K_\nu' . $$ {#eq:bsfn-modified-recurrence}
The first line follows from the series. The second one follows from @eq:bsfn-k-definition, because $\sin (\nu \pm 1)\pi = -\sin \nu\pi$. @fig:bsfn-modified shows the functions for the orders 0 and 1.

::: figure fig:bsfn-modified {fig=n23-bsfn-modified width=0.8}
The functions $I_0$, $I_1$ (solid) and $K_0$, $K_1$ (dashed) on $0 < x < 4$, cut off at the height 4. The first two grow like $e^x/\sqrt{2\pi x}$. The other two decrease from $\infty$ to 0 like $\sqrt{\pi/(2x)} \, e^{-x}$.
:::

To use the results of @sec:bsfn-hankel we need the relation with $J_\nu$ and $H_\nu^{(1)}$. The product $iz$ has the argument $\operatorname{Arg} z + \frac\pi2$ if this is less than $\pi$. So for $-\pi < \operatorname{Arg} z < \frac\pi2$ we have $(iz/2)^{\pm\nu} = e^{\pm i\nu\pi/2} (z/2)^{\pm\nu}$, and by @eq:bsfn-hankel-quotient
$$ I_\nu(z) = e^{-i\nu\pi/2} J_\nu(iz) , \qquad K_\nu(z) = \frac{\pi i}{2} \, e^{i\nu\pi/2} H_\nu^{(1)}(iz) \qquad \big( {-\pi} < \operatorname{Arg} z < \tfrac\pi2 \big) . $$ {#eq:bsfn-modified-turn}
For the other $z$ use $\overline{K_\nu(z)} = K_{\bar\nu}(\bar z)$ and the same for $I_\nu$.

## Macdonald's integral

::: theorem thm:bsfn-macdonald-integral (Macdonald's integral) {lean="none: Mathlib has no modified Bessel function"}
Let $\operatorname{Re} z > 0$ and $\nu \in \mathbb{C}$. Then
$$ K_\nu(z) = \int_0^\infty e^{-z \cosh t} \cosh \nu t \, dt . $$ {#eq:bsfn-macdonald}
:::

::: proof
Let $\nu$ be no integer and $z = x > 0$. In step 1 of the proof of @thm:bsfn-schlafli-integral we may write $-x^2$ in place of $z^2$. With $t = \frac x2 s$ this gives
$$ I_\nu(x) = \frac{1}{2\pi i} \int_H e^{\frac x2 (s + \frac1s)} \, s^{-\nu-1} \, ds . $$
On the unit circle $s + \frac1s = 2 \cos \theta$, and on the two sides of the cut $s = e^{t \pm i\pi}$ and $s + \frac1s = -2 \cosh t$. So, as in step 2 there,
$$ I_\nu(x) = \frac1\pi \int_0^\pi e^{x \cos \theta} \cos \nu\theta \, d\theta - \frac{\sin \nu\pi}{\pi} \int_0^\infty e^{-x \cosh t - \nu t} \, dt . $$ {#eq:bsfn-i-integral}
In $I_{-\nu} - I_\nu$ the first integral cancels, and the two others add up to
$$ I_{-\nu}(x) - I_\nu(x) = \frac{\sin \nu\pi}{\pi} \int_0^\infty e^{-x \cosh t} \big( e^{\nu t} + e^{-\nu t} \big) \, dt . $$
This is @eq:bsfn-macdonald for $z = x$. Both sides are entire in $\nu$, the right side by @lem:gmfn-parameter, so the formula holds for integers too. Both sides are holomorphic for $\operatorname{Re} z > 0$, because the integrand is at most $e^{-\varepsilon \cosh t + |\nu| t}$ in modulus for $\operatorname{Re} z \ge \varepsilon$. So they agree there (@thm:cif-identity).
:::

The integral shows at once what the series hides: for real $\nu$ and $x > 0$ the function $K_\nu(x)$ is positive and decreases, and it increases with $|\nu|$. The substitution $s = \frac x2 e^t$ in $K_\nu(x) = \frac12 \int_{-\infty}^\infty e^{-x \cosh t - \nu t} \, dt$ gives a second form that occurs often in probability and number theory:
$$ K_\nu(x) = \frac12 \Big( \frac x2 \Big)^\nu \int_0^\infty e^{-s - x^2/(4s)} \, s^{-\nu-1} \, ds . $$ {#eq:bsfn-k-second}

## Large arguments

::: corollary cor:bsfn-modified-expansion (The expansions of $K_\nu$ and $I_\nu$) {lean="none: Mathlib has no modified Bessel function"}
Let $\nu \in \mathbb{C}$, $\ell \ge 1$ and $0 < \delta < \pi$, and let $a_k(\nu)$ be the numbers of @eq:bsfn-ak.

1. For $|z| \ge 1$ and $|\operatorname{Arg} z| \le \pi - \delta$
$$ K_\nu(z) = \sqrt{\frac{\pi}{2z}} \, e^{-z} \bigg( \sum_{k=0}^{\ell-1} \frac{a_k(\nu)}{z^k} + O \big( |z|^{-\ell} \big) \bigg) . $$ {#eq:bsfn-k-expansion}
2. For $x \ge 1$
$$ I_\nu(x) = \frac{e^x}{\sqrt{2\pi x}} \bigg( \sum_{k=0}^{\ell-1} \frac{(-1)^k a_k(\nu)}{x^k} + O \big( x^{-\ell} \big) \bigg) . $$ {#eq:bsfn-i-expansion}

The constants depend only on $\nu$, $\ell$ and, in part 1, on $\delta$.
:::

::: proof
*Part 1.* Let $-\pi + \delta \le \operatorname{Arg} z \le 0$. Then $-\frac\pi2 < \operatorname{Arg}(iz) \le \frac\pi2$. We put $iz$ into @eq:bsfn-hankel-expansion and use @eq:bsfn-modified-turn. The factors are
$$ \frac{\pi i}{2} \, e^{i\nu\pi/2} \sqrt{\frac{2}{\pi z}} \, e^{-i\pi/4} \; e^{-z - i\nu\pi/2 - i\pi/4} = \sqrt{\frac{\pi}{2z}} \, e^{-z} , \qquad \frac{i^k a_k(\nu)}{(iz)^k} = \frac{a_k(\nu)}{z^k} . $$
For $\operatorname{Arg} z > 0$ take complex conjugates.

*Part 2.* By @eq:bsfn-modified-turn and $J_\nu = \frac12 ( H_\nu^{(1)} + H_\nu^{(2)} )$
$$ I_\nu(x) = \tfrac12 e^{-i\nu\pi/2} H_\nu^{(2)}(ix) - \frac i\pi \, e^{-i\nu\pi} K_\nu(x) . $$ {#eq:bsfn-i-two-parts}
For the first part we use the expansion of $H_\nu^{(2)}$ at $\operatorname{Arg}(ix) = \frac\pi2$, which is inside its sector. The same computation gives $e^x/\sqrt{2\pi x}$ and the terms $\frac{(-i)^k a_k(\nu)}{(ix)^k} = \frac{(-1)^k a_k(\nu)}{x^k}$. The second part is $O(e^{-x})$ by part 1. Compared with $e^x/\sqrt{2\pi x}$ this is $O(\sqrt{x} \, e^{-2x})$, which is smaller than any power of $\frac1x$.
:::

The second part of @eq:bsfn-i-two-parts is invisible for $x > 0$. But if $x$ turns to $z$ with $\operatorname{Arg} z \to \pm \frac\pi2$, both parts have the same size, and there $I_\nu$ oscillates like $J_\nu$. So @eq:bsfn-i-expansion holds for $|\operatorname{Arg} z| \le \frac\pi2 - \delta$, and not in a larger sector. This is the phenomenon of Stokes from @sec:asxp-stokes.

::: remark rem:bsfn-k-bound (A bound for $K_\nu$)
For $\operatorname{Re} \nu > -\frac12$ and $x > 0$, @eq:bsfn-hankel-integral at $ix$ is
$$ K_\nu(x) = \sqrt{\frac{\pi}{2x}} \, \frac{e^{-x}}{\Gamma(\nu + \frac12)} \int_0^\infty e^{-u} u^{\nu - 1/2} \Big( 1 + \frac{u}{2x} \Big)^{\nu - 1/2} du . $$
Now the proof of @prop:bsfn-hankel-bound applies word for word. For real $\nu$ and $\ell \ge \max(1, |\nu| - \frac12)$ the error in the bracket of @eq:bsfn-k-expansion at $x$ is at most $|a_\ell(\nu)| x^{-\ell}$. For example, $K_0(2) = 0.113894$. The first term is $0.119938$, and two terms give $0.112442$. The error of the bracket is then $0.0121$, and the bound is $\frac{9}{512} = 0.0176$.
:::

## The Airy function

The equation $y'' = xy$ has a coefficient that grows, and the substitution $\zeta = \frac23 x^{3/2}$ makes it a modified Bessel equation of order $\frac13$.

::: proposition prop:bsfn-airy (Airy's function and $K_{1/3}$) {lean="none: Mathlib has neither the Airy function nor the modified Bessel function"}
For $x > 0$ and $\zeta = \frac23 x^{3/2}$
$$ \mathrm{Ai}(x) = \frac1\pi \sqrt{\frac x3} \; K_{1/3}(\zeta) . $$ {#eq:bsfn-airy}
:::

::: proof
We use the definition of N4, $\mathrm{Ai} = c_1 y_1 - c_2 y_2$ (@eq:frob-ai-bi). Here $c_1 = \frac{3^{-2/3}}{\Gamma(2/3)}$ and $c_2 = \frac{3^{-1/3}}{\Gamma(1/3)}$, and $y_1 = 1 + \frac{x^3}{6} + \cdots$ and $y_2 = x + \frac{x^4}{12} + \cdots$ are the two series of @eq:frob-airy-series. In each of them the coefficient of $x^{k+3}$ is that of $x^k$ divided by $(k + 2)(k + 3)$. For $k = 3m$ the divisor is $9 (m + 1)(m + \frac23)$, and for $k = 3m + 1$ it is $9 (m + 1)(m + \frac43)$. Now $\frac\zeta2 = \frac13 x^{3/2}$, so $\big( \frac\zeta2 \big)^2 = \frac{x^3}{9}$, and
$$ \begin{aligned} \sqrt{x} \; I_{-1/3}(\zeta) &= \frac{3^{1/3}}{\Gamma(\frac23)} \sum_{m=0}^{\infty} \frac{x^{3m}}{9^m \, m! \, (\frac23)_m} = 3 c_1 y_1(x) , \\ \sqrt{x} \; I_{1/3}(\zeta) &= \frac{3^{-1/3}}{\Gamma(\frac43)} \sum_{m=0}^{\infty} \frac{x^{3m+1}}{9^m \, m! \, (\frac43)_m} = 3 c_2 y_2(x) . \end{aligned} $$
In the last step $\Gamma(\frac43) = \frac13 \Gamma(\frac13)$. Since $\sin \frac\pi3 = \frac{\sqrt3}{2}$, we have $K_{1/3} = \frac{\pi}{\sqrt3} (I_{-1/3} - I_{1/3})$. So the right side of @eq:bsfn-airy is $\frac{\sqrt x}{3} (I_{-1/3} - I_{1/3})(\zeta) = c_1 y_1 - c_2 y_2$.
:::

With @eq:bsfn-k-expansion and $a_1(\frac13) = -\frac{5}{72}$ this gives $\mathrm{Ai}(x) = \frac{e^{-\zeta}}{2 \sqrt\pi \, x^{1/4}} \big( 1 - \frac{5}{72 \zeta} + O(\zeta^{-2}) \big)$. In @sec:sdpt-examples the saddle points gave the first term.

::: check chk:bsfn-modified
1. Write $I_{1/2}(z)$ in closed form.
2. Show that for $\nu > -1$ all zeros of $z^{-\nu} I_\nu(z)$ lie on the imaginary axis.
3. A solution of @eq:bsfn-modified-equation with real $\nu$ is bounded on $[1, \infty)$. Which solutions are these?
:::
