---
title: Notes
---

## History

Fitting's long paper on finite groups appeared in 1938 [@fitting1938]. It shows that each finite group has a largest solvable normal subgroup. The quotient by it lies in the automorphism group of a product of nonabelian simple groups. The paper also has the largest nilpotent normal subgroup of a solvable group and proves that it contains its centralizer.

Wielandt studied subnormal subgroups in 1939 under the name "nachinvariante Untergruppen" [@wielandt1939]. He proved that they are closed under intersection and join, if the group has a composition series. Baer's theorem is from a paper of 1957 on Engel elements [@baer1957]. Alperin and Lyons gave a proof on two pages in 1971 [@alperinlyons1971].

Hall and Higman needed their lemma for a question of Burnside: how large is a finite group with a given number of generators and a given exponent [@hallhigman1956]? The group $F^*(G)$ comes from a paper of Bender of 1970 on groups with abelian Sylow 2-subgroups [@bender1970].

Sylvester counted the synthematic totals in 1844 [@sylvester1844], long before anyone spoke of automorphisms of groups. That $S_n$ has no outer automorphism for $n \ne 2, 6$ is usually credited to a paper of Hölder of 1895 [@holder1895a]. Janusz and Rotman give a short modern account of the outer automorphism of $S_6$ [@janusz1982].

## Where it goes

Chapter 10 uses the powers $T^k$ of a simple group as socles of primitive permutation groups. In the classification of the finite simple groups, which is the subject of Chapter 11, one looks at $F^*$ of the centralizer of an involution. There a component is the first trace of a known simple group.

@thm:gfit-local-core is a statement on $p$-solvable groups. For general groups the subgroups $O_{p'}(N_G(R))$ can be large, and the control of them was one of the hard parts of the classification.

## Other books

Isaacs treats subnormal subgroups and Baer's theorem early, and components much later [@isaacs2008, Chapters 2 and 9]. Kurzweil and Stellmacher have subnormal subgroups and components in one chapter [@kurzweil2004, Chapter 6]. Aschbacher has a chapter on $F^*(G)$ with a view to the classification [@aschbacher2000, Chapter 11].

Mathlib has subnormal subgroups as `Subgroup.IsSubnormal`, with intersections, images and preimages [@mathlib2026]. We found no Fitting subgroup, no components and no $p$-solvable groups there.
