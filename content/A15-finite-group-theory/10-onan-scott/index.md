---
title: "The O'Nan-Scott theorem"
---

Take a square board with 25 cells. One group permutes the five rows, permutes the five columns, and may exchange rows and columns. A second group sees the same cells as the plane over the field $\mathbb{F}_5$ and moves them by affine maps. @fig:onan-opening shows an element of each. Both groups are primitive, so neither of them preserves a division of the cells into smaller parts. Yet they have little in common. Are there more kinds of primitive groups, and how many?

::: figure fig:onan-opening {fig=a15-onan-opening width=0.95}
Two ways to move 25 cells. Left: a permutation of the rows moves each cell inside its column. The three thick arrows show a cycle of three rows in the first column, and every other column moves in the same way. Right: the affine map $(x, y) \mapsto (x + y, y)$ of the plane over $\mathbb{F}_5$. It fixes the bottom row, and it shifts the row $y$ by $y$ places to the right. The arrows show this for the middle column. An arrow that leaves the board enters again from the left.
:::

The O'Nan-Scott theorem says that there are five kinds. It looks at the socle $N$ of the group. By Chapter 1 the socle is a product $T_1 \times \dots \times T_k$ of isomorphic simple groups. The kind of the group depends on how the stabilizer of a point meets this product. The theorem turns questions about all primitive groups into questions about simple groups and about linear groups.

Section 10.1 compares the two groups on the board. Section 10.2 explains why the socle decides if a group is primitive. Section 10.3 describes the subgroups of a product that map onto each factor. After this, each kind of primitive group gets a section. Section 10.4 has the affine and the almost simple groups, and Section 10.5 the groups of diagonal type. Section 10.6 is about the product action, and Section 10.7 about twisted wreath products. Section 10.8 proves that there are no other kinds. Section 10.9 uses the theorem to describe the maximal subgroups of $A_n$ and $S_n$, and it contains a program that finds the type of a group.

## Goals

After this chapter you can:

- decide from the socle and a point stabilizer if a transitive group is primitive;
- describe each subgroup of $T^k$ that maps onto every factor, for a nonabelian simple group $T$;
- build primitive groups of affine, almost simple, diagonal, product and twisted wreath type, and compute their degrees;
- prove the O'Nan-Scott theorem, and say which part of it needs Schreier's conjecture;
- find the type of a primitive group that is given by permutations;
- list the maximal subgroups of $A_n$ and $S_n$ up to the almost simple ones.

## Prerequisites

From Chapter 1 you need blocks and primitive groups (@lem:prim-transitive, @prop:prim-cosets, @thm:prim-blocks, @cor:prim-maximal, @thm:prim-normal-transitive, @pit:prim-quasiprimitive, @cor:prim-regular-primitive), the centralizer of a transitive group (@thm:prim-centralizer) and the holomorph (@thm:prim-holomorph). You also need minimal normal subgroups and the socle (@thm:prim-minimal-normal, @def:prim-socle, @thm:prim-two-minimal, @ex:prim-two-minimal, @thm:prim-affine). Section 10.6 and Section 10.9 use imprimitive wreath products and the search for minimal blocks (@thm:prim-imprimitive, @thm:prim-minimal-block). From Chapter 7 come almost simple groups (@def:gfit-almost-simple, @eq:gfit-inner-conjugate), the automorphisms of $T^k$ (@thm:gfit-power) and Schreier's conjecture, which Section 7.7 states. Section 10.7 uses one fact on coprime action (@thm:schz-coprime-action). The exercises use orbital graphs (@thm:prim-higman), the group $\mathrm{PGL}_2(7)$ (@prop:prim-pgl2) and two results of Chapter 4 on groups of small or squarefree order (@thm:tnsf-metacyclic, @thm:tnsf-below-168). They also use the automorphisms of $A_5$ and $A_6$ (@thm:gfit-aut-symmetric, @exr:gfit-aut-a5, @ex:gfit-a6).

From A3 you need actions on cosets (@prop:act-coset-action), the first isomorphism theorem (@thm:hom-first-isomorphism) and a count of fixed points modulo $p$ (@prop:act-fixed-points-mod-p). You also need direct and semidirect products (@lem:sdp-commute, @thm:sdp-internal-semidirect) and wreath products (@def:sdp-wreath, @eq:sdp-shuffle). On $A_n$ and $S_n$ you need that $A_n$ is simple for $n \ge 5$ (@thm:alt-an-simple), the classes of $A_n$ (@prop:alt-class-split), and the normal subgroups of $S_n$ (@cor:alt-normal-sn). The last points are solvable groups (@thm:solv-closure, @lem:solv-simple, @thm:solv-sn) and the fact that no group of composite order below 60 is simple (@prop:syl-not-simple). From A8 you need the rank of a permutation action (@def:indr-rank).
