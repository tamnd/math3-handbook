---
title: Notes
---

## History

Green argued in 1828 from physics that the potential he needed exists, since an electric charge on a conductor must find an equilibrium [@green1828]. Riemann made the least energy the foundation of his theory of functions in his dissertation of 1851 and his paper on Abelian functions of 1857 [@riemann1851; @riemann1857], and named the principle after Dirichlet. Weierstrass read his objection to the Berlin Academy on 14 July 1870, with the example of @ex:hodg-weierstrass [@weierstrass1870]. In the same year Schwarz solved the Dirichlet problem on many regions by an alternating method that does not use a minimum [@schwarz1870].

Hilbert returned to the minimum in 1900 [@hilbert1900]. Weyl's book of 1913 built the theory of Riemann surfaces on Hilbert's method [@weyl1913]. In 1940 Weyl replaced the minimum by orthogonal projection, and proved the lemma that carries his name [@weyl1940]. Hodge's book of 1941 treats harmonic forms of all degrees on manifolds of all dimensions [@hodge1941]. Courant's book describes the principle and its use for conformal maps and minimal surfaces [@courant1950].

## Where it goes

Chapter 5 uses the functions of @thm:hodg-functions-exist to find divisors and line bundles. Chapter 6 proves the Riemann-Roch theorem from @cor:hodg-dbar. Chapter 7 studies the periods of the $g$ holomorphic differentials and uses differentials of the third kind. Chapter 8 shows that each compact Riemann surface is an algebraic curve. Chapter 9 starts from the dipole of @thm:hodg-singularities on a simply connected surface.

In Mathlib [@mathlib2026], the completion of a normed space is `UniformSpace.Completion`. The projection theorem is in the files on `Submodule.HasOrthogonalProjection`. We did not find Weyl's lemma, the star operator on a Riemann surface or the Hodge decomposition there.

## Other books

Donaldson [@donaldson2011] proves the existence of harmonic forms on a compact surface by the Riesz representation theorem and Weyl's lemma, the way that Section 4.8 sketches. Forster [@forster1981] solves the equation $\bar\partial f = \eta$ on discs and uses the cohomology of sheaves instead.
