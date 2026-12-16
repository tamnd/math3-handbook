---
title: Isometries of the plane
---

Draw a triangle on a sheet of paper, and move a copy of it to another place on the sheet. The copy may be slid, turned or flipped over, but its sides and angles do not change. @fig:hax-opening of Chapter 1 used such moves without a word: Euclid proves his congruence tests by laying one triangle on another. This chapter studies the moves themselves. @fig:ipl-opening shows a triangle and four of its images.

::: figure fig:ipl-opening {fig=g2-ipl-opening width=0.95}
A triangle $T$ and its images under four types of isometry of the plane. A translation slides it, a rotation turns it about a point $P$, and a reflection flips it in a line $\ell$. A glide reflection flips it in $\ell$ and slides it along $\ell$. The fifth type, the identity, leaves it in place. The dot marks one vertex and its image. In (c) and (d) the image has the opposite orientation.
:::

An isometry of the plane is a map that keeps the distance of each two points. We prove that each isometry is a product of at most three reflections in lines. This is the first case of the theorem that ends the book, where the same statement holds on the sphere and in the hyperbolic plane. With coordinates, an isometry is a map $x \mapsto Ax + b$ with an orthogonal matrix $A$. The isometries form a group, the Euclidean group $E(2)$, and from the two forms we find its five types of elements, its conjugacy classes and its finite subgroups. The finite subgroups are cyclic or dihedral, so the symmetry group of a bounded pattern is one of the groups of A3. The chapter then admits a change of size, with the similarities, and ends with a program that finds the type of an isometry and its reflections.

## Goals

After this chapter you can:

- prove that an isometry of the plane is fixed by the images of three points that are not on one line;
- write each isometry of the plane as a product of at most three reflections;
- write an isometry as $x \mapsto Ax + b$, and decide from $A$ and $b$ whether it is a translation, a rotation, a reflection or a glide reflection;
- compute products and conjugates of rotations, reflections and translations;
- prove that each finite group of isometries of the plane is cyclic or dihedral;
- find the fixed point of a similarity, and write similarities with complex numbers.

## Prerequisites

From A1 you need the [[dot-product]], [[orthogonal-matrix|orthogonal matrices]] and the [[determinant]] of a $2 \times 2$ matrix. From A3 you need groups and subgroups, the [[dihedral-group|dihedral groups]] (@def:grp-dihedral), [[conjugacy-class|conjugacy classes]] and the [[semidirect-product]] (@def:sdp-semidirect). From school geometry you need slides, flips and turns, and the complex numbers in the form $re^{i\theta}$. Chapter 1 is not needed: here the plane is $\mathbb{R}^2$ with its usual distance.
