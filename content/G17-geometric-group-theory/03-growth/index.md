---
title: "Growth and Gromov's polynomial growth theorem"
---

Count the elements of a group that you can reach with at most $n$ steps. For $\mathbb{Z}^2$ this number grows like $n^2$, for a free group like $3^n$. These numbers seem to say little about the group: they do not even name a product. But Gromov proved in 1981 that they can decide its structure. If the number is at most $Cn^d$, then the group has a nilpotent subgroup of finite index. This theorem is the milestone of this book, and Sections 3.2 to 3.8 prove it.

::: figure fig:grow-opening {fig=g17-grow-opening width=1.0}
The size $b(n)$ of the ball of radius $n$ in five groups, with logarithmic scales on both axes. Each dot is a computed value. A power $n^d$ is a line with the slope $d$ in such a picture, and the two dashed lines have the slopes $2$ and $4$. Section 3.9 is about the group $\mathfrak{G}$.
:::

The proof is a path through several parts of mathematics. It uses analysis on the group, matrices near $1$, and integer matrices. Each part is a tool of its own, and we use them again in later chapters.

## Goals

After this chapter you can:

- compute the first values of a growth function, and find its type for many groups;
- prove that nilpotent groups have polynomial growth, and that other solvable groups have exponential growth;
- construct a harmonic function on a group, and bound the dimension of a space of harmonic functions;
- prove Gromov's theorem, and say where each hypothesis is used;
- compute in Grigorchuk's group, whose growth lies between the powers and the exponential functions.

## Prerequisites

From Chapter 1 you need word metrics (@def:wmet-word-metric), subgroups of finite index (@thm:wmet-finite-index) and the Heisenberg group (@def:wmet-heisenberg), and from Chapter 2 quasi-isometries (@prop:qiso-first). From A3 you need solvable and nilpotent groups (@thm:solv-closure, @def:solv-lower-central) and finitely generated abelian groups (@thm:fab-structure). Section 3.5 uses self-adjoint operators from N7 (@thm:sptr-self-adjoint, @prop:gelf-square-root).

In this chapter $G$ is a group with a finite generating set $S$, and $S$ is symmetric: if $s \in S$, then $s^{-1} \in S$. The ball $B(n)$ has $b(n)$ elements. The edges of the Cayley graph go from $x$ to $xs$, and $G$ acts from the left. A generating set $T$ that is not symmetric gives the same lengths as $T \cup T^{-1}$, so this is no restriction.
