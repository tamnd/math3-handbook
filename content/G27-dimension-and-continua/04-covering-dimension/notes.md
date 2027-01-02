---
title: Notes
---

## History

In 1911 Lebesgue stated that the cube $I^n$ has finite closed covers of small mesh with no point in $n + 2$ members [@lebesgue1911]. He also stated that it has no such cover of mesh less than $1$ with no point in $n + 1$ members. His outline of proof had a gap. Brouwer filled it in 1913, and Lebesgue gave his own proof in a later paper [@engelking1978, notes to Section 1.1]. In the same 1913 paper Brouwer defined the first dimension function, the inductive Dimensionsgrad of a compact metric space [@brouwer1913], [@engelking1978, notes to Section 1.1].

Čech formally introduced the covering dimension $\dim$ of normal spaces in 1933 [@cech1933]. Engelking credits to this paper the closed shrinkings of finite covers, the bound for closed subspaces and the countable sum theorem [@engelking1978, notes to Sections 1.6 and 3.1]. The theorem $\dim \beta X = \dim X$ is due to Wallman [@wallman1938], [@engelking1978, notes to Section 3.1]. Hurewicz and Wallman wrote in 1941 a book on dimension for separable metric spaces [@hurewicz1941].

Dowker proved in 1947 the shrinking theorem for locally finite covers and its form for paracompact spaces [@dowker1947]. Engelking credits the theorem on partitions and the product theorem for compact spaces to Hemmingsen (1946). The theorem on extending maps to spheres was found independently by Hemmingsen, Alexandroff and Dowker, and for compact spaces by Alexandroff and by Morita, both in 1940. Kuratowski proved in 1933 the forms for metric spaces of the theorems on maps into polyhedra [@engelking1978, notes to Section 3.2]. Ostrand proved his theorem on $n + 1$ disjoint families in 1965 for metrizable spaces, and in 1971 for normal spaces [@ostrand1965], [@engelking1978, notes to Section 3.2].

## Where it goes

The chapter on Euclidean spaces proves $\dim [0, 1]^n = n$, the lower bound that Lebesgue stated. Later chapters of this volume compare $\dim$ with the inductive dimensions, embed compacta of dimension $n$ in $\mathbb{R}^{2n+1}$ with ε-maps, and read $\dim$ from cohomology through @thm:covd-spheres.

Mathlib [@mathlib2026] has no covering dimension. `Mathlib/Order/KrullDimension.lean` defines `Order.krullDim` of a preorder, the supremum of the lengths of chains. `Mathlib/Topology/KrullDimension.lean` defines `topologicalKrullDim`, the Krull dimension of the closed irreducible sets, and proves `topologicalKrullDim_subspace_le`. This dimension suits the Zariski topology. In a Hausdorff space two points have disjoint open neighbourhoods, so each irreducible closed set is a point, and a nonempty Hausdorff space has topological Krull dimension $0$. So it does not give $\dim [0, 1] = 1$. Mathlib has the tools that the proofs here use: `PartitionOfUnity`, `ParacompactSpace`, `IsCompact.elim_finite_subcover` and `stoneCechExtend`.

## Other books

Engelking [@engelking1978, Chapter 3] proves the theorems of this chapter for normal spaces, with many more, and his historical notes are the source of most credits above. Hurewicz and Wallman [@hurewicz1941] work with separable metric spaces and define the dimension inductively. They prove the covering theorem, the approximation by polytopes and the theorem on spheres in that setting [@hurewicz1941, Theorems V 8, V 9 and VI 4].
