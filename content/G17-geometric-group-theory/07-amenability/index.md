---
title: "Amenable groups"
---

Take a square of $100$ points in the plane lattice. Only $40$ edges lead out of it, and for larger squares the boundary becomes small beside the area. Now take a finite piece of the tree of $F_2$. However we choose it, more than two edges for each point lead out of it (@fig:amen-opening).

::: figure fig:amen-opening {fig=g17-amen-opening width=1.0}
Left: a square of $25$ points in $\mathbb{Z}^2$, and the $20$ edges that leave it. Right: the ball of radius $2$ in the tree of $F_2$ with $17$ points, and the $36$ edges that leave it.
:::

A group whose Cayley graph has finite sets with a relatively small boundary is called *amenable*. We will prove that the group then has an invariant measure for all its subsets, and that otherwise it has a paradox of the kind of Banach and Tarski. The same line between two classes appears in the norm of an operator and in the return chances of a random walk.

## Goals

After this chapter you can:

- find finite sets with a small boundary in lattices, in the lamplighter group and in the Heisenberg group;
- pass from finite sets to an invariant measure and back;
- construct a paradoxical decomposition from a map that takes each value twice;
- decide whether a group is amenable from its subgroups, quotients and extensions;
- compare the isoperimetric constant with the norm of the averaging operator and with return chances.

## Prerequisites

You need Cayley graphs and the word metric (@def:wmet-word-metric), the examples of @sec:wmet-gallery, quasi-isometries (@def:qiso-quasi-isometry) and growth (@def:grow-exponential). From analysis you need compact products (@thm:tych-tychonoff), the separation of convex sets (@cor:hahn-closed-convex) and self-adjoint operators (@thm:sptr-self-adjoint).

As in the chapters before, a group acts on its Cayley graph from the left, and the edges go from $x$ to $xs$. The length of $x$ is $|x|$, and $B(n)$ is the ball of radius $n$ around $1$. The free group $F_2$ has the basis $a, b$, and $F$ without an index is a finite set.
