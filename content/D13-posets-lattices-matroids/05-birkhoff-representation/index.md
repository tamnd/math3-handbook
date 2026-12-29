---
title: "Birkhoff's representation theorem for finite distributive lattices"
---

The divisors of a number, the subsets of a set and the down-sets of a poset all form distributive lattices. This chapter proves that the last example contains all the others. Each finite distributive lattice $L$ is the lattice of the down-sets of one finite poset, and this poset is the set of the join-irreducible elements of $L$. So a question on a distributive lattice becomes a question on a smaller poset, as in @fig:brk-irreducible. We use this to find the maps between such lattices, their dimension and their chains. Then we prove that three families from earlier chapters are distributive lattices: the stable matchings, the maximum antichains and the partitions in a box. The chapter ends with the number of down-sets of the lattice of subsets of an $n$-set, which is known only for $n \le 9$.

::: figure fig:brk-irreducible {fig=d13-brk-irreducible width=0.75}
Left: a poset $Z$ with four elements $a$, $b$, $c$, $d$ and the relations $a < b$, $c < b$ and $c < d$. Right: the eight down-sets of $Z$, ordered by inclusion, with $\varnothing$ at the bottom. The four marked down-sets are the join-irreducible elements. They are $\{a\}$, $\{c\}$, $\{a, b, c\}$ and $\{c, d\}$, and with the order of inclusion they form a copy of $Z$.
:::

## Goals

After this chapter you can:

- list the down-sets of a small poset $P$, draw the lattice $J(P)$, and find its maximal chains and its join-irreducible elements;
- find the poset of the join-irreducible elements of a finite distributive lattice $L$, and prove that $L$ is isomorphic to the lattice of its down-sets;
- turn an order-preserving map between posets into a homomorphism between their lattices of down-sets, in the other direction, and tell which properties change places;
- prove that $J(P)$ has dimension $w(P)$, and use this to decide which lattices fit in a product of few chains;
- compute the zeta polynomial of a finite poset, its values at $2$, $1$, $0$ and $-1$, and the relation with the order polynomial;
- prove that the stable matchings of a matching problem form a distributive lattice, and find the join-irreducible elements of a small one;
- bound the number of down-sets of a poset by its width and its height.

## Prerequisites

You need [[lattice-order|lattices]] (@def:mob-lattice), [[poset-chain|chains]] and their lengths (@def:mob-chain), [[graded-poset|graded posets]] (@def:mob-graded) from D2 Chapter 9. From the same chapter you need multichains and the powers of the [[zeta-function-poset|zeta function]] (@prop:mob-zeta-powers), and the [[mobius-function-poset|Möbius function]] with Hall's theorem (@thm:mob-hall). @sec:brk-three uses the partitions in a box of D2 Chapter 4 (@thm:qan-partitions-in-box) and the [[stable-matching|stable matchings]] of D1 Chapter 12 (@def:stable-matching, @thm:gale-shapley).

From this volume you need the width and Dilworth's theorem (@def:dlw-width, @thm:dlw-dilworth) and the [[lattice-of-maximum-antichains|lattice of maximum antichains]] (@thm:dlw-maximum-antichains) from Chapter 1. From Chapter 2 you need [[linear-extension|linear extensions]] (@def:lnx-extension), down-sets (@sec:lnx-counting) and the [[order-polynomial|order polynomial]] (@def:lnx-order-polynomial). From Chapter 4 you need [[distributive-lattice|distributive lattices]] (@def:dml-distributive), [[sublattice|sublattices]] and [[lattice-homomorphism|lattice homomorphisms]] (@def:dml-sublattice, @def:dml-homomorphism), and [[join-irreducible-element|join-irreducible elements]] (@def:dml-join-irreducible, @prop:dml-irreducible-join). Only @sec:brk-dimension uses Chapter 3, for the dimension of a poset (@def:odm-dimension).
