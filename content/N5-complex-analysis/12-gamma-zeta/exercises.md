---
title: Exercises
---

::: exercise exr:gz-series-continuation {level=1}
1. Expand $f(z) = \sum_{n \ge 0} z^n$ about $b = -\frac12$, and find the radius of the new series. Which part of the new disc lies outside $D(0, 1)$?
2. Let $g(z) = \sum_{n \ge 0} (-1)^n z^{2n}$ on $D(0, 1)$. Find the radius of its series about $b = 1$, and the singular points of $g$ on the unit circle.
3. Show that $h(z) = \sum_{n \ge 1} \frac{z^n}{n}$ agrees with $-\operatorname{Log}(1 - z)$ on $D(0, 1)$, and find a direct continuation of $(h, D(0, 1))$ to a disc that contains $-2$.
:::

::: exercise exr:gz-half-integers {level=1}
1. Show that $\Gamma(n + \frac12) = \frac{(2n)!}{4^n \, n!} \sqrt\pi$ for every integer $n \ge 0$.
2. Compute $\Gamma(\frac52)$ and $\Gamma(-\frac52)$.
3. Use the duplication formula @thm:gz-duplication at $z = n + \frac12$ to check part 1 again.
:::

::: exercise exr:gz-residues {level=1}
1. Find the poles of $\Gamma(2z)$ and their residues.
2. Take the logarithmic derivative of @eq:gz-weierstrass, and show that $\Gamma'(1) = -\gamma$.
3. Find the residue of $\Gamma(z)^2$ at $0$.
:::

::: exercise exr:gz-zeta-four {level=1}
1. Use @thm:res-series-sum with $f(z) = \frac{1}{z^4}$, and @eq:laur-cot, to show that $\zeta(4) = \frac{\pi^4}{90}$.
2. Do the same with $f(z) = \frac{1}{z^6}$, and compare the result with @eq:gz-zeta-even for $k = 3$.
:::

::: exercise exr:gz-zeta-values {level=1}
Use $B_6 = \frac{1}{42}$ and $B_8 = -\frac{1}{30}$.

1. Compute $\zeta(6)$, $\zeta(-5)$ and $\zeta(-6)$.
2. Check $\zeta(-1) = -\frac{1}{12}$ from @eq:gz-asymmetric at $s = 2$.
3. Is $\zeta(-2k - 1)$ positive or negative? Find the sign from $(-1)^{k + 1} B_{2k} > 0$.
:::

::: exercise exr:gz-log-paths {level=2}
Start with the element $\log 1 = 0$, and continue $\log z$ along each path. Give the value at the end.

1. Along the upper half of the unit circle from $1$ to $-1$.
2. Along the closed polygon from $1$ to $i$, $-1$, $-i$, $1$, and then on to $i$.
3. Along a path that goes twice around $0$ clockwise and ends at $e$.
4. Continue $\sqrt{z} = \exp(\frac12 \log z)$ from $\sqrt 1 = 1$ along the paths of parts 2 and 3.
:::

::: exercise exr:gz-beta {level=2}
1. Prove @prop:gz-beta-gamma for real $a, b > 0$. Justify the change of variables and the use of Fubini's theorem.
2. Extend the identity to $\operatorname{Re} a > 0$, $\operatorname{Re} b > 0$ by the identity theorem.
3. Show that $\int_0^{\pi/2} \sin^{2a - 1} \theta \cos^{2b - 1} \theta \, d\theta = \frac12 B(a, b)$, and compute $\int_0^{\pi/2} \sin^4 \theta \, d\theta$.
:::

::: exercise exr:gz-gamma-critical {level=2}
1. Show that $|\Gamma(\frac12 + it)|^2 = \frac{\pi}{\cosh \pi t}$ for real $t$.
2. Show that $|\Gamma(it)|^2 = \frac{\pi}{t \sinh \pi t}$ for real $t \ne 0$.
3. Deduce that $|\Gamma(\frac12 + it)| \sim \sqrt{2\pi} \, e^{-\pi |t|/2}$ as $|t| \to \infty$.
:::

::: exercise exr:gz-eta {level=2}
1. Show that $(2m - 1)^{-s} - (2m)^{-s} = s \int_{2m - 1}^{2m} x^{-s - 1} \, dx$, and deduce that the series @eq:gz-eta converges locally uniformly on $\operatorname{Re} s > 0$ when its terms are taken in pairs.
2. Show that the series converges there also without the pairs, and that its sum is holomorphic.
3. The factor $1 - 2^{1 - s}$ vanishes at $s_k = 1 + \frac{2\pi i k}{\ln 2}$. Show that the alternating sum vanishes at $s_k$ for each integer $k \ne 0$.
:::

::: exercise exr:gz-prime-sums {level=2}
1. Show that $\prod_{p \le N} (1 - \frac1p)^{-1} \ge \sum_{n \le N} \frac1n > \ln N$.
2. Deduce that $\sum_{p \le N} \frac1p \ge \ln \ln N - 1$ for $N \ge 2$. Use $-\ln(1 - x) \le x + x^2$ for $0 \le x \le \frac12$, and $\sum_p \frac{1}{p^2} < 1$.
3. Show that $\sum_p p^{-\sigma} = \ln \frac{1}{\sigma - 1} + O(1)$ as $\sigma \to 1^+$.
:::

::: exercise exr:gz-hardy-zeros {level=2 compute=true}
Use the program of @alg:gz-zeta.

1. Find the sign changes of the Hardy function $Z$ of @eq:gz-hardy-z on $[40, 50]$, and refine them by bisection.
2. Compute $|\zeta(\frac12 + 14.134725i)|$ with $n = 10$, $20$ and $30$. How fast does the error fall?
3. Compare $\zeta(\frac12 + 40i)$ for $n = 30$ and $n = 80$. Why does the same $n$ give less accuracy at $t = 40$ than at $t = 14$?
:::

::: exercise exr:gz-lean {level=2 lean=true}
Mathlib states the reflection formula as `Complex.Gamma_mul_Gamma_one_sub`: for every complex `s`, `Gamma s * Gamma (1 - s) = π / sin (π * s)`.

1. Prove $\Gamma(\frac12)^2 = \pi$ in Lean from this lemma.
2. Prove $\Gamma(\frac14) \Gamma(\frac34) = \pi \sqrt 2$ for the real gamma function, from `Real.Gamma_mul_Gamma_one_sub`.
3. The lemma has no hypothesis $s \notin \mathbb{Z}$. Explain why it is still true in Mathlib, where $\Gamma(-n) = 0$ and $\frac{\pi}{0} = 0$.
:::

::: lean exr:gz-lean
:::

::: exercise exr:gz-monodromy-proof {level=3}
Complete the proof of part 1 of @thm:gz-monodromy.

1. Show that an $\varepsilon > 0$ as in the proof exists. Use the compactness of each piece $\gamma_t([s_j, s_{j+1}])$.
2. Show that a path within $\varepsilon$ of $\gamma_t$ has the same chain of discs, and that the continuation along it ends with the same element.
3. Show that the set of $t$ with $g_t = g_0$ near $b$ is open and closed in $[0, 1]$.
4. Give an example on $\mathbb{C} \setminus \{0\}$ that shows that part 2 fails without the hypothesis that $U$ is simply connected.
:::

::: exercise exr:gz-factorial-series {level=3}
Let $f(z) = \sum_{n \ge 1} z^{n!}$.

1. Show that $f$ has the radius $1$.
2. Let $w = e^{2\pi i p/q}$ with integers $p$ and $q \ge 1$. Show that $|f(rw)| \to \infty$ as $r \to 1^-$.
3. Deduce that the unit circle is the natural boundary of $f$. Does @thm:gz-gap also give this?
:::

::: exercise exr:gz-reflection-product {level=3}
Prove @thm:gz-reflection a second way. Use @eq:gz-weierstrass and Euler's product $\sin \pi z = \pi z \prod_{k \ge 1} (1 - \frac{z^2}{k^2})$, which the chapter on entire functions proves.

1. Show that $\frac{1}{\Gamma(z) \Gamma(-z)} = -z^2 \prod_{k \ge 1} (1 - \frac{z^2}{k^2})$.
2. Deduce the reflection formula with $\Gamma(1 - z) = -z \Gamma(-z)$.
3. Use part 1 at $z = \frac12$ to find Wallis's product for $\frac{\pi}{2}$.
:::

::: exercise exr:gz-no-zeros {level=3}
Complete the proof of @thm:gz-no-zeros-line.

1. Show that the exponential of the double sum @eq:gz-log-zeta is $\zeta(s)$ for $\operatorname{Re} s > 1$.
2. Prove the identity $3 + 4 \cos \phi + \cos 2\phi = 2(1 + \cos \phi)^2$.
3. The inequality $1 + \cos \phi \ge 0$ gives $|\zeta(\sigma) \zeta(\sigma + it)| \ge 1$ by the same method. Why does this not prove the theorem?
:::

::: exercise exr:gz-bohr-mollerup {level=4 source=artin1931}
Let $f \colon (0, \infty) \to (0, \infty)$ satisfy $f(1) = 1$ and $f(x + 1) = x f(x)$, and let $\ln f$ be a [[convex-function]].

1. Show that $\ln \Gamma$ is convex on $(0, \infty)$. Use Hölder's inequality on Euler's integral.
2. For $0 < x \le 1$ and $n \ge 2$, use the convexity of $\ln f$ on the points $n - 1$, $n$, $n + x$ and $n + 1$ to show that
$$ \frac{(n - 1)^x \, (n - 1)!}{x (x + 1) \cdots (x + n - 1)} \le f(x) \le \frac{n^x \, (n - 1)!}{x (x + 1) \cdots (x + n - 1)} . $$
3. Deduce from @eq:gz-gauss that $f = \Gamma$ on $(0, \infty)$.
:::

::: exercise exr:gz-theta-proof {level=4 source=edwards1974}
This exercise proves @prop:gz-theta. Let $t > 0$.

1. For real $a$, integrate $e^{-\pi t z^2}$ around the rectangle with the corners $\pm R$ and $\pm R + \frac{ia}{t}$. Use @thm:gaussian-integral to show that $\int_{-\infty}^{\infty} e^{-\pi t x^2} e^{-2\pi i a x} \, dx = t^{-1/2} e^{-\pi a^2/t}$.
2. Let $g(x) = \sum_{n \in \mathbb{Z}} e^{-\pi t (x + n)^2}$. Show that $g$ has the period $1$, and that its Fourier coefficients are $\int_0^1 g(x) e^{-2\pi i m x} \, dx = t^{-1/2} e^{-\pi m^2/t}$.
3. The Fourier series of a periodic function with a continuous derivative converges to the function. Use this fact at $x = 0$ to prove @eq:gz-theta-transform.
:::
