---
title: Summary
---

- The rule $f(x + 1) = x f(x)$ and $f(1) = 1$ do not determine $\Gamma$. All solutions are $p \, \Gamma$ with a function $p$ of period 1 (@ex:gmfn-all-solutions).
- $\ln \Gamma$ is convex on $(0, \infty)$ (@prop:gmfn-gamma-log-convex), and $\Gamma$ is the only positive solution of the rule with $f(1) = 1$ and this property (@thm:gmfn-bohr-mollerup). The proof gives the bounds $L_n(x) \le \Gamma(x) \le L_n(x) (1 + \frac1n)^x$ for $0 < x \le 1$ (@cor:gmfn-gauss-bounds).
- A holomorphic solution on $\operatorname{Re} z > 0$ that is bounded for $1 \le \operatorname{Re} z < 2$ is $F(1) \, \Gamma$ (@thm:gmfn-wielandt).
- $\psi = \Gamma'/\Gamma$ has the series $\psi(z) = -\gamma - \frac1z + \sum_{n \ge 1} \big( \frac1n - \frac{1}{n + z} \big)$ and the rule $\psi(z + 1) = \psi(z) + \frac1z$ (@thm:gmfn-digamma-series). Also $\psi(1 - z) - \psi(z) = \pi \cot \pi z$ (@prop:gmfn-digamma-reflection).
- $\operatorname{Log} \Gamma$ is holomorphic on the slit plane. It has the power series $-\gamma z + \sum_{k \ge 2} \frac{(-1)^k \zeta(k)}{k} z^k$ at 1 (@prop:gmfn-taylor), and it is not the principal logarithm of $\Gamma$ (@pit:gmfn-log-branch).
- An integral $\int_0^\infty f(t, z) \, dt$ of holomorphic functions is holomorphic if each compact set of $z$ has one integrable bound (@lem:gmfn-parameter).
- $\prod_{k=0}^{m-1} \Gamma(z + \frac km) = (2\pi)^{(m-1)/2} m^{1/2 - mz} \Gamma(mz)$ (@thm:gmfn-multiplication). A convergent product of rational factors is a quotient of values of $\Gamma$ (@thm:gmfn-rational-product).
- The numbers $\psi(\frac pq)$ are finite sums of cosines and logarithms (@thm:gmfn-gauss-digamma), and they give the sums of convergent series with rational terms and simple poles (@cor:gmfn-rational-series).
- The integral of $x_1^{a_1 - 1} \cdots x_d^{a_d - 1} (1 - x_1 - \dots - x_d)^{a_0 - 1}$ over the simplex is $\frac{\Gamma(a_0) \cdots \Gamma(a_d)}{\Gamma(a_0 + \dots + a_d)}$ (@thm:gmfn-dirichlet). It gives the volume of the set $\sum |x_i|^p \le 1$ for each $p > 0$ (@cor:gmfn-p-balls).
- $\frac{1}{\Gamma(z)} = \frac{1}{2\pi i} \int_H e^t t^{-z} \, dt$ for every complex $z$ (@thm:gmfn-hankel). On a vertical line this gives Cauchy's beta integral (@prop:gmfn-cauchy-beta).
- $\gamma(a, x)$ and $\Gamma(a, x)$ are the two parts of the integral for $\Gamma(a)$ (@def:gmfn-incomplete), with a series for the first one (@prop:gmfn-incomplete-series). For $x > 0$, $\operatorname{erfc}(x)$ lies between two simple bounds, and their quotient tends to 1 (@prop:gmfn-erfc-bounds).
- A shift with the power series gives $\operatorname{Log} \Gamma$ to 15 digits with 32 terms (@alg:gmfn-shift), and the trapezoidal rule on a parabola gives $1/\Gamma$ (@eq:gmfn-contour-rule).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L_n(x)$ | the quotient of Gauss, $n^x n!$ divided by $x(x + 1) \cdots (x + n)$ | @sec:gmfn-bohr-mollerup |
| $\psi(z)$ | the digamma function, $\Gamma'(z)/\Gamma(z)$ | @sec:gmfn-digamma |
| $\operatorname{Log} \Gamma$ | the holomorphic logarithm of $\Gamma$ on the slit plane that is real on $(0, \infty)$ | @sec:gmfn-digamma |
| $H_n$ | the harmonic number $1 + \frac12 + \dots + \frac1n$ | @sec:gmfn-digamma |
| $T_k(c)$ | the sum of $j^{-k}$ over the integers $j \ge c$ | @sec:gmfn-computing |
| $S_d$ | the simplex of all $x$ with $x_i > 0$ and $x_1 + \dots + x_d < 1$ | @sec:gmfn-dirichlet |
| $B_p^d$ | the set of all $x \in \mathbb{R}^d$ with $\sum \lvert x_i \rvert^p \le 1$ | @sec:gmfn-dirichlet |
| $H_{r,\delta}$ | the Hankel contour with the circle of radius $r$ and two rays at the angle $\delta$ to the negative axis | @sec:gmfn-hankel |
| $(a)_n$ | the Pochhammer symbol $a(a + 1) \cdots (a + n - 1)$ | @sec:gmfn-incomplete |
| $\gamma(a, x)$ | the lower incomplete gamma function, the integral over $(0, x)$ | @sec:gmfn-incomplete |
| $\Gamma(a, x)$ | the upper incomplete gamma function, the integral over $(x, \infty)$ | @sec:gmfn-incomplete |
| $\operatorname{erf}$ | the error function, $\frac{2}{\sqrt\pi}$ times the integral of $e^{-t^2}$ over $(0, x)$ | @sec:gmfn-incomplete |
| $\operatorname{erfc}$ | the complementary error function $1 - \operatorname{erf}$ | @sec:gmfn-incomplete |
