---
title: Notes
---

## History

J. C. Adams devised the explicit methods that now bear his name to compute the shape of drops of fluid, and they appeared in a book of F. Bashforth in 1883 [@bashforth1883]. F. R. Moulton added the implicit methods in 1926 for problems of ballistics [@moulton1926], and used them as correctors of the explicit ones. W. E. Milne made the pairs of predictor and corrector popular, with the error estimate of @eq:lmm-milne and the method of order 4 that has his name and Simpson's [@hairer1993, Section III.1]. C. F. Curtiss and J. O. Hirschfelder proposed the backward differentiation formulas in 1952 for the equations of chemical kinetics, whose solutions have parts that decay at rates of different orders of magnitude [@curtiss1952].

The general theory began with G. Dahlquist in 1956 [@dahlquist1956]. He proved that a consistent method converges if and only if it is zero-stable, and he found the barrier on the order. P. Henrici gave the theory its standard form in his book of 1962, with the error analysis for start values and rounding [@henrici1962]. C. W. Gear wrote in 1971 the first widely used code that changes the step and the order of Adams and BDF methods together [@gear1971]. C. W. Cryer proved in 1972 that BDF$k$ is zero-stable only for $k \le 6$ [@cryer1972].

## Where it goes

Chapter 12 applies the methods of this chapter to $y' = \lambda y$ with a fixed $h \lambda$ in place of $h \to 0$. This gives the regions of absolute stability, the second Dahlquist barrier, and the reason why BDF methods suit stiff problems. The volume N4, Ordinary Differential Equations, studies the solutions themselves. Large codes for ordinary differential equations, and many codes for partial differential equations by the method of lines, use variable order Adams methods for nonstiff problems and BDF methods for stiff ones.

## Other books

Hairer, Nørsett and Wanner [@hairer1993, Chapter III] treat multistep methods in full, with variable steps, the Nordsieck form and the proof of the barrier. Henrici [@henrici1962] is the classical source of the error analysis. Iserles [@iserles2009] and Süli and Mayers [@suli2003] give short introductions at the level of this chapter, and Butcher [@butcher2016] places multistep methods next to Runge-Kutta methods in the wider family of general linear methods.
