---
title: Smooth manifolds
---

The four spaces of @fig:smf-opening are the test spaces of this book. The sphere $S^2$ and the torus $T^2$ sit in $\mathbb{R}^3$, and we can see them. The other two are harder to see. The real projective plane $\mathbb{R}P^2$ is the set of lines through $0$ in $\mathbb{R}^3$, and the rotation group $SO(3)$ is the set of rotations of space. The figure draws $\mathbb{R}P^2$ as a disc whose opposite boundary points are one point, and $SO(3)$ as a ball whose opposite boundary points are one point. These pictures do not sit in $\mathbb{R}^3$ in a natural way. All four spaces have one thing in common: near each point, they look like a piece of the plane or of space, and we can do calculus there.

::: figure fig:smf-opening {fig=g4-smf-opening width=1.0}
The four test spaces. (a) The sphere $S^2$. (b) The torus $T^2$. (c) The real projective plane: a disc whose boundary points $p$ and $-p$ are glued, as the matching arrows show. (d) The rotation group: the vector $t\mathbf{n}$ of the ball of radius $\pi$ is the rotation by the angle $t$ about the axis $\mathbf{n}$, and the boundary points $\pi\mathbf{n}$ and $-\pi\mathbf{n}$ are the same rotation.
:::

A chart is a map from a piece of a space to an open set of $\mathbb{R}^n$. G1 used charts to define a topological manifold. To do calculus, we need more: where two charts overlap, the change from one to the other must be smooth. A family of such charts is a smooth atlas, and a smooth manifold is a space with a smooth atlas. This chapter gives the definitions, checks them on the four test spaces, and builds many more examples: products, projective spaces, Grassmannians and manifolds with boundary. The next chapters do calculus on these spaces.

## Goals

After this chapter you can:

- explain why a manifold must be Hausdorff and second countable, with the line with two origins and the long line as examples;
- compute the transition map of two charts and test whether two charts are smoothly compatible;
- describe the maximal atlas of a smooth atlas, and show that the charts $x$ and $x^3$ of $\mathbb{R}$ give two smooth structures;
- build a smooth manifold from a set and a family of maps with the chart lemma;
- give smooth atlases for open sets, graphs, products, the spheres $S^n$, the tori $T^n$, the real projective spaces and the Grassmannians;
- describe $SO(3)$ by axis and angle and by the Cayley transform, and relate it to $\mathbb{R}P^3$;
- define a manifold with boundary and find its boundary and its interior;
- compute transition maps and their Jacobians at sample points with a program.

## Prerequisites

From G1 you need [[topological-manifold|topological manifolds]] (@def:ury-manifold), [[hausdorff-space|Hausdorff spaces]] (@def:tcpt-hausdorff), [[second-countable|second countable spaces]] (@def:sax-second-countable), the [[subspace-topology|subspace topology]] and the [[product-topology|product topology]], the [[quotient-topology|quotient topology]] (@def:spq-quotient) and [[orbit-space|orbit spaces]] (@def:spq-orbit-space), and [[top-homeomorphism|homeomorphisms]] (@def:tmap-homeomorphism). From N2 you need [[smooth-function|smooth maps]] of open sets of $\mathbb{R}^n$, the [[jacobian-matrix|Jacobian matrix]], [[diffeomorphism|diffeomorphisms]] of open sets and the inverse function theorem (@thm:inverse-function). From A1 you need [[orthogonal-matrix|orthogonal matrices]] (@prop:orth-matrix-group) and the [[determinant|determinant]].
