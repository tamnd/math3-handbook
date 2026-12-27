---
title: Holomorphic functions of several variables and Cauchy's formula on polydiscs
---

Take the real function $\frac{xy}{x^2 + y^2}$ on the plane, and give it the value 0 at the origin. Fix $y$ and change $x$: you see a smooth function of $x$. Fix $x$ and change $y$: you see a smooth function of $y$. Now walk to the origin on the line $y = x$. The function has the value $\frac12$ on the whole way, and then it jumps to 0.

@fig:hsev-real shows where the jump comes from. The function is constant on each half line that starts at the origin, and different half lines have different values. So a function of two real variables can be smooth in each variable and not even continuous.

::: figure fig:hsev-real {fig=n15-hsev-real width=0.8}
The level lines of $\frac{xy}{x^2 + y^2}$ are half lines that end at the origin. The numbers at the edge are the values on them. On the two axes the value is 0. The value at the origin is 0 too, but each number from $-\frac12$ to $\frac12$ occurs as close to the origin as you like.
:::

Now take a function $f(z, w)$ of two complex variables. Suppose that it is holomorphic in $z$ for each fixed $w$, and holomorphic in $w$ for each fixed $z$. Can it do the same? This chapter proves that it cannot, if $f$ is bounded near each point. The general case waits for Section 4.3.

The tool is Cauchy's formula. For a function of one variable it gives the values in a disc from the values on the circle. For two variables we use it twice. Then the values on a product of two circles give the values on the product of two discs. This product of circles is a small part of the boundary: it has the dimension 2, and the whole boundary has the dimension 3. From the formula we get power series, estimates and limits, almost as for one variable.

Not everything stays the same. The zeros of $zw$ fill two complex lines. The equation $\bar\partial u = f$ becomes a system with more equations than unknown functions. And the ball and the product of two discs, which look like two versions of the disc, are different domains: no holomorphic change of variables turns one into the other. The last section proves this.

## Goals

After this chapter you can:

- say what a holomorphic function of $n$ variables is in four ways, and pass from each one to the others;
- write a holomorphic function on a polydisc as an integral over a torus, and compute this integral on a grid;
- find the power series of a function and the polydiscs in which it converges;
- decide which theorems of one variable hold in $\mathbb{C}^n$, and give an example where one fails;
- use the inverse function theorem and the implicit function theorem for holomorphic maps;
- split a differential form into its types, and test the condition for $\bar\partial u = f$;
- write down automorphisms of the ball, and prove that the ball and the polydisc are not biholomorphic.

## Prerequisites

N5 gives the theory for one variable:

- the derivative: @def:hol-complex-differentiable, @prop:hol-rules, @def:hol-wirtinger, @thm:hol-cauchy-riemann;
- the formula of Cauchy: @thm:cif-integral-formula, @prop:cif-mean-value, @def:cif-locally-uniform, @thm:cif-weierstrass, @prop:cif-trapezoid-error;
- zeros and values: @thm:cif-identity, @thm:cif-maximum-modulus, @thm:argp-hurwitz, @thm:argp-open-mapping;
- maps: @thm:conf-schwarz-lemma, @thm:conf-disc-automorphisms, @prop:argp-univalent-derivative, @def:rmt-exhaustion.

From N2 we use @thm:c1-implies-differentiable, @thm:chain-rule-rn, @thm:inverse-function, @thm:volume-ball and forms on open sets with @prop:df-wedge-rules, @prop:df-d-product, @thm:d-squared-zero, @thm:pullback-commutes-d. From N3 we use @thm:mcont-heine-cantor, @prop:nsp-derivative-limit, @thm:asc-arzela-ascoli, @cor:mcont-nearest-point. From N6 we use @thm:fub-tonelli, @thm:fub-fubini, @thm:cvar-linear, @thm:cvar-change-of-variables, @thm:cvar-polar, @thm:lsp-holder and @thm:mct-parameter-derivative.

One section needs the Fréchet spaces of N7, @def:lcvx-frechet. Submanifolds of $\mathbb{R}^m$ come from G4, @def:sie-slice-chart. From A2 we use @lem:inv-block-det, @thm:cip-cauchy-schwarz and @thm:cip-unitary-equivalent.

A *domain* is an open set that is connected and not empty. The letter $n$ is the number of complex variables, and $n \ge 1$ if nothing else is said. For $n = 2$ we write $(z, w)$ for the coordinates. "Smooth" means of class $C^\infty$. The programs are in `examples/N15/torus/`.
