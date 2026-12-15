---
title: Solvable and nilpotent groups
---

Peel the group $S_4$ like an onion. Its commutator subgroup is $A_4$, the commutator subgroup of $A_4$ is the Klein group $V$, and $V$ is abelian. At each step the layer that comes off is an abelian group: $\mathbb{Z}/2$, then $\mathbb{Z}/3$, then $V$. @fig:solv-opening draws the layers with the 24 elements of $S_4$ as dots.

::: figure fig:solv-opening {fig=a3-solv-opening width=0.85}
The group $S_4$ in layers. The centre is the identity, the inner disc is $V$, the middle disc is $A_4$ and the outer disc is $S_4$. The dots count the elements of each ring: 1, 3, 8 and 12. Each ring is the difference between two terms of the derived series, and the quotients on the right are abelian.
:::

A group that can be peeled down to the identity in this way is solvable, and the peeling stops early for $S_5$. This chapter studies the solvable groups, the closely related nilpotent groups, and the reason for the name: Galois showed that an equation is solvable by radicals exactly when its group is solvable. We compute the layers of permutation groups by program, from $S_4$ to the Rubik cube, and we find that the finite nilpotent groups are exactly the direct products of groups of prime power order.

## Goals

After this chapter you can:

- decide whether a group is solvable, from a series with abelian factors or from its derived series;
- compute the derived series of a permutation group by hand and with a program;
- prove that subgroups, quotients and extensions of solvable groups are solvable, and that groups of order $pq$ and $p^2 q$ are solvable;
- explain why $S_5$ is not solvable and what this means for the quintic;
- find the lower and the upper central series of a group and its nilpotency class;
- prove that finite $p$-groups are nilpotent, and that a finite group is nilpotent exactly when it is the product of its Sylow subgroups;
- state Burnside's theorem and the Feit-Thompson theorem and use them to show that a group is solvable.

## Prerequisites

From Chapter 3 you need [[commutator|commutators]] and the [[commutator-subgroup|commutator subgroup]] (@def:hom-commutator-subgroup, @prop:hom-abelianization), the isomorphism theorems (@thm:hom-first-isomorphism, @thm:hom-third-isomorphism) and the [[center-of-group|center]]. From Chapters 4 and 5 you need the center of a $p$-group (@prop:act-p-group-center), [[normalizer|normalizers]] and the Sylow theorems (@thm:syl-third, @prop:syl-normalizer-self). From Chapter 6 you need the simplicity of $A_n$ (@thm:alt-an-simple) and the Schreier-Sims algorithm (@alg:alt-schreier-sims). From Chapter 9 you need subnormal series and composition factors (@def:jh-composition-series, @thm:jh-jordan-holder).
