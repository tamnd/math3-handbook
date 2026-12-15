---
title: Homomorphisms, normal subgroups and quotients
---

Sort the rows and the columns of the table of $D_4$ by the pairs $\{e, r^2\}$, $\{r, r^3\}$, $\{s, r^2 s\}$ and $\{rs, r^3 s\}$, and colour each entry by its pair. The table falls into sixteen blocks of $2 \times 2$, and each block has one colour (@fig:hom-opening). So the blocks multiply among themselves, and the four pairs form a group of order 4 with its own table. This is a quotient group: $D_4$ divided by its center.

::: figure fig:hom-opening {fig=a3-hom-opening width=0.95}
Left: the table of $D_4$, with the rows and the columns sorted by the cosets of the center $Z = \{e, r^2\}$ and each entry coloured by its coset. Every $2 \times 2$ block has one colour. Right: the table of the four cosets $Z$, $rZ$, $sZ$ and $rsZ$ in the same colours, the table of the Klein four-group.
:::

Not every subgroup can be divided out in this way. For the subgroup $\langle (1\ 2) \rangle$ of $S_3$ the blocks are mixed, and the product of two cosets is not a coset. The subgroups that work are the normal subgroups, and they are exactly the kernels of homomorphisms, the maps between groups that respect products. The first isomorphism theorem says that a homomorphism is a quotient map followed by an isomorphism. It identifies $\mathbb{R}/\mathbb{Z}$ with the circle, $\mathrm{GL}_n(\mathbb{R})/\mathrm{SL}_n(\mathbb{R})$ with the nonzero reals, and $S_n/A_n$ with $\{1, -1\}$.

The chapter defines homomorphisms with their kernels and images, then automorphisms, conjugation and the center. It defines normal subgroups and quotient groups, proves the three isomorphism theorems and the correspondence theorem, and ends with the commutator subgroup, the smallest normal subgroup with an abelian quotient. Two short programs test normality and build the table of a quotient.

## Goals

After this chapter you can:

- decide whether a map between groups is a homomorphism, and find its kernel and its image;
- compute automorphism groups of small groups, conjugates and the center;
- test a subgroup for normality, by hand or with generators;
- build the quotient $G/N$ and its table, and identify it with a known group by the first isomorphism theorem;
- use the second and third isomorphism theorems and the correspondence theorem to find quotients and their subgroups;
- compute commutator subgroups and abelianizations of small groups.

## Prerequisites

From the companion volume on proofs you need [[equivalence-relation|equivalence relations]], [[quotient-set|quotient sets]] and functions on them (Chapter 6), and [[residue-class|residue classes]] (Chapter 9). From A1 you need [[kernel|kernels]] and [[image|images]] of linear maps (Chapter 6), the [[determinant]] and the [[permutation-sign|sign of a permutation]] (Chapter 7). From Chapters 1 and 2 you need [[group|groups]], [[group-isomorphism|isomorphisms]], [[subgroup|subgroups]], [[subgroup-coset|left cosets]] and Lagrange's theorem.
