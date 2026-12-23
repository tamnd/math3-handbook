---
title: Maximal tori and the Weyl group
---

Move the five coordinates of a vector in $\mathbb{R}^5$ one place on, and put the last one first. This map $Q$ keeps all lengths, and its determinant is $1$. So it is a rotation. But what does it turn, and by which angles? A computer can apply $Q$ in one step, and still the matrix does not show the answer. @fig:mtor-opening does: $\mathbb{R}^5$ is the sum of a line that $Q$ fixes and of two perpendicular planes. In the first plane $Q$ turns by $72^\circ$, and in the second one by $144^\circ$.

::: figure fig:mtor-opening {fig=g12-mtor-opening width=1.0}
The cyclic shift $Q$ of the coordinates of $\mathbb{R}^5$. The unit vectors $\mathbf{e}_0, \dots, \mathbf{e}_4$ are projected to the two planes that $Q$ keeps, and each arrow goes from $\mathbf{e}_j$ to $Q\mathbf{e}_j = \mathbf{e}_{j+1}$. Left: a turn by $72^\circ$. Right: a turn by $144^\circ$.
:::

Each rotation of $\mathbb{R}^5$ has such a form. So two angles are enough to describe it, up to the choice of axes. The rotations with fixed planes form a torus $T$ of dimension $2$ inside the group $SO(5)$ of dimension $10$. Each element of $SO(5)$ is conjugate to an element of $T$. And two elements of $T$ are conjugate exactly if a finite group of eight symmetries takes one to the other.

This chapter proves the same for all compact connected groups. Section 8.2 defines maximal tori, and Section 8.3 the finite group $W$ that acts on such a torus. Section 8.4 shows that the conjugates of one maximal torus fill the group. The proof counts how often a map covers $G$. Then we find the centralizers and the conjugacy classes. Sections 8.6 and 8.7 bring in the roots of A9, and they show that $W$ is the group that the reflections in the roots generate. Section 8.8 computes all of this for the classical groups, and Section 8.9 lets a computer find the torus.

The next chapters rest on this one. Chapter 9 writes the integral over $G$ as an integral over $T$, and finds from it all irreducible characters.

## Goals

After this chapter you can:

- find the planes and the angles of a rotation;
- decide if an element of a torus generates a dense subgroup;
- compute the Weyl group of a maximal torus, for the classical groups by hand;
- say when two elements of a compact connected group are conjugate;
- read the roots, the coroots and the center of a compact group from its torus;
- find a maximal torus and the roots with a computer.

## Prerequisites

Chapters 1 to 6. From G4 Chapter 10: the degree of a map. From A2 Chapter 9: normal operators. From A9 Chapters 6 to 8: roots, root systems and their Weyl groups.
