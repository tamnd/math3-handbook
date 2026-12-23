---
title: "Hyperbolic groups"
---

Draw a large triangle in the plane. Its middle is far from all three sides. In a tree this is impossible: each side of a triangle runs inside the two other sides. The hyperbolic plane behaves almost like a tree. However large a triangle is, each side stays within the distance $0.8814$ of the two others (@fig:hypg-opening).

::: figure fig:hypg-opening {fig=g17-hypg-opening width=1.0}
A triangle in the plane, in a tree and in the disc model of the hyperbolic plane. The coloured region is the neighbourhood of two sides, with the radius $1$ in (a) and $0.8814$ in (c). In (b) the third side lies inside the two others.
:::

Gromov took this property of triangles as a definition. It makes sense for each geodesic space, so also for the Cayley graph of a group. This chapter shows how much of the group it controls: its presentations, its word problem, its subgroups and its shape at infinity.

## Goals

After this chapter you can:

- decide for examples whether a space or a group is hyperbolic, and compute a constant;
- prove that a quasi-geodesic in a hyperbolic space stays near a geodesic, and use it to compare spaces;
- solve the word problem in a hyperbolic group by Dehn's algorithm;
- show that a group is not hyperbolic, by a subgroup that it contains;
- find free subgroups by the ping-pong lemma;
- describe the boundary of a hyperbolic group, and use it to tell groups apart.

## Prerequisites

From Chapter 1 you need geodesic spaces (@def:wmet-geodesic-space), Cayley graphs, and the area of a word and Dehn functions (@def:wmet-area, @def:wmet-dehn-function). From Chapter 2 you need quasi-isometries (@def:qiso-quasi-isometry), the Švarc-Milnor lemma (@thm:qiso-svarc-milnor), the hyperbolic plane with its distance (@prop:qiso-hyperbolic) and the octagon tiling (@thm:qiso-octagon). Section 4.7 uses compact and metrizable spaces, and Section 4.8 simplicial complexes (@def:shom-simplicial-complex).

All spaces are not empty. For points $x, y$ of a geodesic space, $[x, y]$ is a geodesic from $x$ to $y$, and also its image. There can be more than one, and a statement about $[x, y]$ holds for each of them. For elements of a group $[a, b]$ is the commutator. In a group with a finite set $S$ of generators $|g|$ is the word length, $B(r)$ is the ball of radius $r$ around $1$, and $\ell(w)$ is the number of letters of a word $w$. The distance of a point $p$ from a set $A$ is $d(p, A) = \inf_{a \in A} d(p, a)$. The letter $\delta$ is always the constant of a hyperbolic space, so we write "the Dehn function" in words.
