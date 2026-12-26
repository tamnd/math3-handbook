---
title: Exercises
---

::: exercise exr:eums-b4 {level=1}
1. Show that $B_4(x) = x^4 - 2x^3 + x^2 - \frac{1}{30}$, and that $B_4 - B_4(x) = -x^2 (1 - x)^2$.
2. Deduce that $\sum_{k=0}^{N-1} k^3 = \Big( \frac{N(N - 1)}{2} \Big)^2$ for each integer $N \ge 1$.
:::

::: exercise exr:eums-harmonic-block {level=1}
Compute $\sum_{k=101}^{200} \frac1k$ from $\ln 2$ with the two corrections $\frac{f(b) - f(a)}{2}$ and $T_1$. Between which numbers does the sum lie by @thm:eums-sign-of-error?
:::

::: exercise exr:eums-factorial {level=1}
Compute $\ln 100!$ to six decimals with @thm:eums-stirling, and prove that all six are correct.
:::

::: exercise exr:eums-polynomial {level=1}
Let $f$ be a polynomial of degree $d$.

1. Show that the integral in @eq:eums-euler-maclaurin is 0 for all integers $a < b$ if $m \ge d$ and $m \ge 1$. Show the same for $m = d - 1$ if $d \ge 3$ is odd.
2. Find $\sum_{k=1}^{n} k^5$ as a polynomial in $n$.
:::

::: exercise exr:eums-half {level=2}
1. Show that $B_n(\frac12) = -(1 - 2^{1-n}) B_n$ for each $n \ge 0$.
2. Let $f$ have four continuous derivatives on $[a, b]$, let $h = \frac{b - a}{n}$, and let $M_n = h \sum_{k=1}^{n} f \big( a + (k - \frac12) h \big)$ be the midpoint sum. Show that $M_n = \int_a^b f \, dx - \frac{h^2}{24} (f'(b) - f'(a)) + O(h^4)$ as $n \to \infty$.
:::

::: exercise exr:eums-multiplication {level=2}
1. Show that $B_n(mx) = m^{n-1} \sum_{k=0}^{m-1} B_n \big( x + \frac km \big)$ for all integers $m \ge 1$ and $n \ge 0$ and all $x \in \mathbb{C}$.
2. Find $B_n(\frac13)$ for even $n$ as a multiple of $B_n$.
3. Let $n \ge 2$. What does the trapezoidal rule with $m$ intervals give for the function $\tilde B_n$ on $[0, 1]$?
:::

::: exercise exr:eums-simpson {level=2}
Let $f$ have six continuous derivatives on $[a, b]$, and let $h = \frac{b - a}{n}$. Simpson's rule is $S_n = \frac{4 Q_{2n}(f) - Q_n(f)}{3}$.

1. Show that $S_n = \int_a^b f \, dx + \frac{h^4}{2880} (f'''(b) - f'''(a)) + O(h^6)$ as $n \to \infty$.
2. For $f(x) = \frac1x$ on $[1, 2]$ and $n = 4$ the rule gives $S_4 = 0.6931545307$. Subtract the main part of $S_4 - \ln 2$. How many decimals of $\ln 2$ do you get before and after?
:::

::: exercise exr:eums-sqrt {level=2}
1. Show that $\sum_{k=1}^{n} \sqrt k - \frac23 n^{3/2} - \frac12 n^{1/2}$ tends to $\zeta(-\frac12)$ as $n \to \infty$.
2. Compute this number from the four terms $\sqrt1, \sqrt2, \sqrt3, \sqrt4$ and one correction. Prove that the error is at most $1.7 \cdot 10^{-5}$.
3. Use the functional equation to write the number as a multiple of $\zeta(\frac32)$.
:::

::: exercise exr:eums-glaisher {level=2}
1. Show that there is a number $A > 0$ with
$$ 1^1 \cdot 2^2 \cdot 3^3 \cdots n^n = A \; n^{n^2/2 + n/2 + 1/12} \; e^{-n^2/4} \, \Big( 1 + O \Big( \frac{1}{n^2} \Big) \Big) , \qquad n \to \infty . $$
2. For $n = 10$ the logarithm of the product is $102.0828305519$. Compute $A$ to six decimals.
:::

::: exercise exr:eums-odd {level=2}
Show that $\sum_{k=1}^{n} \frac{1}{2k - 1} = \frac12 \ln n + \ln 2 + \frac\gamma2 + \frac{1}{48 n^2} + O \big( \frac{1}{n^4} \big)$ as $n \to \infty$, and test the formula with $n = 10$.
:::

::: exercise exr:eums-central-binomial {level=2}
Show that
$$ \binom{2n}{n} = \frac{4^n}{\sqrt{\pi n}} \Big( 1 - \frac{1}{8n} + \frac{1}{128 n^2} + O \Big( \frac{1}{n^3} \Big) \Big) , \qquad n \to \infty . $$
How large is the error for $n = 10$?
:::

::: exercise exr:eums-half-ratio {level=2}
Let $q(x) = \Gamma(x + \frac12) / \Gamma(x)$ for $x > 0$.

1. Show with @thm:eums-stirling that there are numbers $d_1, d_2, d_3$ with $\ln q(x) = \frac12 \ln x + \frac{d_1}{x} + \frac{d_2}{x^2} + \frac{d_3}{x^3} + O(x^{-4})$ as $x \to \infty$.
2. Show that $q(x) \, q(x + \frac12) = x$, and find $d_1, d_2, d_3$ from this equation.
3. Deduce that $q(x) = \sqrt x \, \big( 1 - \frac{1}{8x} + \frac{1}{128 x^2} + \frac{5}{1024 x^3} + O(x^{-4}) \big)$.
:::

::: exercise exr:eums-alternating {level=2}
1. Define polynomials $E_n(x)$ by $\frac{2 e^{xt}}{e^t + 1} = \sum_{n \ge 0} \frac{E_n(x)}{n!} t^n$ for $|t| < \pi$. Show that $E_n(0) = -\frac{2 (2^{n+1} - 1) B_{n+1}}{n + 1}$ for $n \ge 0$.
2. Let $f \colon [0, \infty) \to \mathbb{C}$ have four continuous derivatives with $\int_0^\infty |f^{(4)}(x)| \, dx < \infty$. Let $f$, $f'$ and $f'''$ tend to 0 at infinity. Apply @eq:eums-even-form to $2 f(2x)$ and to $f(x)$, and show that
$$ \sum_{k=0}^{\infty} (-1)^k f(k) = \frac{f(0)}{2} - \frac{f'(0)}{4} + \frac{f'''(0)}{48} + R , \qquad |R| \le \frac{17}{720} \int_0^\infty |f^{(4)}(x)| \, dx . $$
3. Compare the coefficients with $\frac{E_n(0)}{2 \, n!}$, and compute $\pi = 4 \big( 1 - \frac13 + \frac15 - \cdots \big)$ from ten terms and three corrections.
:::

::: exercise exr:eums-binet-second {level=3}
Prove Binet's second formula: for $\operatorname{Re} z > 0$,
$$ \mu(z) = 2 \int_0^\infty \frac{\arctan(t/z)}{e^{2\pi t} - 1} \, dt , \qquad \text{where } \arctan \frac tz = \frac{1}{2i} \big( \operatorname{Log}(z + it) - \operatorname{Log}(z - it) \big) . $$
:::

::: exercise exr:eums-smooth-periodic {level=3}
Let $f$ have the period 1 and $k \ge 2$ continuous derivatives on $\mathbb{R}$. Let $D_n$ be the difference of the trapezoidal rule with $n$ intervals and the integral of $f$ over $[0, 1]$.

1. Show that $|D_n| \le \frac{2 \zeta(k)}{(2\pi n)^k} \int_0^1 |f^{(k)}(x)| \, dx$.
2. Let $k$ be even. Show that no bound $|D_n| \le C_f \, n^{-p}$ with $p > k + 2$ holds for all these $f$. Look at the function $\tilde B_{k+2}$.
3. Let $f(x) = \sum_{j \ge 1} e^{-\sqrt j} \cos 2\pi j x$. Show that $f$ has derivatives of all orders, that $n^p D_n \to 0$ for each $p$, and that there is no $q < 1$ with $D_n = O(q^n)$.
:::

::: exercise exr:eums-abel-plana-sharp {level=3}
Let $f(z) = \frac{\sin 2\pi z}{1 + z}$.

1. Show that $f$ satisfies @eq:eums-abel-plana-growth with $\delta = 0$, and with no $\delta > 0$.
2. Show that $\int_0^\infty f(x) \, dx = \int_0^\infty \frac{e^{-2\pi y}}{1 + y^2} \, dy$, where the left side is the limit of the integrals over $[0, X]$.
3. Show that the left side of @eq:eums-abel-plana is 0 and that the right side is $-\frac\pi2$.
4. Which step in the proof of @thm:eums-abel-plana fails?
:::

::: exercise exr:eums-exponential-sum {level=4 source=berndt1989}
Show that
$$ \sum_{n=1}^{\infty} \frac{n}{e^{2\pi n} - 1} = \frac{1}{24} - \frac{1}{8\pi} . $$
If you use @eq:eums-tail at $n = 0$ and leave out its remainder, you get $\frac1{12} - \frac{1}{4\pi}$ for this sum, for each $m \ge 1$. This is twice the true value. So the remainder is as large as the sum.
:::

::: exercise exr:eums-zeta-zero {level=2 compute=true}
1. Write a program for $Z_m(s)$ and for the bound of @prop:eums-zeta-error. Compute $|Z_5(\frac12 + it)|$ with $N = 10$ and the bound for $t = 14.1$, $t = 14.134725$ and $t = 14.17$.
2. What do the three numbers prove about $|\zeta(\frac12 + it)|$? Do they prove that $\zeta$ has a zero near $\frac12 + 14.134725 \, i$?
3. How do the value and the bound at $t = 14.134725$ change if you take $m = 10$?
:::

::: exercise exr:eums-lean {level=2 lean=true}
Prove the first step of the Euler-Maclaurin formula on $[0, 1]$. For $f \colon \mathbb{R} \to \mathbb{R}$ with a continuous derivative $f'$,
$$ \int_0^1 \Big( x - \frac12 \Big) f'(x) \, dx = \frac{f(0) + f(1)}{2} - \int_0^1 f(x) \, dx . $$
Use the theorem `intervalIntegral.integral_mul_deriv_eq_deriv_mul` of Mathlib.
:::

## Talk about it

- The Stirling series diverges for every $z$, and still it is the usual way to compute $\Gamma$. Explain to a friend how a divergent series can give 28 correct decimals, and why it cannot give 100 at the same point.
- The trapezoidal rule is the first rule in every course on integration, and it is often called a bad one. For which integrals is it the best one that you know?
- Euler computed $\zeta(2)$ to many decimals with this formula before he knew that it is $\pi^2/6$. What did the number tell him that a proof of convergence did not?
