---
title: The groups of order at most 15
---

How many groups of order 8 are there? You know five already: the clock $\mathbb{Z}/8$, the products $\mathbb{Z}/4 \times \mathbb{Z}/2$ and $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$, the symmetries $D_4$ of a square, and the quaternion group $Q_8$. This chapter proves that there are no others. It does the same for every order up to 15. The result is the list of @fig:cls-all-groups: 28 groups, one box for each.

::: figure fig:cls-all-groups {fig=a3-cls-opening width=0.95}
The groups of order $n \leq 15$, up to isomorphism, one box for each group. Blue boxes are abelian groups, and orange boxes are groups that are not abelian. A prime order gives one group; the orders 8 and 12 give five each.
:::

The tools are the ones of the earlier chapters: Lagrange's theorem, Cauchy's theorem, the Sylow theorems, semidirect products, the structure theorem for finite abelian groups, and presentations. Each order needs two steps. First we show that every group of that order is one of a short list. Then we show that the groups on the list are not isomorphic to each other. For the second step one invariant is enough up to order 15: the number of elements of each order. We end with a look at larger orders, where the count of groups grows fast and this invariant fails.

## Goals

After this chapter you can:

- compute the order profile of a small group, and use it to show that two groups are not isomorphic;
- list the groups of order $p$, $p^2$ and $pq$ for primes $p$ and $q$, and prove that the list is complete;
- prove that there are exactly five groups of order 8 and five of order 12, and describe each of them as symmetries, as permutations and by a presentation;
- name a given group of order at most 15, such as $U(15)$ or the rotations of a box, from its order profile;
- test two small groups for isomorphism by program;
- state what is known about the groups of order $p^3$, of order 16, and of larger orders.

## Prerequisites

This chapter uses most of the book. From Chapter 1 you need [[group-isomorphism|isomorphisms]] and the facts that they keep (@prop:grp-isomorphism-invariants), and the [[dihedral-group|dihedral groups]] (@def:grp-dihedral). From Chapter 2 you need Lagrange's theorem (@thm:cos-lagrange), groups of prime order (@cor:cos-prime-order) and the quaternion group (@def:cos-quaternion). From Chapters 4 and 5 you need Cauchy's theorem (@thm:act-cauchy), groups of order $p^2$ (@cor:act-order-p-squared) and the Sylow theorems (@thm:syl-third). From Chapters 7 and 8 you need [[semidirect-product|semidirect products]] (@thm:sdp-internal-semidirect, @prop:sdp-order-pq) and the count of abelian groups (@prop:fab-count-p-power). From Chapter 11 you need presentations and von Dyck's theorem (@thm:pres-dyck).
