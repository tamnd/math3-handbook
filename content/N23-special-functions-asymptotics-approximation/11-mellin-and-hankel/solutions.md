---
title: Solutions
---

## Check yourself

::: answer chk:melh-opening
1. The residue of $\Gamma$ at $-5$ is $-\frac{1}{120}$. So the term is $-\frac{1}{120} \cdot \frac{1}{252^2} \, x^5 = -\frac{x^5}{7620480}$.
2. We get $D(x) = \sum_{n \ge 1} e^{-nx} = \frac{1}{e^x - 1} = \frac1x - \frac12 + \frac{x}{12} + O(x^3)$. The residues of $\Gamma(s) \zeta(s) x^{-s}$ at $1$, $0$ and $-1$ are $\frac1x$, $\zeta(0) = -\frac12$ and $-\zeta(-1) \, x = \frac{x}{12}$.
:::

::: answer chk:melh-transform
1. The first function is about $x^2$ at 0 and about $x^{-3}$ at $\infty$, so the strip is $-2 < \operatorname{Re} s < 3$. The second is smaller than every power at 0 and tends to 1 at $\infty$, so the strip is $\operatorname{Re} s < 0$.
2. By the rule for $f(\frac1x)$ it is $\Gamma(-s)$ for $\operatorname{Re} s < 0$.
3. The first rule with $c = 1$ gives $\Gamma(s + 1)$. For the second we write $x e^{-x} = -x f'(x)$ with $f(x) = e^{-x}$, and we get $s \, \Gamma(s)$. This is the same function.
:::

::: answer chk:melh-inversion
1. On $\operatorname{Re} s = \frac12$ it is $\frac{1}{1 + x}$, and on $\operatorname{Re} s = -\frac12$ it is $-\frac{x}{1 + x}$, by @pit:melh-strip.
2. For @thm:melh-parseval we need that $x^{2c-1} (1 + x)^{-2}$ is integrable, so $2c - 1 > -1$ and $2c - 3 < -1$. This is $0 < c < 1$. The first condition of @thm:melh-inversion holds for the same $c$, those of the fundamental strip.
3. The function is not continuous, and $\frac1s$ is not integrable on a vertical line. Parseval's formula holds. For $c = 1$ it says $\int_0^1 x \, dx = \frac{1}{2\pi} \int_{-\infty}^\infty \frac{dt}{1 + t^2}$, and both sides are $\frac12$.
:::

::: answer chk:melh-poles
1. We use @eq:melh-dictionary with $M = 1$. There is a simple pole at $s = 1$ with the singular part $\frac{2}{s - 1}$. At $s = 0$ there is a double pole with the singular part $\frac{3}{s^2} + \frac5s$.
2. Near $s = 0$ we have $\frac{\Gamma(s)}{s} = \frac{1}{s^2} - \frac{\gamma}{s} + O(1)$, so the residue of $\frac{\Gamma(s)}{s} x^{-s}$ is $-\ln x - \gamma$. At $s = -1$ the residue is $\frac{-1}{-1} \, x = x$. So $f(x) = -\ln x - \gamma + x + O(x^{3/2})$. The next pole is at $-2$, so the error is even $O(x^2)$.
3. The rule with $p = 2$ gives $\frac12 \Gamma \big( \frac s2 \big)$. The poles are $0, -2, -4, \dots$, and they show the powers $1, x^2, x^4, \dots$ The odd powers do not occur.
:::

::: answer chk:melh-sums
1. For $\operatorname{Re} s > 1$, $\sum (-1)^{n-1} n^{-s} = (1 - 2^{1-s}) \, \zeta(s)$, because the terms with even $n$ are subtracted two times. So $G^*(s) = \Gamma(s) (1 - 2^{1-s}) \zeta(s)$. At $s = 1$ the factor $1 - 2^{1-s}$ is 0, and the pole disappears. The poles are $0, -1, -3, -5, \dots$ In closed form $G(x) = \frac{1}{e^x + 1}$, which has no term $\frac1x$.
2. The transform is $\Gamma(s) \zeta(s) \zeta(s - 1)$ for $\operatorname{Re} s > 2$. The poles at 2 and 1 have the residues $\Gamma(2) \zeta(2) = \frac{\pi^2}{6}$ and $\Gamma(1) \zeta(0) = -\frac12$. At 0 the residue is $\zeta(0) \zeta(-1) = \frac{1}{24}$. For $n \ge 1$ one of the numbers $-n$ and $-n - 1$ is even, so $\zeta(-n) \zeta(-n - 1) = 0$, and there is no pole at $-n$. The bounds are as in the proof of @prop:melh-divisors.
3. It is larger. The first term has the amplitude $\frac{2}{\ln 10} \big| \Gamma \big( \frac{2\pi i}{\ln 10} \big) \big| = 0.0181$. The point $\frac{2\pi i}{\ln 10}$ is closer to 0 than $\frac{2\pi i}{\ln 2}$, and $\Gamma$ decays along the imaginary axis.
:::

::: answer chk:melh-ramanujan
1. The series is $\sum \frac{(-x)^k}{2k + 1} = \frac{\arctan\sqrt x}{\sqrt x}$. For each $\delta < \frac12$ the function $\varphi$ is bounded in $\operatorname{Re} s > -\delta$, so $P = A = 0$. The transform is $\frac{\pi}{(1 - 2s) \sin \pi s}$ for $0 < \operatorname{Re} s < \frac12$.
2. We have $|2^{u + iv}| = e^{u \ln 2}$, so $P = \ln 2$ and $A = 0$. The series is $\Phi(x) = \frac{1}{1 + 2x}$ for $0 < x < \frac12$. By the rule for $f(\lambda x)$ its transform is $2^{-s} \frac{\pi}{\sin \pi s}$, and this is $\frac{\pi}{\sin \pi s} \varphi(-s)$.
3. No. $\Gamma(1 + u)$ grows faster than $e^{Pu}$ for every $P$. The series $\sum k! \, (-x)^k$ converges for no $x > 0$, so it does not define $\Phi$.
:::

::: answer chk:melh-hankel
1. Since $J_{1/2}(xy) \, x = \sqrt{\frac{2}{\pi y}} \, \sqrt x \, \sin xy$, we get $\sqrt y \, \mathcal{H}_{1/2} f(y) = \sqrt{\frac2\pi} \int_0^\infty \sqrt x \, f(x) \sin(xy) \, dx$. For $\nu = -\frac12$ the sine becomes a cosine. These are the sine and cosine transforms of $\sqrt x \, f(x)$.
2. With $x = \frac va$ we get $\mathcal{H}_\nu f_a(y) = \frac{1}{a^2} \mathcal{H}_\nu f \big( \frac ya \big)$.
3. The function is $\phi_1$ for $\nu = 0$. So the transform is $-e^{-y^2/2} (1 - y^2)$.
:::

::: answer chk:melh-uses
1. We differentiate @eq:melh-lipschitz with respect to $a$ and change the sign: $\int_0^\infty x \, e^{-ax} J_0(bx) \, dx = \frac{a}{(a^2 + b^2)^{3/2}}$. For $a = 3$ and $b = 4$ this is $\frac{3}{125}$.
2. The theorem does not apply, since $\int_0^\infty |f|^2 x \, dx = \int_0^\infty \frac{e^{-2ax}}{x} \, dx = \infty$. The other side is $\int_0^\infty \frac{y}{a^2 + y^2} \, dy = \infty$. So the equation says $\infty = \infty$.
3. The first value is $\arcsin \frac12 = \frac\pi6$. In the second integral we put $t = bx$ and get @eq:melh-disc with $r = \frac1b$. So the value is $\frac\pi2$ exactly for $b \ge 1$.
:::

::: answer chk:melh-computing
1. On the line $\operatorname{Re} s = \frac12$ we have $f^* \big( \frac12 + i\tau \big) = \frac{\pi}{\cosh \pi\tau}$. So the error is $2 \sum_{m \ge 1} \frac{\pi}{\cosh(2\pi^2 m/h)}$, and its first term is about $4\pi \, e^{-2\pi^2/h}$. This agrees with @eq:melh-trapezoid-error, because $f$ is holomorphic for $|{\operatorname{Arg} z}| < \pi$, and the bound holds for each $\alpha < \pi$.
2. The kernel depends on $u + w$, and only the sum $u_0 + w_0$ occurs in $b_m$. With another $w_0$ we get the transform at other points $y$. The numbers $b_m$ change, and the work stays the same.
3. No. The indicator has a jump at $x = 1$, so it is not the restriction of a function that is holomorphic in a sector. The error is of the order $h$ and not exponentially small.
:::

::: answer chk:melh-link-dirichlet-series
1. Here $\Lambda = \zeta$. The pole at 1 gives $x$, and the pole at 0 gives $\zeta(0) = -\frac12$. For $x$ not an integer the sum minus $x$ is $\lfloor x \rfloor - x$, and its mean value over a period is $-\frac12$. So the second pole gives the mean value of the error.
2. We get $g^*(s) = \frac1s - \frac{1}{s + 1} = \frac{1}{s(s + 1)}$ for $\operatorname{Re} s > 0$. This is integrable on the line $\operatorname{Re} s = c$, and $\Lambda$ is bounded there. The sum is continuous by part 2 of @thm:melh-harmonic. So @thm:melh-inversion applies, and $\sum_{n < x} a_n \big( 1 - \frac nx \big) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Lambda(s) \, \frac{x^s}{s(s + 1)} \, ds$.
:::

## Exercises

::: solution exr:melh-two
1. The integral $\int_0^\infty e^{-x} x^{s-1} \, dx$ is Euler's integral for $\Gamma(s)$. It converges absolutely exactly for $\operatorname{Re} s > 0$, since $e^{-x}$ is near 1 at 0 and is small at $\infty$.
2. With $u = \frac{x}{1 + x}$ we have $x = \frac{u}{1 - u}$, $\frac{1}{1 + x} = 1 - u$ and $dx = \frac{du}{(1 - u)^2}$. So the integral is $\int_0^1 u^{s-1} (1 - u)^{-s} \, du = B(s, 1 - s)$, and it converges absolutely exactly for $0 < \operatorname{Re} s < 1$. By @prop:gz-beta-gamma and @thm:gz-reflection it is $\Gamma(s) \, \Gamma(1 - s) = \frac{\pi}{\sin \pi s}$.
:::

::: solution exr:melh-rules
1. With $y = \lambda x$ we have $\frac{dx}{x} = \frac{dy}{y}$ and $x^s = \lambda^{-s} y^s$, so the transform is $\lambda^{-s} f^*(s)$ with the same strip. With $y = x^p$ we have $\frac{dx}{x} = \frac{1}{|p|} \frac{dy}{y}$ as measures on $(0, \infty)$, and $x^s = y^{s/p}$. So the transform is $\frac{1}{|p|} f^* \big( \frac sp \big)$. The strip is given by $a < \operatorname{Re} \frac sp < b$. This is $pa < \operatorname{Re} s < pb$ for $p > 0$ and $pb < \operatorname{Re} s < pa$ for $p < 0$.
2. With $p = \frac12$ the transform is $2 \, \Gamma(2s)$ for $\operatorname{Re} s > 0$. The integral is its value at $s = 3$, which is $2 \, \Gamma(6) = 240$.
:::

::: solution exr:melh-strip
1. Let $g_0(x) = e^{-x} - 1$. It is about $-x$ at 0 and about $-1$ at $\infty$, so its strip is $-1 < \operatorname{Re} s < 0$. The function $x g_0'(x) = -x e^{-x}$ has the transform $-\Gamma(s + 1)$. By the rule for $x f'(x)$, $-s \, g_0^*(s) = -\Gamma(s + 1)$, so $g_0^*(s) = \Gamma(s)$.
2. Near 0 the function $g_N$ is about $\frac{(-x)^{N+1}}{(N + 1)!}$, and near $\infty$ it is about $-\frac{(-x)^N}{N!}$. So the strip is $-N - 1 < \operatorname{Re} s < -N$. Let $N \ge 1$. We have $g_N' = -g_{N-1}$. In the strip, $s + 1$ is in the strip of $g_{N-1}$, and the rule gives $-s \, g_N^*(s) = -g_{N-1}^*(s + 1)$. By induction this is $-\Gamma(s + 1)$, and $g_N^*(s) = \Gamma(s)$.
3. The line lies in the strip of $g_2$, and $\Gamma$ is integrable on it. By @thm:melh-inversion the function is $g_2(x) = e^{-x} - 1 + x - \frac{x^2}{2}$.
:::

::: solution exr:melh-indicator
1. $f^*(s) = \int_0^1 x^{s-1} \, dx = \frac1s$ for $\operatorname{Re} s > 0$. For the second function the transform is $\frac{\beta^s - \alpha^s}{s}$, and the strip is the whole plane.
2. At $s = 0$ the numerator is 0 too, so the singularity is removable and the value is $\ln \frac\beta\alpha$. The second function is 0 near 0. By @eq:melh-dictionary a pole at 0 needs a constant term in the expansion at 0.
3. By the rule for products it is $\int_0^\infty f(y) \, f \big( \frac xy \big) \, \frac{dy}{y}$. For $x < 1$ the integrand is $\frac1y$ for $x \le y \le 1$ and 0 elsewhere. So the function is $-\ln x$ for $0 < x < 1$ and 0 for $x \ge 1$. This agrees with @eq:melh-term-integral.
:::

::: solution exr:melh-log
1. Since $\ln(1 + x)$ is about $x$ at 0 and grows more slowly than each power $x^\varepsilon$ at $\infty$, the integral converges for $-1 < \operatorname{Re} s < 0$. The function $x f'(x) = \frac{x}{1 + x}$ has the transform $-\frac{\pi}{\sin \pi s}$ in the same strip, by @pit:melh-strip. The rule for $x f'(x)$ gives $-s f^*(s) = -\frac{\pi}{\sin \pi s}$.
2. For $f(x) = \arctan x$ the strip is $-1 < \operatorname{Re} s < 0$ again. The function $x f'(x) = \frac{x}{1 + x^2}$ has the transform of $\frac{1}{1 + x^2}$ at $s + 1$, which is $\frac{\pi}{2 \sin(\pi(s + 1)/2)} = \frac{\pi}{2 \cos(\pi s/2)}$. So $f^*(s) = -\frac{\pi}{2s \cos(\pi s/2)}$.
3. They are the poles on the right of the strip, at $0, 1, 2, \dots$ for the logarithm and at $0, 1, 3, 5, \dots$ for $\arctan$. Each term is minus the residue of $f^*(s) x^{-s}$. For the logarithm the pole at 0 is double, with the singular part $\frac{1}{s^2}$, and gives $\ln x$. At 1 the residue of $f^*$ is $-1$, which gives $\frac1x$. So $\ln(1 + x) = \ln x + \frac1x + \cdots$ For $\arctan$ the residues of $f^*$ are $-\frac\pi2$ at 0 and $1$ at 1, so $\arctan x = \frac\pi2 - \frac1x + \cdots$
:::

::: solution exr:melh-weighted
In @thm:melh-harmonic we take $g(x) = e^{-x}$, $\lambda_n = n$ and $\mu_n = n^2$. Then $G^*(s) = \Gamma(s) \, \zeta(2s - 1)$ for $\operatorname{Re} s > 1$. The factor $\zeta(2s - 1)$ has a pole at $s = 1$ with the residue $\frac12$, and this gives $\frac{1}{2x}$. At $s = -n$ the residue of $\Gamma$ is $\frac{(-1)^n}{n!}$, so the term is $\frac{(-1)^n}{n!} \, \zeta(-2n - 1) \, x^n$. With $\zeta(-1) = -\frac{1}{12}$, $\zeta(-3) = \frac{1}{120}$ and $\zeta(-5) = -\frac{1}{252}$ the terms are $-\frac{1}{12}$, $-\frac{x}{120}$ and $-\frac{x^2}{504}$. The last one is the next term. The conditions of @thm:melh-converse hold by @eq:melh-zeta-bound and @cor:eums-vertical, as for @prop:melh-divisors.

The values $\zeta(-2n - 1) = -\frac{B_{2n+2}}{2n + 2}$ are never 0, so every pole of $\Gamma$ gives a term. In @ex:melh-theta the values are $\zeta(-2n)$, and they are 0 for $n \ge 1$.
:::

::: solution exr:melh-beta
The integrand is 0 for $y \le x$. For $y > x$ we have $y^b \big( 1 - \frac xy \big)^{b-1} \frac1y = (y - x)^{b-1}$. So the product is
$$ \int_x^\infty e^{-y} (y - x)^{b-1} \, dy = e^{-x} \int_0^\infty e^{-v} v^{b-1} \, dv = \Gamma(b) \, e^{-x} . $$
Let $\operatorname{Re} s > 0$. The transforms $f^*(s) = \Gamma(s + b)$ and $g^*(s) = \int_0^1 x^{s-1} (1 - x)^{b-1} \, dx = B(s, b)$ converge absolutely. The rule for products gives $\Gamma(s + b) \, B(s, b) = \Gamma(b) \, \Gamma(s)$.
:::

::: solution exr:melh-self
1. By @eq:frob-bessel-derivative the derivative of $y^{-\nu} J_\nu(xy)$ with respect to $y$ is $-x \, y^{-\nu} J_{\nu+1}(xy)$. For $y$ in a compact interval the integrand stays below a fixed integrable function, by @eq:melh-bessel-bound for the order $\nu + 1$. So we may differentiate under the integral:
$$ \big( y^{-\nu} F(y) \big)' = -y^{-\nu} \int_0^\infty x^{\nu+1} J_{\nu+1}(xy) \cdot x e^{-x^2/2} \, dx . $$
   We integrate by parts with $x e^{-x^2/2} = -\big( e^{-x^2/2} \big)'$. The boundary terms are 0. Since the derivative of $x^{\nu+1} J_{\nu+1}(xy)$ is $y \, x^{\nu+1} J_\nu(xy)$, the last integral is $y \, F(y)$. This is the equation.

   Hence $y^{-\nu} F(y) = K e^{-y^2/2}$ with a constant $K$. Let $y \to 0+$. Then $y^{-\nu} J_\nu(xy) \to \frac{(x/2)^\nu}{\Gamma(\nu + 1)}$, and by dominated convergence $K = \frac{2^{-\nu}}{\Gamma(\nu + 1)} \int_0^\infty x^{2\nu + 1} e^{-x^2/2} \, dx = 1$. So $F(y) = y^\nu e^{-y^2/2}$.
2. With $x = \frac{v}{\sqrt p}$ the transform is $p^{-\nu/2 - 1} \, F \big( \frac{y}{\sqrt p} \big) = p^{-\nu-1} \, y^\nu \, e^{-y^2/(2p)}$.
:::

::: solution exr:melh-bessel
1. We have $\int_0^\infty x^{\nu+1} e^{-px^2/2} J_\nu(x) \, dx = p^{-\nu-1} e^{-1/(2p)}$. Let $w = 1 + \frac{\nu - s}{2}$. Its real part is positive, because $\operatorname{Re} s < \frac12$ and $\nu > -1$. We multiply by $p^{w-1}$ and integrate over $p$. On the left $\int_0^\infty p^{w-1} e^{-px^2/2} \, dp = \Gamma(w) \, 2^w x^{-2w}$, and $\nu + 1 - 2w = s - 1$. So the left side is $2^w \, \Gamma(w) \int_0^\infty x^{s-1} J_\nu(x) \, dx$.

   The exchange is allowed by @thm:fub-fubini, if $x^{s-1} J_\nu(x)$ is integrable. Near 0 it is $O(x^{\operatorname{Re} s + \nu - 1})$ by @eq:melh-bessel-bound, and near $\infty$ it is $O(x^{\operatorname{Re} s - 3/2})$ by @eq:bsfn-leading. So it is integrable for $-\nu < \operatorname{Re} s < \frac12$.

   On the right we put $q = \frac{1}{2p}$ and get $\int_0^\infty p^{w-\nu-2} e^{-1/(2p)} \, dp = 2^{\nu+1-w} \int_0^\infty q^{\nu-w} e^{-q} \, dq = 2^{\nu+1-w} \, \Gamma \big( \frac{\nu + s}{2} \big)$. We divide by $2^w \, \Gamma(w)$. The power of 2 is $\nu + 1 - 2w = s - 1$, and this is @eq:melh-bessel-transform.
2. Let $-\nu < \operatorname{Re} s < \frac32$. We write $x^{s-1} J_\nu = x^{s-\nu-2} \cdot x^{\nu+1} J_\nu$ and integrate by parts. The boundary term at 0 is 0, since $x^{s-1} J_{\nu+1}(x) = O(x^{\operatorname{Re} s + \nu})$. So
$$ \int_0^R x^{s-1} J_\nu(x) \, dx = R^{s-1} J_{\nu+1}(R) + (\nu + 2 - s) \int_0^R x^{s-2} J_{\nu+1}(x) \, dx . $$
   The first term tends to 0 as $R \to \infty$, because $\operatorname{Re} s < \frac32$. For the second we use part 1 with $\nu + 1$ and $s - 1$. Its strip is $-\nu - 1 < \operatorname{Re} s - 1 < \frac12$, as needed. With $z = 1 + \frac{\nu - s}{2}$ the limit is
$$ 2z \cdot 2^{s-2} \, \frac{\Gamma\big( \frac{\nu + s}{2} \big)}{\Gamma(1 + z)} = 2^{s-1} \, \frac{\Gamma\big( \frac{\nu + s}{2} \big)}{\Gamma(z)} . $$
3. Since $x J_0 = (x J_1)'$, an integration by parts gives
$$ \int_0^\infty e^{-\delta x} \sqrt x \, J_0(x) \, dx = \frac12 \int_0^\infty e^{-\delta x} \frac{J_1(x)}{\sqrt x} \, dx + \delta \int_0^\infty e^{-\delta x} \sqrt x \, J_1(x) \, dx . $$
   *The first term.* By part 2 with $\nu = 1$ and $s = \frac12$ the function $\Phi(t) = \int_0^t x^{-1/2} J_1(x) \, dx$ has the limit $2^{-1/2} \, \frac{\Gamma(3/4)}{\Gamma(5/4)}$. The Laplace integral of $x^{-1/2} J_1$ is $\delta \int_0^\infty e^{-\delta t} \Phi(t) \, dt$, and it tends to the same limit by @prop:lopc-limits. Half of it is $\frac{\sqrt2 \, \Gamma(3/4)}{\Gamma(1/4)}$, since $\Gamma \big( \frac54 \big) = \frac14 \Gamma \big( \frac14 \big)$. This is the right side of @eq:melh-bessel-transform for $\nu = 0$ and $s = \frac32$, and its value is $0.4779888$.

   *The second term.* We use $J_1 = -J_0'$ and integrate by parts once more. The term is $\delta \int_0^\infty J_0(x) \big( \frac{1}{2\sqrt x} - \delta \sqrt x \big) e^{-\delta x} \, dx$. With $|J_0(x)| \le \min(1, C x^{-1/2})$ the integral is at most $1 + \frac C2 \int_1^\infty \frac{e^{-\delta x}}{x} \, dx + C$ in modulus. This grows only like $\ln \frac1\delta$, so the term tends to 0.
:::

::: solution exr:melh-j-zero
1. We have $J_0 = \frac{(x J_1)'}{x}$, and an integration by parts gives $\int_1^t J_0 \, dx = J_1(t) - J_1(1) + \int_1^t \frac{J_1(x)}{x} \, dx$. Since $J_1(x) = O(x^{-1/2})$ by @eq:bsfn-leading, the limit exists. We call it $\ell$, and let $\Phi(t) = \int_0^t J_0(x) \, dx$. For $s > 0$ we have $\mathcal{L}J_0(s) = s \, \mathcal{L}\Phi(s)$, and by @prop:lopc-limits this tends to $\ell$ as $s \to 0+$. By @eq:lopc-bessel, $\mathcal{L}J_0(s) = \frac{1}{\sqrt{1 + s^2}} \to 1$. So $\ell = 1$.
2. With $v = xy$ the integral is $\frac1y \int_0^\infty J_0(v) \, dv = \frac1y$. We can write it as $\int_0^\infty \frac1x \, J_0(xy) \, x \, dx$, so $\frac1x$ is its own transform of order 0, as an improper integral. It is not in the space, since $\int_0^\infty \frac{1}{x^2} \, x \, dx = \infty$.
3. By @eq:frob-bessel-three-term, $J_{n-1} - J_{n+1} = 2 J_n'$. For $n \ge 1$ the function $J_n$ is 0 at 0 and tends to 0 at $\infty$, so $\int_0^\infty J_{n+1} \, dx = \int_0^\infty J_{n-1} \, dx$. Also $\int_0^\infty J_1 \, dx = -\int_0^\infty J_0' \, dx = J_0(0) = 1$. So all the integrals are 1.
:::

::: solution exr:melh-space
1. Here $d = 3$, $\nu = \frac12$ and $f_0(r) = \sqrt r \, F(r)$. With $J_{1/2}(x) = \sqrt{\frac{2}{\pi x}} \sin x$ we have $J_{1/2}(2\pi r\varrho) = \frac{\sin(2\pi r\varrho)}{\pi \sqrt{r\varrho}}$. The integral for $\mathcal{H}_{1/2} f_0(2\pi\varrho)$ is
$$ \int_0^\infty \sqrt r \, F(r) \, \frac{\sin(2\pi r\varrho)}{\pi \sqrt{r\varrho}} \, r \, dr = \frac{1}{\pi \sqrt\varrho} \int_0^\infty F(r) \sin(2\pi r\varrho) \, r \, dr . $$
   It converges absolutely by the assumption. So it is the transform for almost every $\varrho$, by part 3 of @thm:melh-hankel-plancherel. The factor $2\pi \varrho^{-1/2}$ of @eq:melh-radial gives the claim.

   Let $g(r) = r F(r)$ and $G(\varrho) = \varrho \, \hat f(\xi) = 2 \int_0^\infty g(r) \sin(2\pi r\varrho) \, dr$. In polar coordinates the squares of the two norms are $4\pi \int_0^\infty |g|^2 \, dr$ and $4\pi \int_0^\infty |G|^2 \, d\varrho$. So Plancherel's theorem is $\int_0^\infty |G(\varrho)|^2 \, d\varrho = \int_0^\infty |g(r)|^2 \, dr$. The sine transform on the half-line is unitary.
2. For $b > 0$ we have $\int_0^\infty r e^{-r} \sin(br) \, dr = \operatorname{Im} \frac{1}{(1 - ib)^2} = \frac{2b}{(1 + b^2)^2}$. With $b = 2\pi\varrho$ this gives $\hat f(\xi) = \frac{8\pi}{(1 + 4\pi^2 \varrho^2)^2}$. The square of the norm of $f$ is $4\pi \int_0^\infty e^{-2r} r^2 \, dr = \pi$. The other side is
$$ 4\pi \int_0^\infty \frac{64\pi^2 \varrho^2}{(1 + 4\pi^2 \varrho^2)^4} \, d\varrho = 32 \int_0^\infty \frac{b^2}{(1 + b^2)^4} \, db = 32 \cdot \frac{\pi}{32} = \pi . $$
:::

::: solution exr:melh-binomial
Let $\varphi(s) = \frac{\Gamma(a + s)}{\Gamma(a) \, \Gamma(1 + s)}$. Then $\varphi(k) = \frac{(a)_k}{k!}$ and $\sum \varphi(k) (-x)^k = (1 + x)^{-a}$ for $0 < x < 1$. Let $0 < \delta < \min(a, 1)$. The function $\varphi$ is holomorphic in a neighborhood of $\operatorname{Re} s \ge -\delta$.

*The bound.* By @cor:eums-ratio, $|\varphi(s)| \le K |s|^{a-1}$ for $\operatorname{Re} s \ge -\delta$ and large $|s|$. On the compact rest of the half-plane $\varphi$ is bounded. A power of $|s|$ is at most a constant times $e^{\varepsilon |u| + \varepsilon |v|}$ for each $\varepsilon > 0$, and $|u| \le u + 2\delta$. So @eq:melh-ramanujan-bound holds with $P = A = 1$.

*The formula.* For $0 < \operatorname{Re} s < \delta$ the theorem and the reflection formula give
$$ \int_0^\infty \frac{x^{s-1}}{(1 + x)^a} \, dx = \frac{\pi}{\sin \pi s} \cdot \frac{\Gamma(a - s)}{\Gamma(a) \, \Gamma(1 - s)} = \frac{\Gamma(s) \, \Gamma(a - s)}{\Gamma(a)} . $$
The integral converges absolutely for $0 < \operatorname{Re} s < a$, and both sides are holomorphic there. By the identity theorem they are equal in the whole strip.
:::

::: solution exr:melh-log-periodic
*The transform.* Let $g(x) = \frac{x}{1 + x}$, so $S(x) = \sum_{k \ge 0} g(2^{-k} x)$. By @pit:melh-strip, $g^*(s) = -\frac{\pi}{\sin \pi s}$ for $-1 < \operatorname{Re} s < 0$. As in @ex:melh-binary, $\Lambda(s) = \frac{1}{1 - 2^s}$ there, so
$$ S^*(s) = -\frac{\pi}{\sin(\pi s) \, (1 - 2^s)} \qquad (-1 < \operatorname{Re} s < 0) . $$
Since $g(x) \le \min(1, x) \le x^{1/2}$, $S$ is continuous by part 2 of @thm:melh-harmonic with $\sigma = -\frac12$. On $\operatorname{Re} s = -\frac12$ the transform decays like $e^{-\pi|t|}$. So @thm:melh-inversion applies.

*The line.* We move it to $\operatorname{Re} s = \sigma$ with $0 < \sigma < 1$. The horizontal sides are at $\operatorname{Im} s = \pm \frac{(2n + 1)\pi}{\ln 2}$. There $|1 - 2^s| > 1$ and $|\sin \pi s| \ge \sinh \pi |{\operatorname{Im} s}|$, so they tend to 0. The poles are $\chi_j = \frac{2\pi i j}{\ln 2}$ with $j \in \mathbb{Z}$, and each residue counts with a minus sign.

*The pole at 0.* We have $\frac{\pi}{\sin \pi s} = \frac1s + O(s)$ and $1 - 2^s = -s \ln 2 \, \big( 1 + \frac{s \ln 2}{2} + O(s^2) \big)$. So $S^*(s) \, x^{-s} = \frac{1}{s^2 \ln 2} \big( 1 - \frac{s \ln 2}{2} - s \ln x + O(s^2) \big)$, and minus the residue is $\frac{\ln x}{\ln 2} + \frac12$.

*The other poles.* The derivative of $1 - 2^s$ at $\chi_j$ is $-\ln 2$, and $\sin \pi\chi_j = i \sinh \frac{2\pi^2 j}{\ln 2}$. With $v = \frac{\ln x}{\ln 2}$, minus the residue is $\frac{i\pi}{\ln 2} \cdot \frac{e^{-2\pi i j v}}{\sinh(2\pi^2 j/\ln 2)}$. The terms for $j$ and $-j$ together are $\frac{2\pi}{\ln 2} \cdot \frac{\sin 2\pi j v}{\sinh(2\pi^2 j/\ln 2)}$. Their sum over $j \ge 1$ is $P(v)$.

*The rest.* The integral on $\operatorname{Re} s = \sigma$ is at most a constant times $x^{-\sigma}$. This proves @eq:melh-log-periodic for $0 < \sigma < 1$, and for smaller $\sigma$ the claim is weaker. One can compute the integral. There $-\frac{1}{1 - 2^s} = \sum_{m \ge 1} 2^{-ms}$, so it is $\sum_{m \ge 1} \frac{1}{1 + 2^m x}$. This is less than $\frac1x$.
:::

::: solution exr:melh-weber
1. The product of the two series is
$$ J_\nu(ax) \, J_\nu(bx) = \sum_{m, n \ge 0} \frac{(-1)^{m+n} \, (a/2)^{\nu+2m} \, (b/2)^{\nu+2n}}{m! \, n! \, \Gamma(\nu + m + 1) \, \Gamma(\nu + n + 1)} \, x^{2\nu + 2m + 2n} , $$
   and $\int_0^\infty e^{-p^2 x^2} x^{2\nu + 2m + 2n + 1} \, dx = \frac{\Gamma(\nu + m + n + 1)}{2 \, p^{2(\nu + m + n + 1)}}$. If we may integrate term by term, the left side of @eq:melh-weber is
$$ \frac{(AB)^{\nu/2}}{2p^2} \sum_{m, n \ge 0} (-1)^{m+n} c_{mn} A^m B^n , \qquad c_{mn} = \frac{\Gamma(\nu + m + n + 1)}{m! \, n! \, \Gamma(\nu + m + 1) \, \Gamma(\nu + n + 1)} . $$
2. We have $\frac{a^2 + b^2}{4p^2} = A + B$ and $\frac{ab}{2p^2} = 2 \sqrt{AB}$. So the right side is
$$ \frac{(AB)^{\nu/2}}{2p^2} \, e^{-A} e^{-B} \sum_{k \ge 0} \frac{(AB)^k}{k! \, \Gamma(\nu + k + 1)} . $$
   The coefficient of $A^m B^n$ in the product of the three series is $(-1)^{m+n} d_{mn}$ with
$$ d_{mn} = \sum_{k=0}^{\min(m, n)} \frac{1}{(m - k)! \, (n - k)! \, k! \, \Gamma(\nu + k + 1)} = \frac{1}{m! \, n! \, \Gamma(\nu + 1)} \sum_{k=0}^n \frac{(-n)_k \, (-m)_k}{(\nu + 1)_k \, k!} . $$
   Here we used $\frac{n!}{(n - k)!} = (-1)^k (-n)_k$. By @cor:hygf-vandermonde with $b = -m$ and $c = \nu + 1$ the last sum is $\frac{(\nu + 1 + m)_n}{(\nu + 1)_n} = \frac{\Gamma(\nu + m + n + 1) \, \Gamma(\nu + 1)}{\Gamma(\nu + m + 1) \, \Gamma(\nu + n + 1)}$. So $d_{mn} = c_{mn}$.

   *The exchange.* All $c_{mn}$ are positive. By @thm:fub-tonelli the sum of the integrals of the moduli is $\frac{(AB)^{\nu/2}}{2p^2} \sum c_{mn} A^m B^n$. By the same identity without the signs, the double sum is $e^{A + B} \sum_k \frac{(AB)^k}{k! \, \Gamma(\nu + k + 1)} < \infty$. So the term by term integration is allowed.
3. As $b \to 0+$, $b^{-\nu} J_\nu(bx) \to \frac{(x/2)^\nu}{\Gamma(\nu + 1)}$, and by @eq:melh-bessel-bound the limit may be taken under the integral. On the right $b^{-\nu} I_\nu \big( \frac{ab}{2p^2} \big) \to \frac{1}{\Gamma(\nu + 1)} \big( \frac{a}{4p^2} \big)^\nu$. We get
$$ \int_0^\infty x^{\nu+1} e^{-p^2 x^2} J_\nu(ax) \, dx = \frac{a^\nu}{(2p^2)^{\nu+1}} \, e^{-a^2/(4p^2)} . $$
   This is part 2 of @exr:melh-self with $2p^2$ in place of $p$.
:::

::: solution exr:melh-muntz
Let $V = \int_0^\infty |f'(t)| \, dt$, which is finite by the assumptions, and let $F(x) = \sum_{n \ge 1} f(nx)$ and $H(x) = F(x) - \frac Ix$.

*The hint.* For $(n - 1)x \le t \le nx$ we have $|f(nx) - f(t)| \le \int_{(n-1)x}^{nx} |f'|$. We integrate over $t$ and get $\big| x f(nx) - \int_{(n-1)x}^{nx} f \big| \le x \int_{(n-1)x}^{nx} |f'|$. The sum over $n$ gives $|x F(x) - I| \le xV$. So $|H(x)| \le V$ for all $x > 0$.

*Convergence.* For $x \ge 1$, $|F(x)| \le \sum C (nx)^{-\alpha} = C \zeta(\alpha) \, x^{-\alpha}$, so $H(x) = O(\frac1x)$ as $x \to \infty$. Hence $\int_0^\infty x^{s-1} H(x) \, dx$ converges absolutely for $0 < \operatorname{Re} s < 1$.

*The formula to the right of 1.* The transform $f^*$ converges absolutely for $0 < \operatorname{Re} s < \alpha$. By @thm:melh-harmonic, $\zeta(s) f^*(s) = \int_0^\infty x^{s-1} F(x) \, dx$ for $1 < \operatorname{Re} s < \alpha$. With $\int_0^1 x^{s-1} \, \frac Ix \, dx = \frac{I}{s - 1}$ this is
$$ \zeta(s) f^*(s) = \int_0^1 x^{s-1} H(x) \, dx + \frac{I}{s - 1} + \int_1^\infty x^{s-1} F(x) \, dx . $$

*The continuation.* The first integral is holomorphic for $\operatorname{Re} s > 0$, because $H$ is bounded, and the last one for $\operatorname{Re} s < \alpha$. So by the identity theorem the equation holds for $0 < \operatorname{Re} s < \alpha$, $s \ne 1$. For $0 < \operatorname{Re} s < 1$ we have $\frac{I}{s - 1} = -\int_1^\infty x^{s-1} \, \frac Ix \, dx$. The last two terms together are $\int_1^\infty x^{s-1} H(x) \, dx$, and this proves @eq:melh-muntz.

*The example.* For $f(x) = e^{-x}$ we have $I = 1$, and the formula is
$$ \Gamma(s) \, \zeta(s) = \int_0^\infty x^{s-1} \Big( \frac{1}{e^x - 1} - \frac1x \Big) dx \qquad (0 < \operatorname{Re} s < 1) . $$
So the function $\Gamma(s) \zeta(s)$ has a meaning as a transform on the left of its pole too, for another function. This is @pit:melh-strip again.
:::

::: solution exr:melh-eta
1. We have $L(x) = -\sum_{n \ge 1} \sum_{k \ge 1} \frac1k \, e^{-nkx}$. This is a harmonic sum over the pairs $(n, k)$ with the amplitudes $-\frac1k$ and the frequencies $nk$. For $\sigma > 1$, $\sum \frac1k (nk)^{-\sigma} = \zeta(\sigma) \zeta(\sigma + 1) < \infty$, so $L$ is continuous and $L^*(s) = -\Gamma(s) \zeta(s) \zeta(s + 1)$ for $\operatorname{Re} s > 1$.

   *The poles.* At $s = 1$ there is a simple pole of $\zeta(s)$. At $s = 0$ both $\Gamma(s)$ and $\zeta(s + 1)$ have a pole, so the pole is double. At $s = -1$ there is a simple pole. For $n \ge 2$ one of the numbers $-n$ and $1 - n$ is a negative even integer, so $\zeta(-n) \zeta(1 - n) = 0$, and there is no pole at $-n$.
2. We put $s = 1 + \varepsilon$ in @eq:gz-asymmetric. The left side is $\zeta(-\varepsilon) = \zeta(0) - \varepsilon \zeta'(0) + O(\varepsilon^2)$. On the right $\cos \frac{\pi(1 + \varepsilon)}{2} = -\frac{\pi\varepsilon}{2} + O(\varepsilon^3)$, and $\Gamma(1 + \varepsilon) \, \zeta(1 + \varepsilon) = (1 - \gamma\varepsilon) \big( \frac1\varepsilon + \gamma \big) + O(\varepsilon) = \frac1\varepsilon + O(\varepsilon)$. So the right side is
$$ -2 \cdot \frac{1}{2\pi} \cdot \frac\pi2 \, \big( 1 - \varepsilon \ln 2\pi \big) + O(\varepsilon^2) = -\frac12 + \frac\varepsilon2 \ln 2\pi + O(\varepsilon^2) . $$
   Hence $\zeta'(0) = -\frac12 \ln 2\pi$.
3. The bounds for @thm:melh-converse are as in the proof of @prop:melh-divisors. We take $M$ not an integer. The residues of $L^*(s) x^{-s}$ are:

   - at 1: $-\zeta(2) \, \frac1x = -\frac{\pi^2}{6x}$;
   - at 0: here $\Gamma(s) \zeta(s + 1) = \frac{1}{s^2} + O(1)$ and $\zeta(s) x^{-s} = -\frac12 + s \big( \zeta'(0) + \frac12 \ln x \big) + O(s^2)$, so the residue is $\frac12 \ln 2\pi - \frac12 \ln x$;
   - at $-1$: $-(-1) \, \zeta(-1) \zeta(0) \, x = \frac{x}{24}$.

   There are no other poles, so @eq:melh-eta holds for each $M$.
4. Let $\Xi(s) = \Gamma(s) \zeta(s) \zeta(s + 1)$. By @eq:gz-asymmetric, $\Gamma(s) \zeta(s) = \frac{(2\pi)^s \zeta(1 - s)}{2 \cos(\pi s/2)}$, so
$$ \Xi(s) = (2\pi)^s \, \frac{\zeta(1 - s) \, \zeta(1 + s)}{2 \cos(\pi s/2)} , \qquad \Xi(-s) = (2\pi)^{-2s} \, \Xi(s) . $$
   Let $c > 1$ be not an integer. The error in part 3 with $M = c$ is $-\frac{1}{2\pi i} \int_{\operatorname{Re} s = -c} \Xi(s) \, x^{-s} \, ds$. We change $s$ into $-s$ and use the symmetry:
$$ -\frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Xi(-s) \, x^s \, ds = -\frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Xi(s) \, \Big( \frac{4\pi^2}{x} \Big)^{-s} \, ds = L \Big( \frac{4\pi^2}{x} \Big) . $$
   The last step is @thm:melh-inversion for $L$. For $x = 1$ the error is $L(4\pi^2) \approx -e^{-4\pi^2} = -7.2 \cdot 10^{-18}$.
:::

::: solution exr:melh-compute
1. For $P$ in @eq:melh-log-periodic the term with $j = 2$ is smaller than the first by a factor of about $4 \cdot 10^{-13}$. So the amplitude is $\frac{2\pi}{\ln 2 \, \sinh(2\pi^2/\ln 2)} = 7.774892515 \cdot 10^{-12}$. For $P$ in @eq:melh-binary the first term has the amplitude $\frac{2}{\ln 2} \big| \Gamma \big( \frac{2\pi i}{\ln 2} \big) \big| = 1.573157701 \cdot 10^{-6}$, and the second one $7.3 \cdot 10^{-13}$. This changes the seventh digit. We look for the extreme values with Newton's method for $P'(v) = 0$. The minimum is $-1.573158209 \cdot 10^{-6}$ at $v = 0.611104$, and the maximum is $1.573157193 \cdot 10^{-6}$ at $v = 0.111104$. So $\max |P| = 1.573158209 \cdot 10^{-6}$.
2. We take $x = 2^{10 + i/8}$ and 160 terms of each sum, with 30 decimal digits. From $S(x)$ we subtract $\frac{\ln x}{\ln 2} + \frac12$ and the rest $\sum_{m \ge 1} \frac{1}{1 + 2^m x}$ of the solution of @exr:melh-log-periodic. From $B(x)$ we subtract $\log_2 x + \frac{\gamma}{\ln 2} + \frac12$. There the rest $\sum e^{-2^k x}$ is below $10^{-800}$.

   | $i$ | from $S$ | from $B$ |
   | --- | --- | --- |
   | 0 | $0$ | $1.205156 \cdot 10^{-6}$ |
   | 1 | $5.497679 \cdot 10^{-12}$ | $1.567164 \cdot 10^{-6}$ |
   | 2 | $7.774893 \cdot 10^{-12}$ | $1.011150 \cdot 10^{-6}$ |
   | 3 | $5.497679 \cdot 10^{-12}$ | $-1.371818 \cdot 10^{-7}$ |
   | 4 | $0$ | $-1.205155 \cdot 10^{-6}$ |
   | 5 | $-5.497679 \cdot 10^{-12}$ | $-1.567166 \cdot 10^{-6}$ |
   | 6 | $-7.774893 \cdot 10^{-12}$ | $-1.011151 \cdot 10^{-6}$ |
   | 7 | $-5.497679 \cdot 10^{-12}$ | $1.371830 \cdot 10^{-7}$ |

   *With 53 binary digits.* The sums are near 10 to 12, so the rounding errors are near $10^{-15}$. The function from $B$ has about nine correct digits. The function from $S$ is visible too, with three correct digits, for example $7.774 \cdot 10^{-12}$ for $i = 2$. But one sees it only after one has subtracted the rest $\sum \frac{1}{1 + 2^m x}$, which is near $\frac1x \approx 10^{-3}$. A plot of $S(x) - \frac{\ln x}{\ln 2} - \frac12$ shows only this rest.
:::

::: solution exr:melh-lean
The library has the rule for the dilation. For the exponential function the integral of $\Gamma$ is itself written as a Mellin transform.

```lean
import Mathlib.Analysis.SpecialFunctions.Gamma.Deriv

theorem mellin_dilation (f : ℝ → ℂ) (s : ℂ) {l : ℝ} (hl : 0 < l) :
    mellin (fun x => f (l * x)) s = (l : ℂ) ^ (-s) * mellin f s :=
  mellin_comp_mul_left f s hl

theorem mellin_exp (s : ℂ) (hs : 0 < s.re) {l : ℝ} (hl : 0 < l) :
    mellin (fun x => ((Real.exp (-(l * x)) : ℝ) : ℂ)) s = (l : ℂ) ^ (-s) * Complex.Gamma s := by
  rw [Complex.Gamma_eq_integral hs, Complex.GammaIntegral_eq_mellin]
  exact mellin_dilation (fun x => ((Real.exp (-x) : ℝ) : ℂ)) s hl
```
:::
