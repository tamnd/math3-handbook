---
title: Summary
---

- An isometry of space is a map $x \mapsto Ax + b$ with $A$ in $O(3)$ (@def:isp-orthogonal, @prop:isp-affine). It is a product of at most four reflections in planes (@thm:isp-four-reflections).
- Each element of $SO(3)$ is a rotation about an axis (@thm:isp-euler, @def:isp-axis). Its angle comes from $\operatorname{tr} A = 1 + 2\cos\theta$ and its axis from $A - A^{\mathsf{T}}$ (@prop:isp-trace-angle). Rodrigues's formula gives the matrix from the axis and the angle (@thm:isp-rodrigues).
- Two reflections in planes give a rotation or a translation (@prop:isp-two-reflections). Each direct isometry is the identity, a translation, a rotation or a screw motion, and each opposite one is a reflection, a glide reflection or a rotary reflection (@def:isp-screw, @def:isp-rotary-reflection, @thm:isp-classification).
- A regular polyhedron $\{p, q\}$ satisfies $1/p + 1/q = 1/2 + 1/E$ (@def:isp-regular-polyhedron, @def:isp-schlafli, @prop:isp-schlafli-inequality). There are exactly five: $\{3, 3\}$, $\{4, 3\}$, $\{3, 4\}$, $\{5, 3\}$ and $\{3, 5\}$ (@thm:isp-five-solids). The dual of $\{p, q\}$ is $\{q, p\}$, with the same rotation group (@def:isp-dual, @prop:isp-dual-group).
- A rotation group that moves each directed edge to each other one has $2E$ elements (@prop:isp-order). The rotation groups of the solids are $\mathcal{T} \cong A_4$, $\mathcal{O} \cong S_4$ and $\mathcal{I} \cong A_5$, of orders $12$, $24$ and $60$ (@thm:isp-tetrahedral, @thm:isp-octahedral, @thm:isp-icosahedral).
- The poles of a finite group of rotations satisfy $2(1 - 1/N) = \sum (1 - 1/n_i)$ (@def:isp-pole, @prop:isp-pole-counting). So each finite subgroup of $SO(3)$ is $C_n$, $D_n$, $\mathcal{T}$, $\mathcal{O}$ or $\mathcal{I}$ (@thm:isp-finite-so3).
- A finite subgroup of $O(3)$ is a rotation group $H$, or $H \times \{\pm I\}$, or a mixed group $M(K, H)$ (@lem:isp-index-two, @thm:isp-finite-o3).
- Exact arithmetic in $\mathbb{Q}(\sqrt{5})$ finds the axis and the angle (@alg:isp-axis-angle) and generates the groups from their generators (@alg:isp-closure).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $O(3)$, $SO(3)$ | the orthogonal and special orthogonal groups of $3 \times 3$ matrices | @sec:isp-space |
| $E(3)$ | the group of the isometries of space | @sec:isp-space |
| $\sigma_\Pi$ | the reflection in the plane $\Pi$ | @sec:isp-space |
| $R_{\mathbf{u}, \theta}$ | the rotation by $\theta$ about the unit vector $\mathbf{u}$ | @sec:isp-space |
| $\left\{p, q\right\}$ | the Schläfli symbol of a regular polyhedron | @sec:isp-platonic |
| $\operatorname{Rot}(P)$ | the rotation group of the polyhedron $P$ | @sec:isp-solid-groups |
| $\mathcal{T}$ | the tetrahedral group, the rotation group of a regular tetrahedron | @sec:isp-solid-groups |
| $\mathcal{O}$ | the octahedral group, the rotation group of a cube | @sec:isp-solid-groups |
| $\mathcal{I}$ | the icosahedral group, the rotation group of a regular icosahedron | @sec:isp-solid-groups |
| $C_n$ | the cyclic group of the rotations by the multiples of $2\pi/n$ about one axis | @sec:isp-finite-subgroups |
| $D_n$ | the dihedral group of order $2n$, the rotation group of a regular $n$-gon in space | @sec:isp-finite-subgroups |
| $M(K, H)$ | the mixed group of $H$ in $K$ | @sec:isp-finite-o3 |
