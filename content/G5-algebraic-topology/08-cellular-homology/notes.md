---
title: Notes
---

## History

Euler stated $V - E + F = 2$ for convex polyhedra in 1758 [@euler1758], as a relation between the solid angles, the edges and the faces. For a century the formula was a fact about solids. Its exceptions, such as a frame with a hole, led to the first counts of connectivity.

Poincaré made the count a theorem about cells in 1895 and 1899 [@poincare1895; @poincare1899b]. He cut a manifold into cells and wrote the incidence numbers of the cells as matrices with the entries $0$ and $\pm 1$. He showed that the alternating sum of the numbers of cells equals the alternating sum of the Betti numbers. This is @thm:cell-euler-invariance in his language. His proof that the Betti numbers do not depend on the cutting had gaps, which simplicial approximation later closed.

Brouwer defined the degree of a map between closed manifolds of the same dimension in 1911 [@brouwer1911]. He used simplicial approximation and counted the simplices of the image with signs. With the degree he proved the fixed point theorem for the ball in all dimensions, and the theorem that an even sphere has no tangent field without zeros.

Hopf took the degree much further. In 1926 he showed that the degree of the Gauss map of a closed hypersurface of even dimension is half the Euler characteristic [@hopf1926]. In 1927 he proved that the index sum of a vector field with isolated zeros on a closed manifold is the Euler characteristic [@hopf1927], the theorem of @exr:cell-hopf1927. In the same years he proved that the degree classifies the maps $S^n \to S^n$ up to homotopy. In 1935 he proved that a simple closed plane curve has rotation index $\pm 1$ [@hopf1935], the Umlaufsatz that the last section of this chapter reads as a statement about degrees.

Cellular homology in the form of this chapter, with the groups $H_n(X^n, X^{n-1})$ and the connecting maps of the skeleta, came with the CW complexes. Whitehead introduced CW complexes in 1949 [@whitehead1949], with the closure finiteness and the weak topology that give them their name. He proved the cellular approximation theorem there, and he computed homology and homotopy from the cells.

## Where it goes

Chapter 9 dualizes the cellular chain complex to the cellular cochain complex, with the transposed boundary matrices, and finds the cohomology of $\mathbb{R}P^n$ and the lens spaces from the cells of @sec:cell-computations. There lifting and extension over the cells also show that $H^1(X; \mathbb{Z})$ is the group of homotopy classes of maps $X \to S^1$. Chapter 10 puts a product on cohomology and finds the ring of $\mathbb{C}P^n$, whose groups come from @prop:cell-cpn. Chapter 11 proves Poincaré duality for closed manifolds, which explains the symmetry of the Betti numbers of the surfaces and the projective spaces of odd dimension. Chapter 12 proves the Lefschetz fixed point theorem, where the Lefschetz number of the identity is the Euler characteristic of @def:cell-euler, and it proves @cor:cell-spheres-homotopy by simplicial approximation.

In Mathlib [@mathlib2026], `HomologicalComplex.eulerChar` is the alternating sum of the ranks of a finite chain complex of modules, the Euler characteristic of @def:cell-euler applied to the cellular chain complex with rational coefficients. The alternating sum of the ranks of the homology is `HomologicalComplex.homologyEulerChar`, both in the file `Algebra/Homology/EulerCharacteristic.lean`. The step from one to the other is rank and nullity, `LinearMap.finrank_range_add_finrank_ker`, which @exr:cell-lean-rank-nullity uses. CW complexes are `Topology.RelCWComplex` and `Topology.CWComplex`. The degree of a map of spheres, cellular homology and the cellular approximation theorem are not yet in Mathlib.

## Other books

Hatcher [@hatcher2002, Section 2.2] treats the degree and cellular homology as this chapter does, with more examples of cell structures, and proves the cellular approximation theorem in his Section 4.1. Massey [@massey1991] builds the whole of homology from CW complexes and cellular chains, and his book has many computations with cells. Milnor [@milnor1965] defines the degree of a smooth map by counting the preimages of a regular value with signs, as in @lem:cell-local-sum. He then proves the Hopf theorems on vector fields and on the degree with little machinery.
