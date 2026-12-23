---
title: Notes
---

## History

Whitney built the theory of manifolds in $\mathbb{R}^N$ in 1936 and used a neighbourhood of a submanifold with a projection onto it [@whitney1936, Part IV]. Thom made the tube of a submanifold a tool: in his paper of 1954 the maps to a sphere and the submanifolds with a frame come from each other [@thom1954]. Chapter 8 tells this story. The isotopy extension theorem goes back to Thom too. Cerf says so in the introduction of his long paper on spaces of embeddings, where he proves a more general theorem [@cerf1961]. Palais and Cerf found the disc theorem independently of each other, and the note of Palais has four pages [@palais1960].

Ehresmann's theorem on submersions stands in his lecture on connections in the Séminaire Bourbaki [@ehresmann1951]. His statement asks for a compact manifold on top, or for compact connected fibres, and a proper map is what the proof needs. The reach is due to Federer [@federer1959]. He introduced it for closed sets, not only for submanifolds, and found the formula in part 4 of @thm:tubn-reach. The result of @exr:tubn-tischler is due to Tischler [@tischler1970].

## Where it goes

Chapter 6 uses the method of @thm:tubn-ehresmann for a function on a compact manifold. Between two critical values nothing happens, since there the function is a proper submersion. Chapter 7 builds manifolds from handles. It glues along a part of a boundary, so it needs @prop:tubn-corners, and by @prop:tubn-isotopic-gluing only the isotopy class of the gluing map matters. Chapter 9 moves one submanifold off another one. The motion is first an isotopy of a disc, and @thm:tubn-isotopy-extension carries it to the whole manifold. In Chapter 10 the gluing maps of two discs give manifolds that are homeomorphic to a sphere and not diffeomorphic to it.

A knot is a circle in $S^3$ up to ambient isotopy, and @cor:tubn-complements makes the complement of the knot an invariant. G18 studies knots in this way. The gluing of a solid torus into the exterior of a knot starts there from @ex:tubn-solid-tori.

Mathlib [@mathlib2026] has smooth embeddings, partitions of unity, the uniqueness of the solutions of an equation that depends on time, and fibre bundles. It has no tubes, no collars, no isotopies and no reach.

## Other books

Hirsch [@hirsch1976, Chapters 4 and 8] treats tubes, collars and isotopies, and he works with maps of class $C^r$. Kosinski [@kosinski1993, Chapters 3 and 6] goes from isotopies directly to connected sums and handles. He joins two manifolds along a punctured disc instead of a sphere, so that no collar is needed. Lee [@lee2013, Chapters 6 and 9] has the tubes in $\mathbb{R}^n$, the flows that depend on the time and the collar theorem, with all details. Milnor [@milnor1965] moves one point to another by an isotopy, and for the degree this lemma is enough.
