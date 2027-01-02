---
title: Matrix monotone and matrix convex functions
---

If $0 \le a \le b$, then $f(a) \le f(b)$ for every nondecreasing function $f$. For positive semidefinite matrices $A \preceq B$ the same conclusion $f(A) \preceq f(B)$ holds only for a small class of functions. @fig:mmon-classes shows three functions of the class and three increasing functions outside it. Loewner's theorem describes the class completely: on $(0, \infty)$ its positive members are the averages of the functions $t/(\lambda + (1 - \lambda)t)$ with $0 \le \lambda \le 1$.

::: figure fig:mmon-classes {fig=a17-mmon-classes width=0.95}
Six increasing functions on $[0, 3]$. The three on the left, $\sqrt t$, $\log(1 + t)$ and $2t/(1 + t)$, keep the Loewner order for positive semidefinite matrices of every size. The three on the right, $t^{3/2}$, $t^2$ and $e^t - 1$, already fail for some pair of $2 \times 2$ matrices. The curves on the left are concave and those on the right are convex. Section 8.4 shows that this is no accident.
:::

The chapter starts with the rules and the first examples. It differentiates matrix functions and finds Loewner's test with divided differences. It proves the operator Jensen inequality and shows that on $(0, \infty)$ the positive operator monotone functions are the positive operator concave functions. Then it proves Loewner's theorem by the route of Hansen: compactness, extreme points and an integral. At the end it moves the theorem to an interval and uses it for the powers $t^r$, for the concavity theorem of Lieb and Ando and for operator means.

## Goals

After this chapter you can:

- decide if a function is operator monotone or operator convex with the rules, with Loewner matrices and with integral formulas;
- compute the derivative of a matrix function with the Daleckii-Krein formula;
- prove and use the operator Jensen inequality, and pass between monotone and concave functions on $(0, \infty)$;
- state Loewner's theorem, find the measure of a given operator monotone function and explain each step of the proof;
- write $t^r$ and $\log t$ as integrals of simple functions and deduce Lieb's concavity theorem.

## Prerequisites

From A2 you need the spectral theorem (@thm:spec-complex) and square roots of positive operators (@thm:spec-square-root). You also need the operator norm (@def:man-operator-norm), Weyl's bound for eigenvalues (@cor:man-weyl) and the [[kronecker-product|Kronecker product]] (@def:tp-kronecker, @prop:tp-kronecker-rules, @prop:tp-vec). From N1 you need the mean value theorem (@thm:mean-value), Taylor's theorem (@thm:taylor-peano) and the theorem of Bolzano and Weierstrass (@thm:bolzano-weierstrass). You also need the Weierstrass approximation theorem (@thm:weierstrass-approximation), derivatives of uniform limits (@thm:uniform-limit-derivative) and differentiation under the integral sign (@lem:tech-differentiate-under). From N3 you need the [[riemann-stieltjes-integral|Riemann-Stieltjes integral]] (@def:bv-rs-integral) with its representation of positive functionals (@prop:bv-riesz-positive), and the space of square summable sequences (@def:ms-sequence-spaces).

From earlier chapters of this volume you need matrices with given blocks (@prop:usim-complete-isometry) and the Rayleigh bounds (@lem:wmin-rayleigh). You also need most of Chapter 7: block matrices (@thm:psdm-block), the rules for the order (@prop:psdm-order-rules, @thm:psdm-loewner-heinz), the Schur product theorem (@thm:psdm-schur-product), Cauchy matrices (@prop:psdm-cauchy) and the parallel sum (@prop:psdm-parallel-sum).

Sections 8.1 to 8.4 are the core. Sections 8.5 to 8.7 prove Loewner's theorem and can be read as one unit. Section 8.8 needs Sections 8.2 and 8.7, and Section 8.9 needs only Section 8.2 and the statement of Loewner's theorem. On a first reading you can take the proof of @prop:mmon-kraus on trust.
