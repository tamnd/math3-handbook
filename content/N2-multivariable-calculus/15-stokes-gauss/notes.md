---
title: Notes
---

## History

Gauss used special cases of the divergence theorem in 1813, in his work on the attraction of a solid ellipsoid [@gauss1813]. He turned integrals over the solid into integrals over its boundary surface, one coordinate at a time, as in the proof of @thm:gauss-elementary. Ostrogradsky presented the theorem for a general solid to the Academy of Paris in 1826 and 1827. He read a proof to the Academy of St. Petersburg in 1828, in a note on the theory of heat [@ostrogradsky1831]. In Russian books the theorem still carries his name. In the same year Green proved the identities of @exr:sg-green-identities for his theory of electric potentials [@green1828].

The theorem of Stokes has a different history. William Thomson stated it in a letter to Stokes of 2 July 1850. Stokes set it as question 8 of the Smith's Prize examination at Cambridge in February 1854, without a proof [@stokes1905]. The first published proof is in a prize essay of Hankel of 1861 on the motion of fluids, for a surface that is the graph of a function [@hankel1861], which is the route of @exr:sg-stokes-graph. Maxwell stated the theorem in his treatise of 1873 with a reference to the examination, and the name of Stokes stayed with the theorem [@maxwell1873]. Katz tells this history in detail [@katz1979].

Maxwell also gave the curl its name; for the divergence he used the convergence, its negative [@maxwell1873]. The notation with $\nabla$, the dot and the cross came later, from the vector analysis of Gibbs and Heaviside, which Crowe describes [@crowe1967].

## Where it goes

Chapter 16 writes the theorems of Green, Stokes and Gauss, and the gradient theorem, as one formula $\int_{\partial M} \omega = \int_M d\omega$ for differential forms. The identities $\operatorname{curl} \nabla f = \mathbf{0}$ and $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$ become one identity, $d(d\omega) = 0$. The volume G4 Manifolds proves the general formula, and its de Rham cohomology measures the holes that stop fields with zero curl from being gradients. In physics the four equations of Maxwell relate the curl and the divergence of the electric and magnetic fields, and Gauss's law is one of them. The heat equation and the Laplace equation start the theory of partial differential equations.

## Other books

[@spivak1965, Chapter 5] proves Stokes's theorem for manifolds with boundary and derives the divergence theorem and the classical theorem of Stokes from it at the end of the chapter. [@hubbard2015, Chapter 6] proves a general Stokes theorem for pieces with boundary of manifolds and translates it into the language of vector calculus. In Mathlib the divergence theorem on a box is `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable` [@mathlib2026]. It allows a countable set of points where the field has no derivative, which is more than @thm:gauss-box allows. We did not find the theorem of Stokes for surfaces in Mathlib.
