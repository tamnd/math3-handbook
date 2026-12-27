---
title: Notes
---

## History

Galois saw the difference between primitive and imprimitive groups as the main division in the theory of equations. His papers, which Liouville printed in 1846, contain the statement that a primitive equation can be solved by radicals only if its degree is a power of a prime [@galois1846]. The maps $v \mapsto Av + b$ of @thm:prim-affine come from the same circle of ideas. Jordan's book of 1870 is the first long account of permutation groups, and it treats the linear groups over $\mathbb{F}_p$ for this reason [@jordan1870]. In a paper of 1872 on the limits of transitivity he studied how transitive a group can be if it does not contain all even permutations [@jordan1872]. The theorems of @sec:prim-jordan go back to his work of these years.

Bochert gave the bound of @exr:prim-bochert in 1889 [@bochert1889]. The question had been asked in another form: how many different values can a function of $n$ letters take when the letters are permuted? Burnside's book of 1911 has a chapter on groups that are 2-transitive or primitive, with the minimal normal subgroups [@burnside1911]. Wielandt's lectures became the standard small book on the subject [@wielandt1964]. The study of a group through its orbits on pairs, with the graphs of @sec:prim-orbitals, is due in large part to Higman [@higman1967].

Atkinson published the algorithm for blocks in 1975 on three pages [@atkinson1975]. Dixon proved in 1969 that two random permutations generate $A_n$ or $S_n$ with a probability that goes to 1 [@dixon1969]. The puzzle with two shuffles of twelve cards is from an article of Kriz and Siegel in a popular magazine, which also offers it as a computer game [@kriz2008].

## Where it goes

Chapter 6 studies transitive groups in which only the identity fixes two points. Chapter 8 proves that $\mathrm{PSL}_n(q)$ is simple by its action on lines, which is 2-transitive. Chapter 10 continues @thm:prim-two-minimal: it describes all primitive groups by the shape of their socle. Chapter 11 returns to the group of the two shuffles and gives it a name. In D5 the same group returns as the group of the symmetries of a block design on twelve points.

## Other books

[@dixon1996, Chapters 1 to 3] covers actions, blocks, orbital graphs and theorems of the kind of Jordan, and [@dixon1996, Chapter 7] is about multiply transitive groups. [@wielandt1964] is short and still good to read, with actions written on the right. [@praegerschneider2018, Chapters 2 and 3] treats minimal normal subgroups of permutation groups with modern methods. For algorithms see [@seress2003]: stabilizer chains in Chapter 4, blocks in Chapter 5 and the recognition of $A_n$ and $S_n$ in Chapter 10.

Mathlib has blocks as `MulAction.IsBlock`, the correspondence of @thm:prim-blocks as `MulAction.block_stabilizerOrderIso`, primitive actions as `MulAction.IsPreprimitive`, multiple transitivity as `MulAction.IsMultiplyPretransitive`, and the theorems of Jordan in the file `Mathlib/GroupTheory/GroupAction/Jordan.lean` [@mathlib2026]. Orbital graphs and @thm:prim-higman are not there.
