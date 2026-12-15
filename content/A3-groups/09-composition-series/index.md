---
title: Composition series and the Jordan-Hölder theorem
---

The subgroups of $\mathbb{Z}/60$ form a lattice, one subgroup for each divisor of 60, and @fig:jh-opening draws it. Walk down from the top to $\{0\}$, and at each step go to a subgroup of prime index. One walk divides the order by $2, 2, 3, 5$, and another divides it by $5, 3, 2, 2$. Each step has a quotient of prime order, and every walk meets the same four quotients $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/5$, in some order.

::: figure fig:jh-opening {fig=a3-jh-opening width=0.9}
The lattice of the subgroups of $\mathbb{Z}/60$, labelled by their orders, with a line for each step of prime index. Two composition series are drawn thick, with the factors $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/5$ on the right and $\mathbb{Z}/5, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$ on the left.
:::

This chapter does the same for every finite group. A composition series cuts a group into simple pieces, its composition factors, as a number is cut into primes. The Jordan-Hölder theorem says that the pieces do not depend on the cuts. We prove it twice, first by induction on the order and then with the Zassenhaus lemma and Schreier's refinement theorem, which work in every group. Then we find the pieces of the groups of the earlier chapters, and we see that the finite simple groups are the pieces of all finite groups.

## Goals

After this chapter you can:

- decide whether a chain of subgroups is a subnormal series or a composition series, and find its factors;
- find a composition series of a finite group from its maximal normal subgroups, by hand or with a program;
- state and prove the Jordan-Hölder theorem, and use it to show that two groups are not isomorphic;
- prove the Zassenhaus lemma and the Schreier refinement theorem, and carry out Schreier's construction for two series;
- find the composition factors of cyclic, dihedral, symmetric and alternating groups, of $p$-groups and of direct products;
- explain why the finite simple groups are the building blocks of all finite groups.

## Prerequisites

From F1 you need unique factorization into primes (@thm:fundamental-theorem-arithmetic). From Chapters 2 to 6 you need Lagrange's theorem (@thm:cos-lagrange), the second and third isomorphism theorems (@thm:hom-second-isomorphism, @thm:hom-third-isomorphism) and the correspondence theorem (@thm:hom-correspondence). You also need [[simple-group|simple groups]] (@def:alt-simple-group), the simplicity of $A_n$ for $n \geq 5$ (@thm:alt-an-simple) and the center of a $p$-group (@prop:act-p-group-center).
