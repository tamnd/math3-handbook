---
title: The projective plane
---

Draw a floor of square tiles as an artist sees it, as in @fig:rpp-opening. The edges of the tiles that run away from you are parallel on the floor, but in the drawing they meet at a point $V$ on the horizon. The diagonals of the tiles are parallel too, and they meet at another point $W$ of the horizon. In the drawing, each class of parallel lines gets a common point, and these points fill one line.

::: figure fig:rpp-opening {fig=g2-rpp-opening width=0.9}
A floor of square tiles in perspective. The edges that run away from the viewer meet at the point $V$ of the horizon. The diagonals of the tiles, one drawn in colour, meet at the point $W$. No point of the floor is drawn on the horizon.
:::

This chapter adds these points to the plane. The result is the projective plane, in which any two lines meet in exactly one point. We build it in two ways. The first way uses coordinates: a point is a line through the origin of $F^3$ for a field $F$. The cross product of A1 then finds the line through two points and the common point of two lines. The second way uses axioms, as Chapter 1 did for the affine plane. The axioms have finite models, the smallest of which is the Fano plane with seven points.

The axioms treat points and lines alike, so each theorem has a dual theorem, with the roles of points and lines exchanged. Two theorems about configurations of points and lines, those of Desargues and Pappus, then tell the planes over fields apart from the other planes. Pappus's theorem holds exactly when the multiplication of the coordinates commutes. At the end we look at the real projective plane as a surface, and we check the theorems by program on every configuration of a small plane.

## Goals

After this chapter you can:

- explain points at infinity with perspective drawing, and describe the real projective plane as the set of lines through $0$ in $\mathbb{R}^3$;
- compute the line through two points and the common point of two lines in homogeneous coordinates, with the cross product;
- state the axioms of a projective plane, and count the points and lines of a finite projective plane;
- pass from an affine plane to a projective plane and back;
- state the dual of a theorem, and use the principle of duality;
- prove the theorems of Desargues and Pappus in $\mathbf{P}^2(F)$, and explain why Pappus fails over the quaternions;
- describe $\mathbb{RP}^2$ as a disc with opposite boundary points glued, and find a Möbius band in it;
- list the points and lines of $\mathbf{P}^2(\mathbb{F}_p)$ by program and test the theorems on them.

## Prerequisites

From A1 you need the cross product and its rules (@def:cross-product), and homogeneous coordinates (@def:homogeneous-coordinates). From A2 you need vector spaces over a field, their subspaces and their dimension, and the [[prime-field]] $\mathbb{F}_p$. From Chapter 1 you need incidence geometries, the Fano plane of @fig:hax-fano and the finite affine planes of @sec:hax-finite-models.
