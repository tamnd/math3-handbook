---
title: Isometries of space and the finite rotation groups
---

Five solids have regular polygons of one kind as faces, with the same number of faces at each corner. @fig:isp-opening shows them. Each one can be turned in many ways so that it looks the same as before, and these turns form a group. The groups of the five solids are the main examples of this chapter.

::: figure fig:isp-opening {fig=g2-isp-opening width=1}
The five regular polyhedra, drawn from the coordinates of @sec:isp-platonic, with the hidden edges dashed. Under each name is its Schläfli symbol $\{p, q\}$: the faces are regular $p$-gons, and $q$ of them meet at each vertex.
:::

We start with all the isometries of space. Each one is an orthogonal matrix followed by a translation, and there are seven kinds. The rotations about a fixed point are the orthogonal matrices with determinant $1$, and Euler's theorem says that each of them turns space about an axis. Then we find the regular polyhedra and their rotation groups, which are $A_4$, $S_4$ and $A_5$. At the end we prove that each finite group of rotations is cyclic, dihedral, or one of these three.

## Goals

After this chapter you can:

- write an isometry of space as $x \mapsto Ax + b$, find its kind, and write it as a product of reflections;
- find the axis and the angle of a rotation matrix, and build the matrix from them with Rodrigues's formula;
- prove that there are exactly five regular polyhedra, and give coordinates for each;
- identify the rotation groups of the solids with $A_4$, $S_4$ and $A_5$, and list their conjugacy classes;
- prove that each finite group of rotations is cyclic, dihedral, tetrahedral, octahedral or icosahedral;
- describe the finite groups of isometries that contain reflections;
- generate a finite rotation group by computer from a few generators.

## Prerequisites

From A1 you need [[orthogonal-matrix|orthogonal matrices]] (@def:orthogonal-matrix), the [[determinant]], the [[cross-product]], [[eigenvalue|eigenvalues]] and the [[trace]] (@prop:similar-charpoly). A reflection in a plane through $0$ is a [[householder-reflection]] (@def:householder-reflection). From A3 you need [[group-action|group actions]], orbits and stabilizers (@thm:act-orbit-stabilizer), [[conjugacy-class|conjugacy classes]], and the groups $S_n$ and $A_n$, with the fact that $A_5$ is simple (@thm:alt-a5-simple). From Chapter 7 you need the isometries of the sphere (@thm:sph-isometries, @thm:sph-three-reflections) and Euler's formula $V - E + F = 2$ (@thm:sph-legendre-euler).
