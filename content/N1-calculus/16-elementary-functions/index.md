---
title: The elementary functions
---

At school $2^x$ is first defined for whole numbers $x$, then for fractions through roots. Then it is extended "by continuity" to all real $x$, which nobody explains. The sine is the ratio of two sides of a right triangle, and its derivative is the cosine "because the picture says so". The number $\pi$ is the ratio of the length of a circle to its width, for a length that nobody has defined. The earlier chapters used $\pi = 3.14159\ldots$ with this school meaning, in examples only. This chapter gives $\pi$ its definition in @def:pi of @sec:elem-pi. This chapter builds all of these functions again from power series, and proves each of the facts that school takes on trust. @fig:elem-exp-log shows the first pair: the exponential function and its inverse, the logarithm.

::: figure fig:elem-exp-log {fig=n1-exp-log width=0.8}
The exponential function and the natural logarithm. Each graph is the mirror image of the other in the line $y = x$ (dashed). The points $(0, 1)$ and $(1, e)$ on the graph of $\exp$ correspond to the points $(1, 0)$ and $(e, 1)$ on the graph of $\ln$.
:::

The exponential function is the sum of the series $\sum x^n/n!$. The Cauchy product of Chapter 4 gives the rule $\exp(x + y) = \exp x \exp y$, and termwise differentiation from Chapter 15 gives $\exp' = \exp$. The logarithm is the inverse of $\exp$, and it agrees with the integral of $1/t$. Real powers $a^x = \exp(x \ln a)$ follow, with all the rules of exponents. The sine and cosine are two more power series. From their series we get their derivatives, the identity $\sin^2 + \cos^2 = 1$, the addition formulas, and the number $\pi$, defined as twice the first positive zero of the cosine (@def:pi). The tangent, the arctangent and the hyperbolic functions come next, and the chapter ends with proofs that $e$ and $\pi$ are irrational. A Go program computes $\exp$, $\ln$ and $\sin$ to within 2 units in the last place.

## Goals

After this chapter you can:

- define $\exp$, $\ln$, $a^x$, $\sin$, $\cos$, $\tan$, $\arctan$, $\sinh$ and $\cosh$, and prove their derivatives and their main identities from the definitions;
- prove that $\pi$, as twice the first positive zero of the cosine, is a period of $\sin$ and $\cos$, and give bounds on it;
- compare the growth of exponentials, powers and logarithms, and compute limits such as $(1 + x/n)^n \to e^x$;
- compute $\exp$, $\ln$ and $\sin$ in floating point by range reduction and a short series, with an estimate of the error;
- prove that $e$ and $\pi$ are irrational.

## Prerequisites

You need series and absolute convergence (@def:series-converges, @def:absolute-convergence) and the Cauchy product (@thm:cauchy-product) from Chapter 4, and the intermediate value theorem (@thm:intermediate-value) and the continuity of inverse functions (@thm:continuous-inverse) from Chapter 6. From Chapters 7 to 11 you need the derivative and its rules, with the chain rule (@thm:chain-rule) and the derivative of an inverse (@thm:inverse-derivative). You also need the sign of the derivative and monotonicity (@prop:derivative-sign-monotone), and the fundamental theorem of calculus (@thm:ftc-first, @thm:ftc-second). From Chapter 15 you need the termwise differentiation of power series (@thm:power-series-differentiable). The number $e$ is the limit of $(1 + 1/n)^n$ from Chapter 3 (@def:euler-number).
