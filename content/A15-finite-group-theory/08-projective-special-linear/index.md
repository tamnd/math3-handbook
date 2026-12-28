---
title: The projective special linear groups
---

The Fano plane has seven points and seven lines, with three points on each line and one line through each two points. Permute its points such that each line goes to a line. There are 168 ways to do this. Now take the eight points $0, 1, \dots, 6, \infty$ and the maps $x \mapsto (ax + b)/(cx + d)$ modulo 7, where $ad - bc$ is a square other than 0. There are 168 of these maps too. @fig:pslq-opening shows both sets of points.

::: figure fig:pslq-opening {fig=a15-pslq-opening width=0.95}
Two groups with 168 elements. Left: the Fano plane with the seven nonzero vectors of $\mathbb{F}_2^3$. Its seven lines are the six segments and the circle. Right: the eight points of the projective line over $\mathbb{F}_7$. The solid arrows show $x \mapsto x + 1$, and the dashed lines show $x \mapsto -1/x$.
:::

The first group consists of $3 \times 3$ matrices over a field with two elements, the second one comes from $2 \times 2$ matrices over a field with seven elements. Nevertheless they are isomorphic, and there is no other simple group with 168 elements. Both belong to the family $\mathrm{PSL}_n(q)$. After the cyclic groups of prime order and the alternating groups this is the third family of finite simple groups in this book. Many other families are built in a similar way.

Section 8.1 compares the two groups. Section 8.2 defines the groups and computes their orders. Section 8.3 finds simple generators, the transvections, and Section 8.4 derives that the groups are simple from a lemma of Iwasawa. Section 8.5 uses chains of subspaces to describe the Sylow $p$-subgroups and to cut the group into cells. Section 8.6 compares the small groups. Section 8.7 studies the subgroups for $n = 2$ and proves a theorem of Galois. Section 8.8 finds the automorphisms for $n = 2$, and Section 8.9 computes with matrices as permutations.

## Goals

After this chapter you can:

- compute the orders of $\mathrm{SL}_n(q)$ and $\mathrm{PSL}_n(q)$, and write a matrix of determinant 1 as a product of transvections;
- prove with Iwasawa's lemma that a group is simple;
- find the cell $BwB$ of a matrix and its number of elements;
- identify the small groups $\mathrm{PSL}_n(q)$ with alternating groups, and recognize a simple group of order 168;
- sort the elements of $\mathrm{PSL}_2(q)$ by their fixed points, and use this to study subgroups;
- describe all automorphisms of $\mathrm{PSL}_2(q)$.

## Prerequisites

From A3 you need actions on cosets (@prop:act-coset-action), the Sylow theorems (@thm:syl-second, @thm:syl-third), the order of $\mathrm{GL}_n(p)$ (@prop:syl-gl-order), and solvable groups (@thm:solv-sn, @thm:solv-closure). You also need the simple alternating groups (@thm:alt-an-simple) and the algorithm of Schreier and Sims (@alg:alt-schreier-sims). From A8 you need the count of a double coset (@prop:mck-double-coset-size) and the case $n = 2$ of the Bruhat decomposition (@prop:mck-bruhat). From A4, Section 8.2 uses the characteristic of a field (@thm:idom-characteristic), the map $x \mapsto x^p$ (@prop:idom-frobenius-hom) and irreducible polynomials over $\mathbb{F}_p$ (@cor:irrt-exists). By A3 a finite group of units of a field is cyclic (@prop:fab-field-cyclic).

From Chapter 1 you need primitive and 2-transitive actions (@lem:prim-transitive, @thm:prim-normal-transitive, @prop:prim-two-transitive) and the group $\mathrm{PGL}_2(q)$ with its action @eq:prim-fractional (@prop:prim-pgl2). From Chapter 4 you need Burnside's theorem on normal complements (@thm:tnsf-burnside) and the simple groups of small order (@thm:tnsf-below-168, @eq:tnsf-survivors, @prop:tnsf-a5-cover). Section 8.8 compares the results with Section 7.7 on $S_n$ and $A_6$ (@thm:gfit-aut-symmetric, @thm:gfit-s6, @ex:gfit-a6).
