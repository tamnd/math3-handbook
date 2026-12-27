---
title: The convexity theorem and Delzant's toric manifolds
---

Take many random Hermitian $3 \times 3$ matrices with the eigenvalues $3$, $1$, $0$, and mark for each one the first two diagonal entries as a point in the plane. The points fill a hexagon with straight sides (@fig:delz-hexagon). Its corners are the six points that belong to diagonal matrices.

::: figure fig:delz-hexagon {fig=g16-delz-hexagon width=0.7}
The points $(a_{11}, a_{22})$ for $3000$ random Hermitian matrices with the eigenvalues $3$, $1$, $0$. The hexagon has its corners at the first two entries of the six permutations of $(3, 1, 0)$.
:::

The diagonal is a moment map, and the hexagon is a case of a general theorem. Two questions lead through this chapter. Why is the image of such a moment map a convex polytope? What does the polytope know about the manifold?

The first answer is the theorem of Atiyah, Guillemin and Sternberg. For a torus action with a moment map on a compact connected symplectic manifold, the image is the convex hull of the values at the fixed points. We prove it from a normal form near each orbit and an argument on shortest paths. The theorem of Schur and Horn on the diagonals of Hermitian matrices follows.

The second answer is complete if the torus has half the dimension of the manifold. Then the polytope determines the manifold, its form and the action. Delzant found which polytopes occur: at each corner the edge directions form a basis of the integer lattice. We build the manifold from the polytope by the reduction of Chapter 6. Then we read its volume, its Euler characteristic and the areas of its spheres from a drawing.

## Goals

After this chapter you can:

- write a torus action near a fixed point or an orbit in normal form, and find the local cone of the image;
- prove that the image is convex and that the fibers are connected;
- find the possible diagonals of a Hermitian matrix with given eigenvalues;
- test the lattice condition of a polygon, and construct a toric manifold from it;
- explain why the polytope determines a toric manifold;
- read volumes, Betti numbers, areas and self-intersections from a polygon, and blow up a fixed point by cutting a corner.

## Prerequisites

From this volume you need moment maps and their images (@sec:momt-image), the equivariant theorem of Darboux (@cor:darb-equivariant), reduction (@thm:redu-mwm) and blow-ups (@def:redu-blow-up). @sec:delz-reading also uses de Rham cohomology from Volume G4, with Mayer-Vietoris, the Künneth formula and Poincaré duality. G4 states the last two without proof.

As before, $\omega(X_H, \cdot) = dH$, the torus is $T^n = \mathbb{R}^n/\mathbb{Z}^n$, and the flow of $\pi\lvert z\rvert^2$ is $z \mapsto e^{-2\pi it}z$. With these units a polytope and its manifold have the same volume.
