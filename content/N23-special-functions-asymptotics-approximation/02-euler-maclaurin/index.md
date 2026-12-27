---
title: Euler-Maclaurin summation and Stirling's formula
---

A sum with a million terms takes a million additions. An integral of the same function often takes one line. How far is the sum from the integral, and can we compute the difference? @fig:eums-staircase compares the two for the function $f(x) = 4/x$ on $[1, 5]$. The sum $f(2) + f(3) + f(4) + f(5)$ is the area of the four rectangles, and it misses the integral by 1.304. Half of $f(1) - f(5)$ is 1.6, and it repairs most of the gap: the trapezoids in the right picture exceed the integral by 0.296. One more correction, $\frac{1}{12} (f'(5) - f'(1)) = 0.32$, uses only the derivatives at the two ends.

::: figure fig:eums-staircase {fig=n23-eums-staircase width=1}
The function $f(x) = 4/x$ on $[1, 5]$. Left: the rectangle over $[k - 1, k]$ has the height $f(k)$, for $k = 2, 3, 4, 5$. The shaded area between the rectangles and the graph is $4 \ln 5 - \frac{77}{15} = 1.304$. Right: the chords over the same intervals. The shaded area between the chords and the graph is $\frac{101}{15} - 4 \ln 5 = 0.296$.
:::

The formula of Euler and Maclaurin continues this list of corrections as far as we like. Each correction needs one more odd derivative at the two ends, and its coefficient comes from a Bernoulli number. The formula has an exact remainder, so every approximation in this chapter comes with an error bound.

With the formula we compute Euler's constant and the zeta function to many digits from ten terms. We prove Stirling's formula for the gamma function in the whole plane without the negative axis. Its series of corrections diverges, and still it gives $\Gamma(10)$ with a relative error below $3 \cdot 10^{-29}$ if we stop at the right term. For some sums all corrections are 0. Then the error of the trapezoidal rule is much smaller than any power of the step, and the residue theorem says how good the rule is. The same contours give a formula of Abel and Plana, which replaces the corrections by one integral.

## Goals

After this chapter you can:

- compute with Bernoulli polynomials and with their periodic extensions;
- use the Euler-Maclaurin formula with its remainder, and say when the error has the sign of the first omitted term;
- compute a slowly convergent sum, or the constant in the growth of a divergent sum, to many digits;
- use Stirling's formula with an error bound for complex arguments, and find the size of $\Gamma$ on vertical lines;
- decide after which term a divergent series of corrections must stop;
- predict the error of the trapezoidal rule for a holomorphic function from the width of a strip;
- write a sum as an integral with the formula of Abel and Plana.

## Prerequisites

From N1 you need integration by parts, the [[trapezoidal-rule]], [[euler-constant|Euler's constant]] (@cor:euler-constant) and Stirling's formula for factorials (@thm:stirling).

From N5 you need the principal logarithm and the principal power (@def:cps-principal-log, @def:cps-power), the [[identity-theorem]] (@thm:cif-identity), Weierstrass's theorem on limits (@thm:cif-weierstrass), holomorphic integrals (@prop:cif-integral-holomorphic) and the [[residue-theorem]] (@thm:res-residue-theorem). You also need the products of the [[gamma-function]] (@thm:gz-gamma-product) and the continuation of the [[riemann-zeta-function]] (@thm:gz-functional-equation). The Bernoulli numbers $B_n$ are those of @eq:laur-bernoulli, with $B_1 = -\frac12$.

From N3 you need the test of Weierstrass (@prop:nsp-m-test). From N6 you need dominated convergence and the theorems of Tonelli and Fubini (@thm:mct-dominated, @thm:fub-tonelli, @thm:fub-fubini). We use them for functions with complex values, by looking at the real part and the imaginary part. From N8 you need the Fourier series of the Bernoulli polynomials (@prop:ltwo-bernoulli), absolutely convergent Fourier series (@thm:fser-absolute-convergence) and Poisson's summation formula (@thm:psum-poisson).

For $x > 0$, $\ln x$ is the natural logarithm. For complex $z \ne 0$, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ is the principal logarithm with $-\pi < \operatorname{Arg} z \le \pi$, and $z^s = e^{s \operatorname{Log} z}$. The *slit plane* is $\mathbb{C} \setminus (-\infty, 0]$. The number $\lfloor x \rfloor$ is the largest integer that is at most $x$.
