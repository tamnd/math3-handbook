---
title: Transfer and Burnside's normal p-complement theorem
---

Of the numbers from 2 to 1000, 831 are not prime. Only five of these are orders of simple groups: 60, 168, 360, 504 and 660. How can one know this without a list of all groups? The Sylow theorems remove most numbers, but some resist. An example is the order 90. A group of this order can have 6 Sylow 5-subgroups, 10 Sylow 3-subgroups and 45 Sylow 2-subgroups, as far as the Sylow theorems can tell. Still it is never simple, and @fig:tnsf-opening shows why.

::: figure fig:tnsf-opening {fig=a15-tnsf-opening width=0.95}
An element $x$ of order 2 acts on its group by $g \mapsto xg$, and it exchanges the elements in pairs. In a group of order 90 there are 45 pairs, and the sign of the permutation is $-1$. In a group of order 60 there are 30 pairs, and the sign is $+1$.
:::

A group of order 90 has a homomorphism onto a group of order 2. We find it because we can compute the sign of one permutation. For a prime $p > 2$ there is no such sign. What takes its place?

The answer is the transfer, a homomorphism from a group $G$ to the abelian group $H/H'$, for each subgroup $H$ of finite index. It exists in every group, but it can be trivial. The question of the chapter is when it is not. If $H$ is a Sylow $p$-subgroup, then a nontrivial transfer gives a normal subgroup of index $p$, and $G$ is not simple unless $|G| = p$.

Section 4.1 explains the case of order 90. Section 4.2 defines the transfer and shows how to compute it. In Section 4.3 the subgroup lies in the center, and the transfer is a power map. Section 4.4 contains the theorem of Burnside, the main result: if a Sylow $p$-subgroup lies in the center of its normalizer, then the elements of order prime to $p$ form a normal subgroup. Section 4.5 describes all groups with cyclic Sylow subgroups. Section 4.6 computes the transfer to an abelian Sylow subgroup completely. Section 4.7 goes through the orders below 1000. In Section 4.8 the transfer limits the central extensions of a group. Section 4.9 is about programs.

## Goals

After this chapter you can:

- compute the transfer of an element from the cycles that it has on the cosets of a subgroup;
- show that a group has a normal $p$-complement from the normalizer of a Sylow $p$-subgroup;
- describe the groups whose Sylow subgroups are all cyclic, and count the groups of a squarefree order;
- decide for many numbers that no simple group has this order;
- explain what the Schur multiplier of a perfect group is, and find it for $A_5$.

## Prerequisites

From A3 you need the action on cosets (@prop:act-coset-action), the sign of a permutation (@prop:alt-sign-hom), the derived subgroup (@prop:hom-abelianization) and the Sylow theorems (@thm:syl-second, @thm:syl-third). You also need the automorphisms of a cyclic group (@prop:hom-aut-cyclic), semidirect products (@def:sdp-semidirect, @prop:sdp-isomorphic-twists) and solvable groups (@thm:solv-closure). Smaller facts from A3 are Cauchy's theorem (@thm:act-cauchy), the groups of order $p^2$ (@cor:act-order-p-squared) and the structure of nilpotent groups (@thm:solv-finite-nilpotent). Section 4.7 uses the first tests for simple groups (@prop:syl-not-simple), and Sections 4.7 and 4.8 use the normal subgroups of $S_n$ (@cor:alt-normal-sn). Section 4.9 uses the algorithm of Schreier and Sims (@alg:alt-schreier-sims). Some solutions use @cor:solv-pq and @prop:solv-normalizers-grow. Section 4.8 uses free groups (@thm:pres-universal), and Section 4.3 uses their subgroups of finite index (@prop:pres-schreier-index). The order of $\mathrm{GL}_n(\mathbb{F}_q)$ (@prop:syl-gl-order) is used in Sections 4.4 and 4.8, and the simplicity of $A_n$ in Sections 4.7 and 4.8 (@thm:alt-an-simple). From A8 the sieve takes Burnside's theorem on two primes (@thm:bpq-burnside). From Chapter 1 you need regular actions (@def:prim-regular). Section 4.5 and Gauss's lemma need that the units modulo a prime form a cyclic group (@prop:fab-field-cyclic). Section 4.5 also uses the subgroups of a cyclic group (@thm:cos-cyclic-subgroups) and the units modulo a product (@cor:sdp-units-crt). Two remarks point to @thm:schz-abelian of Chapter 3 and to the homology of groups in A10 (@eq:grss-hopf). No proof uses them.
