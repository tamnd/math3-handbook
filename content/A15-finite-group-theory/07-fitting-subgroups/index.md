---
title: The Fitting subgroup and the generalized Fitting subgroup
---

Six elements of $S_4$, one from each coset of $V_4$, act in six different ways on $V_4$ by conjugation. The reason is that only the elements of $V_4$ commute with all of $V_4$. In $S_5$ no nilpotent normal subgroup can do the same, because the only one is $1$. There the simple group $A_5$ takes its place: only $1$ commutes with all of $A_5$. @fig:gfit-opening compares the two groups. Is there such a normal subgroup in every finite group, and what does it look like?

::: figure fig:gfit-opening {fig=a15-gfit-opening width=0.9}
The dots are the elements of $S_4$ on the left and of $S_5$ on the right. Each block is a coset of $V_4$ or of $A_5$, and the shaded block is this normal subgroup. The large dots are the elements that commute with all of it.
:::

The chapter answers yes. In a solvable group the largest nilpotent normal subgroup $F(G)$ contains its centralizer. In general we must add the components of $G$, which are simple groups or perfect central extensions of simple groups. The product is the generalized Fitting subgroup $F^*(G)$. It is close to a nilpotent group or to a product of simple groups, and still only finitely many groups $G$ have a given $F^*(G)$. This explains why the finite simple groups and their automorphisms are so important for all finite groups.

Section 7.1 looks at two groups where a nilpotent subgroup is not enough. Section 7.2 defines $F(G)$ and treats solvable groups. Section 7.3 is about subnormal subgroups and contains Baer's theorem. Components follow in Section 7.4, and Section 7.5 proves the main theorem on $F^*(G)$. Section 7.6 fixes a prime $p$ and proves the lemma of Hall and Higman. In Section 7.7 we study groups between a simple group and its automorphism group, with $S_6$ as the main example. Section 7.8 cuts a finite group into four layers, and Section 7.9 has the programs.

## Goals

After this chapter you can:

- compute $F(G)$ from the $p$-cores of $G$, and find the Fitting series of a solvable group;
- decide with two generators at a time if an element lies in $F(G)$;
- find the components of a group, and the groups $E(G)$ and $F^*(G)$;
- use the lemma of Hall and Higman in a $p$-solvable group;
- show that $S_6$ has an automorphism that is not inner, and explain why no other $S_n$ has one;
- describe a finite group by its radical, the simple groups above it and their permutations.

## Prerequisites

From A3 you need the Sylow theorems (@thm:syl-second), the Frattini argument (@prop:syl-frattini), nilpotent and solvable groups (@thm:solv-finite-nilpotent, @prop:solv-normalizers-grow, @thm:solv-closure), and direct products inside a group (@lem:sdp-commute, @thm:sdp-internal-direct). For the symmetric groups you need the normal subgroups (@cor:alt-normal-sn), the sizes of the classes (@prop:alt-class-size, @prop:alt-class-split) and the fact that transpositions generate $S_n$ (@prop:alt-transpositions-generate). Section 7.7 uses wreath products (@def:sdp-wreath, @eq:sdp-shuffle). One solution uses the automorphisms of a cyclic group (@prop:hom-aut-cyclic). Section 7.8 uses that no group of composite order below 60 is simple (@prop:syl-not-simple).

From Chapter 1 you need characteristic subgroups (@lem:prim-characteristic), minimal normal subgroups and the socle (@thm:prim-minimal-normal, @def:prim-socle). From Chapter 2 come the three subgroups lemma (@lem:pgrp-three-subgroups) and the Frattini subgroup (@thm:pgrp-frattini-nilpotent). Section 7.2 uses chief series (@def:schz-chief). Section 7.6 uses the theorem of Schur and Zassenhaus for an abelian normal subgroup (@thm:schz-abelian) and coprime action (@thm:schz-coprime-action, @cor:schz-trivial-series). Perfect groups and the group $\mathrm{SL}_2(5)$ come from Section 4.8 (@def:tnsf-perfect, @prop:tnsf-a5-cover).
