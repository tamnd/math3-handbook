---
title: Notes
---

## History

The notes of [@stanley2012, Chapter 3] say that L. Weisner found the Möbius inversion formula for posets in 1935, and that P. Hall found it again shortly after. Hall proved the count of chains of @thm:mob-hall, which is why it carries his name. His paper on the Eulerian functions of a group appeared in 1936 [@hall1936]. The same notes say that G.-C. Rota, in 1964, first saw the link between the homology of a poset and its Möbius function. Our form of Hall's theorem, $\mu(s, t) = \tilde{\chi}(\Delta(s, t))$, is [@wachs2007, Proposition 1.2.6].

The notes of [@stanley2012, Chapter 3] also say that J. Folkman proved a result that is equivalent to the statement that geometric lattices are Cohen-Macaulay. Wachs states his theorem in the form of @sec:ocx-ranks and gives the year 1966 [@wachs2007, Section 1.3]. We did not open Folkman's paper.

I. Rival proved in 1976 that a finite poset that can be taken apart as in @sec:ocx-dismantling has the fixed point property. We follow the statement of [@gargantiniottina2020, Section 2], which cites it as [@rival1976, Corollary 2]. Gargantini and Ottina call the removable elements "irreducible points".

Stanley studied the rank-selected numbers $\alpha(S)$ and $\beta(S)$ for more and more general posets in the 1970s [@stanley2012, Chapter 3, Notes]. In the same years he used labellings of the covers to count chains by their descent sets. A. Björner gave these labellings their final form [@bjorner1980]. He and M. Wachs then extended them to labels that belong to pairs of a maximal chain and a cover in it, the CL-labellings, and applied these to the face lattices of polytopes [@bjornerwachs1983]. Later they extended shellings to complexes that are not pure [@wachs2007, Theorem 3.1.3]. The proof of @thm:ocx-labelling follows [@wachs2007, Theorem 3.2.2].

## Where it goes

The volume G5 defines homology and proves the facts that @sec:ocx-ranks states in words. The volume G26 treats shellings, f-vectors and h-vectors of polytopes. Chapter 9 meets the lattices of flats of matroids, and Folkman's theorem applies to them. Chapters 12 and 13 use the Möbius function of the intersection lattice of an arrangement to count its regions.

## Other books

[@stanley2012, Sections 3.8, 3.13 and 3.14] treats Hall's theorem, rank selection and labellings of the covers. Stanley uses R-labellings, in which each interval has exactly one chain with weakly increasing labels; our EL-labellings follow [@wachs2007, Definition 3.2.1], where increasing means strictly increasing. [@wachs2007] is a full course on the topology of posets, with homology, shellings and fiber theorems.

In Mathlib [@mathlib2026], `PreAbstractSimplicialComplex` is a family of finite sets closed under nonempty subsets, so it has no empty face. `Geometry.SimplicialComplex` is a complex of simplices in a vector space. `IncidenceAlgebra.mu` is the Möbius function, and `IncidenceAlgebra.eulerChar` is its value at the bottom and the top of a bounded order, with no complex; `IncidenceAlgebra.eulerChar_prod` is the product theorem. Chains are `IsChain`, maximal chains are `Flag`, order-preserving maps are `OrderHom`, join-irreducible elements are `SupIrred`, and `IsUpperModularLattice` is semimodularity. Mathlib has no order complex, no Hall's theorem, no shellings and no EL-labellings at the commit that this edition uses.
