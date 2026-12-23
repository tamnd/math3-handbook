---
title: "Lattices in Lie groups: first examples and Mahler's compactness criterion"
---

Draw a region of area $A$ in the plane. Then choose a lattice at random among all lattices whose cells have area $1$, and count its nonzero points in the region (@fig:mahl-opening). The mean of this number is exactly $A$, for each region. How can one choose a lattice at random, and why is there a uniform law at all?

::: figure fig:mahl-opening {fig=g12-mahl-opening width=1.0}
Three random lattices with cells of area $1$, and one region of area $5$. The large dots are the nonzero lattice points in the region. Their mean number over all lattices is $5$.
:::

The lattices with cells of volume $1$ in $\mathbb{R}^n$ are the points of the space $X_n = SL(n, \mathbb{R})/SL(n, \mathbb{Z})$. A uniform law on $X_n$ is an invariant measure of total mass $1$. It exists because the discrete group $SL(n, \mathbb{Z})$ is large in $SL(n, \mathbb{R})$: it is a lattice in this Lie group. This chapter proves the theorem, and it uses the space $X_n$ to study short vectors, quadratic forms and approximation by fractions.

Section 12.1 makes the question precise. Section 12.2 defines a lattice in a Lie group. Sections 12.3 and 12.4 prove that $SL(2, \mathbb{Z})$ and $SL(n, \mathbb{Z})$ are lattices, by the reduction of bases. Section 12.5 finds the compact subsets of $X_n$, and Section 12.6 the mean number of points in a region. Section 12.7 constructs a lattice with a compact quotient. In Section 12.8 the orbits of a flow on $X_2$ measure how well a real number is approximated by fractions. Section 12.9 has the algorithms.

## Goals

After this chapter you can:

- decide in simple cases whether a discrete subgroup is a lattice, and compute its covolume;
- reduce a basis of a plane lattice and find its point in the modular domain;
- prove that $SL(n, \mathbb{Z})$ is a lattice in $SL(n, \mathbb{R})$ by a Siegel set;
- use Mahler's criterion to show that a set of lattices has a compact closure;
- compute mean values over random lattices with Siegel's formula;
- translate a question on approximation by fractions into a question on an orbit in $X_2$.

## Prerequisites

From Chapter 2: discrete subgroups of $\mathbb{R}^n$. From Chapter 3: quotients $G/H$ and orbits. From Chapter 5: Haar measure, the modular function and invariant measures on quotients. From A4: subgroups of $\mathbb{Z}^n$. From N6: the theorem of Tonelli and the change of variables. No result of Chapters 8 to 11 is needed.
