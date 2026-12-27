---
title: Notes
---

## History

Leonhard Euler found two transformations of the series, and Pfaff, Jacobi and Gudermann gave other proofs. Kummer tells this at the start of his paper of 1836 [@kummer1836].

Carl Friedrich Gauss made the series a function of four quantities, in the memoir that he presented in January 1812 [@gauss1813b]. In its fifth article he lists 23 known functions that are cases of $F$. Then he gives the 15 contiguous relations. For the convergence at 1 he promises proofs "with all rigor", for readers who like the methods of the ancient geometers. His value of $F(a, b; c; 1)$ comes from the step from $c$ to $c + 1$, as in @thm:hygf-gauss. The limit of the product there is a new function for him, and he takes this product as the definition of the gamma function.

The memoir is only a first part, and Gauss never published the second one. It was found in his papers and printed in 1866 [@gauss1866b]. The manuscript has the date November 1811. It starts from the differential equation. It contains the connection between $z$ and $1 - z$, and Gauss says why he wants it: the series is slow between 0.5 and 1. The case with a logarithm is there too. Equation 101 is our @thm:hygf-quadratic.

Ernst Eduard Kummer did not know this second part, but he knew that it was missing. He wrote that Gauss had not compared series with different arguments, and that this would be his main subject [@kummer1836]. He found 24 solutions of the equation. Each of the six solutions of @sec:hygf-ode and @sec:hygf-connection has four forms, by the transformations of Pfaff and Euler.

Ernest William Barnes developed the theory again in 1908, from integrals of gamma functions [@barnes1908]. Hjalmar Mellin had studied such integrals before him, and they have the names of both.

Roger Apéry announced his proof that $\zeta(3)$ is irrational in June 1978, in a lecture in Marseille. His paper is from 1979 [@apery1979]. The numbers of @exr:hygf-apery are the denominators in his approximations, and each of them is a ${}_4F_3$ at 1. For $\zeta(5)$ no refereed proof is known on December 27, 2026. Three preprints of 2026 claim one: Fauzan in September 2026 [@fauzan2026], Davidson on December 4, 2026 [@davidson2026], and OpenAI on December 9, 2026 [@openai2026q]. The last one claims more, namely that $\pi, \zeta(3), \zeta(5), \zeta(7), \dots$ are algebraically independent. This chapter uses none of them.

## Where it goes

Chapter 8 studies orthogonal polynomials. The polynomials of Jacobi, Legendre, Laguerre and Hermite are finite cases of $F$ and $M$. In Chapter 9 the function $U$ gives a second way to the expansion of the Bessel functions at infinity. Chapter 11 treats the Mellin transform. There the poles of a transform give the expansions at 0 and at infinity, as the poles of $\Phi$ do in @sec:hygf-barnes.

The quotient of two solutions of @eq:hygf-ode maps the upper half-plane onto a triangle with circular sides (@exr:hygf-triangle). For special angles the inverse function is one-valued, and this leads to modular functions. The identities of @prop:hygf-theta are a first example.

A computer can find and prove identities such as @thm:hygf-saalschutz. The certificate in the solution of @exr:hygf-apery is of the kind that such programs give.

## Other books

[@andrewsaskeyroy1999] is the best next book. Its Chapters 2 and 3 treat the hypergeometric series, its integrals and its sums. Chapter 4 treats Bessel functions and confluent functions. [@olver1974, Chapter 5] derives the theory from the differential equation, and Chapter 7 there has the confluent equation with error bounds. The formulas are in [@olver2026]: Chapter 13 for $M$ and $U$, Chapter 15 for $F$, and Chapter 16 for ${}_pF_q$. For the arithmetic-geometric mean see [@cox1984].

In Mathlib [@mathlib2026] the function $F$ is `ordinaryHypergeometric`. The theorem `ordinaryHypergeometric_eq_tsum` gives the series, and `ordinaryHypergeometricSeries_radius_eq_one` gives the radius of convergence. The series ${}_pF_q$, divided by the gamma factors of its lower parameters, is `Complex.regularizedHGFun`. The Beta integral is `Complex.betaIntegral`, and the arithmetic-geometric mean is `NNReal.agm`. Mathlib has no value at 1, no transformation, no differential equation and no connection formula for $F$. The solution of @exr:hygf-lean proves the formula for $F'$ in the case of a polynomial.
