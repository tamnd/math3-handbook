---
title: Frobenius groups
---

A group of 72 permutations moves nine points, and it brings any ordered pair of different points to any other such pair by exactly one element. There are two groups of this kind that are not isomorphic. @fig:frbg-opening shows the part of each group that fixes the point in the middle. In one group this part is cyclic. In the other it is the quaternion group.

::: figure fig:frbg-opening {fig=a15-frbg-opening width=0.95}
The nine points $s + ti$ of the field $\mathbb{F}_9$, and permutations that fix 0. The points of the ring are the powers of $1 + i$, clockwise from 1. Left: the map $x \mapsto (1 + i)x$ has order 8, and its powers are the whole stabilizer. Right: the maps $x \mapsto ix$ (solid arrows) and $x \mapsto (1 + i)x^3$ (dashed arrows) have order 4, and together they generate a quaternion group.
:::

In both groups the elements without a fixed point form a subgroup together with the identity. A theorem of Frobenius from 1901 says that this always happens when only the identity fixes two points. A8 proved it with characters. This chapter studies the groups with this property, the Frobenius groups. Such a group has a normal subgroup $N$, the kernel, and a subgroup $H$, the complement. Each element of $H$ other than 1 acts on $N$ without a fixed point other than 1. What does this say about $H$ and about $N$?

Section 6.1 studies the two groups of order 72. Section 6.2 gives three descriptions of a Frobenius group. In Section 6.3 the conjugates of $H$ may meet, but only inside a normal subgroup of $H$. Section 6.4 shows that $H$ belongs to a short list of types, because its Sylow subgroups are cyclic or generalized quaternion. Section 6.5 looks at one automorphism without fixed points, and Section 6.6 proves Thompson's theorem that $N$ is nilpotent. In Section 6.7 the groups that are sharply transitive on pairs become near-fields, which are almost fields. Section 6.8 explains how characters of a subgroup give characters of the group, a method that led to the odd order theorem. Section 6.9 contains a program that finds the kernel.

## Goals

After this chapter you can:

- recognize a Frobenius group by its subgroups, by its action or by a semidirect product, and find its kernel and complement;
- use the theorem of Frobenius and Wielandt to find a normal subgroup;
- show that a given group is not a Frobenius complement, or that it is not a Frobenius kernel;
- prove properties of a finite group from an automorphism without fixed points;
- build a near-field that is not a field, and the sharply 2-transitive group that belongs to it;
- induce class functions from the normalizer of a trivial intersection subgroup, and find degrees of characters from them.

## Prerequisites

From A8 you need Frobenius groups and the theorem on the kernel (@def:bpq-frobenius-group, @thm:bpq-frobenius-kernel). Sections 6.3 and 6.8 use the orthogonality relations (@thm:chor-orthogonality, @thm:ctab-column-orthogonality), virtual characters (@prop:chor-virtual-irreducible), kernels of characters (@prop:ctab-kernel) and induced characters (@def:indr-induced-character, @thm:indr-induced-character, @thm:indr-frobenius-reciprocity). An example uses the character table of $A_5$ (@thm:ctab-a5).

From A3 you need the orbit-stabilizer theorem (@thm:act-orbit-stabilizer), the center of a $p$-group (@prop:act-p-group-center), the Sylow theorems (@thm:syl-second), semidirect products (@def:sdp-semidirect), and solvable and nilpotent groups (@thm:solv-closure, @thm:solv-finite-nilpotent). A smaller fact is that a finite group of units of a field is cyclic (@prop:fab-field-cyclic).

From the earlier chapters of this volume you need point stabilizers and multiply transitive actions (@lem:prim-transitive, @def:prim-multiply-transitive), and characteristic subgroups (@lem:prim-characteristic). You also need the $p$-groups with one subgroup of order $p$ (@thm:pgrp-unique-subgroup) and the Thompson subgroup (@prop:pgrp-thompson). Sections 6.4 and 6.6 use coprime action (@thm:schz-coprime-action), groups with cyclic Sylow subgroups (@thm:tnsf-metacyclic) and Thompson's normal $p$-complement theorem (@thm:fusn-thompson). An example uses the cover of $A_5$ (@prop:tnsf-a5-cover), and Section 6.9 uses the algorithm of Schreier and Sims (@alg:alt-schreier-sims). Some exercises use commutators (@lem:pgrp-hall-witt, @thm:pgrp-lower-central), the group $\mathrm{PGL}_2(q)$ (@prop:prim-pgl2) and conjugate complements (@thm:schz-conjugacy).
