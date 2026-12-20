---
title: Notes
---

## History

Hamilton found the quaternions on 16 October 1843 and published them the next year [@hamilton1844]. Rodrigues had already given the composition of rotations by half-angles in 1840 [@rodrigues1840], the formula of @exr:lgp-rodrigues1840, without quaternions. The rotation $v \mapsto q v \bar{q}$ was noticed by Cayley and by Hamilton soon after, and it gives the double cover of @thm:lgp-su2-so3.

Lie began from the symmetries of differential equations. The first of his three volumes with Engel [@lie1888] studies groups of transformations through their infinitesimal generators, the fields of @eq:lgp-generator, and proves that the generators span a space closed under the bracket. For Lie a group was a local object, given by functions near the identity. Killing classified the simple Lie algebras over $\mathbb{C}$ in a series of papers [@killing1888], and Cartan completed and corrected the classification in his thesis of 1894. Hawkins tells the story of these years [@hawkins2000].

The global view came later. Cartan's survey of 1930 [@cartan1930] treats Lie groups as manifolds, and proves that each closed subgroup of a Lie group is a Lie group, the theorem of @sec:lgp-closed-subgroups. Von Neumann had proved the case of matrix groups the year before [@vonneumann1929], with the logarithm and the argument of Step 2. Cartan reduced the Betti numbers of compact groups to their invariant forms [@cartan1929], conjecturing the theorem de Rham proved in 1931. Chevalley's book of 1946 [@chevalley1946] gave the first full account of Lie groups as smooth manifolds, with the definitions of this chapter.

## Where it goes

The Lie algebra controls the group near the identity, but not globally: $SU(2)$ and $SO(3)$ share a Lie algebra and differ by the kernel $\{\pm 1\}$. G5 builds the fundamental group, which measures this difference, and covering spaces, which make the lifting of @lem:lgp-lifting a general tool. G12 studies the structure of Lie groups: the classification of compact Lie groups and of semisimple Lie algebras, root systems, and representations. Riemannian geometry in G8 gives each compact Lie group an invariant metric, whose geodesics through $e$ are the one-parameter subgroups, and proves that $\exp$ is onto for compact connected groups.

## Other books

Stillwell [@stillwell2008] gives a short introduction through matrix groups and quaternions, at the level of this chapter, with history. Hall [@hall2015] treats matrix Lie groups in full, with the closed subgroup theorem, the Lie product formula and the theory of $\mathfrak{sl}(2, \mathbb{C})$. [@lee2013, Chapters 7, 8, 19, 20 and 21] covers Lie groups as manifolds, the exponential map, closed subgroups and homogeneous spaces, with complete proofs of the sketches of @thm:lgp-homogeneous and @prop:lgp-subalgebra. [@tu2011, Chapters 15 and 16] computes the Lie algebras of the matrix groups. In Mathlib [@mathlib2026] a Lie group is the class `LieGroup`, and the circle and the units of a normed algebra are instances. The identity $\det e^A = e^{\operatorname{tr} A}$ of @prop:lgp-det-exp is still marked as a TODO there.
