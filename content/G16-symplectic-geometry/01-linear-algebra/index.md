---
title: Symplectic linear algebra
---

A linear map of $\mathbb{R}^4$ can turn the unit ball into a long thin ellipsoid. Suppose that the map comes from mechanics, so that it keeps the form $\omega_0 = dq_1 \wedge dp_1 + dq_2 \wedge dp_2$. Then the ellipsoid still throws a shadow of area at least $\pi$ on the plane of $q_1$ and $p_1$. A map that keeps only the volume can make this shadow as small as we like. @fig:slin-shadows shows two maps of the first sort and one of the second. The difference between them is the subject of this chapter.

::: figure fig:slin-shadows {fig=g16-slin-shadows width=0.95}
Shadows on the plane of $q_1$ and $p_1$ of three images of the unit ball of $\mathbb{R}^4$. The dashed circle is the shadow of the ball before the map. (a) The map $\operatorname{diag}(\frac13, 3, \frac13, 3)$ of the coordinates $(q_1, p_1, q_2, p_2)$ keeps the form, and the shadow has the area $\pi$. (b) The map $\operatorname{diag}(\frac13, \frac13, 3, 3)$ keeps the volume but not the form, and the area is $\pi/9$. (c) The map $q_1' = q_1 + p_2$, $q_2' = q_2 + p_1$ keeps the form, and the area is $\pi\sqrt2$.
:::

Sections 1.2 to 1.6 study the vector spaces with such a form, their subspaces, their maps and the complex structures that fit them. The spaces of these objects have a shape, and two of them carry an integer for each loop, the Maslov index. Sections 1.7 to 1.9 come back to the ball. They bring each ellipsoid to a normal form, prove that a symplectic linear map cannot squeeze a ball into a thinner cylinder, and show that this property recovers the form up to its sign. Chapters 10 and 11 prove the same facts for maps that are not linear, and there this chapter is the first step of the proofs.

## Goals

After this chapter you can:

- find the symplectic complement of a subspace, and say if the subspace is isotropic, coisotropic, Lagrangian or symplectic;
- test if a matrix is symplectic, and group its eigenvalues;
- pass between compatible complex structures, symmetric matrices of norm less than $1$ and inner products;
- write a symplectic matrix as a unitary matrix times a positive one;
- compute the Maslov index of a loop of matrices or of Lagrangian subspaces;
- bring a positive definite quadratic form to its normal form, and read off the areas $\pi r_j^2$;
- bound the shadow of a ball from below, and compute the linear width of an ellipsoid.

## Prerequisites

From A2: alternating forms and symplectic bases (@thm:form-symplectic-basis), and the square root and the polar form of a matrix (@thm:spec-square-root, @thm:spec-polar). From C8: linear canonical maps (@prop:cano-linear). From G4: Sard's theorem (@thm:pou-sard), closed subgroups and homogeneous spaces (@thm:lgp-closed-subgroup, @thm:lgp-homogeneous). From G5: the fundamental group of the circle (@thm:fgrp-circle).

The coordinates of $\mathbb{R}^{2n}$ are $(q_1, \dots, q_n, p_1, \dots, p_n)$ unless the text gives another order. We write $\langle v, w \rangle$ for the usual inner product and $|v|$ for the length. The ball $B^{2n}(r)$ and the cylinder $Z(R) = \{ q_1^2 + p_1^2 < R^2 \}$ are open sets.
