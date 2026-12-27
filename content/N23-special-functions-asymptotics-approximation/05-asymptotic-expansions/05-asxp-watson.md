---
title: "Watson's lemma"
---

## The lemma

Many functions are given as integrals $\int_0^\infty e^{-zt} f(t) \, dt$ with a large parameter $z$. The factor $e^{-zt}$ makes the integrand small, except where $t$ is not much larger than $\frac{1}{|z|}$. So only the behavior of $f$ near 0 should matter. @fig:asxp-watson shows this for $z = 1$, 5 and 20.

::: figure fig:asxp-watson {fig=n23-asxp-watson width=0.8}
The function $f(t) = (1 + t)^{-1/2}$ on $[0, 2]$ (thick), and the weights $e^{-xt}$ for $x = 1$, 5 and 20 (from top to bottom). For large $x$ the weight is concentrated near $t = 0$, where $f$ is close to the first terms $1 - \frac t2 + \frac{3t^2}{8}$ of its Taylor series (dashed).
:::

If $f$ is a power of $t$, the integral is known. For $\lambda > 0$ and $\operatorname{Re} z > 0$,
$$ \int_0^\infty e^{-zt} \, t^{\lambda - 1} \, dt = \Gamma(\lambda) \, z^{-\lambda} . $$ {#eq:asxp-laplace-power}
For $z > 0$ the substitution $u = zt$ gives Euler's integral. Both sides are holomorphic for $\operatorname{Re} z > 0$ (@lem:gmfn-parameter), so by @thm:cif-identity they agree there. If $f$ has an expansion in powers of $t$ near 0, we can use the formula for each term.

::: theorem thm:asxp-watson (Watson's lemma) {lean="none: Mathlib has the gamma integral but no expansion of a Laplace integral"}
Let $f \colon (0, \infty) \to \mathbb{C}$ be locally integrable, with $\int_0^\infty |f(t)| \, e^{-ct} \, dt < \infty$ for some $c \ge 0$. Suppose that
$$ f(t) \sim \sum_{n=0}^{\infty} a_n t^{\lambda_n - 1} \qquad (t \to 0+) , $$ {#eq:asxp-watson-hypothesis}
where $0 < \lambda_0 < \lambda_1 < \cdots$ and $\lambda_n \to \infty$. Then for each $\delta \in (0, \frac\pi2)$
$$ \int_0^\infty e^{-zt} f(t) \, dt \sim \sum_{n=0}^{\infty} a_n \Gamma(\lambda_n) \, z^{-\lambda_n} \qquad (z \to \infty) , $$ {#eq:asxp-watson}
uniformly for $|\operatorname{Arg} z| \le \frac\pi2 - \delta$.
:::

This is **Watson's lemma**. The proof has two steps. Near 0 the error of the expansion @eq:asxp-watson-hypothesis is at most a constant times a power of $t$, and its integral is the error that we want. Away from 0 the factor $e^{-zt}$ is exponentially small.

::: proof
Fix $N \ge 0$ and let $r_N(t) = f(t) - \sum_{n<N} a_n t^{\lambda_n - 1}$. By @eq:asxp-laplace-power, the error after $N$ terms of @eq:asxp-watson is $\int_0^\infty e^{-zt} r_N(t) \, dt$. By hypothesis there are $K$ and $T > 0$ with $|r_N(t)| \le K t^{\lambda_N - 1}$ for $0 < t \le T$. Let $c' = c + 1$. Then
$$ C_N = \int_T^\infty |r_N(t)| \, e^{-c' t} \, dt < \infty , $$
because this holds for $f$ and for each power of $t$.

Let $\sigma = \sin \delta$. For $|\operatorname{Arg} z| \le \frac\pi2 - \delta$ we have $\operatorname{Re} z \ge \sigma |z|$. If also $\sigma |z| \ge c'$, then the integral over $(0, T)$ is at most
$$ \int_0^T e^{-\sigma |z| t} K t^{\lambda_N - 1} \, dt \le K \, \Gamma(\lambda_N) \, (\sigma |z|)^{-\lambda_N} . $$
For $t \ge T$ we write $e^{-\sigma |z| t} = e^{-(\sigma |z| - c') t} e^{-c' t} \le e^{-(\sigma |z| - c') T} e^{-c' t}$. So the integral over $(T, \infty)$ is at most $C_N e^{-(\sigma |z| - c') T}$. This is $O(|z|^{-\lambda_N})$ as $z \to \infty$. The constants depend on $N$ and $\delta$, and not on $\operatorname{Arg} z$.
:::

The theorem has weak hypotheses. The function $f$ can have jumps or integrable singularities away from 0, and two functions that agree on a small interval $(0, T)$ give the same expansion. The price is that the result can diverge even if the series of $f$ converges near 0. The new factor $\Gamma(\lambda_n)$ grows faster than each power $r^n$ in the common case $\lambda_n = \lambda_0 + n$. The integral $S$ is the example: for $x > 0$ the substitution $t = \frac sx$ in @eq:asxp-integral gives
$$ x \, S(x) = \int_0^\infty e^{-s/x} \frac{1}{1 + s} \, ds , $$ {#eq:asxp-integral-laplace}
and the geometric series $\sum (-1)^n s^n$ becomes $\sum (-1)^n n! \, x^{n+1}$.

::: pitfall pit:asxp-exponent (The exponent is one less)
A term $a t^\mu$ of $f$ has $\lambda = \mu + 1$. So $\sqrt t$ gives $\Gamma(\frac32) z^{-3/2}$, and the constant 1 gives $\Gamma(1) z^{-1}$. If you forget the shift, a constant term gives $\Gamma(0)$, and this warns you.
:::

## A bound for the error

::: proposition prop:asxp-watson-bound (An error bound for Watson's lemma) {lean="none: Mathlib has the gamma integral but no expansion of a Laplace integral"}
Let $f$, $c$, $a_n$ and $\lambda_n$ be as in @thm:asxp-watson, let $N \ge 0$, and suppose that there is a constant $K$ with
$$ \Big| f(t) - \sum_{n=0}^{N-1} a_n t^{\lambda_n - 1} \Big| \le K \, t^{\lambda_N - 1} e^{ct} \qquad \text{for all } t > 0 . $$
Then for $\operatorname{Re} z > c$
$$ \Big| \int_0^\infty e^{-zt} f(t) \, dt - \sum_{n=0}^{N-1} a_n \Gamma(\lambda_n) z^{-\lambda_n} \Big| \le \frac{K \, \Gamma(\lambda_N)}{(\operatorname{Re} z - c)^{\lambda_N}} . $$ {#eq:asxp-watson-bound}
:::

::: proof
As in the last proof, the left side is the modulus of $\int_0^\infty e^{-zt} r_N(t) \, dt$. It is at most $\int_0^\infty e^{-(\operatorname{Re} z - c) t} K t^{\lambda_N - 1} \, dt$, and @eq:asxp-laplace-power gives the value of this integral.
:::

::: example ex:asxp-watson (A square root)
Let $I(x) = \int_0^\infty e^{-xt} \frac{dt}{\sqrt{t (1 + t)}}$ for $x > 0$. Near 0 the binomial series gives $f(t) = \sum \binom{-1/2}{n} t^{n - 1/2}$, so $\lambda_n = n + \frac12$. We have $\Gamma(n + \frac12) = \sqrt\pi \, (\frac12)_n$ with $(\frac12)_n = \frac12 \cdot \frac32 \cdots (n - \frac12)$, and $\binom{-1/2}{n} = (-1)^n \frac{(1/2)_n}{n!}$. By Watson's lemma
$$ I(x) \sim \sqrt{\frac\pi x} \sum_{n=0}^{\infty} \frac{(-1)^n}{n!} \Big( \frac12 \Big)_n^2 \, x^{-n} = \sqrt{\frac\pi x} \Big( 1 - \frac{1}{4x} + \frac{9}{32 x^2} - \frac{75}{128 x^3} + \frac{3675}{2048 x^4} - \cdots \Big) . $$ {#eq:asxp-sqrt-integral}

How good is it? Let $g(t) = (1 + t)^{-1/2}$. The sign of $g^{(N)}$ is $(-1)^N$, and $|g^{(N)}|$ decreases on $[0, \infty)$. So by Taylor's formula with the remainder of Lagrange, the error of the binomial series after $N$ terms lies between 0 and the first omitted term, for every $t > 0$. The integral keeps this property. Hence the error of @eq:asxp-sqrt-integral after $N$ terms lies between 0 and the first omitted term, for every $x > 0$.

At $x = 10$ the value is $I(10) = 0.5478075643$, and $I(10) / \sqrt{\pi/10} = 0.9773566865$. The partial sums of the bracket are $1$, $0.975$, $0.9778125$, $0.9772266$ and $0.9774060$. After four terms the error (sum minus value) is $-1.3 \cdot 10^{-4}$, and the first omitted term is $1.79 \cdot 10^{-4}$.
:::

For complex $z$ the bound @eq:asxp-watson-bound becomes bad when $\operatorname{Arg} z$ is close to $\pm \frac\pi2$, since then $\operatorname{Re} z$ is small. The next section repairs this if $f$ is holomorphic.

Watson's lemma also explains an expansion of @sec:eums-stirling. Binet's function is $\mu(z) = \int_0^\infty e^{-zt} f(t) \, dt$ with $f(t) = \frac1t \big( \frac{1}{e^t - 1} - \frac1t + \frac12 \big)$ (@prop:eums-binet). By the generating function of the Bernoulli numbers, $f(t) = \sum_{j \ge 1} \frac{B_{2j}}{(2j)!} t^{2j-2}$ near 0. Here $\lambda = 2j - 1$, and the lemma gives the terms $\frac{B_{2j}}{(2j)!} \, (2j - 2)! \, z^{1 - 2j} = \frac{B_{2j}}{2j (2j - 1) z^{2j - 1}}$ of Stirling's series. The Euler-Maclaurin formula gives more, namely explicit bounds.

::: check chk:asxp-watson
1. Find the expansion of $\int_0^\infty e^{-xt} \cos t \, dt$ from Watson's lemma, and compare it with the exact value $\frac{x}{x^2 + 1}$.
2. Let $f(t) = e^{\sqrt t}$. What are $\lambda_n$ and $a_n$, and what are the first three terms of the expansion of $\int_0^\infty e^{-xt + \sqrt t} \, dt$?
3. Let $f(t) = \frac{1}{1 + t}$ for $t \le 5$ and $f(t) = 0$ for $t > 5$. How does the expansion of $\int_0^\infty e^{-xt} f(t) \, dt$ differ from the one for $\frac{1}{1 + t}$?
:::
