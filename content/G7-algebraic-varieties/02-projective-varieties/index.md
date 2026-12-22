---
title: Projective varieties
---

Point a torch at a wall. The edge of the light is an ellipse, and when you turn the torch along the wall it opens to a parabola and then to a branch of a hyperbola. The light is one cone all the time, and the wall is a plane that cuts it (@fig:pvar-opening). In school the three curves have three names and three equations. Are they three curves, or three views of one?

::: figure fig:pvar-opening {fig=g7-pvar-opening width=0.95}
The cone $x^2 + y^2 = z^2$ and three planes. The plane in (a) cuts it in an ellipse, the plane in (b) in a parabola, and the plane in (c) in a hyperbola. Each straight line of the cone meets each plane in at most one point.
:::

A point of the wall is a line through the lamp. So let us forget the wall and keep the lines. The set of all lines through $0$ in $k^{n+1}$ is projective $n$-space. It contains the affine space $\mathbb{A}^n$ of @def:avar-affine-space, and it has extra points, the points at infinity, where parallel lines meet. In this space the ellipse, the parabola and the hyperbola are one curve. They differ only in the points that the plane of the drawing does not show.

This chapter builds projective space and the zero sets in it. Two theorems carry the dictionary of @thm:avar-dictionary over: the Nullstellensatz for homogeneous ideals, and the description of what an affine variety gains at infinity. The gain is a set of statements without exceptions. Two lines in a plane always meet, a line meets a conic in two points when we count well, and there is one conic of rank $3$ up to a change of coordinates, if $\operatorname{char} k \ne 2$.

## Goals

After this chapter you can:

- compute with homogeneous coordinates, and pass between projective space and its standard affine pieces;
- use the projective Nullstellensatz to decide whether forms have a common zero, and to find the ideal of a projective variety;
- find the projective closure of an affine variety and its points at infinity, and say why the equations of the generators may not be enough;
- classify quadrics by their rank, in every characteristic except $2$;
- show that three quadrics cut out the twisted cubic, and that two of them do not;
- move points in general linear position by a projective map, and find the conic through five points;
- count the points of a projective variety over a finite field.

## Prerequisites

From Chapter 1 you need affine space with its Zariski topology (@def:avar-affine-space, @def:avar-topology), the ideal $I(X)$ of a variety, and irreducible varieties (@def:avar-irreducible). From A4 you need the [[affine-variety|zero sets]] of Chapter 11, and unique factorization in a [[multivariate-polynomial-ring|polynomial ring]] (Chapter 5). From A7 you need the [[radical-of-ideal|radical]] of an ideal, [[noetherian-space|Noetherian spaces]] and [[irreducible-component|irreducible components]] (Chapter 1), and [[hilbert-nullstellensatz|Hilbert's Nullstellensatz]] (Chapter 6). From A1 you need the dimension of a sum of [[subspace|subspaces]] (Chapter 5), and from A2 the diagonal form of a symmetric matrix up to [[congruent-matrices|congruence]] (Chapter 10). The counts at the end use the [[finite-field|finite fields]] of A5 (Chapter 5).
