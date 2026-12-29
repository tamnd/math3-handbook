---
title: Notes
---

## History

E. Szpilrajn proved in 1930 that each partial order extends to a total order [@szpilrajn1930]. S. S. Kislitsyn stated the $1/3$-$2/3$ conjecture in 1968. In 1976 M. L. Fredman published "How good is the information theory bound in sorting?" [@fredman1976]. The preprint [@aireschanpakpanova2026, Section 1] says that Kislitsyn and Fredman proposed the conjecture independently. N. Linial proved the case of width $2$ in 1984, in a paper on merging [@linial1984].

J. Kahn and M. Saks proved the constant $3/11$ for all posets in 1984 [@kahnsaks1984]. J. Kahn and N. Linial gave an easier proof of the weaker constant $1/(2e)$ with the Brunn-Minkowski inequality in 1991 [@kahnlinial1991]. They stated one step for pairs with equal average positions. The preprint [@aireschanpakpanova2026, Lemma 2.1] notes that their proof covers the general case, and @exr:lnx-centroid proves this case. The survey [@chanpak2025, Section 13] tells more on the known bounds. G. Brightwell, S. Felsner and W. T. Trotter raised the constant to $(5 - \sqrt{5})/10$ in 1995 [@brightwellfelsnertrotter1995]. G. Brightwell proved the conjecture for semiorders in 1989 [@brightwell1989]. G. Brightwell and P. Winkler proved in 1991 that counting linear extensions is #P-complete [@brightwellwinkler1991]. The inequality of B. Grünbaum on convex bodies is from 1960 [@grunbaum1960].

## Where it goes

Chapter 3 asks how many linear extensions are needed to fix a poset, and this number is the dimension. Chapter 5 studies the lattice $J(P)$ of the down-sets, the sets that index the table of @alg:lnx-count. Chapter 6 explains the values of $\Omega(P, m)$ at negative $m$ by reciprocity, with the Möbius function. Outside this volume, the planned volume D20, Linear Extensions and Order Dimension, goes on from this chapter. It treats the complexity of counting, random generation and sorting under partial information.

## Other books

[@stanley2012, Chapter 3] treats posets, the lattice of down-sets and the order polynomial.

Mathlib has the theorem `extend_partialOrder`, the type `LinearExtension` and the map `toLinearExtension` [@mathlib2026]. @exr:lnx-lean-extension uses the first of them.
