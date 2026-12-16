---
title: Summary
---

- An isometry of the plane keeps distances (@def:ipl-isometry). It maps lines into lines (@lem:ipl-lines-to-lines), and it is fixed by the images of three points that are not on one line (@thm:ipl-three-point).
- The reflection in a line swaps the two sides of the line (@def:ipl-reflection). Each isometry is a product of at most three reflections, so it is a bijection (@thm:ipl-three-reflections), and two triangles with equal sides differ by exactly one isometry (@cor:ipl-triangles).
- Each isometry is a map $x \mapsto Ax + b$ with $A$ in the orthogonal group $O(2)$ (@thm:ipl-affine, @def:ipl-orthogonal-group). The elements of $O(2)$ are the rotation matrices $R_\theta$ and the reflection matrices $S_\varphi$ (@prop:ipl-o2). The Euclidean group $E(2)$ is the semidirect product $\mathbb{R}^2 \rtimes O(2)$ (@def:ipl-euclidean-group, @prop:ipl-semidirect).
- An isometry is direct when $\det A = 1$ and opposite when $\det A = -1$ (@def:ipl-direct). A product of an even number of reflections is direct, and of an odd number opposite (@cor:ipl-orientation).
- Two reflections give a translation or a rotation (@prop:ipl-two-reflections). Each isometry is the identity, a translation, a rotation, a reflection or a glide reflection (@def:ipl-glide, @thm:ipl-chasles).
- Two rotations give a rotation or a translation (@prop:ipl-rotation-product). Conjugation moves the centre, the mirror or the vector by the conjugating map (@prop:ipl-conjugation). A finite group of isometries is cyclic or dihedral and fixes a point (@thm:ipl-leonardo).
- A similarity multiplies all distances by a ratio $k$, and it is a map $x \mapsto kAx + b$ (@def:ipl-similarity, @prop:ipl-similarity-form). For $k \ne 1$ it has a unique centre (@thm:ipl-similarity-fixed-point). In complex numbers the direct similarities are $z \mapsto az + b$ and the opposite ones are $z \mapsto a\overline{z} + b$ (@prop:ipl-complex-form).
- With exact rational data a program finds the type of an isometry (@alg:ipl-classify) and a shortest list of reflections for it (@alg:ipl-decompose).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\tau_{\mathbf{v}}$ | the translation by the vector $\mathbf{v}$ | @sec:ipl-isometries |
| $\rho_{P, \theta}$ | the rotation about the point $P$ by the angle $\theta$ | @sec:ipl-isometries |
| $\sigma_\ell$ | the reflection in the line $\ell$ | @sec:ipl-reflections |
| $O(2)$ | the orthogonal group of $2 \times 2$ matrices | @sec:ipl-affine |
| $SO(2)$ | the special orthogonal group of $2 \times 2$ matrices | @sec:ipl-affine |
| $E(2)$ | the Euclidean group of the plane | @sec:ipl-affine |
| $\delta_{C, k}$ | the dilation with centre $C$ and factor $k$ | @sec:ipl-similarities |
