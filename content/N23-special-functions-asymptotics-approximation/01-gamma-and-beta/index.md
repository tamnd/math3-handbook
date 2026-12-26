---
title: The gamma and beta functions
---

The gamma function continues the factorials: $\Gamma(n + 1) = n!$ for $n = 0, 1, 2, \dots$, and $\Gamma(x + 1) = x \Gamma(x)$ for all $x > 0$. Many other functions do the same. @fig:gmfn-impostor shows one of them. It has the value 1 at 1, it satisfies the same rule, and it passes through the same factorials. In the left picture it is hard to say which curve is the right one.

::: figure fig:gmfn-impostor {fig=n23-gmfn-impostor width=1}
Left: the function $\Gamma(x)$ (solid) and the function $G(x) = \Gamma(x) (1 + 0.1 \sin 2\pi x)$ (dashed) for $0.15 \le x \le 4.4$. The dots are the values $0!, 1!, 2!, 3!$ at $x = 1, 2, 3, 4$. Right: $\ln \Gamma(x)$ (solid) and $\ln G(x)$ (dashed) for $0.2 \le x \le 5$. The first graph is convex. The second one is not.
:::

The right picture gives a hint. The logarithm of $\Gamma$ bends only upward, and the logarithm of the second function does not. This is a property that selects $\Gamma$ among all functions with the same rule, by a theorem of H. Bohr and J. Mollerup. There is a second property that does the same in the complex plane. It is due to H. Wielandt, and it is about the size of the function in a strip.

A theorem that says "only one function has these properties" is also a tool. To prove a formula for $\Gamma$, we show that the other side has the properties. This chapter uses the tool for the multiplication formula of Gauss. Then it builds the logarithmic derivative of $\Gamma$, which gives exact sums of many series. It ends with integrals: over a simplex, over a contour in the complex plane, and over a part of the half-line. The contour integral also gives a fast way to compute $\Gamma$.

Volume N5 has the continuation of $\Gamma$ to the complex plane, its products, its reflection formula and the [[beta-function]]. We use them here and do not prove them again.

## Goals

After this chapter you can:

- prove that a function is $\Gamma$, by the convexity of its logarithm or by a bound in a strip;
- compute with the digamma function and its derivatives, and find the exact sum of a convergent series with rational terms;
- use the multiplication formula of Gauss, and write a convergent infinite product of rational factors with gamma functions;
- compute integrals over a simplex and the volumes of the sets $\sum |x_i|^p \le 1$;
- write $1/\Gamma$ as an integral over a contour in the complex plane, for each complex argument, and say which contours give the same value;
- use the incomplete gamma functions and the error function with bounds;
- compute $\Gamma$ and its logarithm in the complex plane, and compare the errors of three methods.

## Prerequisites

You need the [[gamma-function]] for $x > 0$ (@def:gamma-function, @prop:gamma-factorial) and [[euler-constant|Euler's constant]] $\gamma$ (@cor:euler-constant) from N1. You also need [[convex-function|convex functions]] with the inequalities for the slopes of chords (@def:convex-function, @lem:mvt-three-chords).

From N5 you need the principal logarithm and the principal power (@def:cps-principal-log, @def:cps-power), and Cauchy's theorem and its consequences (@thm:cint-simply-connected, @thm:cif-identity, @thm:cif-liouville, @thm:cif-weierstrass, @thm:cif-morera). You also need the facts on $\Gamma$ in the complex plane: the continuation (@thm:gz-gamma-continuation), the two products (@thm:gz-gamma-product), the reflection formula (@thm:gz-reflection) and the beta function (@prop:gz-beta-gamma).

From N6 you need dominated convergence and the theorems of Tonelli and Fubini (@thm:mct-dominated, @thm:fub-tonelli, @thm:fub-fubini). We use them for functions with complex values, by looking at the real part and the imaginary part.

For $x > 0$, $\ln x$ is the natural logarithm. For complex $z \ne 0$, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ is the principal logarithm with $-\pi < \operatorname{Arg} z \le \pi$. The power $z^s$ is $e^{s \operatorname{Log} z}$, unless the text names another branch. The *slit plane* is $\mathbb{C} \setminus (-\infty, 0]$, where $\operatorname{Log}$ is holomorphic.
