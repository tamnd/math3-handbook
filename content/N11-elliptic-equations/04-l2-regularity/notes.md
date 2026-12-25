---
title: Notes
---

## History

In 1900 Hilbert asked, in Problem 19 of his famous list [@hilbert1902b], whether the solutions of regular variational problems are always analytic. This made regularity a subject of its own. For the Laplace operator Weyl gave the first statement on weak solutions in 1940 [@weyl1940]. Friedrichs showed how to smooth a weak solution of an equation with variable coefficients by averages over a small kernel [@friedrichs1944].

Difference quotients in place of averages made the proofs short. Nirenberg used them in 1955 for equations of any even order, inside and at the boundary [@nirenberg1955]. His proof is still the standard one, and this chapter follows it. The inequality of @prop:edq-caccioppoli is named after a paper of Caccioppoli from 1951 [@caccioppoli1951].

Kadlec proved the theorem on convex domains in 1964 [@kadlec1964]. Kondratiev treated corners and cones for equations of any order in 1967 [@kondratiev1967]. He expanded the solution in powers of the distance to the corner, as one expands a solution of an ordinary differential equation at a singular point. The book of Grisvard has the complete theory for polygons [@grisvard1985].

Aubin and Nitsche found the duality argument for finite elements independently [@aubin1967; @nitsche1968]. The paper of Nitsche has three pages.

## Where it goes

Each later chapter on regularity changes one word of this one. Chapter 6 replaces $L^2$ by Hölder spaces, and Chapter 7 replaces it by $L^p$. Chapter 9 drops the smoothness of $A$ and starts again from Caccioppoli's inequality. Chapter 8 uses @cor:edq-smooth for the eigenfunctions of a smooth domain. In Chapter 12 the method works for systems of equations too, but the theorem of De Giorgi does not.

The bound of @thm:edq-convex and the duality argument are used in most error estimates for finite elements. Programs that choose the mesh by themselves find small triangles at the corners without a formula, from the size of the jumps of $\nabla u_\mathcal{T}$ across the sides.

## Other books

[@evans2010, Section 6.3] proves interior and boundary regularity by the same method, with all lower terms in one computation. [@gilbargtrudinger2001, Sections 7.11, 8.3 and 8.4] has the difference quotients and the theorems, also with boundary values that are not $0$. [@grisvard1985, Chapter 3] treats convex domains with other boundary conditions, and Chapter 4 there treats polygons.

Mathlib has Sobolev spaces on the whole space, defined with the Fourier transform [@mathlib2026]. There the step from $\Delta u \in L^2$ to $u \in H^2$ is a statement on the factor $1 + |\xi|^2$. At the time of writing we found no difference quotients of weak derivatives and no regularity theorem on open sets there. The rule @eq:edq-parts on the integers is a first exercise (@exr:edq-lean-parts).
