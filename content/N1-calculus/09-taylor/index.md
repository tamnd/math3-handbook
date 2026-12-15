---
title: Taylor's theorem
---

A calculator has to return $\sqrt{1.1}$ or $\sin 0.5$, but its hardware can only add and multiply. So it replaces the function by a polynomial that is close to it near a point, and it needs a bound for the error. The tangent line of Chapter 7 is such a polynomial of degree 1. This chapter takes polynomials of higher degree that agree with the function and its first $n$ derivatives at the point. @fig:tay-polys-exp shows these polynomials for the exponential function: as the degree grows, the polynomials follow the graph over a longer range.

::: figure fig:tay-polys-exp {fig=n1-taylor-polys-exp width=0.8}
The graph of $\exp$ on $[-3, 2.5]$, in ink, and its Taylor polynomials $T_1, \dots, T_5$ at 0, drawn in colour. Near 0 all of them are close to $\exp$. The polynomials of higher degree stay close over a longer interval.
:::

Taylor's theorem says how far the polynomial is from the function. The error has the form of the next term of the polynomial, with the derivative taken at an unknown point between. This bound computes $e$ to many decimals with a few terms, and it gives the second derivative test for maxima and minima. The chapter then introduces the notation $o$ and $O$ for the size of an error near a point, and ends with a smooth function that is not given by its Taylor polynomials at all.

## Goals

After this chapter you can:

- compute the Taylor polynomial of a function at a point, from the derivatives or from known polynomials;
- state and prove Taylor's theorem with the Lagrange and the Cauchy remainder, and bound the error of an approximation;
- decide with the second derivative and the higher derivatives whether a critical point is a local maximum or a local minimum;
- compute with $o$ and $O$ near a point, and use the Peano form of the remainder for limits;
- explain why a smooth function need not be the sum of its Taylor series.

## Prerequisites

You need the higher derivatives of Chapter 7 (@def:higher-derivative and @def:class-ck), the linear approximation (@prop:linear-approximation), and from Chapter 8 the mean value theorem (@thm:mean-value), Cauchy's form (@thm:cauchy-mean-value) and the sign of the derivative (@prop:derivative-sign-monotone). Euler's number $e$ is defined in Chapter 3 (@def:euler-number). The examples use $\exp$, $\sin$ and $\cos$ with the facts listed in @sec:tay-polynomial, which Chapter 16 proves.
