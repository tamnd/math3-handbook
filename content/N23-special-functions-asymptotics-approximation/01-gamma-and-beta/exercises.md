---
title: Exercises
---

::: exercise exr:gmfn-values {level=1}
Compute $\Gamma(\frac72)$ and $\Gamma(-\frac32)$ from $\Gamma(\frac12) = \sqrt\pi$.
:::

::: exercise exr:gmfn-quartic-integral {level=1}
Show that $\int_0^1 \frac{dx}{\sqrt{1 - x^4}} = \frac14 B(\frac14, \frac12) = \frac{\Gamma(1/4)^2}{4 \sqrt{2\pi}}$, and compute the number from $\Gamma(\frac14) = 3.6256099$.
:::

::: exercise exr:gmfn-product-log-convex {level=1}
1. Let $f$ and $g$ be log-convex on an interval $I$, and let $c > 0$. Show that $fg$ and $x \mapsto c^x f(x)$ are log-convex.
2. Give a log-convex function $f$ for which $1/f$ is not log-convex.
:::

::: exercise exr:gmfn-digamma-half-integers {level=1}
Show that $\psi(n + \frac12) = -\gamma - 2 \ln 2 + 2 \sum_{k=1}^{n} \frac{1}{2k - 1}$ for each integer $n \ge 0$, and compute $\psi(\frac72)$.
:::

::: exercise exr:gmfn-sum-log-convex {level=2}
1. Let $a, b, c, d > 0$ and $0 \le \lambda \le 1$. Show that $a^\lambda b^{1-\lambda} + c^\lambda d^{1-\lambda} \le (a + c)^\lambda (b + d)^{1-\lambda}$.
2. Deduce that the sum of two log-convex functions on an interval is log-convex.
3. Deduce that the limit of a sequence of log-convex functions is log-convex if it is positive. How does this give a proof of @prop:gmfn-gamma-log-convex without Hölder's inequality?
:::

::: exercise exr:gmfn-log-integral {level=2}
1. Show that $\int_0^\infty e^{-t} \ln t \, dt = -\gamma$.
2. Show that $\int_0^\infty e^{-t} (\ln t)^2 \, dt = \gamma^2 + \frac{\pi^2}{6}$.
3. Deduce from part 1 that $\gamma = \int_0^1 \frac{1 - e^{-t}}{t} \, dt - \int_1^\infty \frac{e^{-t}}{t} \, dt$.
:::

::: exercise exr:gmfn-raabe {level=2}
1. Show that $\int_0^1 \ln \sin \pi x \, dx = -\ln 2$. Use $\sin \pi x = 2 \sin \frac{\pi x}{2} \cos \frac{\pi x}{2}$.
2. Show that $\int_0^1 \ln \Gamma(x) \, dx = \frac12 \ln 2\pi$.
3. Deduce Raabe's formula $\int_x^{x+1} \ln \Gamma(t) \, dt = x \ln x - x + \frac12 \ln 2\pi$ for $x > 0$.
:::

::: exercise exr:gmfn-cosine-product {level=2}
Compute $\prod_{n=0}^{\infty} \Big( 1 - \frac{z^2}{(n + \frac12)^2} \Big)$ for each $z \in \mathbb{C}$ with @thm:gmfn-rational-product. Give the answer without the gamma function.
:::

::: exercise exr:gmfn-odd-series {level=2}
Compute $\sum_{n=0}^{\infty} \frac{1}{(2n + 1)(4n + 1)}$.
:::

::: exercise exr:gmfn-digamma-shape {level=2}
1. Show that $\psi$ is strictly increasing and strictly concave on $(0, \infty)$.
2. Show that $\psi'(x) > \frac1x$ for $x > 0$.
3. Let $\varepsilon = 0.005$. Show that $(1 - \varepsilon)(\psi^2 + \psi') > \varepsilon (4\pi |\psi| + 4\pi^2)$ on $(0, \infty)$. Deduce that the function $f$ in @pit:gmfn-convex-not-enough is convex. Treat $x \le 4$ and $x \ge 4$ separately.
:::

::: exercise exr:gmfn-p-ellipsoids {level=2}
1. Let $p > 0$ and $r_1, \dots, r_d > 0$. Find the volume of the set $\sum_i |x_i / r_i|^p \le 1$.
2. Let $p_1, \dots, p_d > 0$. Show that the volume of the set $\sum_i |x_i|^{p_i} \le 1$ is $\prod_i 2\Gamma(1 + \frac{1}{p_i}) \, / \, \Gamma \big( 1 + \sum_i \frac{1}{p_i} \big)$.
3. Compute the area of the set $x^2 + y^4 \le 1$, and check it with an integral of one variable.
:::

::: exercise exr:gmfn-modulus {level=2}
Let $x > 0$ and $y \in \mathbb{R}$.

1. Show that $|\Gamma(x + iy)| \le \Gamma(x)$.
2. Show that $\frac{\Gamma(x)^2}{|\Gamma(x + iy)|^2} = \prod_{n=0}^{\infty} \Big( 1 + \frac{y^2}{(x + n)^2} \Big)$. When is the inequality in part 1 an equality?
:::

::: exercise exr:gmfn-entire-solutions {level=3}
1. Let $F$ be an entire function with $F(z + 1) = z F(z)$ for all $z$. Show that $F = \Gamma P$ with an entire function $P$ that has the period 1 and is 0 at all integers.
2. Show that each such $P$ gives an entire solution $F$ in this way.
3. Let $F$ be an entire solution that is bounded on the strip $1 \le \operatorname{Re} z < 2$. What does @thm:gmfn-wielandt say about $F$?
:::

::: exercise exr:gmfn-gauss-error {level=3}
Let $x > 0$ be fixed.

1. Show that $\Gamma(x) / L_n(x) = \prod_{k=n+1}^{\infty} \big( 1 - \frac1k \big)^{-x} \big( 1 + \frac xk \big)^{-1}$.
2. Show that $\Gamma(x) = L_n(x) \Big( 1 + \frac{x(x + 1)}{2n} + O \big( \frac{1}{n^2} \big) \Big)$ as $n \to \infty$, where the constant of $O$ depends on $x$.
3. Compute $L_{100}(\frac12)$ with the correction of part 2, and compare the error with the errors in @ex:gmfn-gamma-half.
:::

::: exercise exr:gmfn-kummer {level=3}
Kummer found the Fourier series of $\ln \Gamma$ [@kummer1847b]: for $0 < x < 1$,
$$ \ln \Gamma(x) = \frac12 \ln 2\pi + \sum_{n=1}^{\infty} \frac{\cos 2\pi n x}{2n} + \sum_{n=1}^{\infty} \frac{\gamma + \ln 2\pi n}{\pi n} \sin 2\pi n x . $$ {#eq:gmfn-kummer}

1. Show that the Fourier series of the function with period 1 that is $\ln \Gamma$ on $(0, 1)$ converges to $\ln \Gamma(x)$ at each $x \in (0, 1)$. Find the constant term.
2. Find the coefficients of the cosines. Use $\ln \Gamma(x) + \ln \Gamma(1 - x)$ and the identity $\cot \pi x \, \sin 2\pi n x = 1 + 2 \sum_{k=1}^{n-1} \cos 2\pi k x + \cos 2\pi n x$.
3. Show that $\int_0^1 \frac{1 - \cos v}{v} \, dv - \int_1^\infty \frac{\cos v}{v} \, dv = \gamma$, where the second integral is improper. Compare with part 3 of @exr:gmfn-log-integral and integrate $e^{iz}/z$ over the boundary of a quarter of a ring.
4. Find the coefficients of the sines from $\ln \Gamma(x) = -\gamma x - \ln x + \sum_{k \ge 1} \big( \frac xk - \ln (1 + \frac xk) \big)$.
:::

::: exercise exr:gmfn-lemniscate {level=4 source=olver2026}
Let $K(k) = \int_0^{\pi/2} \frac{d\theta}{\sqrt{1 - k^2 \sin^2 \theta}}$ for $0 \le k < 1$.

1. Show that $K(\frac{1}{\sqrt2}) = \sqrt2 \int_0^1 \frac{dx}{\sqrt{1 - x^4}}$, and deduce $K(\frac{1}{\sqrt2}) = \frac{\Gamma(1/4)^2}{4 \sqrt\pi} = 1.8540746773$.
2. Deduce that the arithmetic-geometric mean of $1$ and $\frac{1}{\sqrt2}$ is $\frac{2 \pi^{3/2}}{\Gamma(1/4)^2}$.
3. Compute $\Gamma(\frac14)$ to 10 digits with three steps of the arithmetic-geometric mean.
:::

::: exercise exr:gmfn-contour-compute {level=2 compute=true}
Use @eq:gmfn-contour-rule for $z = 2 + 3i$, where $1/\Gamma(z) = -5.41664322231 - 6.03321714871 \, i$.

1. Compute the error for $n = 8, 16, 24, 32$ with $\mu = \frac{\pi n}{24}$ and $h = \frac6n$.
2. For $n = 24$, compute the error with $\mu = 5.45$ and $h = 0.185$. Then try to find a better pair on a grid with the steps $0.05$ for $\mu$ and $0.005$ for $h$.
3. Fix $\mu = \pi$ and $h = \frac14$ and increase $n$. Why does the error stop at about $2 \cdot 10^{-7}$?
:::

::: exercise exr:gmfn-lean {level=2 lean=true}
Let $f \colon \mathbb{R} \to \mathbb{R}$ be a function with $f(1) = 1$ and $f(x + 1) = x f(x)$ for all $x > 0$.

1. Prove in Lean that $f(n + 1) = n!$ for each natural number $n$. The proof is an induction, and it does not use convexity.
2. Let $f$ also be positive on $(0, \infty)$, and let $\ln f$ be convex there. Prove $f(\frac12) = \sqrt\pi$ from `Real.eq_Gamma_of_log_convex` and `Real.Gamma_one_half_eq`.
:::

## Talk about it

1. The hypothesis of Bohr and Mollerup is on the real axis, and the hypothesis of Wielandt is in a strip of the complex plane. Which one is easier to check for an integral, for an infinite product, and for a limit?
2. Why do we say "$\operatorname{Log} \Gamma$" and not "the logarithm of $\Gamma$"? Find another function for which a program can make the same mistake.
3. For which numbers $z$ would you use each of the three methods of @sec:gmfn-computing? What changes if you need 100 digits and not 15?
