---
title: Power series
---

For $|x| < 1$ the geometric series gives $1 + x + x^2 + \cdots = \frac{1}{1 - x}$, and for $|x| \ge 1$ it diverges, which is natural, since $1/(1 - x)$ is not defined at $x = 1$. Now put $-x^2$ in place of $x$:
$$ 1 - x^2 + x^4 - x^6 + \cdots = \frac{1}{1 + x^2} \qquad\text{for } |x| < 1 . $$
The function $1/(1 + x^2)$ is defined and smooth on all of $\mathbb{R}$, but the series stops at $|x| = 1$ in the same way. @fig:ps-opening shows both. Why does the second series stop where the function has no fault?

::: figure fig:ps-opening {fig=n1-geometric-partial-sums width=1}
Partial sums of two geometric series. (a) $1/(1 - x)$ and the partial sums $s_2$, $s_5$ and $s_{10}$ of $\sum x^n$. They agree with the function inside $(-1, 1)$, and the function grows without bound at $x = 1$. (b) $1/(1 + x^2)$ and the partial sums of $\sum (-1)^n x^{2n}$ of degree 4, 10 and 20. They break away from the function at $|x| = 1$, although the function has no fault there.
:::

A power series $\sum c_n x^n$ is a polynomial of infinite degree. This chapter shows that a power series converges on an interval, symmetric about 0, with a radius that the coefficients determine. Inside the interval the series behaves like a polynomial: it converges uniformly on smaller intervals, and you can differentiate and integrate it term by term. This gives the series for $\ln(1 + x)$ and $\arctan x$, the binomial series, Abel's theorem for the end points, and $\pi$ to 1000 digits. The notes answer the question of @fig:ps-opening with complex numbers.

## Goals

After this chapter you can:

- find the radius of convergence of a power series, and test the two end points;
- differentiate and integrate a power series term by term inside its interval;
- find the Taylor series of a function, and prove that it converges to the function;
- use the binomial series to compute roots;
- use Abel's theorem to find the sum of a series at an end point;
- multiply power series, and compute $\pi$ with a proved error bound.

## Prerequisites

From Chapter 4 you need series and their tests (@def:series-converges, @prop:ser-geometric, @thm:comparison-test, @thm:ratio-test, @thm:alternating-series-test, @def:absolute-convergence) and the Cauchy product (@thm:cauchy-product). From Chapters 2 and 3 you need $\sqrt[n]{n} \to 1$ (@prop:seq-nth-root-n) and the limit superior (@def:limsup, @prop:limsup-characterization). From Chapters 7 to 11 you need derivatives (@def:derivative, @thm:derivative-rules, @thm:chain-rule, @def:higher-derivative, @def:class-ck, @prop:zero-derivative-constant), Taylor's theorem (@thm:taylor-lagrange) and the fundamental theorem (@thm:ftc-second). From Chapter 14 you need uniform convergence and its theorems (@def:uniform-convergence, @thm:weierstrass-m-test, @thm:uniform-limit-continuous, @thm:uniform-limit-integral, @thm:uniform-limit-derivative). The functions $\exp$, $\ln$, $\sin$, $\cos$ and $\arctan$ appear only in examples and exercises. Chapter 16 defines them, and no theorem here depends on them.
