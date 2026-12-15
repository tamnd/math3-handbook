---
title: Notes
---

## History

In the manuscript De analysi of 1669 Newton solved $x^3 - 2x - 5 = 0$: from the start 2 he wrote $x = 2 + q$, kept the terms of first degree in $q$, and repeated the substitution with the new polynomial [@ypma1995]. Joseph Raphson published a simpler form in 1690, which worked with the original polynomial at each step [@ypma1995]. Neither of them used derivatives. Thomas Simpson gave the method for general equations, with fluxions, in 1740, so the form @eq:num-newton is his [@oconnor2005s; @ypma1995]. In return, the rule of @def:simpson-rule is older than Simpson: he learned it from Newton, as he said himself [@oconnor2005s].

Stefan Banach proved the contraction mapping theorem in his thesis paper of 1922, for the complete normed spaces that the same paper defines [@banach1922]. @thm:contraction-fixed-point is its special case for an interval.

Lewis Fry Richardson computed the stresses in a masonry dam in 1911 with two grid sizes and removed the leading error term [@richardson1911]; in 1927 he and J. Arthur Gaunt described the method in general as "the deferred approach to the limit" [@richardson1927]. Werner Romberg arranged the repeated extrapolation as a table in 1955. Huygens used the idea in 1654 to improve his bounds for $\pi$ [@oconnor2013r].

The floating point numbers of @def:num-float are those of the IEEE 754 standard of 1985, which almost all computers follow. Before it, each make of computer had its own arithmetic [@goldberg1991; @higham2002].

## Where it goes

Chapters 14 and 15 study limits of functions and power series; Taylor polynomials are then a method of computation, with remainders that are error bounds of the kind that this chapter proves. Chapter 16 defines $\exp$, $\ln$, $\sin$ and $\cos$, and the methods of this chapter compute their values. Chapter 17 builds approximate solutions of differential equations step by step, with a step size and an order of convergence.

For a smooth periodic function over a full period the terms of the Euler-Maclaurin formula cancel, and the trapezoidal rule converges faster than any power of $h$ [@trefethen2014]. Gauss quadrature reaches the same speed for smooth functions on an interval [@trefethen2019]. The volume C1 on numerical analysis takes up these rules and the rounding errors of whole algorithms.

## Other books

Süli and Mayers [@suli2003] is a first course in numerical analysis with full proofs. Higham [@higham2002] is the reference on rounding errors. Ortega and Rheinboldt [@ortega2000] treat Newton's method in several variables, with the Kantorovich theorem of @exr:num-kantorovich.
