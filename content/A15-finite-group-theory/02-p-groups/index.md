---
title: p-groups
---

How many groups have order 16? There are fourteen, and Section 2.8 has a table of them. For order 32 there are 51, for order 64 there are 267, and for order 128 there are 2328. For order 512 the number is 10494213. @fig:pgrp-opening shows the number of groups for each order up to 1000. The powers of 2 stand out, and so do their multiples by a small number.

::: figure fig:pgrp-opening {fig=a15-pgrp-opening width=0.95}
The number of groups of order $n$ for $1 \le n \le 1000$, up to isomorphism. Each step up on the vertical axis is a factor of 10. The thick bars belong to the powers of 2, with their orders above the largest ones. All orders up to 1000 together have 11758814 groups, and 10494213 of them have order 512.
:::

A group whose order is a power of a prime $p$ is a [[p-group]]. The [[sylow-subgroup|Sylow subgroups]] of every finite group are such groups, so the rest of this book needs to know them. But nobody can hold ten million groups in the head, and for order 2048 not even the number is known. What can one still say about all of them, or about those that occur in practice?

This chapter answers with structure in place of a list. Section 2.1 has the numbers and the first facts on every $p$-group. Section 2.2 computes with commutators, the measure of how far a group is from an abelian one. Section 2.3 shows that a $p$-group has a shadow, a vector space over $\mathbb{F}_p$, from which one reads all generating sets. Section 2.4 finds large abelian subgroups. Section 2.5 has a complete answer for a small family: the groups with a cyclic subgroup of index $p$. Section 2.6 describes the extraspecial groups by a form on a vector space. Section 2.7 explains why the numbers grow so fast. Section 2.8 goes to the other end, where the lower central series is as long as possible. Section 2.9 builds the Sylow subgroups of the symmetric groups and shows how a computer multiplies in a $p$-group.

## Goals

After this chapter you can:

- compute with commutators, and use the three subgroups lemma to bound a commutator of two subgroups;
- find the Frattini subgroup of a $p$-group, count its maximal subgroups, and decide if some elements generate it;
- recognize the dihedral, semidihedral and generalized quaternion groups from their cyclic subgroups, their involutions or their derived subgroup;
- turn an extraspecial group into a symplectic space, and decide with one count if two such groups are isomorphic;
- explain why there are at least $p^{(2/27)n^3 - 2n^2}$ groups of order $p^n$;
- write a Sylow subgroup of $S_n$ as a product of wreath products, and multiply in a $p$-group by collection.

## Prerequisites

From A3 you need the class equation and the center of a $p$-group (@prop:act-p-group-center), the Sylow theorems with the Frattini argument (@prop:syl-frattini). You also need nilpotent groups with their central series (@def:solv-lower-central, @thm:solv-finite-nilpotent). Then come semidirect and wreath products (@def:sdp-semidirect, @def:sdp-wreath), free groups (@thm:pres-universal), and the groups of order $p^3$ (@prop:cls-p-cubed). From A2 you need alternating and quadratic forms (@thm:form-symplectic-basis, @def:form-quadratic-field). From Chapter 1 you need characteristic subgroups and elementary abelian groups, both in @sec:prim-minimal-normal. Some proofs use the structure of finite abelian groups (@thm:fab-structure) and von Dyck's theorem (@thm:pres-dyck). One exercise uses Schur's lemma (@thm:ssm-schur) and the orthogonality relations (@thm:chor-orthogonality).
