---
title: Notes
---

## History

We follow the introduction of McNeal and Varolin [@mcnealvarolin2015]. In the 1940s Bochner found a technique that gets results from the curvature term in an integration by parts, and Kodaira developed it further. In the late 1950s and the early 1960s this line of work and the work of Oka came together, in a method from partial differential equations.

Spencer had defined the $\bar\partial$-Neumann problem. It asks for the solution of least norm and for its derivatives up to the boundary. Kohn solved it on strongly pseudoconvex domains, after work of Morrey [@kohn1963; @kohn1964]. Shortly after, Hörmander [@hormander1965] and, independently, Andreotti and Vesentini found estimates with weights. The weights make the method work on every pseudoconvex domain.

The lemma of Section 5.5 goes back to a paper of Friedrichs on weak and strong extensions of differential operators [@friedrichs1944]. The theorem of @exr:dbar-donnelly-fefferman is from the 1980s [@donnellyfefferman1983]. Ohsawa and Takegoshi adapted its technique for an extension theorem [@mcnealvarolin2015], the subject of Chapter 12.

## Where it goes

Chapter 6 solves the Levi problem with @thm:dbar-smooth and @lem:dbar-vanish. Chapter 10 uses @cor:dbar-local for sheaves on Stein manifolds. In Chapter 11 the minimal solution gives estimates for the Bergman kernel. Chapter 12 changes the basic identity by one more function, and then holomorphic functions extend from a hyperplane with a bound.

## Link: unbounded operators

The volume N12 studies closed operators for their own sake. In its language $T T^* + S^* S$ is a self-adjoint operator on the space of $(0, 1)$-forms, a Laplacian with a boundary condition. An estimate $c \lVert f \rVert^2 \le \lVert T^* f \rVert^2 + \lVert S f \rVert^2$ says that its spectrum lies in $[c, \infty)$. So it has a bounded inverse $N$, and $u = T^* N f$ is the minimal solution for a closed form $f$.

## Link: energy methods

In N9 a solution of $- \Delta u = f$ comes from the identity $\int \lvert \nabla u \rvert^2 = \int f u$ and an inequality of Poincaré. The pattern is the same here, but the positive term contains no derivatives. Its factor is the Levi form of a weight that we choose.

## Other books

Hörmander's book [@hormander1990] has the proof with three weights in its Chapter IV, and our proof is close to it. Demailly [@demailly2012] proves the theorem on complex manifolds, with complete metrics in the place of the three weights. Another textbook proof is in Krantz [@krantz2001], Chapter 4.

## Lean

Mathlib has closed operators and adjoints for operators with a domain, `LinearPMap.IsClosed` and `LinearPMap.adjoint`, and the theorem `LinearPMap.adjoint_isClosed` [@mathlib2026]. The theorem of Riesz is `InnerProductSpace.toDual`. We did not find the operator $\bar\partial$ on forms, the basic identity or an estimate of this chapter there. A first step would be @lem:dbar-functional for closed operators.
