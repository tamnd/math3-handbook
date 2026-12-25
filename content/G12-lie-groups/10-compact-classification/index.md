---
title: The classification of compact Lie groups
---

Take the pairs of unit quaternions, so the group $SU(2) \times SU(2)$. Its center has only four elements, $(\pm1, \pm1)$, and these four form a group with five subgroups. If we divide by one of the five, we get a compact connected group. All five results have the same Lie algebra, and it has the dimension $6$. So how many different groups are there? @fig:ccls-opening shows the answer: there are four, because two of the five are mirror images of each other.

::: figure fig:ccls-opening {fig=g12-ccls-opening width=1.0}
The five subgroups of the center of $SU(2) \times SU(2)$ and the quotients by them. Filled points are the elements of the subgroup. The second and the third quotient are isomorphic, by the swap of the two factors. So the Lie algebra of $SU(2) \times SU(2)$ belongs to four compact connected groups.
:::

Two of the four are $SO(4)$ and $SO(3) \times SU(2)$. Both have the fundamental group $\mathbb{Z}/2$ and a center of order $2$, but they are not isomorphic. So the Lie algebra, the center and the fundamental group together do not determine the group. What does?

The answer of this chapter is a small piece of data in a lattice. A maximal torus $T$ has a lattice of characters and a lattice of closed one-parameter subgroups. In the first one lie the roots, in the second one the coroots. These two lattices with their finite sets are the root datum of $G$. We prove that the root datum determines a compact connected group, and that each root datum occurs. For four of the exceptional types, the second part rests on a theorem of Serre that A9 states without proof. So a list of diagrams and lattices describes all compact connected groups.

Section 10.2 shows that a compact connected group is a torus times simple parts, divided by a finite group. Section 10.3 reads the fundamental group and the center from the lattices. Section 10.4 constructs a compact form for each semisimple complex Lie algebra. Sections 10.5 and 10.6 define the root datum and prove the classification. Section 10.7 gives the table of the simple groups. Section 10.8 constructs one exceptional group by hand: $G_2$ is the group of symmetries of the octonions, which are $\mathbb{R}^8$ with a multiplication. In Section 10.9 a computer finds the invariants of a group from its integers.

Chapter 11 uses the compact form of Section 10.4 to study the groups that are not compact.

## Goals

After this chapter you can:

- write a compact connected group as a torus times a simply connected group, divided by a finite group;
- compute the fundamental group and the center from roots and coroots;
- list all compact connected groups with a given Lie algebra;
- find the compact form of a semisimple complex Lie algebra;
- decide with root data if two groups are isomorphic, and find the dual of a root datum;
- multiply octonions, and explain why their symmetry group has the dimension $14$.

## Prerequisites

Chapters 1 to 6, 8 and 9. From A9 Chapter 4: the Killing form. From A9 Chapters 6 to 9: roots, root systems, Weyl groups and Dynkin diagrams. From A9 Chapter 11: the weight lattice. From G5 Chapter 4: covering spaces. From A4 Chapter 9: the Smith normal form.
