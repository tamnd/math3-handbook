---
title: Group cohomology and Galois cohomology
---

Four groups of order $8$ have a normal cyclic subgroup of order $4$ with a quotient of order $2$: $C_8$, $C_4 \times C_2$, the dihedral group $D_4$ and the quaternion group $Q_8$. @fig:grco-opening shows them. In the first two groups the subgroup is central, so the action of the quotient on it is trivial. In the last two the quotient acts by inversion. So the action splits the list into two pairs. Is the list complete? And what separates the two groups of a pair, which have the same subgroup, the same quotient and the same action?

::: figure fig:grco-opening {fig=a10-grco-opening width=0.95}
Four groups over one kernel. In each group the ring on the left is the subgroup $\langle x \rangle$ of order $4$, and the ring on the right is its other coset. The arrow leads from an element $u$ of the coset to its square $u^2$. The square lies in the subgroup, and it separates the two groups in each row.
:::

The answer is one element of a group of order $2$. That group is the second cohomology group of the quotient with values in the subgroup. The cohomology of a group $G$ consists of the derived functors of $A \mapsto A^G$, the functor that takes the fixed elements. Its first group counts complements, and its second group counts extensions. We compute it for cyclic and for free groups, compare a group with its subgroups, and multiply classes. The last two sections apply all of this to Galois groups. There the first group explains Hilbert's Theorem 90, and the second one is the Brauer group of a field.

## Goals

After this chapter you can:

- define $H^n(G, A)$ and $H_n(G, A)$, and compute them with the bar resolution;
- find the cohomology of cyclic groups and of free groups with every module;
- describe complements by crossed homomorphisms, and extensions with abelian kernel by factor sets;
- use restriction, corestriction and Shapiro's lemma, and pass to Sylow subgroups;
- multiply cohomology classes, and pass to a limit of finite groups;
- prove Hilbert's Theorem 90 in the form of Noether, and describe the algebras that a Galois extension splits.

## Prerequisites

You need [[derived-functor|derived functors]] and dimension shifting from Chapter 4, and from Chapter 5 that Ext and Tor can be computed with a resolution of either variable. From A3 we use semidirect products and complements (@def:sdp-semidirect, @def:sdp-complement), free groups (@def:pres-free-group) and the Sylow theorems. The two link sections at the end recall Galois extensions from A5. @sec:grco-brauer also uses the central simple algebras of A6, Chapter 13.
