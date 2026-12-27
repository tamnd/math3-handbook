---
title: Fusion and Alperin's fusion theorem
---

The symmetries of a square form the group $D_4$ of order 8. Five of its elements have order 2: the half turn and four reflections. In $D_4$ they form three conjugacy classes. Now make the group larger without a larger power of 2 in its order. In $S_4$ the half turn becomes conjugate to two of the reflections, and in $\mathrm{GL}_3(2)$ all five elements are conjugate. @fig:fusn-opening shows the patterns. How many patterns are possible, and which part of the large group produces them?

::: figure fig:fusn-opening {fig=a15-fusn-opening width=1.0}
The group $D_4$ is a Sylow 2-subgroup of five groups. Each panel shows its eight elements, with $r$ of order 4 and a reflection $s$. Equal numbers in the circles mean that two elements are conjugate in the larger group.
:::

In Chapter 4 we saw why this matters. Burnside's theorem gives a normal $p$-complement when no two different elements of an abelian Sylow subgroup $P$ are conjugate in $G$. If $P$ is not abelian, the transfer still needs to know which elements of $P$ are conjugate in $G$. This relation is called fusion.

The main result of the chapter says that fusion is local. If an element of $G$ maps a subgroup of $P$ into $P$, then this map is a product of simpler maps. Each factor comes from the normalizer of a subgroup of $P$. So a finite list of normalizers contains all fusion. For $D_4$ only two subgroups of order 4 matter, and there are three patterns.

Section 5.1 compares the five groups. Section 5.2 defines fusion and shows two cases where a single normalizer controls it. Section 5.3 computes $P \cap G'$ from the fusion. Section 5.4 contains Alperin's theorem, and Section 5.5 shows which normalizers are needed. Section 5.6 proves the theorem of Frobenius on normal $p$-complements. Section 5.7 proves the theorem of Thompson, which needs only two subgroups for odd $p$. Section 5.8 treats the fusion as a category without the group around it. Section 5.9 is about programs.

## Goals

After this chapter you can:

- find the fused classes of a Sylow subgroup in a small group, and say which subgroups cause them;
- compute the focal subgroup $P \cap G'$ and the largest abelian $p$-quotient;
- write a conjugation as a product of maps from normalizers of subgroups of $P$;
- find the essential subgroups of a group;
- decide with the theorems of Frobenius and Thompson if a group has a normal $p$-complement;
- explain what a saturated fusion system is.

## Prerequisites

From A3 you need the Sylow theorems (@thm:syl-second), the Frattini argument (@prop:syl-frattini), the fixed points of a $p$-group (@prop:act-fixed-points-mod-p) and the growth of normalizers (@prop:solv-normalizers-grow). One step in Section 5.7 uses that a finite subgroup of $F^\times$ is cyclic for a field $F$ (@prop:fab-field-cyclic), and another uses Maschke's theorem from A8 (@thm:msk-maschke). The same section uses a field with a root of a given polynomial from A4 (@cor:rquo-root-exists) and common eigenvectors from A2 (@thm:inv-simultaneous-diagonal). Some solutions use the automorphisms of a cyclic group (@prop:hom-aut-cyclic), the order of $\mathrm{GL}_n(\mathbb{F}_p)$ (@prop:syl-gl-order) and the structure of nilpotent groups (@thm:solv-finite-nilpotent).

From Chapter 1 you need that a characteristic subgroup of a normal subgroup is normal (@lem:prim-characteristic). From Chapter 2 come the basic facts on $p$-groups (@lem:pgrp-basic), the 2-groups with a cyclic subgroup of index 2 (@prop:pgrp-two-groups) and the Thompson subgroup $J(P)$ (@def:pgrp-thompson-subgroup, @prop:pgrp-thompson). From Chapter 3 you need Dedekind's identity (@lem:schz-dedekind), the theorem of Schur and Zassenhaus (@thm:schz-existence) with its case of an abelian normal subgroup (@thm:schz-abelian, @cor:schz-abelian-split), and coprime action (@thm:schz-coprime-action). From Chapter 4 you need the transfer and its evaluation (@def:tnsf-transfer, @lem:tnsf-evaluation), Burnside's theorem and its lemma (@thm:tnsf-burnside, @lem:tnsf-burnside-fusion), the transfer to an abelian Sylow subgroup (@thm:tnsf-abelian-sylow) and the subgroup $O^p(G)$ (@exr:tnsf-kernel). Section 5.8 uses @cor:tnsf-smallest-prime in one example.
