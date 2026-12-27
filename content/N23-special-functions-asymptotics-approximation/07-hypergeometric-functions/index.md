---
title: "Hypergeometric functions"
---

Take the series of $\ln(1 + x)$, of $\arcsin x$, of $(1 - x)^{-a}$ and of the period of a pendulum. In each of them the quotient of two neighboring terms is a rational function of $n$. For the first three functions we know closed forms, and for the pendulum there is none. One series with three parameters contains all four. This is the hypergeometric function $F(a, b; c; z)$, the subject of this chapter, and @fig:hygf-members shows six cases.

::: figure fig:hygf-members {fig=n23-hygf-members width=1}
Six functions $F(a, b; c; x)$ for $-1 < x < 1$. Left: the parameters $(1, b; b)$, $(1, 1; 2)$ and $(\frac12, \frac12; 1)$. These functions tend to infinity at 1, the first like a power and the other two like a logarithm. Right: $(\frac12, \frac12; \frac32)$, $(-\frac12, b; b)$ and the polynomial $(-2, 3; 1)$. They have a limit at 1.
:::

What do we gain from the general function? Its series converges only for $|z| < 1$, and its coefficients are elementary. Everything else about it needs a second description. We use three of them: an integral over $[0, 1]$, a differential equation with the singular points $0$, $1$ and $\infty$, and an integral of gamma functions along a vertical line. The first one gives the function on the whole plane with a cut, and its value at 1. The second one connects the behavior at 0 with the behavior at 1 and at infinity. The third one shows that the expansions at 0 and at infinity are two sides of one integral.

The results are formulas that one can compute with. The sum of the squares of the binomial coefficients is one line. The period of a pendulum near the upper position comes from a logarithm. Landen's transformation doubles the number of correct digits with each step. If one parameter goes to infinity, we get the confluent functions. The error function, the incomplete gamma function and Bessel's functions are among them. The last section says which formula to use for which $z$.

## Goals

After this chapter you can:

- find the parameters of a hypergeometric series from the quotient of two terms;
- continue $F$ from the unit disc to the plane without $[1, \infty)$, and give its value at 1;
- evaluate sums of binomial coefficients with the sums of Vandermonde, Pfaff and Saalschütz;
- transform $F$ to another argument, and connect its behavior at $0$, $1$ and $\infty$;
- say when a logarithm appears, and find its coefficient;
- compute $K(k)$ with the arithmetic-geometric mean, and write it with theta functions;
- give the asymptotic expansions of $M(a, c, z)$ and $U(a, c, z)$, with the sectors in which they hold;
- write $F$ as a Mellin-Barnes integral, and move the path to get a series;
- choose a good formula for the computation of $F(a, b; c; z)$, and see where digits are lost.

## Prerequisites

From N1 you need the test of Weierstrass for uniform convergence (@thm:weierstrass-m-test). From N4 you need the method of Frobenius (@sec:frob-method) and the Bessel function $J_\nu$ (@def:frob-bessel). The exercises use the Legendre polynomials (@def:frob-legendre-poly) and the Hermite polynomials (@eq:frob-hermite).

From N5 you need the binomial series (@prop:cps-binomial), Cauchy's theorem (@thm:cint-simply-connected), the [[identity-theorem]] (@thm:cif-identity), Weierstrass's theorem on limits (@thm:cif-weierstrass) and the [[residue-theorem]] (@thm:res-residue-theorem). You also need the reflection formula and the Beta integral (@thm:gz-reflection, @prop:gz-beta-gamma), the pendulum (@eq:ell-pendulum) and the [[arithmetic-geometric-mean]] (@def:ell-agm). From N6 you need Fubini's theorem (@thm:fub-fubini). A remark on theta functions uses their transformation law from N8 (@thm:psum-theta).

From Chapter 1 of this volume you need the Pochhammer symbol (@eq:gmfn-pochhammer), holomorphic integrals over a half-line (@lem:gmfn-parameter), a product formula (@thm:gmfn-rational-product) and the [[digamma-function]]. From Chapter 2 you need the size of the gamma function (@cor:eums-ratio, @cor:eums-vertical). From Chapter 5 you need the notion of an [[asymptotic-expansion]]. No proof uses Chapters 3, 4 or 6.

For $x > 0$, $\ln x$ is the natural logarithm. For complex $z \ne 0$, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ is the principal logarithm with $-\pi < \operatorname{Arg} z \le \pi$, and $z^s = e^{s \operatorname{Log} z}$. We write $\arg z$ if the argument can leave this interval, and then we say which value we take. The *slit plane* is $\mathbb{C} \setminus (-\infty, 0]$. The letter $K$ is the complete elliptic integral with the modulus $k$ as its argument, and $k' = \sqrt{1 - k^2}$.
