---
title: Hankel's expansion
---

For large $x$ the graph of $J_0$ looks like a wave whose height falls like $x^{-1/2}$. In this section we find this wave, and then the next terms. The method is to split $J_\nu$ into two parts that do not oscillate in modulus, one like $e^{ix}$ and one like $e^{-ix}$, and to treat each part with its own integral.

## Two solutions that behave like $e^{\pm iz}$

::: definition def:bsfn-hankel-function (Hankel functions) {lean="none: Mathlib has no Hankel function"}
For $\nu \in \mathbb{C}$ and $z$ in the slit plane, the **Hankel function** of the first kind and the one of the second kind are
$$ H_\nu^{(1)}(z) = J_\nu(z) + i \, Y_\nu(z) , \qquad H_\nu^{(2)}(z) = J_\nu(z) - i \, Y_\nu(z) . $$ {#eq:bsfn-hankel-function}
:::

They are to $J_\nu$ and $Y_\nu$ what $e^{\pm ix}$ are to $\cos x$ and $\sin x$. By @thm:bsfn-second-solution they are solutions of Bessel's equation and entire in $\nu$. If $\nu$ is no integer, we put @eq:bsfn-second into the definition and get
$$ H_\nu^{(1)} = \frac{J_{-\nu} - e^{-i\nu\pi} J_\nu}{i \sin \nu\pi} , \qquad H_\nu^{(2)} = - \frac{J_{-\nu} - e^{i\nu\pi} J_\nu}{i \sin \nu\pi} . $$ {#eq:bsfn-hankel-quotient}
In the first formula we change $\nu$ to $-\nu$ and multiply above and below by $-e^{-i\nu\pi}$. With the limit for integers this gives, for all $\nu$,
$$ H_{-\nu}^{(1)} = e^{i\nu\pi} H_\nu^{(1)} , \qquad H_{-\nu}^{(2)} = e^{-i\nu\pi} H_\nu^{(2)} . $$ {#eq:bsfn-hankel-reflection}
The coefficients of the series @eq:bsfn-series are real for real $\nu$. So $\overline{J_{\nu}(z)} = J_{\bar\nu}(\bar z)$ and the same holds for $Y_\nu$, and
$$ H_\nu^{(2)}(z) = \overline{ H_{\bar\nu}^{(1)}(\bar z) } . $$ {#eq:bsfn-hankel-conjugate}
Each fact on $H^{(1)}$ gives a fact on $H^{(2)}$ in this way.

## The integral

In this section and later we write
$$ \omega = \omega_\nu(z) = z - \frac{\nu\pi}{2} - \frac\pi4 . $$ {#eq:bsfn-omega}

::: theorem thm:bsfn-hankel-integral (Hankel's integral) {lean="none: Mathlib has no Hankel function"}
Let $\operatorname{Re} \nu > -\frac12$. For $-\frac\pi2 < \operatorname{Arg} z < \pi$
$$ H_\nu^{(1)}(z) = \sqrt{\frac{2}{\pi z}} \, \frac{e^{i\omega}}{\Gamma(\nu + \frac12)} \int_0^\infty e^{-u} u^{\nu - 1/2} \Big( 1 + \frac{iu}{2z} \Big)^{\nu - 1/2} du , $$ {#eq:bsfn-hankel-integral}
with the principal branches. For $-\pi < \operatorname{Arg} z < \frac\pi2$ the function $H_\nu^{(2)}(z)$ is given by the same formula with $-i$ in place of $i$.
:::

For $u > 0$ the number $\frac{iu}{2z}$ has the argument $\frac\pi2 - \operatorname{Arg} z$. In the sector of the theorem it lies between $-\frac\pi2$ and $\pi$. So $1 + \frac{iu}{2z}$ is not in $(-\infty, 0]$, and the principal power is defined. At $\operatorname{Arg} z = -\frac\pi2$ the integrand meets the branch point at $u = 2iz > 0$.

The plan: for $z = x > 0$ we move the segment of @eq:bsfn-poisson-line up to infinity. Only the two vertical half-lines at $-1$ and $1$ are left, and they give $J_\nu = \frac12 (h_1 + h_2)$ with the two functions of the theorem. That does not yet show that $h_1$ is $H_\nu^{(1)}$. For this we compare $h_1$ for $\nu$ and for $-\nu$.

::: proof
*Step 1: the contour.* Let $z = x > 0$. For $\operatorname{Im} t > 0$ the numbers $1 - t$ and $1 + t$ are not real, so $(1 - t)^{\nu - 1/2} (1 + t)^{\nu - 1/2}$ with principal powers is holomorphic there. On $(-1, 1)$ it is $(1 - t^2)^{\nu - 1/2}$. We apply Cauchy's theorem (@thm:cint-simply-connected) to $e^{ixt} (1 - t)^{\nu - 1/2} (1 + t)^{\nu - 1/2}$ and the rectangle with the corners $\pm 1$ and $\pm 1 + iT$, with small quarter circles of radius $\varepsilon$ cut off at $\pm 1$. The integrals over the quarter circles are $O(\varepsilon^{\operatorname{Re} \nu + 1/2}) \to 0$. The integral over the upper side is at most a power of $T$ times $e^{-xT}$, so it goes to 0 too. Hence
$$ \int_{-1}^1 e^{ixt} (1 - t^2)^{\nu - 1/2} dt = \int_{-1}^{-1 + i\infty} - \int_{1}^{1 + i\infty} . $$
On the half-line at 1 put $t = 1 + \frac{iu}{x}$. There $e^{ixt} = e^{ix} e^{-u}$, $1 - t = \frac ux e^{-i\pi/2}$ and $1 + t = 2 \big( 1 + \frac{iu}{2x} \big)$. So the last term, with its sign, is
$$ - \frac ix \, e^{ix} \, e^{-i\pi(\nu - 1/2)/2} \Big( \frac2x \Big)^{\nu - 1/2} \int_0^\infty e^{-u} u^{\nu - 1/2} \Big( 1 + \frac{iu}{2x} \Big)^{\nu - 1/2} du . $$
Here $-i \, e^{-i\pi(\nu - 1/2)/2} = e^{-i\nu\pi/2 - i\pi/4}$. We multiply by the factor $\frac{(x/2)^\nu}{\sqrt\pi \, \Gamma(\nu + 1/2)}$ of @eq:bsfn-poisson-line, and $\frac{1}{\sqrt\pi \, x} \big( \frac x2 \big)^{1/2} = \frac12 \sqrt{\frac{2}{\pi x}}$. The result is $\frac12 h_1$, where $h_1 = h_{1,\nu}(x)$ is the right side of @eq:bsfn-hankel-integral. In the same way the half-line at $-1$ gives $\frac12 h_2$, where $h_2$ is the formula with $-i$. So
$$ J_\nu(x) = \tfrac12 \big( h_{1,\nu}(x) + h_{2,\nu}(x) \big) \qquad (\operatorname{Re} \nu > -\tfrac12) . $$ {#eq:bsfn-hankel-halves}

*Step 2: the order $-\nu$.* Let $|\operatorname{Re} \nu| < \frac12$. For $\operatorname{Re} w > 0$ and $\operatorname{Re} b > 0$ we have $\Gamma(b) \, w^{-b} = \int_0^\infty e^{-sw} s^{b-1} ds$: for $w > 0$ this is Euler's integral, and both sides are holomorphic in $w$ (@lem:gmfn-parameter). With $w = 1 + \frac{iu}{2x}$ and $b = \frac12 - \nu$ the integral of $h_{1,\nu}$, divided by $\Gamma(\nu + \frac12)$, becomes
$$ \frac{1}{\Gamma(\frac12 + \nu) \, \Gamma(\frac12 - \nu)} \int_0^\infty \int_0^\infty e^{-u - s - ius/(2x)} \, u^{\nu - 1/2} \, s^{-\nu - 1/2} \, ds \, du . $$
The double integral converges absolutely, so the order of integration is free (@thm:fub-fubini). If we exchange the names $u$ and $s$, we get the same expression with $-\nu$ in place of $\nu$. So it is even in $\nu$. In $h_{1,\nu}$ there remains the factor $e^{i\omega}$, and $\omega_{-\nu} = \omega_\nu + \nu\pi$. Hence
$$ h_{1,-\nu} = e^{i\nu\pi} h_{1,\nu} , \qquad h_{2,-\nu} = e^{-i\nu\pi} h_{2,\nu} . $$

*Step 3: the identification.* Let $|\operatorname{Re} \nu| < \frac12$ and $\nu \ne 0$. We put step 2 into @eq:bsfn-hankel-halves for $-\nu$:
$$ J_{-\nu} - e^{-i\nu\pi} J_\nu = \tfrac12 \big( e^{i\nu\pi} h_{1,\nu} + e^{-i\nu\pi} h_{2,\nu} \big) - \tfrac12 e^{-i\nu\pi} \big( h_{1,\nu} + h_{2,\nu} \big) = i \sin \nu\pi \; h_{1,\nu} . $$
By @eq:bsfn-hankel-quotient, $h_{1,\nu}(x) = H_\nu^{(1)}(x)$.

*Step 4: all $\nu$ and $z$.* Fix $x$. Both sides of @eq:bsfn-hankel-integral are holomorphic in $\nu$ for $\operatorname{Re} \nu > -\frac12$, the right side by @lem:gmfn-parameter. They agree for $0 < |\nu| < \frac12$, so they agree for all these $\nu$ (@thm:cif-identity). Now fix $\nu$. In a compact part of the sector $-\frac\pi2 < \operatorname{Arg} z < \pi$ we have $c \le |1 + \frac{iu}{2z}| \le C(1 + u)$ with positive constants. So the integrand has an integrable bound there, and the right side is holomorphic in $z$. Both sides agree for $z > 0$, and hence in the sector. The formula for $H_\nu^{(2)}$ follows from @eq:bsfn-hankel-conjugate.
:::

## The expansion

Let $a_0(\nu) = 1$ and for $k \ge 1$
$$ a_k(\nu) = \frac{(4\nu^2 - 1^2)(4\nu^2 - 3^2) \cdots (4\nu^2 - (2k - 1)^2)}{k! \; 8^k} . $$ {#eq:bsfn-ak}
These numbers are even in $\nu$. For $\nu = 0$ they are $1, -\frac18, \frac{9}{128}, -\frac{75}{1024}, \dots$

::: theorem thm:bsfn-hankel-expansion (Hankel's expansion) {lean="none: Mathlib has no Hankel function"}
Let $\nu \in \mathbb{C}$, $0 < \delta < \pi$ and $\ell \ge 1$. There is a constant $C$, which depends only on $\nu$, $\delta$ and $\ell$, such that for $|z| \ge 1$ and $|\operatorname{Arg} z| \le \pi - \delta$
$$ H_\nu^{(1)}(z) = \sqrt{\frac{2}{\pi z}} \, e^{i\omega} \bigg( \sum_{k=0}^{\ell-1} \frac{i^k a_k(\nu)}{z^k} + R_\ell(z) \bigg) , \qquad |R_\ell(z)| \le \frac{C}{|z|^\ell} . $$ {#eq:bsfn-hankel-expansion}
The same holds for $H_\nu^{(2)}$ with $-i$ in place of $i$.
:::

The plan: we put Taylor's formula for $(1 + w)^{\nu - 1/2}$ into Hankel's integral. The powers of $w$ give the terms of the sum. If $\operatorname{Arg} z$ is close to $-\frac\pi2$ or to $\pi$, the path comes too near to the branch point, and we turn it first.

::: proof
*Step 1: the turned path.* Let $\operatorname{Re} \nu > -\frac12$ and $\theta = \operatorname{Arg} z \in (-\pi, \pi)$. We claim that in @eq:bsfn-hankel-integral the path may be the ray $\operatorname{arg} u = \frac\theta2$, and that this holds in the whole slit plane.

Let first $\varphi \in (-\frac\pi2, \frac\pi2)$ be fixed. On the ray $\operatorname{arg} u = \varphi$ the number $\frac{iu}{2z}$ has the argument $\frac\pi2 + \varphi - \theta$. So for $\varphi - \frac\pi2 < \theta < \pi$ the integral over this ray exists and is holomorphic in $z$, as in step 4 of the last proof. For $\theta$ in $(-\frac\pi2, \pi)$ and in this interval, no $u$ between the two rays meets the branch point, whose argument is $\theta + \frac\pi2$. By Cauchy's theorem the integrals over the two rays are equal: the arc $|u| = \rho$ between them gives at most a power of $\rho$ times $e^{-\rho \cos \varphi}$, and a small arc $|u| = \varepsilon$ gives $O(\varepsilon^{\operatorname{Re} \nu + 1/2})$. By @thm:cif-identity the integral over the ray $\varphi$ gives $H_\nu^{(1)}(z)$ for all $\theta \in (\varphi - \frac\pi2, \pi)$. The value $\varphi = \frac\theta2$ is allowed for each $\theta \in (-\pi, \pi)$, because $\theta > \frac\theta2 - \frac\pi2$.

*Step 2: Taylor's formula.* Let $p \in \mathbb{C}$ and $1 + w \notin (-\infty, 0]$. Repeated integration by parts gives
$$ (1 + w)^p = \sum_{k=0}^{\ell-1} \binom pk w^k + \ell \binom p\ell w^\ell \int_0^1 (1 - s)^{\ell-1} (1 + sw)^{p - \ell} \, ds . $$ {#eq:bsfn-taylor}
We take $p = \nu - \frac12$ and $w = \frac{iu}{2z}$. The integral of $e^{-u} u^{\nu - 1/2 + k}$ over the ray is $\Gamma(\nu + \frac12 + k)$, again by Cauchy's theorem. Divided by $\Gamma(\nu + \frac12)$, it is $(\nu + \frac12)_k$. So the term with $k$ is $i^k z^{-k}$ times
$$ \binom{\nu - \frac12}{k} \frac{(\nu + \frac12)_k}{2^k} = \frac{1}{k! \, 2^k} \prod_{j=1}^{k} \big( \nu - j + \tfrac12 \big) \big( \nu + j - \tfrac12 \big) = \frac{1}{k! \, 8^k} \prod_{j=1}^{k} \big( 4\nu^2 - (2j - 1)^2 \big) = a_k(\nu) . $$

*Step 3: the error for $\operatorname{Re} \nu > -\frac12$.* Suppose first that $\ell \ge \operatorname{Re} \nu - \frac12$. On the ray $\operatorname{arg} u = \frac\theta2$ the argument of $w$ is $\frac\pi2 - \frac\theta2$, which lies in $[\frac\delta2, \pi - \frac\delta2]$. The point $1 + sw$ is on a ray from 1 with this direction, so $|1 + sw| \ge \sin \frac\delta2$, and its argument is in $[0, \pi)$. The exponent $p - \ell$ has a real part $\le 0$, so $|(1 + sw)^{p - \ell}| \le C$. Also $|e^{-u}| = e^{-|u| \cos(\theta/2)}$ with $\cos \frac\theta2 \ge \sin \frac\delta2$. Hence
$$ |R_\ell(z)| \le \frac{C}{|z|^\ell} \int_0^\infty e^{-r \sin(\delta/2)} \, r^{\operatorname{Re} \nu - 1/2 + \ell} \, dr = \frac{C'}{|z|^\ell} . $$
For a smaller $\ell$ take some $\ell' \ge \operatorname{Re} \nu - \frac12$. The difference of the two sums has terms $a_k(\nu) z^{-k}$ with $k \ge \ell$, and $|z|^{-k} \le |z|^{-\ell}$ for $|z| \ge 1$.

*Step 4: the other cases.* If $\operatorname{Re} \nu \le -\frac12$, use the expansion for $-\nu$. By @eq:bsfn-hankel-reflection $H_\nu^{(1)} = e^{-i\nu\pi} H_{-\nu}^{(1)}$, and $e^{-i\nu\pi} e^{i\omega_{-\nu}} = e^{i\omega_\nu}$. The numbers $a_k$ are even in $\nu$. So the formula for $-\nu$ is the formula for $\nu$. The case of $H_\nu^{(2)}$ follows from @eq:bsfn-hankel-conjugate, because the sector is symmetric.
:::

In the language of Chapter 5 the bracket has the [[asymptotic-expansion]] $\sum i^k a_k(\nu) z^{-k}$. If no $a_k(\nu)$ is 0, then $|a_{k+1}/a_k|$ grows like $\frac k2$, so the series diverges for all $z$. By addition we get the expansions of $J_\nu$ and $Y_\nu$. Let
$$ P_\ell(z) = \sum_{2k < \ell} \frac{(-1)^k a_{2k}(\nu)}{z^{2k}} , \qquad Q_\ell(z) = \sum_{2k + 1 < \ell} \frac{(-1)^k a_{2k+1}(\nu)}{z^{2k+1}} . $$ {#eq:bsfn-pq}
Then for $|z| \ge 1$ and $|\operatorname{Arg} z| \le \pi - \delta$
$$ J_\nu(z) = \sqrt{\frac{2}{\pi z}} \, \Big( P_\ell(z) \cos \omega - Q_\ell(z) \sin \omega + e^{|\operatorname{Im} z|} \, O \big( |z|^{-\ell} \big) \Big) , $$ {#eq:bsfn-j-expansion}
$$ Y_\nu(z) = \sqrt{\frac{2}{\pi z}} \, \Big( P_\ell(z) \sin \omega + Q_\ell(z) \cos \omega + e^{|\operatorname{Im} z|} \, O \big( |z|^{-\ell} \big) \Big) , $$ {#eq:bsfn-y-expansion}
where the constants depend only on $\nu$, $\delta$ and $\ell$. With $\ell = 1$ and $z = x \ge 1$ this is
$$ J_\nu(x) = \sqrt{\frac{2}{\pi x}} \, \Big( \cos \Big( x - \frac{\nu\pi}{2} - \frac\pi4 \Big) + O \Big( \frac1x \Big) \Big) . $$ {#eq:bsfn-leading}
N4 stated this without proof as @eq:frob-bessel-asymptotic, and now it is proved.

::: pitfall pit:bsfn-tilde (The error stands next to the cosine)
Do not write $J_\nu(x) \sim \sqrt{2/(\pi x)} \cos \omega$. The sign $\sim$ says that the quotient goes to 1. But the cosine has zeros, and $J_\nu$ is in general not 0 there. The error $O(1/x)$ in @eq:bsfn-leading is an error next to the cosine, in the bracket. For $H_\nu^{(1)}$ there is no such problem, because $e^{i\omega}$ has no zeros.
:::

## A bound that you can use

::: proposition prop:bsfn-hankel-bound (The error is at most the next term) {lean="none: Mathlib has no Hankel function"}
Let $\nu$ be real, $x > 0$, and let $\ell \ge 1$ be an integer with $\ell \ge |\nu| - \frac12$. Then the error in @eq:bsfn-hankel-expansion at $z = x$ satisfies
$$ |R_\ell(x)| \le \frac{|a_\ell(\nu)|}{x^\ell} , $$ {#eq:bsfn-hankel-bound}
and the same holds for $H_\nu^{(2)}$. The errors in the brackets of @eq:bsfn-j-expansion and @eq:bsfn-y-expansion have the same bound.
:::

::: proof
By step 4 of the last proof the errors for $\nu$ and $-\nu$ are equal, so let $\nu \ge 0$. For $z = x$ the path is $u > 0$ and $w = \frac{iu}{2x}$. Then $|1 + sw| \ge 1$, and $1 + sw$ has the real exponent $\nu - \frac12 - \ell \le 0$. This is where we use the condition on $\ell$. So the last factor in @eq:bsfn-taylor is at most 1 in modulus, and $\ell \int_0^1 (1 - s)^{\ell-1} ds = 1$. Hence
$$ |R_\ell(x)| \le \bigg| \binom{\nu - \frac12}{\ell} \bigg| \, \frac{1}{(2x)^\ell} \, \frac{1}{\Gamma(\nu + \frac12)} \int_0^\infty e^{-u} u^{\nu - 1/2 + \ell} \, du = \frac{|a_\ell(\nu)|}{x^\ell} . $$
The brackets for $J_\nu$ and $Y_\nu$ are half the sum and half the difference of the two brackets, up to factors of modulus 1.
:::

If $\nu = \pm \frac12, \pm \frac32, \dots$, then $a_\ell(\nu) = 0$ for $\ell \ge |\nu| + \frac12$. The bound is 0, and the finite sum is exact. For $\nu = \frac12$ this is @eq:bsfn-half. For $\nu = \frac32$ we have $a_1 = 1$ and $a_2 = 0$, so
$$ J_{3/2}(x) = \sqrt{\frac{2}{\pi x}} \, \Big( \cos (x - \pi) - \frac1x \sin(x - \pi) \Big) = \sqrt{\frac{2}{\pi x}} \, \Big( \frac{\sin x}{x} - \cos x \Big) . $$

@fig:bsfn-hankel compares $J_0$ with the first one and with the first two terms.

::: figure fig:bsfn-hankel {fig=n23-bsfn-hankel width=0.85}
The function $J_0$ (solid) on $0 \le x \le 7$, its leading term $\sqrt{2/(\pi x)} \cos(x - \frac\pi4)$ (dashed), and the form with one more term, $\sqrt{2/(\pi x)} \big( \cos(x - \frac\pi4) + \frac{1}{8x} \sin(x - \frac\pi4) \big)$ (dotted). Near 0 both forms fail. For $x \ge 3$ the dotted curve lies on the solid one.
:::

::: example ex:bsfn-hankel ($J_0$ at 1, 5 and 10)
The leading term is good already for small $x$.

| $x$ | $J_0(x)$ | leading term | difference |
|---|---|---|---|
| 1 | 0.76519769 | 0.77958210 | 0.0144 |
| 5 | -0.17759677 | -0.17037757 | 0.0072 |
| 10 | -0.24593576 | -0.24676089 | -0.0008 |

The difference is the leading term minus $J_0(x)$. Now take $x = 5$ and the bracket of $H_0^{(1)}(5)$ with $\ell$ terms. The error and its bound $|a_\ell(0)| \, 5^{-\ell}$ are

| $\ell$ | $\lvert R_\ell(5) \rvert$ | bound |
|---|---|---|
| 1 | 0.0246 | 0.0250 |
| 2 | 0.00271 | 0.00281 |
| 5 | 0.0000637 | 0.0000727 |

The bounds are close to the true errors.
:::

The terms $|a_\ell(0)| x^{-\ell}$ fall as long as $\ell$ is less than about $2x$, and then they grow. At $x = 5$ the smallest bound is about $10^{-5}$, and more terms do not help. At $x = 10$ it is about $4 \cdot 10^{-10}$, and at $x = 20$ about $5 \cdot 10^{-19}$. This is the optimal truncation of @sec:asxp-stokes. We use it in @sec:bsfn-computing.

::: check chk:bsfn-hankel
1. Write $H_{1/2}^{(1)}(z)$ in closed form.
2. How many terms of the expansion does @prop:bsfn-hankel-bound need at least for $\nu = 4$, and why does it not hold for fewer terms by our proof?
3. Which of the two functions $H_0^{(1)}(iy)$ and $H_0^{(2)}(iy)$ goes to 0 as $y \to \infty$?
:::
