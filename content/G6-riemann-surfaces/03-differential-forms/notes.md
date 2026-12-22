---
title: Notes
---

## History

Integrals of algebraic functions came before surfaces. In a memoir presented to the Paris Academy in 1826 and printed in 1841 [@abel1841], Abel studied sums of integrals $\int f(x, y) \, dx$, where $x$ and $y$ satisfy a polynomial equation. He showed that a sum of any number of such integrals with the same $f$ reduces to a sum of a fixed number of them and algebraic and logarithmic terms. Chapter 7 proves the modern form of his theorem. Jacobi named these integrals after Abel [@jacobi1832], and asked for the inverse functions of sums of them. The elliptic functions of N5 answer the question for one integral of genus $1$.

Riemann put the integrals on a surface in 1857 [@riemann1857]. For him the constants that an integral gains across the cuts of the surface, its periods, are part of the data that determine it. The three kinds of @exr:sdf-three-kinds are the kinds of integrals in this theory. Gauss had found the relation @eq:sdf-agm-period between the arithmetic-geometric mean and an elliptic integral in 1799. Cox tells this history and explains the mean for complex numbers [@cox1984].

The operator $\bar{\partial}$ is named after Dolbeault, who in 1953 built a cohomology from it on complex manifolds of any dimension [@dolbeault1953]. The periods of the Fermat curves in @exr:sdf-fermat-periods are in an appendix by Rohrlich to a paper of Gross [@rohrlich1978].

## Where it goes

Chapter 4 completes the inner product of Section 3.7 to a Hilbert space, and finds a harmonic form in each cohomology class. This gives functions and differentials with given poles on every compact surface, so the hypothesis of @thm:sdf-degree falls away. Chapter 5 turns the zeros and poles of a differential into a divisor, the canonical divisor. Chapter 6 proves $\dim \Omega(X) = g$ and that the constraint @eq:sdf-pole-constraint is the only one on principal parts. Chapter 7 collects the periods of a basis of $\Omega(X)$ in a lattice in $\mathbb{C}^g$, as $\Lambda$ came from $dz$ on a torus.

In Mathlib [@mathlib2026], the integral of a function round a circle is `circleIntegral`, with the notation `∮ z in C(c, R), f z`. The period of $dz/z$ in @exr:sdf-lean is `circleIntegral.integral_sub_inv_of_mem_ball`. Differential forms on a normed space are functions with values in continuous alternating maps, with the exterior derivative `extDeriv`. Forms on manifolds, and with them the holomorphic differentials and the residue theorem of this chapter, are not in Mathlib yet.

## Other books

Springer [@springer1957] treats differentials and their periods in detail, and proves the existence theorems by the method of orthogonal projection that Chapter 4 follows. Forster [@forster1981] develops the calculus of $\partial$ and $\bar{\partial}$ and the residue theorem in his Sections 9 and 10. Miranda [@miranda1995] works with differentials in charts, on many plane curves. Donaldson [@donaldson2011] uses the forms and the inner product of Section 3.7 for his proof of the main existence theorem.
