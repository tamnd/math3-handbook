---
title: Moment maps
---

Cut a sphere of radius $1$ with two horizontal planes. The part of the surface between the planes is a zone. Its area depends only on the distance of the planes, and not on their position. A zone at the equator and a zone near a pole have the same area if they have the same height. In a cylinder around the sphere the two planes cut a band with the same area again. @fig:momt-archimedes shows the zone, the band, and all heights as points of an interval.

::: figure fig:momt-archimedes {fig=g16-momt-archimedes width=0.95}
(a) A zone of the unit sphere between two heights. (b) The band between the same heights on the cylinder around the sphere. Its area is the area of the zone. (c) The interval of the values of $H = 2\pi h$, with the values that belong to the zone. The length of this part is the area of the zone.
:::

This old theorem is a statement on a symmetry. The sphere turns around its axis, and the turning keeps all areas. A turning that keeps the areas has a Hamiltonian, and here it is $2\pi$ times the height. So the symmetry comes with a function, and the values of this function measure the area. A larger group of symmetries comes with several functions. Together they are one map into a vector space, and this is the moment map. Two questions guide the chapter. When does a symmetry have such a map? What can its image look like?

@sec:momt-opening treats the sphere, and @sec:momt-definition gives the definition and two theorems on existence. @sec:momt-linear computes the moment maps of linear actions. In @sec:momt-coadjoint the group acts on the dual space of its own Lie algebra, and each orbit there is a symplectic manifold. @sec:momt-unitary-orbits describes these orbits for the unitary groups, and @sec:momt-homogeneous shows that they are the only homogeneous examples, up to coverings. @sec:momt-obstruction answers the first question with two actions that fail. @sec:momt-image gives the first facts on the image, and Chapter 7 will complete the answer to the second question for a torus.

## Goals

After this chapter you can:

- compute the moment map of a linear action, of a lifted action and of an action on a coadjoint orbit;
- decide whether an action has a moment map, and whether the map can be made equivariant;
- find the coadjoint orbits of a small group and their symplectic forms;
- describe the Hermitian matrices with one spectrum as a symplectic manifold, and find its dimension;
- read the rank of a moment map from the stabilizers, and bound the dimension of a torus that acts.

## Prerequisites

From Chapter 1 we use the [[symplectic-complement|symplectic complement]] (@prop:slin-complement) and the Lie algebra of $\operatorname{Sp}(2n)$ (@prop:slin-lie-algebra). From Chapter 2 we use the form of $\mathbb{C}P^n$ (@prop:darb-fubini-study) and the mean over a compact group (@cor:darb-equivariant). From Chapter 3 we use the [[poisson-bracket|Poisson bracket]] and the bracket on the dual of a Lie algebra (@thm:hflw-lie-poisson). From G4 we use Lie groups, the exponential map and smooth actions (@sec:lgp-actions).

The signs are those of the volume: $\omega_0 = \sum_i dq_i \wedge dp_i$, $\omega(X_H, \cdot) = dH$ and $\{f, g\} = \omega(X_f, X_g)$. On $\mathbb{C}^n$ we write $z = q + ip$. The torus is $T^n = \mathbb{R}^n/\mathbb{Z}^n$, and its Lie algebra is $\mathbb{R}^n$.
