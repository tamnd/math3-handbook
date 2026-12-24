---
title: "Cube complexes and right-angled Artin groups"
---

Draw a graph with a letter at each vertex, and let two letters commute exactly if an edge joins them. This gives a group. It also gives a space: one circle for each letter, and one torus for each edge (@fig:spcc-opening).

::: figure fig:spcc-opening {fig=g17-spcc-opening width=1.0}
(a) A graph with four vertices in a line. (b) The three squares of its complex. Sides with the same letter are glued along the arrows, so each square becomes a torus. The coloured lines join midpoints of opposite sides. (c) A scheme of the result: neighbouring tori share a circle.
:::

The space is made of cubes, and it is nonpositively curved. Its geometry solves the word problem of the group and shows that finite quotients separate its elements. The surprise is how many other groups are subgroups of such a group. Fundamental groups of many cube complexes are. By a theorem of Agol the group of each closed hyperbolic $3$-manifold has a subgroup of finite index that is one too.

## Goals

After this chapter you can:

- test with a combinatorial condition whether a cube complex is nonpositively curved;
- find the hyperplanes of a cube complex and use them to test edge paths;
- decide whether two words are equal in a right-angled Artin group;
- decide whether a complex of squares is special, and map its group into a right-angled Artin group;
- complete a finite complex to a finite cover, and use it to separate an element from a subgroup;
- follow the chain of theorems from cube complexes to $3$-manifolds.

## Prerequisites

From Chapter 9 you need complexes of polygons and their links (@def:catz-link), nonpositive curvature (@def:catz-nonpositive), the theorem of Cartan and Hadamard (@thm:catz-cartan-hadamard) and the flat torus theorem (@thm:catz-flat-torus). From Chapter 1 you need the Cayley complex (@thm:wmet-cayley-complex) and residually finite groups (@def:wmet-residually-finite). We use presentations (@thm:pres-dyck), covering spaces (@thm:covr-classification) and the fundamental group of a complex of cells (@prop:cw-presentation).

Groups act from the left if we do not say otherwise, and $[x, y] = xyx^{-1}y^{-1}$. An edge path is a sequence of oriented edges in which each one starts where the one before it ends. Its length is the number of its edges. The reverse of an oriented edge $e$ is $\bar e$. In the Cayley graph the path from $g$ with the word $w$ ends at $gw$.
