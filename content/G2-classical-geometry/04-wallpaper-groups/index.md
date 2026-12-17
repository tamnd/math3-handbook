---
title: Frieze groups and the seventeen wallpaper groups
---

Look at @fig:wpg-opening. A small shape repeats over the whole plane. You can slide the pattern onto itself in two directions, and you can also turn it by a right angle about each black dot. Some lines act as mirrors. Along other lines, the pattern goes onto itself when you reflect it and then slide it.

::: figure fig:wpg-opening {fig=g2-wpg-opening width=0.5}
A pattern with the group p4g. The pattern turns onto itself by a quarter turn about each black dot and by a half turn about each white dot. The solid lines are mirrors. Along each dashed line, a reflection followed by a slide of half a step maps the pattern onto itself. No mirror passes through a black dot.
:::

The motions that map a pattern onto itself form a group. In this chapter we find all the groups that can occur. For a pattern that repeats in one direction, as on a border, there are seven. For a pattern that repeats in two directions, as on a wallpaper, there are seventeen.

The tools are short. The linear parts of the motions form a finite group of orthogonal matrices, the point group. The slides form a lattice, and the point group maps the lattice to itself. A rotation that maps a lattice to itself has the order 1, 2, 3, 4 or 6. After this, the count is a careful study of cases.

## Goals

After this chapter you can:

- find the translation subgroup and the point group of a group of motions of the plane;
- prove that a discrete subgroup of $\mathbb{R}^2$ is $\{0\}$, a cyclic group or a plane lattice;
- name the seven frieze groups and find the group of a border pattern;
- reduce a basis of a plane lattice, and find the type of the lattice;
- prove that a rotation that keeps a lattice has the order 1, 2, 3, 4 or 6;
- prove that there are exactly seventeen wallpaper groups;
- name the group of a wallpaper pattern with a chart of questions, and give its orbifold signature;
- compute the group of a pattern and a reduced basis by computer.

## Prerequisites

From A1 you need [[orthogonal-matrix|orthogonal matrices]] and the [[trace]] of a matrix. From A3 you need [[group-homomorphism|homomorphisms]], [[normal-subgroup|normal subgroups]] and [[quotient-group|quotient groups]] with the first isomorphism theorem (@thm:hom-first-isomorphism), the [[dihedral-group|dihedral groups]] (@def:grp-dihedral), [[group-action|group actions]] (@def:act-action), the [[semidirect-product]] (@def:sdp-semidirect) and [[free-abelian-group|free abelian groups]] (@def:fab-free-abelian). From Chapter 5 you need [[affine-map|affine maps]] (@def:afg-affine-map). From S12 you need [[translation|translations]], [[rotation-about-a-point|rotations]] and [[reflection-in-a-line|reflections]].

Chapter 2 shows that each isometry of the plane has the form $x \mapsto Ax + b$ with $A$ in $\mathrm{O}(2)$, and that it is a translation, a rotation, a reflection or a glide reflection. We use these facts, and we recall what we need in @sec:wpg-discrete.
