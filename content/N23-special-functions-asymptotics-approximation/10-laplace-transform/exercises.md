---
title: Exercises
---

::: exercise exr:lopc-power {level=1}
1. Let $a > -1$ and $b \in \mathbb{C}$. Find the transform of $t^a e^{bt}$, and say for which $s$ the formula holds.
2. Differentiate the transform of $t^a$ with respect to $a$, and find the transform of $\ln t$ for real $s > 0$. Give a reason for the derivative under the integral.
:::

::: exercise exr:lopc-periodic {level=1}
Let $f$ be locally integrable on $[0, \infty)$ with $f(t + P) = f(t)$ for all $t \ge 0$, where $P > 0$.

1. Show that the transform converges absolutely for $\operatorname{Re} s > 0$, and that
$$ F(s) = \frac{1}{1 - e^{-Ps}} \int_0^P e^{-st} f(t) \, dt . $$
2. Find $F$ for the square wave with $f = 1$ on $[0, 1)$, $f = -1$ on $[1, 2)$ and $P = 2$. What are the limits of $s F(s)$ at $0$ and at $\infty$?
:::

::: exercise exr:lopc-damped {level=1}
Find the function with the transform $\frac{1}{s^2 + 2s + 5}$ in two ways: with the rules of @sec:lopc-rules, and with @prop:lopc-residues.
:::

::: exercise exr:lopc-half-integral {level=1}
1. Compute $I^{1/2} f$ for a constant function $f = c$ from the definition.
2. Compute $I^{1/2} \{ t^{-1/2} \}$ for $t > 0$.
3. Which $f$ satisfies $I^{1/2} f = 1$ on $(0, T]$? Compare with part 1: is $I^{1/2}$ of a constant ever a constant?
:::

::: exercise exr:lopc-bessel-more {level=2}
1. Find the transforms of $J_1(t)$ and of $t J_0(t)$ for $\operatorname{Re} s > 0$.
2. Compute $\int_0^\infty e^{-t} \, t J_0(t) \, dt$ and $\int_0^\infty e^{-t} J_1(t) \, dt$.
3. Find $\int_0^t J_0(t - u) \, J_1(u) \, du$.
:::

::: exercise exr:lopc-beta {level=2}
Let $a, b > -1$. Find the convolution of $t^a$ and $t^b$ with the transform. Derive the formula for the beta function from it, and say which earlier results your proof uses.
:::

::: exercise exr:lopc-delay {level=2}
A shower reacts late. Let $y(t)$ be the error of the temperature, with
$$ y'(t) = -y(t - 1) \quad (t > 0) , \qquad y(t) = 1 \quad (-1 \le t \le 0) , $$
where $y$ is continuous on $[-1, \infty)$.

1. Show that there is exactly one solution, and that $|y(t)| \le 2^{t + 1}$ for $t \ge 0$.
2. Find the transform $Y(s)$, and show for large real $s$ that $Y(s) = \frac1s - \sum_{n \ge 0} (-1)^n \frac{e^{-ns}}{s^{n+2}}$.
3. Find $y(t)$ as a finite sum for each $t$. What are $y(2)$ and $y(3)$?
:::

::: exercise exr:lopc-monotone-product {level=2}
1. Show that the sum and the product of two completely monotone functions are completely monotone.
2. Let $F_1, F_2, \dots$ be completely monotone, and let $\sum_k F_k(s)$ converge for each $s > 0$. Show with Bernstein's theorem that the sum is completely monotone.
3. Show that $e^{1/s}$ is completely monotone, and find its measure.
:::

::: exercise exr:lopc-stable {level=3}
1. Let $F$ be completely monotone, and let $\varphi : (0, \infty) \to (0, \infty)$ have a completely monotone derivative. Show that $F \circ \varphi$ is completely monotone.
2. Show that $e^{-s^a}$ is completely monotone for $0 < a \le 1$. What is its measure for $a = \frac12$?
3. Show that $e^{-s^a}$ is not completely monotone for $a > 1$.
:::

::: exercise exr:lopc-widder-power {level=2}
1. Show that $L_n f(t) = \frac{(n + k)!}{n! \, n^k} \, t^k$ for $f(t) = t^k$ and $k = 0, 1, 2, \dots$
2. Compute the factor for $k = 3$ and $n = 10$.
3. Compare the factor with @eq:lopc-widder-error. About which $n$ does one need for a relative error of 1 percent if $k = 3$?
:::

::: exercise exr:lopc-never-absolute {level=3}
Let $f(t) = 2t \, e^{t^2/2} \cos\big( e^{t^2} \big)$ for $t \ge 0$.

1. Show that the transform of $f$ converges for every $s \in \mathbb{C}$. So $F$ is entire.
2. Show that $\int_0^\infty |f(t)| \, e^{-ct} \, dt = \infty$ for every real $c$.
:::

::: exercise exr:lopc-no-converse {level=2}
1. Give a bounded function $f$ for which $s F(s)$ has a limit as $s \to 0+$, while $f(t)$ has no limit as $t \to \infty$.
2. Give an unbounded function with this property.
3. Let $s F(s) \to L$ as $s \to 0+$ and let $f$ be real and nondecreasing. Show directly that $f(t) \to L$.
:::

::: exercise exr:lopc-abel-square {level=2}
Solve $\displaystyle \int_0^t \frac{f(u)}{\sqrt{t - u}} \, du = t^2$ for $t \ge 0$, once with the transform and once with @thm:lopc-abel-equation. Check the result by integration.
:::

::: exercise exr:lopc-mittag-leffler {level=3}
Let $0 < \alpha < 1$. We look for a locally integrable $f$ on $[0, \infty)$ with $f + I^\alpha f = 1$ almost everywhere.

1. Show that $f(t) = \sum_{n \ge 0} (-1)^n \frac{t^{\alpha n}}{\Gamma(\alpha n + 1)}$ is a solution, and that there is no other one up to values on a set of measure 0.
2. Show that $F(s) = \frac{s^{\alpha - 1}}{1 + s^\alpha}$ for $\operatorname{Re} s > 0$, and that this function is holomorphic for $|\operatorname{Arg} s| < \pi$.
3. Show that $f(t) \sim \frac{t^{-\alpha}}{\Gamma(1 - \alpha)}$ as $t \to \infty$, and give the whole expansion.
4. What is $f$ for $\alpha = \frac12$?
:::

::: exercise exr:lopc-square-zero {level=2}
Let $f$ be locally integrable on $[0, \infty)$ with $\int_0^\infty |f(t)| \, e^{-ct} \, dt < \infty$ for some real $c$.

1. Show without the theorem of Titchmarsh: if $f * f = 0$ almost everywhere, then $f = 0$ almost everywhere.
2. Show that no such function $f$ satisfies $f * g = g$ for all continuous $g$ with compact support in $[0, \infty)$.
:::

::: exercise exr:lopc-hausdorff {level=4 source=hausdorff1921}
Let $c_0, c_1, c_2, \dots$ be real numbers. For $k \ge 0$ let $d_{n,k} = \sum_{j=0}^k (-1)^j \binom kj c_{n+j}$. Prove the theorem of Hausdorff: there is a positive Borel measure $\mu$ on $[0, 1]$ with
$$ c_n = \int_{[0, 1]} x^n \, d\mu(x) \qquad (n = 0, 1, 2, \dots) $$ {#eq:lopc-hausdorff}
if and only if $d_{n,k} \ge 0$ for all $n, k \ge 0$. Show that $\mu$ is unique.

*Hint.* For $0 \le k \le N$ consider the masses $\binom Nk d_{k,N-k}$ at the points $\frac kN$.
:::

::: exercise exr:lopc-compute {level=2 compute=true}
Let $f$ be the continuous function with the transform $F(s) = \frac{e^{-\sqrt s}}{1 + \sqrt s}$. Compute $f(1)$ and $f(100)$ to 10 digits with two methods that have nothing in common. Compare $f(100)$ with the first two nonzero terms of @thm:lopc-large-time.
:::

::: exercise exr:lopc-lean {level=2 lean=true}
Prove in Lean for a continuous $f : \mathbb{R} \to \mathbb{R}$ and real $t$ the case $\alpha = \beta = 1$ of @prop:lopc-fractional:
$$ \int_0^t \int_0^v f(u) \, du \, dv = \int_0^t (t - u) \, f(u) \, du . $$
:::

## Talk about it

- Heaviside used rules that he had not proved, and he tested them on problems with a known answer. When is it right to work like this? What did this chapter add to his rules?
- For the same transform we have the line, the residues, the formula of Post and Widder, the loop for large times and Talbot's contour. For which question would you use each of them?
- A computer gives you a value of an inverse transform with 15 digits. Which questions about $F$ do you ask before you believe it?
