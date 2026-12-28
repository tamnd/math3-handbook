---
title: The classification of the finite simple groups
---

There are 56 nonabelian simple groups whose order is below 1000000. @fig:cfsg-opening shows their orders on a line. Fifty-one of them are alternating groups or groups of matrices like those of Chapters 8 and 9. The other five have the orders 7920, 95040, 175560, 443520 and 604800, and they belong to no family. We have met one of them before. The group of 95040 permutations is the group of the two shuffles in Section 1.1.

::: figure fig:cfsg-opening {fig=a15-cfsg-opening width=0.95}
The 56 nonabelian simple groups of order below 1000000, on a logarithmic scale. Upper row: the five alternating groups $A_5, \dots, A_9$. Middle row: the 46 groups of matrices. Lower row: the five other groups, with their orders. The groups $A_8$ and $\mathrm{PSL}_3(4)$ have the same order 20160, and they stand on the same vertical line.
:::

The classification says that this picture never becomes much more complicated. Every finite simple group is cyclic of prime order, or alternating, or of Lie type, or it is one of only 26 others. The proof fills thousands of journal pages, and this book does not contain it. So this chapter has two kinds of results. Some have a complete proof here. The others are only stated, with a source, and we mark each of them. We also say what a reader can check without help and what one has to believe.

Section 11.1 looks for simple groups of small order. Section 11.2 states the classification and explains its words. Section 11.3 constructs the five groups of Mathieu, point by point, and proves that they are simple. Section 11.4 has a theorem of Brauer and Fowler on elements of order 2, from which the plan of the proof came. Section 11.5 tells the story of the proof, with its state on the day of writing. Section 11.6 has a table of the 26 exceptional groups. Section 11.7 lists some theorems that follow from the classification, and Section 11.8 describes problems that were solved with it. In Section 11.9 a program finds the name of a simple group.

## Goals

After this chapter you can:

- state the classification, and name the coincidences between its families;
- add a point to a multiply transitive group, and prove that the five Mathieu groups are simple;
- bound the order of a simple group by the centralizer of one involution;
- explain the main cases of the proof, and say which parts are published;
- find out from the source of a theorem if it needs the classification;
- name a simple permutation group with the help of its order.

## Prerequisites

From Chapter 1 you need multiply transitive groups (@lem:prim-one-point-more, @prop:prim-pgl2) and the facts that a 2-transitive group is primitive and that its nontrivial normal subgroups are transitive (@prop:prim-two-transitive, @thm:prim-normal-transitive). You also need centralizers and regular normal subgroups (@thm:prim-centralizer, @thm:prim-regular-normal, @prop:prim-simple-stabilizer) and the search of @alg:prim-giant. From Chapters 8 and 9 come the groups $\mathrm{PSL}_n(q)$ (@lem:pslq-points, @thm:pslq-orders, @thm:pslq-simple, @prop:pslq-20160), the isomorphisms of small groups (@thm:pslq-168, @thm:pslq-isomorphisms, @thm:liet-a8) and the table of the families, @thm:liet-table.

Some places use one fact from another chapter. These are the 2-groups with one involution (@thm:pgrp-unique-subgroup), three results on small orders and cyclic Sylow subgroups (@cor:tnsf-smallest-prime, @cor:tnsf-eight-or-twelve, @eq:tnsf-survivors), and the group $M_{10}$ (@ex:gfit-a6). Section 11.7 refers to @thm:onan-scott and @exr:onan-two-transitive. The words component, Schreier's conjecture and fusion system are from Sections 7.5, 7.7 and 5.8, and Section 6.8 states the odd order theorem.

From A3 you need actions (@prop:act-coset-action, @prop:act-class-size), Sylow's theorems (@thm:syl-third, @prop:syl-frattini) and stabilizer chains (@prop:alt-chain-order, @alg:alt-schreier-sims). You also need solvable groups (@thm:solv-closure) and dihedral groups (@prop:grp-dihedral-relations). From A8, Section 11.4 uses the number of square roots and the sum of the squares of the degrees (@thm:fsi-square-roots, @cor:chor-sum-squares). One exercise uses Burnside's theorem (@thm:bpq-burnside), and Section 11.8 recalls blocks (@def:modr-block).
