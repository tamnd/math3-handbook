---
title: Notes
---

## History

Whitney's paper of 1936 set up the notions of this chapter for manifolds defined by charts [@whitney1936]. It defined the rank of a smooth map, used immersions and embeddings, and proved that each smooth $n$-manifold embeds in $\mathbb{R}^{2n+1}$ and immerses in $\mathbb{R}^{2n}$. The proofs are local normal forms, as in @thm:sie-rank-theorem, put together with a partition of unity. In 1944 Whitney lowered the dimensions to $\mathbb{R}^{2n}$ for embeddings [@whitney1944] and $\mathbb{R}^{2n-1}$ for immersions when $n \ge 2$ [@whitney1944b]. The second paper studies the umbrella of @exr:sie-whitney, the one singular point that a map of a surface into $\mathbb{R}^3$ cannot lose under small changes.

The rank theorem itself is older. In the nineteenth century it was a theorem on functional dependence: if the Jacobian matrix of $n$ functions has rank $r$ near a point, then $n - r$ of them are functions of the other $r$. Step 3 of the proof of @thm:sie-rank-theorem is this statement.

Hopf found the map $S^3 \to S^2$ in 1931, to show that a map between spheres of different dimensions can be essential [@hopf1931]. His invariant of such a map is the linking number of two fibres, and @exr:sie-hopf computes it for the Hopf map. The Hopf map makes $S^3$ a bundle of circles over $S^2$ that is not a product: $S^3$ is not diffeomorphic to $S^2 \times S^1$.

## Where it goes

Chapter 4 proves Sard's theorem: the critical values of a smooth map have measure zero, so almost each value is regular, and @thm:sie-regular-level-set applies to almost each level set. It then proves Whitney's embedding theorem in the easy form: each manifold is diffeomorphic to an embedded submanifold of some $\mathbb{R}^N$. Chapter 6 builds vector bundles, whose projections are submersions with the local form of @cor:sie-local-forms. Chapter 12 shows that the matrix groups of @sec:sie-level-sets are Lie groups, and uses the tangent space at $I$, the skew matrices for $O(n)$, as the Lie algebra.

## Other books

[@lee2013, Chapter 4 and Chapter 5] is the closest source for this chapter. It proves the rank theorem in the same way, treats embedded and immersed submanifolds with slice charts, and has the same examples of the figure eight and the dense line. [@tu2011, Chapter 9 and Chapter 11] proves the regular level set theorem first and the rank theorem after it, with many matrix groups as examples. [@guillemin1974, Chapter 1] works with manifolds in $\mathbb{R}^N$ from the start, so all its submanifolds are embedded, and it reaches the local immersion and submersion theorems in a few pages. Its next chapter, on transversality, is a good next step after this one.

Mathlib has `Manifold.IsImmersionAt` and `Manifold.IsImmersion`, and `Manifold.IsSubmersionAt` and `Manifold.IsSubmersion`, together with `Manifold.IsSmoothEmbedding` [@mathlib2026]. Its immersions are defined by the local normal form of @cor:sie-local-forms, through charts in which the map is the inclusion of a complement, not by an injective differential. In finite dimension the two definitions agree, by @thm:sie-rank-theorem. The orthogonal groups are `Matrix.orthogonalGroup` and `Matrix.specialOrthogonalGroup`, and the smooth structure of the sphere comes with the lemma `contMDiff_coe_sphere` of @exr:sie-lean. Mathlib has no Hopf map at the time of writing.
