---
title: Notes
---

## History

The equations of elasticity are older than the theory of this book. Navier, Cauchy and Lamé worked them out in the first half of the nineteenth century. Around 1909 Korn studied the boundary value problems of elasticity and proved the inequality that has his name [@korn1909]. It has several forms and many proofs, and the best constants are known for a few domains only [@horgan1995].

The two conditions of ellipticity come from the calculus of variations, where they belong to the second derivative of an integral. Legendre studied one variable. Hadamard found the condition on matrices of rank $1$ in his work on waves. In 1947 Van Hove proved that for constant coefficients this condition is enough [@vanhove1947]. Gårding's paper of 1953 treats equations of any even order with variable coefficients [@garding1953].

Morrey's theorem of 1938 on the plane was proved for several unknown functions from the beginning [@morrey1938]. After the theorem of 1957 the question for systems in higher dimensions was open. In 1968 the answer came in one volume of an Italian journal, in two papers of three and eight pages: first De Giorgi's linear system [@degiorgi1968], and then the system of Giusti and Miranda with smooth coefficients [@giustimiranda1968]. In the same year Giusti and Miranda showed what is still true, the regularity outside of a small set [@giustimiranda1968b]. The idea to look at small balls where the solution is nearly flat came from the theory of minimal surfaces, where De Giorgi and Almgren used it.

Schoen and Uhlenbeck brought the method to harmonic maps in 1982 [@schoenuhlenbeck1982]. The map $\frac{x}{|x|}$ was then studied as a model of defects in liquid crystals [@breziscoronlieb1986].

## Where it goes

N17 treats integrals $\int G(\nabla v) \, dx$ for vector functions. There convex functions $G$ are too special, since an elastic body can bend. The right condition is weaker, and for quadratic $G$ it is the condition on matrices of rank $1$ of @sec:esy-ellipticity. Partial regularity holds for these integrals too.

This is the last chapter of the book. Its methods have the longest reach: energy, comparison with constant coefficients, and iteration over small balls work in every number of unknowns. The methods with the maximum principle and with level sets are stronger, and they belong to one equation.

## Other books

[@giaquinta1983] is the classic text on this chapter: Chapters I and II have the examples, Chapter IV and Chapter VI two proofs of partial regularity. [@hanlin2011, Section 3.3] has the comparison with constant coefficients for one equation. [@evans2010, Section 8.1] explains the role of the determinant for integrals of the gradient.

Mathlib contains the theorem of Lax and Milgram, but no theorem of this chapter [@mathlib2026]. @exr:esy-lean-exponent asks only for the algebra of De Giorgi's exponent.
