---
title: Notes
---

## History

Grassmann built the algebra of extensive quantities in 1844, with a product of lines and planes that changes sign when the factors are swapped [@grassmann1844]. His book was hard to read, and few mathematicians followed it for decades. The alternating tensors and the wedge product of @sec:dfm-alternating are his products in modern form.

Multiple integrals led to forms by another road. In a change of variables, the element $dx \, dy$ changes by the Jacobian determinant, with its sign, as in @eq:dfm-top-change. Poincaré studied the double integrals of functions of two complex variables in 1887, with the conditions under which such an integral depends only on its boundary [@poincare1887]. These conditions are the first cases of the statement that closed forms are exact on a ball.

Cartan gave the first definition of differential forms and of the exterior derivative in his paper of 1899 on the problem of Pfaff [@cartan1899] (@exr:dfm-cartan1899). He wrote $\omega'$ for the derived expression of $\omega$, which is our $d\omega$. In his book of 1945 he made the exterior calculus a tool for systems of differential equations and for geometry [@cartan1945]. The formula $\mathcal{L}_X = d \, i_X + i_X \, d$ is named after him, though it reached its present form only after the Lie derivative was defined in the 1930s.

Maxwell published his equations of the electromagnetic field in 1865 [@maxwell1865] (@exr:dfm-maxwell1865). He wrote them as twenty equations for the components, and he found that the fields can travel as waves at the speed of light. The form of @sec:dfm-maxwell came much later, with the relativity of Minkowski and Einstein, who joined space and time into one space with the electric and magnetic fields as one tensor.

Hamilton wrote mechanics with the energy as a function of the positions and the momenta in the 1830s. Poincaré saw about 1890 that the integral of $\sum_i p_i \, dq^i$ over a closed curve is kept by the flow. Cartan wrote such integral invariants with forms in 1922, and $\sum_i dq^i \wedge dp_i$ became the center of mechanics. Spivak's short book of 1965 brought forms and Stokes's theorem into undergraduate courses [@spivak1965].

## Where it goes

Chapter 9 orients manifolds and integrates forms of the top degree. Its theorem of Stokes, $\int_M d\omega = \int_{\partial M} \omega$, contains the integrals of @prop:dfm-angle-form and gives the area $4\pi$ of $S^2$, which shows that the area form is not exact. Chapter 10 makes the quotient of the closed forms by the exact forms into the de Rham cohomology, and computes it for the circle, the torus and the spheres. Chapter 12 finds the forms on a Lie group that its left translations keep, such as the forms on $SO(3)$ of @sec:dfm-forms. C8, Classical Mechanics, builds Lagrangian and Hamiltonian mechanics on the forms of @sec:dfm-symplectic. G16, Symplectic Geometry, proves Darboux's theorem and studies symplectic manifolds for their own sake.

## Other books

[@lee2013, Chapters 14 and 22] is the closest source for this chapter. It covers alternating tensors, forms, the exterior derivative, Cartan's formula, closed and exact forms, and symplectic manifolds. [@spivak1965, Chapter 4] gives a short treatment of forms on $\mathbb{R}^n$ and their integrals.

Mathlib has alternating maps as `AlternatingMap`, their continuous version `ContinuousAlternatingMap`, and the exterior algebra `ExteriorAlgebra` of a module [@mathlib2026]. A differential form on a normed space $E$ is a map `E → E [⋀^Fin k]→L[ℝ] ℝ`, with the exterior derivative `extDeriv`. The theorems `extDeriv_extDeriv` and `extDeriv_extDeriv_apply` give $d \circ d = 0$ (@exr:dfm-lean), and `extDeriv_pullback` gives the commutation with the pullback on normed spaces. Mathlib does not yet have differential forms on manifolds, Cartan's formula or symplectic forms.
