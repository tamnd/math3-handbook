---
title: Notes
---

## History

Whitney proved @thm:hpri-whitney-graustein in 1937 [@whitney1937]. He says there that the theorem and a straightforward proof were suggested to him by Graustein, and this explains the second name. The same paper computes the turning number of a curve from its crossings.

Smale classified the immersions of the two-dimensional sphere [@smale1959] and then the immersions of all spheres in Euclidean spaces of larger dimension [@smale1959b]. Both papers appeared in 1959. The result for $S^2$ in $\mathbb{R}^3$ says that the sphere can be turned inside out, but the paper shows no eversion. In the same year Hirsch extended the classification to all manifolds, for targets of larger dimension [@hirsch1959].

It was a separate problem to show an eversion. The first ones were designed by hand. Arnold Shapiro found one whose middle stage is the surface of Boy, covered twice. Francis and Morin described it later [@francismorin1980]. The surface itself is an immersion of the projective plane from 1903 [@boy1903]. Phillips published drawings of another eversion in 1966 [@phillips1966], and Morin found one with a middle stage of fourfold symmetry. The formula in @sec:hpri-computing has a middle stage with this symmetry too, and it follows a paper of Bednorz and Bednorz [@bednorz2019]. In 1994 a film of the Geometry Center showed an eversion by corrugations, after an idea of Thurston. Sullivan's survey [@sullivan1999] tells this story with pictures.

Phillips proved the theorem on submersions of open manifolds in 1967 [@phillips1967]. Nash's paper of 1954 [@nash1954] and Kuiper's of 1955 [@kuiper1955] are older than all of this, and they already use small fast waves. Gromov saw the common idea. He introduced convex integration for relations of first order [@gromov1973], and his book of 1986 is the standard source [@gromov1986]. The formula of @prop:hpri-corrugation is due to Theillière [@theilliere2022]. It replaces the integral along a coordinate line in Gromov's proof.

## Where it goes

The turning number of plane curves also belongs to G3, where it is studied together with curvature. G3 also treats isometric embeddings of surfaces, in its Chapter 12. There the smooth case is rigid in many situations in which the $C^1$ case of @thm:hpri-nash-kuiper is flexible. G36 treats the border between flexible and rigid problems, with symplectic and contact manifolds as the main field.

In this book the chapter is an end point: Chapters 9 and 10 do not use it. The proof of the h-principle by holonomic approximation in the book of Eliashberg and Mishachev is a second way to the theorems of @sec:hpri-flexible.

Van Doorn, Massot and Nash proved a local form of @thm:hpri-ample in Lean, for maps between vector spaces and with parameters, and they derived the sphere eversion from it [@massotnashvandoorn2023]. Their proof uses the corrugation of Theillière, as ours does. In 2026 the project also contains the global theorem. It is not a part of Mathlib [@mathlib2026]. Mathlib has the convex hulls, the partitions of unity and the integrals that such a proof needs, and it has immersions of manifolds. It has no jets, no relations and no regular homotopies.

## Other books

Eliashberg and Mishachev [@eliashberg2002] is the best next book: short, with many pictures and applications. Gromov [@gromov1986] is a research monograph and hard to read. Hirsch [@hirsch1976] proves approximation by immersions in his Chapter 2, without the h-principle.
