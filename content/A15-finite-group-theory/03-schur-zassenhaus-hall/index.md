---
title: The Schur-Zassenhaus theorem and Hall subgroups
---

A group of order 1001 has a subgroup of order 77, and a group of order 12 with a normal subgroup of order 4 has a subgroup of order 3. For the second statement Cauchy's theorem is enough. For the first one the number 1001 decides, as we will see. But for the group $A_5$ of order 60 the number 15 is not the order of a subgroup, although 15 and $60/15 = 4$ have no common prime divisor. @fig:schz-opening compares $A_5$ with another group of order 60.

::: figure fig:schz-opening {fig=a15-schz-opening width=0.95}
The twelve divisors of 60. A line goes up from a divisor to its product with one prime. A thick frame marks the divisors $d$ that are prime to $60/d$. Filled boxes are orders of subgroups, on the left for $A_5$ and on the right for $S_3 \times D_5$. On the left two thick frames are empty.
:::

When does a group have a subgroup of order $d$ if $d$ is prime to $|G|/d$?

There are two situations with a good answer. In the first one the group has a normal subgroup of the order $|G|/d$. Then a subgroup of order $d$ is a [[semidirect-product|complement]] of it, and it always exists. In the second one the group is solvable. Then there is a subgroup for every such $d$, and all of them are conjugate. And only solvable groups have this property.

The chapter proves these statements in this order. Section 3.1 compares two groups of order 60. Section 3.2 finds complements of abelian normal subgroups by an average over the cosets, and Section 3.3 extends this to all normal subgroups. Section 3.4 studies automorphisms of an order prime to $|G|$. This is the tool of the chapter that the rest of the book uses most. Sections 3.5 and 3.6 contain the theorem of P. Hall and its converse. Section 3.7 looks at Sylow subgroups that fit together, and at a class of nilpotent subgroups in each solvable group. Section 3.8 describes the groups in which all maximal subgroups have prime index. Section 3.9 finds complements and Hall subgroups by linear algebra.

## Goals

After this chapter you can:

- correct a set of representatives by an average, and decide with a Sylow subgroup if an abelian normal $p$-subgroup has a complement;
- prove the Schur-Zassenhaus theorem, and say which part needs a solvable group;
- split a group into fixed points and commutators under a coprime action, and find invariant Sylow subgroups;
- find the Hall subgroups of a solvable group, and use missing Hall subgroups to show that a group is not solvable;
- recognize a supersolvable group from its chief factors or from its maximal subgroups;
- compute complements from linear equations, and a Hall subgroup along a chief series.

## Prerequisites

From A3 you need group actions (@prop:act-coset-action, @thm:act-orbit-stabilizer), the Sylow theorems with the Frattini argument (@thm:syl-second, @prop:syl-frattini) and semidirect products with complements (@def:sdp-complement). You also need solvable and nilpotent groups (@def:solv-solvable, @thm:solv-closure, @thm:solv-finite-nilpotent). From A8 the converse of Hall's theorem takes Burnside's theorem on two primes (@thm:bpq-burnside), and Section 3.8 takes Maschke's theorem (@thm:msk-maschke). From Chapter 1 you need minimal normal and characteristic subgroups, both in @sec:prim-minimal-normal. From Chapter 2 you need the rules for commutators (@lem:pgrp-commutator-rules) and the Frattini subgroup of a $p$-group with @thm:pgrp-coprime-automorphism. Section 3.9 uses presentations (@thm:pres-dyck).
