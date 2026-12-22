---
title: Notes
---

## History

Lagrange found the equation of a graph with the least area as an example for his new method of variations [@lagrange1760]. Scherk gave new solutions in 1835, among them @eq:eql-scherk [@scherk1835]. In the nineteenth century Plateau dipped wires of many shapes into soap water, and there was a film each time [@plateau1873]. That a film exists for each wire became a problem for mathematicians, and it has his name.

Bernstein had the central idea of this chapter in 1912. He bounded the solution and its gradient before he had a solution, and he used comparison functions to do it [@bernstein1912b]. His method was for two variables. Haar solved the problem of least area over convex plane domains in 1927. His condition was on the planes through three points of the boundary curve [@haar1927]. The bounded slope condition with its two planes at each point is the form that Hartman and Stampacchia used in 1966 [@hartmanstampacchia1966].

Leray and Schauder gave the fixed point theorem in 1934, and with it equations with coefficients of a general form came into reach [@lerayschauder1934]. Their proof uses the degree of a map, a number that counts solutions and does not change along the path in $t$. Schaefer found the short proof with Schauder's theorem in 1955 [@schaefer1955]. For more than two variables one thing was still missing, the Hölder bound for the gradient. It came with the theorem of De Giorgi and Nash in 1957.

Jenkins and Serrin found the right condition on the domain for the minimal surface equation [@jenkinsserrin1968]. One year later Serrin treated quasilinear equations in general, with a long list of examples [@serrin1969]. The interior bound for the gradient has its own history, from Finn [@finn1954] to Bombieri, De Giorgi and Miranda [@bombieridegiorgimiranda1969] and Korevaar [@korevaar1986].

## Where it goes

A solution of the minimal surface equation on the whole plane is affine. This is a theorem of Bernstein [@bernstein1915]. Fleming, De Giorgi, Almgren and Simons proved it for functions on $\mathbb{R}^n$ with $n \le 7$. For $n = 8$ Bombieri, De Giorgi and Giusti found a solution that is not affine [@bombieri1969].

A film in space need not be a graph. Douglas used maps from the disc to solve Plateau's problem for all closed curves without double points [@douglas1931]. G3 studies the geometry of these surfaces, and N20 treats surfaces of least area in general. N17 looks for minimizers of integrals directly. There a minimizer exists for a large class of densities, and its smoothness is the question.

Chapter 12 turns to systems. There comparison fails, and with it every argument of @sec:eql-boundary-gradient and @sec:eql-interior-gradient.

## Other books

[@gilbargtrudinger2001] is the standard work on this subject. Its Chapter 11 has the fixed point theorems, and Chapter 13 has the Hölder bound for the gradient. Chapters 14 and 15 bound the gradient at the boundary and inside, and Chapter 16 treats the equations of mean curvature. The equations there may contain $x$ and $u$. [@evans2010, Section 9.2] has the theorem of Schaefer with an example. [@hanlin2011, Chapter 6] compares several methods to prove existence.

Mathlib has the fixed point theorem for contractions, but not the theorem of Schauder, and so not @thm:eql-leray-schauder [@mathlib2026]. It has no minimal surface equation. The first integral of the catenary in @exr:eql-lean-catenary needs only the derivative of the hyperbolic cosine.
