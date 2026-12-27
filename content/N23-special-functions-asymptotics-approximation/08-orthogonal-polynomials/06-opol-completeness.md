---
title: Completeness
---

The polynomials $p_0, p_1, p_2, \dots$ are an orthonormal family in $L^2(\mu)$. When is it complete, so that each $f \in L^2(\mu)$ is the sum of its series $\sum \langle p_n, f \rangle \, p_n$? By @thm:hilb-parseval we have to show that the polynomials are dense, and by @prop:hilb-perp-perp that only $g = 0$ is orthogonal to all polynomials.

## Bounded intervals

::: proposition prop:opol-complete-compact (Compact support) {lean="none: Mathlib has no orthogonal polynomials of a measure"}
If $\mu$ has a compact support, then the polynomials are dense in $L^2(\mu)$.
:::

::: proof
Let the support be contained in $[a, b]$, and let $g \in L^2(\mu)$ with $\int p \, g \, d\mu = 0$ for all polynomials $p$. As $\mu$ is finite, $g$ is integrable. Let $f$ be continuous on $[a, b]$. By @thm:weierstrass-approximation there are polynomials that converge to $f$ uniformly on $[a, b]$. So $\int f \, g \, d\mu = 0$. Let $c \in \mathbb{R}$, and let $f_\delta$ be 1 on $(-\infty, c]$, 0 on $[c + \delta, \infty)$ and linear between. As $\delta \to 0$, dominated convergence (@thm:mct-dominated) gives
$$ \int_{(-\infty, c]} g \, d\mu = 0 . $$
The Borel sets $S$ with $\int_S g \, d\mu = 0$ form a Dynkin system (@def:salg-dynkin); $\mathbb{R}$ is one of them because of the case $c = b$. The half-lines $(-\infty, c]$ form a π-system that generates the Borel sets. By @thm:salg-pi-lambda $\int_S g \, d\mu = 0$ for all Borel sets $S$. We take for $S$ the sets on which the real or the imaginary part of $g$ is positive or negative. So $g = 0$ almost everywhere, by @prop:lint-zero-ae.
:::

::: example ex:opol-step (A step in Legendre polynomials)
Let $f(x) = -1$ for $x < 0$ and $f(x) = 1$ for $x > 0$, in $L^2(-1, 1)$. Its series is $\sum c_n P_n$ with $c_n = \frac{2n+1}{2} \int_{-1}^1 f \, P_n \, dx$. For even $n$ this is 0. For odd $n$ we use the equation $((1 - x^2) P_n')' = -n(n+1) P_n$ of @eq:frob-legendre-selfadjoint and integrate over $[0, 1]$:
$$ c_n = (2n + 1) \int_0^1 P_n \, dx = \frac{(2n+1) \, P_n'(0)}{n(n+1)} . $$ {#eq:opol-step}
So $f = \frac32 P_1 - \frac78 P_3 + \frac{11}{16} P_5 - \frac{75}{128} P_7 + \cdots$ in $L^2(-1, 1)$. The norm of the error after $1$, $2$, $3$ and $4$ terms is $0.707$, $0.530$, $0.442$ and $0.387$. After 11 terms, up to the degree 21, it is $0.238$. The series converges, as @prop:opol-complete-compact says, but the step makes it slow. The coefficients decrease only like $n^{-1/2}$.
:::

## Weights on the whole line

If the support is not bounded, the theorem of Weierstrass does not help. The example of Stieltjes gives a warning: the function $g(x) = \sin(2\pi \ln x)$ is not 0 in $L^2(w_0 \, dx)$. By @eq:opol-stieltjes-moments, with the cases $\varepsilon = 0$ and $\varepsilon = 1$, it is orthogonal to all polynomials. So the polynomials are not dense in this space. The weight $x^{-\ln x}$ tends to 0 faster than each power of $x$, but this is not enough. An exponential rate is enough.

::: theorem thm:opol-complete (Completeness for weights with exponential decay) {lean="none: Mathlib has no completeness theorem for polynomials on the line"}
Let $w \ge 0$ be a measurable function on $\mathbb{R}$, and let $\int e^{c|x|} \, w(x) \, dx < \infty$ for some $c > 0$. Then the polynomials are dense in $L^2(\mathbb{R}, w \, dx)$.
:::

::: proof
The polynomials are in $L^2(\mathbb{R}, w \, dx)$, because $|x|^n \le C_n e^{c|x|}$. Let $g \in L^2(\mathbb{R}, w \, dx)$ with $\int p \, g \, w \, dx = 0$ for all polynomials $p$. We show that $g w = 0$ almost everywhere.

*A holomorphic function.* Let $S = \{ z : |\operatorname{Im} z| < \frac c2 \}$. For $z \in S$ let
$$ \Phi(z) = \int_{-\infty}^\infty e^{-ixz} \, g(x) \, w(x) \, dx . $$
We have $|e^{-ixz}| = e^{x \operatorname{Im} z} \le e^{c|x|/2}$. By the inequality of Cauchy and Schwarz (@thm:lsp-holder)
$$ \int e^{c|x|/2} \, |g| \, w \, dx \le \Big( \int |g|^2 \, w \, dx \Big)^{1/2} \Big( \int e^{c|x|} \, w \, dx \Big)^{1/2} < \infty . $$
So one integrable function bounds the integrand for all $z \in S$. We apply @lem:gmfn-parameter to each half-line. The function $\Phi$ is holomorphic in $S$, and
$$ \Phi^{(n)}(0) = \int_{-\infty}^\infty (-ix)^n \, g(x) \, w(x) \, dx = 0 \qquad (n \ge 0) . $$

*The end.* The power series of $\Phi$ at 0 is 0. So $\Phi = 0$ near 0, and by the [[identity-theorem|identity theorem]] (@thm:cif-identity) $\Phi = 0$ in $S$. For real $\xi$ the number $\Phi(2\pi\xi)$ is the Fourier transform of $g w$ at $\xi$, and $g w \in L^1(\mathbb{R})$. By @cor:ftr-injective $g w = 0$ almost everywhere. So $g$ is 0 in $L^2(\mathbb{R}, w \, dx)$, and @prop:hilb-perp-perp gives the claim.
:::

The theorem covers the weight $e^{-x^2}$, so it gives a second proof that the functions of Hermite are complete (@thm:plch-hermite-basis). It covers $x^\alpha e^{-x}$ on $(0, \infty)$ with $\alpha > -1$, and $e^{-|x|^s}$ for all $s \ge 1$. For a slower decay the theorem can fail: @exr:opol-quarter shows it for $e^{-x^{1/4}}$ on $(0, \infty)$.

::: check chk:opol-completeness
1. Let $\mu$ be a sum of point masses $m_k > 0$ at $\frac1k$ for $k = 1, 2, \dots$, with $\sum m_k < \infty$. Are the polynomials dense in $L^2(\mu)$?
2. Where does the proof of @thm:opol-complete fail for $w_0(x) = x^{-\ln x}$ on $(0, \infty)$?
3. What does @eq:opol-step give for the sum $\sum \frac{2 c_n^2}{2n+1}$?
:::
