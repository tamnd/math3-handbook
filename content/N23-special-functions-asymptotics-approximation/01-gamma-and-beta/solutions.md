---
title: Solutions
---

## Check yourself

::: answer chk:gmfn-opening
1. Both quotients are $1 + 0.1 \sin \frac\pi2 = 1.1$, because the sine has the period 1 in $x$.
2. $f(x) = \Gamma(x) \cos^2 \pi x$ is one such function. The factor $\cos^2 \pi x$ has the period 1, is 1 at 1, and is 0 at $\frac12$.
3. The quotient $P = f / \Gamma$ has the period 1. So $P(x) = P(x + n)$ for each integer $n \ge 0$, and the right side tends to the limit $c$. Hence $P(x) = c$ for each $x$.
:::

::: answer chk:gmfn-bohr-mollerup
1. Yes. Its logarithm is $(x - 1) \ln 2 + \ln \Gamma(x)$, a linear function plus a convex function. Also $f(1) = 1$. The functional equation fails, since $f(x + 1) = 2x f(x)$.
2. $L_n(1) = \frac{n \cdot n!}{(n + 1)!} = \frac{n}{n + 1}$ is the lower bound. The upper bound is $\frac{n}{n + 1} \big( 1 + \frac1n \big) = 1$, and this is the exact value.
3. It is used in the continuation of $v$. The formula $v(z) = v(z + 1)/z$ gives a pole at 0 if $v(1) \ne 0$. With $v(1) = 0$ the singularity is removable, and the next steps to the left give no poles.
:::

::: answer chk:gmfn-digamma
1. $\psi(\frac52) = \psi(\frac12) + 2 + \frac23 = \frac83 - \gamma - 2 \ln 2 = 0.7031566$.
2. $\psi'(1) = \sum_{n \ge 1} \frac{1}{n^2} = \frac{\pi^2}{6}$. In @eq:gmfn-digamma-series one term is $-\frac{1}{z + n}$, and all other terms are holomorphic near $-n$. So the residue is $-1$.
3. For real $z \ne 0$ the integral is $\frac1z$, and for $z = 0$ it is 0. There is no common integrable bound near 0. For $t > 0$ the largest value of $z e^{-tz^2}$ over real $z$ is $(2et)^{-1/2}$, at $z = (2t)^{-1/2}$. This is not integrable near $\infty$. Also, for $\operatorname{Re} z^2 < 0$ the integral does not exist.
:::

::: answer chk:gmfn-multiplication
1. For $m = 4$ the value is $\frac{(2\pi)^{3/2}}{\sqrt4} = \pi \sqrt{2\pi}$. By reflection, $\Gamma(\frac14) \Gamma(\frac34) = \pi / \sin \frac\pi4 = \pi \sqrt2$, and $\Gamma(\frac12) = \sqrt\pi$. The product is the same.
2. No. The sums are $3$ and $2$, so the factor number $n$ is $1 + \frac1n + O(\frac{1}{n^2})$. The product of the first $N$ factors grows like a constant times $N$.
3. The factor with $n = 2$ is 0, so the product is 0. The theorem applies because $-2 + 5 = 1 + 2$. It gives $\frac{\Gamma(1) \Gamma(2)}{\Gamma(-2) \Gamma(5)}$, and this is 0 because $\frac{1}{\Gamma(-2)} = 0$.
:::

::: answer chk:gmfn-gauss-digamma
1. By @prop:gmfn-digamma-reflection with $z = \frac14$, $\psi(\frac34) = \psi(\frac14) + \pi \cot \frac\pi4 = \psi(\frac14) + \pi = -1.0858609$.
2. The cotangent is 0, and the sum has one term, $\cos \pi \cdot \ln 4 = -2 \ln 2$. So the formula gives $-\gamma - \ln 2 - \ln 2$, and this is $\psi(\frac12)$.
3. No. There is one coefficient, $c_1 = 1$, and the sum of the coefficients is not 0. The series diverges like the harmonic series.
:::

::: answer chk:gmfn-dirichlet
1. With $a_0 = \dots = a_d = 1$ the volume is $\frac{1}{\Gamma(d + 1)} = \frac{1}{d!}$.
2. Here $a_1 = a_2 = a_3 = 2$ and $a_0 = 1$. The integral is $\frac{1}{\Gamma(7)} = \frac{1}{720}$.
3. With $p = \frac12$ and $d = 2$ the area is $\frac{(2\Gamma(3))^2}{\Gamma(5)} = \frac{16}{24} = \frac23$. The integral is $4 \int_0^1 (1 - \sqrt x)^2 \, dx = 4 \big( 1 - \frac43 + \frac12 \big) = \frac23$.
:::

::: answer chk:gmfn-hankel
1. The integrand is holomorphic in the upper half-plane, and it is small far to the left. So Cauchy's theorem gives the integral 0 for each such contour, but $\frac{1}{\Gamma(z)}$ is not 0 for most $z$. The contour must go round 0, from one side of the cut to the other.
2. For $z \ne 0$ the function $t^{-z-1}$ is the derivative of $-\frac1z t^{-z}$. The boundary terms are 0 because of $e^t$. So $\frac{1}{2\pi i} \int_H e^t t^{-z-1} \, dt = \frac1z \cdot \frac{1}{2\pi i} \int_H e^t t^{-z} \, dt$.
3. In @prop:gmfn-cauchy-beta we take $a = 2$ and $b = 1$. The value is $\pi \, 2^{-1} \, \frac{\Gamma(2)}{\Gamma(2) \Gamma(1)} = \frac\pi2$.
:::

::: answer chk:gmfn-incomplete
1. $(\frac12)_3 = \frac12 \cdot \frac32 \cdot \frac52 = \frac{15}{8}$, and $(-2)_4 = (-2)(-1) \cdot 0 \cdot 1 = 0$.
2. The first integral is $\frac{\sqrt\pi}{2} \operatorname{erfc}(0) = \frac{\sqrt\pi}{2}$. With $t = \sqrt2 \, s$ the second integral is $\sqrt{\frac\pi2} \, \operatorname{erfc} \big( \frac{x}{\sqrt2} \big)$.
3. The integral $\int_x^\infty e^{-t} t^{-1} \, dt$ does not reach the point 0, where $t^{-1}$ is not integrable. As $x \to 0^+$ it tends to $\infty$ like $-\ln x$, since $\int_x^1 t^{-1} \, dt = -\ln x$ and $\int_0^1 \frac{1 - e^{-t}}{t} \, dt$ is finite.
:::

::: answer chk:gmfn-computing
1. The relative error is about $\frac{x(x + 1)}{2n} = \frac{0.375}{n}$ by @exr:gmfn-gauss-error. So $n$ must be about $375\,000$.
2. We have $c = m + 2$ and $|w| = 3$. So $c = 10$ and $m = 8$.
3. The nodes are $\pm (k + \frac12) h$. A change of the sign of $u$ changes $1 + iu$ to its conjugate. For real $z$ the terms are then conjugate too. So the sum is twice the real part of the sum over $k \ge 0$, and this needs half of the exponentials.
:::

## Exercises

::: solution exr:gmfn-values
The rule $\Gamma(x + 1) = x \Gamma(x)$ gives $\Gamma(\frac72) = \frac52 \cdot \frac32 \cdot \frac12 \sqrt\pi = \frac{15}{8} \sqrt\pi = 3.3233510$. In the other direction, $\Gamma(\frac12) = (-\frac12)(-\frac32) \Gamma(-\frac32)$. So $\Gamma(-\frac32) = \frac43 \sqrt\pi = 2.3632718$.
:::

::: solution exr:gmfn-quartic-integral
With $u = x^4$ we have $dx = \frac14 u^{-3/4} \, du$, and the integral is $\frac14 \int_0^1 u^{-3/4} (1 - u)^{-1/2} \, du = \frac14 B(\frac14, \frac12)$. By @prop:gz-beta-gamma this is $\frac{\sqrt\pi \, \Gamma(1/4)}{4 \Gamma(3/4)}$. The reflection formula gives $\Gamma(\frac34) = \frac{\pi \sqrt2}{\Gamma(1/4)}$. So the value is $\frac{\sqrt\pi \, \Gamma(1/4)^2}{4\pi \sqrt2} = \frac{\Gamma(1/4)^2}{4\sqrt{2\pi}} = 1.3110288$.
:::

::: solution exr:gmfn-product-log-convex
1. $\ln (fg) = \ln f + \ln g$ is a sum of convex functions. The logarithm of $c^x f(x)$ is $x \ln c + \ln f(x)$, a linear function plus a convex function.
2. The logarithm of $1/f$ is $-\ln f$. This is convex only if $\ln f$ is linear, since $\ln f$ is convex. So $f = \Gamma$ on $(0, \infty)$ is an example, and $f(x) = e^{x^2}$ is a simpler one.
:::

::: solution exr:gmfn-digamma-half-integers
Part 3 of @thm:gmfn-digamma-series, used $n$ times, gives $\psi(n + \frac12) = \psi(\frac12) + \sum_{k=1}^{n} \frac{1}{k - \frac12}$, and $\frac{1}{k - 1/2} = \frac{2}{2k - 1}$. The value $\psi(\frac12)$ is in @eq:gmfn-digamma-half. For $n = 3$ this is $-1.9635100 + 2 (1 + \frac13 + \frac15) = 1.1031566$.
:::

::: solution exr:gmfn-sum-log-convex
1. The weighted inequality of the two means is $u^\lambda v^{1-\lambda} \le \lambda u + (1 - \lambda) v$ for $u, v > 0$. We use it for $u = \frac{a}{a + c}$, $v = \frac{b}{b + d}$ and for $u = \frac{c}{a + c}$, $v = \frac{d}{b + d}$. The sum of the two right sides is $\lambda + (1 - \lambda) = 1$. We multiply by $(a + c)^\lambda (b + d)^{1-\lambda}$.
2. Let $h = f + g$ and $z = \lambda x + (1 - \lambda) y$. By @eq:gmfn-log-convex and part 1, $h(z) \le f(x)^\lambda f(y)^{1-\lambda} + g(x)^\lambda g(y)^{1-\lambda} \le h(x)^\lambda h(y)^{1-\lambda}$.
3. The inequality @eq:gmfn-log-convex has only the three numbers $f(x)$, $f(y)$ and $f(\lambda x + (1 - \lambda) y)$, and it stays true in the limit. For fixed $t > 0$ the function $x \mapsto e^{-t} t^{x-1}$ is log-convex, because its logarithm is linear in $x$. For $x > 0$, $\Gamma(x)$ is the limit of the integrals over $[\frac1n, n]$. Each of these is the limit of its Riemann sums, and by part 2 these finite sums are log-convex.
:::

::: solution exr:gmfn-log-integral
1. By @eq:gmfn-gamma-derivatives with $z = 1$ and $n = 1$, the integral is $\Gamma'(1) = \psi(1) \Gamma(1) = -\gamma$.
2. For $n = 2$ it is $\Gamma''(1)$. From $\Gamma' = \psi \Gamma$ we get $\Gamma'' = (\psi' + \psi^2) \Gamma$. By @eq:gmfn-polygamma, $\psi'(1) = \sum_{n \ge 1} n^{-2} = \frac{\pi^2}{6}$. So the value is $\gamma^2 + \frac{\pi^2}{6} = 1.9781120$.
3. We integrate by parts on both sides of 1. On $(0, 1)$ we use the primitive $1 - e^{-t}$ of $e^{-t}$: $\int_0^1 e^{-t} \ln t \, dt = \big[ (1 - e^{-t}) \ln t \big]_0^1 - \int_0^1 \frac{1 - e^{-t}}{t} \, dt$, and the bracket is 0. On $(1, \infty)$ we use the primitive $-e^{-t}$: $\int_1^\infty e^{-t} \ln t \, dt = \int_1^\infty \frac{e^{-t}}{t} \, dt$. The sum is $-\gamma$ by part 1.
:::

::: solution exr:gmfn-raabe
1. Let $J$ be the integral. It converges, since $\ln \sin \pi x$ is at most $|\ln x| + |\ln (1 - x)|$ plus a constant in modulus. Then $J = \ln 2 + \int_0^1 \ln \sin \frac{\pi x}{2} \, dx + \int_0^1 \ln \cos \frac{\pi x}{2} \, dx$. The substitution $x \mapsto 1 - x$ shows that the last two integrals are equal. The first of them is $2 \int_0^{1/2} \ln \sin \pi y \, dy = J$, by the symmetry about $\frac12$. So $J = \ln 2 + 2J$, and $J = -\ln 2$.
2. Since $\ln \Gamma(x) = \ln \Gamma(x + 1) - \ln x$, the integral $I$ converges. With $x \mapsto 1 - x$ and the reflection formula, $2I = \int_0^1 \ln \big( \Gamma(x) \Gamma(1 - x) \big) \, dx = \ln \pi - J = \ln 2\pi$.
3. Let $R(x) = \int_x^{x+1} \ln \Gamma(t) \, dt$. Then $R'(x) = \ln \Gamma(x + 1) - \ln \Gamma(x) = \ln x$, so $R(x) = x \ln x - x + C$. As $x \to 0^+$, $R(x) \to I$. So $C = I = \frac12 \ln 2\pi$.
:::

::: solution exr:gmfn-cosine-product
The factor number $n$ is $\frac{(n + \frac12 - z)(n + \frac12 + z)}{(n + \frac12)^2}$. The sums in @thm:gmfn-rational-product are both 1. So the product is $\frac{\Gamma(1/2)^2}{\Gamma(\frac12 - z) \Gamma(\frac12 + z)}$. The reflection formula at $\frac12 + z$ gives $\Gamma(\frac12 + z) \Gamma(\frac12 - z) = \frac{\pi}{\sin \pi(\frac12 + z)} = \frac{\pi}{\cos \pi z}$ if $z - \frac12$ is not an integer. So the product is $\cos \pi z$. If $z - \frac12$ is an integer, then one factor of the product is 0, and $\cos \pi z = 0$ too.
:::

::: solution exr:gmfn-odd-series
The partial fractions are $\frac{1}{(2n + 1)(4n + 1)} = \frac12 \Big( \frac{1}{n + 1/4} - \frac{1}{n + 1/2} \Big)$. By @cor:gmfn-rational-series the sum is $\frac12 \big( \psi(\frac12) - \psi(\frac14) \big)$. With $\psi(\frac12) = -\gamma - 2 \ln 2$ and $\psi(\frac14) = -\gamma - \frac\pi2 - 3 \ln 2$ this is $\frac\pi4 + \frac12 \ln 2 = 1.1319718$.
:::

::: solution exr:gmfn-digamma-shape
1. By @eq:gmfn-polygamma, $\psi'(x) = \sum_{n \ge 0} (n + x)^{-2} > 0$ and $\psi''(x) = -2 \sum_{n \ge 0} (n + x)^{-3} < 0$.
2. The function $t^{-2}$ is strictly decreasing, so $(n + x)^{-2} > \int_{n + x}^{n + x + 1} t^{-2} \, dt$. The sum over $n$ is $\int_x^\infty t^{-2} \, dt = \frac1x$.
3. We have $4\pi \varepsilon < 0.0629$ and $4\pi^2 \varepsilon < 0.1974$. Since $2 \sqrt{0.02 \cdot 0.05} > 0.0632$, the inequality of the two means gives $4\pi \varepsilon |\psi| \le 0.02 + 0.05 \psi^2$. So it is enough that $0.945 \psi^2 + 0.995 \psi' > 0.2174$. For $x \le 4$, part 2 gives $0.995 \psi' > 0.995 \cdot \frac14 > 0.248$. For $x \ge 4$, $\psi(x) \ge \psi(4) = \frac{11}{6} - \gamma > 1.25$, and $0.945 \psi^2 > 1.4$. In the formula for $f''/\Gamma$ in @pit:gmfn-convex-not-enough we have $\Gamma''/\Gamma = \psi^2 + \psi'$ and $\Gamma'/\Gamma = \psi$. So $f''/\Gamma$ is at least the difference of the two sides, and $f'' > 0$.
:::

::: solution exr:gmfn-p-ellipsoids
1. The map $x_i = r_i y_i$ takes $B_p^d$ onto the set, and it multiplies volumes by $r_1 \cdots r_d$ (@thm:linear-change-volume). So the volume is $r_1 \cdots r_d \cdot \big( 2\Gamma(1 + \frac1p) \big)^d / \Gamma(1 + \frac dp)$.
2. In the proof of @cor:gmfn-p-balls we substitute $x_i = u_i^{1/p_i}$. The part with positive coordinates has the volume $\prod_i \frac{1}{p_i} \int_{S_d} \prod_i u_i^{1/p_i - 1} \, du = \prod_i \frac{1}{p_i} \Gamma(\frac{1}{p_i}) \, / \, \Gamma(1 + \sum_i \frac{1}{p_i})$. We multiply by $2^d$.
3. With $p_1 = 2$ and $p_2 = 4$ the area is $4 \, \Gamma(\frac32) \Gamma(\frac54) / \Gamma(\frac74) = 3.4960767$. Also, the area is $4 \int_0^1 \sqrt{1 - y^4} \, dy$. With $u = y^4$ this is $B(\frac14, \frac32) = \Gamma(\frac14) \Gamma(\frac32) / \Gamma(\frac74)$, and $\Gamma(\frac14) = 4 \Gamma(\frac54)$.
:::

::: solution exr:gmfn-modulus
1. $|\Gamma(x + iy)| \le \int_0^\infty e^{-t} |t^{x + iy - 1}| \, dt = \int_0^\infty e^{-t} t^{x-1} \, dt = \Gamma(x)$.
2. We use @thm:gmfn-rational-product with $a = (x + iy, x - iy)$ and $b = (x, x)$. The factor number $n$ is $\frac{(n + x)^2 + y^2}{(n + x)^2}$. The value is $\frac{\Gamma(x)^2}{\Gamma(x + iy) \Gamma(x - iy)}$, and $\Gamma(x - iy)$ is the conjugate of $\Gamma(x + iy)$. All factors are at least 1, and they are greater than 1 for $y \ne 0$. So we have equality only for $y = 0$.
:::

::: solution exr:gmfn-entire-solutions
1. Let $P = F \cdot \frac1\Gamma$. This is entire, because $\frac1\Gamma$ is entire. If $z$ is not in $\{0, -1, -2, \dots\}$, then $\Gamma(z + 1) = z \Gamma(z)$ gives $P(z + 1) = \frac{z F(z)}{z \Gamma(z)} = P(z)$. By continuity this holds for all $z$. Since $\frac1\Gamma$ is 0 at the point 0, $P(0) = 0$, and by the period $P$ is 0 at all integers.
2. Let $F = \Gamma P$. The poles of $\Gamma$ are simple, and $P$ is 0 at each of them. So the singularities of $F$ are removable (@thm:laur-riemann-removable), and $F$ is entire. The rule $F(z + 1) = z F(z)$ holds outside the poles, and by continuity it holds everywhere. An example is $F(z) = \Gamma(z) \sin 2\pi z$.
3. The theorem gives $F = F(1) \Gamma$, and $F(1) = \Gamma(1) P(1) = 0$. So $F = 0$. Every entire solution other than 0 is unbounded on the strip.
:::

::: solution exr:gmfn-gauss-error
1. For $k \ge 2$, $\frac{L_k(x)}{L_{k-1}(x)} = \Big( \frac{k}{k - 1} \Big)^x \frac{k}{x + k} = \big( 1 - \frac1k \big)^{-x} \big( 1 + \frac xk \big)^{-1}$. We take the product over $n < k \le N$ and let $N \to \infty$. Then $L_N(x) \to \Gamma(x)$ by @eq:gz-gauss.
2. The logarithm of the factor number $k$ is
$$ -x \ln \Big( 1 - \frac1k \Big) - \ln \Big( 1 + \frac xk \Big) = \frac xk + \frac{x}{2k^2} - \frac xk + \frac{x^2}{2k^2} + O \Big( \frac{1}{k^3} \Big) = \frac{x(x + 1)}{2k^2} + O \Big( \frac{1}{k^3} \Big) . $$
Here $\sum_{k > n} k^{-3} = O(n^{-2})$. Since $\int_{n+1}^\infty t^{-2} \, dt \le \sum_{k > n} k^{-2} \le \int_n^\infty t^{-2} \, dt$, we have $\sum_{k > n} k^{-2} = \frac1n + O(n^{-2})$. So $\ln \frac{\Gamma(x)}{L_n(x)} = \frac{x(x + 1)}{2n} + O(n^{-2})$, and the exponential of this is the formula.
3. For $x = \frac12$ and $n = 100$ the correction is the factor $1 + \frac{3/4}{200} = 1.00375$. This gives $1.7658416 \cdot 1.00375 = 1.7724635$. The error is $9.6 \cdot 10^{-6}$. The error of $L_{100}(\frac12)$ itself is $6.6 \cdot 10^{-3}$.
:::

::: solution exr:gmfn-kummer
1. The function is integrable, because $\ln \Gamma(x) = \ln \Gamma(x + 1) - \ln x$. Near each $x \in (0, 1)$ it is continuously differentiable, so it has bounded variation there. By @thm:fejr-jordan, with the period 1 in place of $2\pi$, the Fourier series converges to $\ln \Gamma(x)$. The constant term is $\int_0^1 \ln \Gamma = \frac12 \ln 2\pi$ by @exr:gmfn-raabe.
2. The coefficient is $a_n = 2 \int_0^1 \ln \Gamma(x) \cos 2\pi n x \, dx$. The substitution $x \mapsto 1 - x$ does not change the cosine. So $a_n = \int_0^1 \big( \ln 2\pi - \ln (2 \sin \pi x) \big) \cos 2\pi n x \, dx = -\int_0^1 \ln (2 \sin \pi x) \cos 2\pi n x \, dx$. We integrate by parts. The boundary terms are 0, since $\sin 2\pi n x \cdot \ln (2 \sin \pi x) \to 0$ at both ends. So $a_n = \frac{1}{2\pi n} \int_0^1 \pi \cot \pi x \, \sin 2\pi n x \, dx = \frac{1}{2n}$ by the identity, whose cosines have the integral 0. The identity follows from $2 \sin \pi x \cos 2\pi k x = \sin (2k + 1) \pi x - \sin (2k - 1) \pi x$ and a sum over $k$.
3. By @exr:gmfn-log-integral it is enough that $\int_\varepsilon^R \frac{\cos t - e^{-t}}{t} \, dt \to 0$ as $\varepsilon \to 0$ and $R \to \infty$. Let the contour go on the real axis from $\varepsilon$ to $R$, on $|z| = R$ to $iR$, on the imaginary axis to $i\varepsilon$, and on $|z| = \varepsilon$ back to $\varepsilon$. The function $e^{iz}/z$ is holomorphic inside, so
$$ \int_\varepsilon^R \frac{e^{it}}{t} \, dt + A_R - \int_\varepsilon^R \frac{e^{-s}}{s} \, ds + A_\varepsilon = 0 . $$
The integral $A_R$ over the large arc has a modulus of at most $\int_0^{\pi/2} e^{-R \sin \theta} \, d\theta \to 0$. The integral $A_\varepsilon$ over the small arc tends to $-\frac{i\pi}{2}$. This is imaginary, so the real parts give the claim.
4. Let $b_n = 2 \int_0^1 \ln \Gamma(x) \sin 2\pi n x \, dx$. The series in the hint converges uniformly on $[0, 1]$, so we integrate term by term. We use $\int_0^1 x \sin 2\pi n x \, dx = -\frac{1}{2\pi n}$ and $\ln (1 + \frac xk) = \ln (k + x) - \ln k$. The number $\ln k$ gives the integral 0, and the integrals of $\ln (k + x)$ over $(0, 1)$ join to one integral:
$$ \frac{b_n}{2} = \frac{\gamma}{2\pi n} - \lim_{N \to \infty} \Big( \frac{1}{2\pi n} \sum_{k=1}^{N-1} \frac1k + \int_0^N \ln y \, \sin 2\pi n y \, dy \Big) . $$
Let $M = 2\pi n N$ and $v = 2\pi n y$. The integral of the sine over full periods is 0, so the last integral is $\frac{1}{2\pi n} \int_0^M \ln v \, \sin v \, dv$. By parts, with the primitive $1 - \cos v$, it is $-\frac{1}{2\pi n} \int_0^M \frac{1 - \cos v}{v} \, dv$, because $\cos M = 1$. By part 3 this integral is $\ln M + \gamma + o(1)$. So
$$ \frac{b_n}{2} = \frac{1}{2\pi n} \lim_{N \to \infty} \big( \gamma - H_{N-1} + \ln (2\pi n N) + \gamma \big) = \frac{\gamma + \ln 2\pi n}{2\pi n} , $$
since $H_{N-1} - \ln N \to \gamma$. This is the coefficient in @eq:gmfn-kummer.
:::

::: solution exr:gmfn-lemniscate
1. With $x = \cos \varphi$ we have $1 - x^4 = \sin^2 \varphi \, (1 + \cos^2 \varphi)$, so $\int_0^1 \frac{dx}{\sqrt{1 - x^4}} = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 + \cos^2 \varphi}} = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{2 - \sin^2 \varphi}} = \frac{1}{\sqrt2} K \big( \frac{1}{\sqrt2} \big)$. By @exr:gmfn-quartic-integral, $K(\frac{1}{\sqrt2}) = \sqrt2 \cdot \frac{\Gamma(1/4)^2}{4 \sqrt{2\pi}} = \frac{\Gamma(1/4)^2}{4\sqrt\pi}$. The value is in [@olver2026, Section 23.5(iii)] as a half-period of a lattice.
2. We have $1 - \frac12 \sin^2 \theta = \cos^2 \theta + \frac12 \sin^2 \theta$. So @thm:ell-agm-period with $a = 1$ and $b = \frac{1}{\sqrt2}$ gives $K(\frac{1}{\sqrt2}) = \frac{\pi}{2 M(1, 1/\sqrt2)}$. Hence $M(1, \frac{1}{\sqrt2}) = \frac{2\pi \sqrt\pi}{\Gamma(1/4)^2}$.
3. The steps are
$$ \begin{aligned} (a_1, b_1) &= (0.853553390593, 0.840896415254) , \\ (a_2, b_2) &= (0.847224902923, 0.847201266747) , \\ (a_3, b_3) &= (0.847213084835, 0.847213084753) . \end{aligned} $$
The two numbers $a_3$ and $b_3$ agree to 9 digits, and their mean is $0.847213084794$. So $\Gamma(\frac14) = \big( 2\pi^{3/2} / 0.847213084794 \big)^{1/2} = 3.6256099082$.
:::

::: solution exr:gmfn-contour-compute
1. The errors $|S_n - 1/\Gamma(z)|$ are $1.0$, $5.9 \cdot 10^{-4}$, $2.2 \cdot 10^{-7}$ and $7.0 \cdot 10^{-11}$.
2. The error for $\mu = 5.45$ and $h = 0.185$ is $8.0 \cdot 10^{-12}$. On the grid with $2 \le \mu < 8$ and $0.1 \le h < 0.35$ this pair is the best one.
3. A larger $n$ removes only the error from the ends of the sum. The error of the rule on the whole line with the step $h = \frac14$ stays. It depends on $\mu$, $h$ and $z$ and not on $n$.
:::

::: solution exr:gmfn-lean
1. For $n = 0$ the claim is $f(1) = 1$. The step is $f(n + 1 + 1) = (n + 1) f(n + 1) = (n + 1) \cdot n!$.
2. The theorem of Mathlib gives $f = \Gamma$ on $(0, \infty)$. Its hypotheses are the three hypotheses of @thm:gmfn-bohr-mollerup and the positivity.

```lean
import Mathlib.Analysis.SpecialFunctions.Gamma.BohrMollerup
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral

open Real Set

theorem natural_values (f : ℝ → ℝ) (h1 : f 1 = 1)
    (hf : ∀ x : ℝ, 0 < x → f (x + 1) = x * f x) (n : ℕ) :
    f (n + 1) = n.factorial := by
  induction n with
  | zero => simpa using h1
  | succ n ih =>
    have h := hf (n + 1) (by positivity)
    rw [ih] at h
    push_cast [Nat.factorial_succ]
    exact h

theorem half_value (f : ℝ → ℝ) (h1 : f 1 = 1)
    (hf : ∀ x : ℝ, 0 < x → f (x + 1) = x * f x)
    (hpos : ∀ x : ℝ, 0 < x → 0 < f x)
    (hconv : ConvexOn ℝ (Ioi 0) (log ∘ f)) :
    f (1 / 2) = √π := by
  have h : EqOn f Gamma (Ioi 0) :=
    eq_Gamma_of_log_convex hconv (fun {y} hy => hf y hy)
      (fun {y} hy => hpos y hy) h1
  rw [h (show (0 : ℝ) < 1 / 2 by norm_num), Gamma_one_half_eq]
```
:::
