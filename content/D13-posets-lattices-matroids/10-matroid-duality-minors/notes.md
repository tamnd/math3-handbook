---
title: Notes
---

## History

H. Whitney introduced matroids in 1935 [@whitney1935]. In the same paper he asked which matroids come from vectors, as the account of J. Geelen, B. Gerards and G. Whittle tells [@geelengerardswhittle2014]. Three years before, in his paper on non-separable and planar graphs, Whitney had defined the dual of a graph by the ranks and nullities of its subgraphs. He proved there that a graph is planar exactly when it has such a dual [@whitney1932c]. In the words of matroids, this is the statement of @thm:mdm-planar that $M(G)^{*}$ is graphic exactly when $G$ is planar [@geelengerardswhittle2014].

W. T. Tutte proved in 1958 that $U_{2,4}$ is the only excluded minor of the binary matroids [@tutte1958; @geelengerardswhittle2014]. The list of excluded minors of the graphic matroids is also his [@geelengerardswhittle2014]. In his paper of 1966 on connectivity in matroids, Tutte proved a result on each element $e$ of a connected matroid. At least one of the two, deleting $e$ or contracting $e$, leaves a connected matroid. This is the result of @thm:mdm-connected [@tutte1966]. R. E. Bixby and P. D. Seymour proved independently that the ternary matroids have four excluded minors, as R. Reid had announced earlier. Their papers appeared in 1979 [@bixby1979; @seymour1979; @geelengerardswhittle2014]. @sec:mdm-frontier gives the later history of the lists.

The inequality of @lem:mdm-ingleton has the name of A. W. Ingleton. His paper of 1971 gives conditions that a matroid must satisfy to be representable [@ingleton1971].

## Where it goes

The next chapter of this volume builds the Tutte polynomial of a matroid from deletion and contraction. The dual of @thm:mdm-dual exchanges its two variables, and the direct sum of @sec:mdm-connected multiplies the polynomials.

Outside this volume, D3 proves the theorems of Kuratowski and Wagner on planar graphs, which @sec:mdm-planar uses. C7, Chapter 8, uses matroids for optimization, with the intersection and the union of two matroids.

## Other books

The book of Oxley [@oxley2011] treats duality, minors, connectivity, and representable and binary matroids at length, with full proofs. The account of Geelen, Gerards and Whittle [@geelengerardswhittle2014] is a short account of Rota's conjecture and of the work on its proof.

Mathlib has the dual `Matroid.dual`, the deletion `Matroid.delete`, the contraction `Matroid.contract`, the relation `Matroid.IsMinor`, and the sum `Matroid.disjointSum` of two matroids on disjoint sets [@mathlib2026]. @exr:mdm-lean-dual-dual uses the theorem `Matroid.dual_dual`. At the commit that this volume uses, Mathlib has no matroids of vectors, no uniform matroids and no connectivity of matroids.
