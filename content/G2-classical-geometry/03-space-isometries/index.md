---
title: Isometries of space
---

A die can rest on a table in $24$ ways, one for each rotation that maps the cube to itself. The ball of a joystick turns about its centre, and each position is reached by a single turn about one axis. A screw goes into the wood with a turn and a push along the same line. This chapter finds all the motions of space that keep distances, and the finite groups that they form. @fig:isp-opening shows the five solids whose groups are the heart of the chapter.

::: figure fig:isp-opening {fig=g2-isp-opening width=1}
The five Platonic solids: the tetrahedron $\{3, 3\}$, the cube $\{4, 3\}$, the octahedron $\{3, 4\}$, the dodecahedron $\{5, 3\}$ and the icosahedron $\{3, 5\}$. Hidden edges are dashed.
:::

An isometry of space is a map $x \mapsto Ax + b$ with $A$ in $O(3)$, and it is a product of at most four reflections in planes. Euler's theorem says that each rotation about a point is a rotation about an axis, and with it we find all the types. There are rotations, translations and screw motions, and reflections, glide reflections and rotary reflections. Then we turn to the Platonic solids. Euler's formula $V - E + F = 2$ allows only five of them, and their rotation groups are $A_4$, $S_4$ and $A_5$. A count of the fixed points on the sphere shows that these three groups, the cyclic groups and the dihedral groups are all the finite groups of rotations. The chapter ends with a program that generates the groups exactly.

## Goals

After this chapter you can:

- write each isometry of space as a product of at most four reflections, and name its type;
- find the axis and the angle of a rotation matrix, and write the matrix of a rotation with a given axis and angle;
- list the five regular polyhedra with their Schläfli symbols and duals;
- find the rotation groups of the Platonic solids and identify them with $A_4$, $S_4$ and $A_5$;
- prove that each finite group of rotations of space is cyclic, dihedral, tetrahedral, octahedral or icosahedral;
- build the finite subgroups of $O(3)$ from those of $SO(3)$, and compute a group from its generators.

## Prerequisites

Chapter 2 is the model for this chapter, and we use its plane results, @prop:ipl-o2 and @thm:ipl-leonardo. From A1 you need [[orthogonal-matrix|orthogonal matrices]], the [[cross-product]], the [[trace]] and [[eigenvalue|eigenvalues]]. From A3 you need [[group-action|group actions]] with the orbit-stabilizer theorem, [[conjugacy-class|conjugacy classes]], the [[alternating-group|alternating groups]] and [[simple-group|simple groups]]. We use Euler's formula for polyhedra, which Chapter 7 proves with spherical areas.
