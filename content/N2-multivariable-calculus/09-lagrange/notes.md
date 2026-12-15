---
title: Notes
---

## History

Joseph-Louis Lagrange introduced the multipliers in his Méchanique analitique of 1788, a book on mechanics without one figure [@lagrange1788]. A system of bodies with constraints, such as rods of fixed length or a bead on a wire, is in equilibrium when the forces do no work in each motion that the constraints allow. Lagrange wrote each constraint as an equation $g = 0$, added each $g$ times an unknown factor to the work of the forces, and then treated all the coordinates as free. The unknown factors turned out to be the forces with which the constraints act, the same reading as the rate of @prop:lag-multiplier-rate. He later used the same method for the largest and smallest values of functions.

The method was used for more than a century before its conditions were made precise. The proof of @sec:lag-theorem needs the implicit function theorem, which became a theorem with a proof only in the nineteenth century. Inequality constraints came with the planning problems of the twentieth century. William Karush stated the conditions of @rem:lag-kkt in his master's thesis at Chicago in 1939 [@karush1939]. Fritz John proved the weak form of @exr:lag-degenerate, with a factor on $\nabla f$ too, in 1948, and Harold Kuhn and Albert Tucker published the conditions in 1951 [@kuhn1951]. For years the conditions carried only the names of Kuhn and Tucker, until the thesis of Karush became known.

## Where it goes

Chapter 10 starts the theory of integration in several variables, and Chapter 11 needs the Jacobian determinant from the same circle of ideas as this chapter. The volumes on geometry describe the set $\{\mathbf{g} = \mathbf{c}\}$ with independent gradients as a manifold, and the condition of @thm:lagrange-several-constraints says that $df$ vanishes on its tangent space. The calculus of variations uses multipliers that are functions, not numbers, for problems such as the curve of given length that encloses the largest area. The volume C4 Optimization proves the conditions of Karush, Kuhn and Tucker, studies duality, in which the multipliers become the unknowns of a second problem, and turns the equations of this chapter into algorithms.

## Other books

[@spivak1965, Chapter 5] proves the theorem with several constraints as an exercise on manifolds. [@lebl2023, Chapter 8] proves the implicit function theorem on which our proof rests. Mathlib states the theorem in the form of @exr:lag-degenerate: at a local extremum on a level set, a nonzero combination of the derivatives of $f$ and of the constraints is zero, as `IsLocalExtrOn.exists_multipliers_of_hasStrictFDerivAt` [@mathlib2026].
