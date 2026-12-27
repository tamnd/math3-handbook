---
title: Exercises
---

::: exercise exr:melh-two {level=1}
1. Find the Mellin transform of $e^{-x}$ and its fundamental strip from the definition.
2. Find the Mellin transform of $\frac{1}{1 + x}$ and its fundamental strip. Use the substitution $u = \frac{x}{1 + x}$ and the beta function.
:::

::: exercise exr:melh-rules {level=1}
Let $f$ have the fundamental strip $a < \operatorname{Re} s < b$.

1. Let $\lambda > 0$ and let $p \ne 0$ be real. Prove the rules for $f(\lambda x)$ and $f(x^p)$, and find the fundamental strips of these functions.
2. Find the transform of $e^{-\sqrt x}$, and with it $\int_0^\infty x^2 e^{-\sqrt x} \, dx$.
:::

::: exercise exr:melh-strip {level=1}
1. Show that $e^{-x} - 1$ has the transform $\Gamma(s)$ in the strip $-1 < \operatorname{Re} s < 0$.
2. For $N \ge 0$ let $g_N(x) = e^{-x} - \sum_{k=0}^N \frac{(-x)^k}{k!}$. Find the fundamental strip and the transform of $g_N$.
3. Which function of $x > 0$ is $\frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Gamma(s) \, x^{-s} \, ds$ for $c = -\frac52$?
:::

::: exercise exr:melh-indicator {level=1}
1. Find the transform of the indicator $f$ of $[0, 1]$ on $(0, \infty)$, and the transform of the indicator of $[\alpha, \beta]$ with $0 < \alpha < \beta$. What are the strips?
2. The transform of the second function is entire. Where did the pole go?
3. Which function has the transform $\frac{1}{s^2}$ for $\operatorname{Re} s > 0$? Use the rule for products.
:::

::: exercise exr:melh-log {level=2}
1. Show that $\ln(1 + x)$ has the transform $\frac{\pi}{s \sin \pi s}$ for $-1 < \operatorname{Re} s < 0$.
2. Find the transform of $\arctan x$ and its fundamental strip.
3. Which poles belong to the expansions of $\ln(1 + x)$ and of $\arctan x$ as $x \to \infty$? Find the first two terms from them.
:::

::: exercise exr:melh-weighted {level=2}
Show that $\sum_{n \ge 1} n \, e^{-n^2 x} = \frac{1}{2x} - \frac{1}{12} - \frac{x}{120} + O(x^2)$ as $x \to 0+$. What is the next term? Why does this expansion not stop, while the one in @ex:melh-theta does?
:::

::: exercise exr:melh-beta {level=2}
Let $b > 0$, let $f(x) = x^b e^{-x}$, and let $g(x) = (1 - x)^{b-1}$ for $0 < x < 1$ and $g(x) = 0$ for $x \ge 1$. Compute the product $\int_0^\infty f(y) \, g(\frac xy) \, \frac{dy}{y}$, and derive the formula $B(s, b) = \frac{\Gamma(s) \Gamma(b)}{\Gamma(s + b)}$ for $\operatorname{Re} s > 0$.
:::

::: exercise exr:melh-self {level=2}
Let $\nu > -1$, and let $F(y) = \int_0^\infty x^{\nu+1} e^{-x^2/2} J_\nu(xy) \, dx$ for $y > 0$.

1. Do not use the theorem of this chapter. Show with a derivative under the integral that $\big( y^{-\nu} F(y) \big)' = -y \cdot y^{-\nu} F(y)$, and find $F$.
2. Find the Hankel transform of order $\nu$ of $x^\nu e^{-px^2/2}$ for $p > 0$.
:::

::: exercise exr:melh-bessel {level=2}
Let $\nu > -1$. We want the Mellin transform of $J_\nu$:
$$ \int_0^\infty x^{s-1} J_\nu(x) \, dx = 2^{s-1} \, \frac{\Gamma\big( \frac{\nu + s}{2} \big)}{\Gamma\big( 1 + \frac{\nu - s}{2} \big)} . $$ {#eq:melh-bessel-transform}

1. Take $y = 1$ in part 2 of @exr:melh-self, multiply by $p^{w-1}$ and integrate over $p$. Prove @eq:melh-bessel-transform for $-\nu < \operatorname{Re} s < \frac12$, with absolute convergence.
2. Show with $\big( x^{\nu+1} J_{\nu+1} \big)' = x^{\nu+1} J_\nu$ that @eq:melh-bessel-transform holds for $-\nu < \operatorname{Re} s < \frac32$ as an improper integral.
3. Let $\nu = 0$ and $s = \frac32$. The integral does not converge. Show that $\int_0^\infty e^{-\delta x} \sqrt x \, J_0(x) \, dx$ still tends to the right side of @eq:melh-bessel-transform as $\delta \to 0+$.
:::

::: exercise exr:melh-j-zero {level=2}
1. Show that $\int_0^t J_0(x) \, dx$ has a limit as $t \to \infty$, and find the limit with @eq:lopc-bessel and @prop:lopc-limits.
2. Deduce that $\int_0^\infty J_0(xy) \, dx = \frac1y$ for $y > 0$. Which function is its own Hankel transform of order 0 in this sense? Is it in $L^2((0, \infty), x \, dx)$?
3. Find $\int_0^\infty J_n(x) \, dx$ for each integer $n \ge 1$.
:::

::: exercise exr:melh-space {level=2}
Let $f(x) = F(|x|)$ be in $L^2(\mathbb{R}^3)$, and let $\varrho = |\xi|$.

1. Let $\int_0^\infty |F(r)| \, r \, dr < \infty$ too. Show with @cor:melh-radial that $\hat f(\xi) = \frac{2}{\varrho} \int_0^\infty F(r) \sin(2\pi r \varrho) \, r \, dr$ for almost every $\xi$. Which formula for the function $r F(r)$ on the half-line is Plancherel's theorem?
2. Check the formula for $F(r) = e^{-r}$: compute $\hat f$ and both sides of Plancherel's theorem.
:::

::: exercise exr:melh-binomial {level=2}
Let $a > 0$. Use @thm:melh-ramanujan to show that $(1 + x)^{-a}$ has the transform $\frac{\Gamma(s) \, \Gamma(a - s)}{\Gamma(a)}$ for $0 < \operatorname{Re} s < a$.
:::

::: exercise exr:melh-log-periodic {level=3}
For $x > 0$ let $S(x) = \sum_{k \ge 0} \frac{x}{x + 2^k}$. Show that for each $\sigma < 1$
$$ S(x) = \frac{\ln x}{\ln 2} + \frac12 + P \Big( \frac{\ln x}{\ln 2} \Big) + O(x^{-\sigma}) \quad (x \to \infty) , \qquad P(v) = \frac{2\pi}{\ln 2} \sum_{j=1}^\infty \frac{\sin 2\pi jv}{\sinh(2\pi^2 j/\ln 2)} . $$ {#eq:melh-log-periodic}
:::

::: exercise exr:melh-weber {level=3}
Let $\nu > -1$ and $a, b, p > 0$. Prove Weber's formula
$$ \int_0^\infty e^{-p^2 x^2} J_\nu(ax) \, J_\nu(bx) \, x \, dx = \frac{1}{2p^2} \, \exp \Big( {-\frac{a^2 + b^2}{4p^2}} \Big) \, I_\nu \Big( \frac{ab}{2p^2} \Big) , $$ {#eq:melh-weber}
where $I_\nu$ is the modified Bessel function (@eq:bsfn-i-series).

1. Insert both power series, and write the left side as a double series in $A = \frac{a^2}{4p^2}$ and $B = \frac{b^2}{4p^2}$.
2. Compare the coefficients with those of the right side. Use @cor:hygf-vandermonde.
3. Divide by $b^\nu$ and let $b \to 0+$. Which formula do you get?
:::

::: exercise exr:melh-muntz {level=3}
Let $f$ be continuously differentiable on $[0, \infty)$, and let $f(x) = O(x^{-\alpha})$ and $f'(x) = O(x^{-\alpha})$ as $x \to \infty$ with some $\alpha > 1$. Let $I = \int_0^\infty f(t) \, dt$. Prove the formula of Müntz
$$ \zeta(s) \, f^*(s) = \int_0^\infty x^{s-1} \Big( \sum_{n=1}^\infty f(nx) - \frac Ix \Big) dx \qquad (0 < \operatorname{Re} s < 1) , $$ {#eq:melh-muntz}
with absolute convergence. What does it say for $f(x) = e^{-x}$?

*Hint.* Show first that $\big| x \sum_{n \ge 1} f(nx) - I \big| \le x \int_0^\infty |f'(t)| \, dt$.
:::

::: exercise exr:melh-eta {level=4 source=hardyramanujan1918}
For $x > 0$ let $L(x) = \sum_{n=1}^\infty \ln(1 - e^{-nx})$. The function $e^{-L(x)}$ generates the numbers of partitions, and Hardy and Ramanujan start from its behavior near $x = 0$ [@hardyramanujan1918].

1. Show that $L^*(s) = -\Gamma(s) \, \zeta(s) \, \zeta(s + 1)$ for $\operatorname{Re} s > 1$, and find all poles of the continuation.
2. Compute $\zeta'(0) = -\frac12 \ln 2\pi$ from @eq:gz-asymmetric.
3. Show that for each $M > 0$
$$ L(x) = -\frac{\pi^2}{6x} + \frac12 \ln \frac{2\pi}{x} + \frac{x}{24} + O(x^M) \qquad (x \to 0+) . $$ {#eq:melh-eta}
4. Show that the error is $L \big( \frac{4\pi^2}{x} \big)$ exactly. So how large is it for $x = 1$?
:::

::: exercise exr:melh-compute {level=2 compute=true}
1. Compute the amplitude $\max |P|$ of the function $P$ in @eq:melh-log-periodic and of the function $P$ in @eq:melh-binary to 10 digits.
2. Compute $S(x)$ and $B(x)$ directly from the sums at eight points of one period, with enough digits. Can you see the two functions $P$ in arithmetic with 53 binary digits?
:::

::: exercise exr:melh-lean {level=1 lean=true}
Mathlib writes the Mellin transform of $f : \mathbb{R} \to \mathbb{C}$ at $s$ as `mellin f s`. Prove in Lean with a lemma of the library that $\int_0^\infty f(\lambda x) \, x^{s-1} \, dx = \lambda^{-s} f^*(s)$ for $\lambda > 0$. Derive that $e^{-\lambda x}$ has the transform $\lambda^{-s} \, \Gamma(s)$ for $\operatorname{Re} s > 0$.
:::

## Talk about it

- A function and its Mellin transform contain the same information. Which questions about $f$ are easier on the side of $f^*$, and which are harder?
- The periodic term in @ex:melh-binary has the size $10^{-6}$. When does such a term matter? How would you find it if you had only a table of the sum?
- Ramanujan used the master theorem as a rule for finding integrals, before a proof with conditions existed. What is such a rule good for, and what must follow after its use?
