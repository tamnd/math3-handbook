---
title: The fundamental theorem of projective geometry
---

Square each coordinate. Over the field $\mathbb{F}_4$ with four elements this sends the point $[x : y : z]$ of the plane $\mathbf{P}^2(\mathbb{F}_4)$ to $[x^2 : y^2 : z^2]$. The map is a bijection of the $21$ points, and it maps lines onto lines. @fig:fprj-squares shows the seven points that it fixes. Four of them form a frame, and a matrix that fixes each point of a frame over a field gives the identity. So no matrix gives this map.

::: figure fig:fprj-squares {fig=g25-fprj-squares width=0.85}
The $21$ points of $\mathbf{P}^2(\mathbb{F}_4)$. The $16$ points $[x : y : 1]$ are in a square, with $x$ and $y$ in the order $0, 1, \omega, \omega^2$. The five points $[1 : m : 0]$ and $[0 : 1 : 0]$ of the line $z = 0$ are in the column at the right. The squaring map fixes the seven coloured points, and it exchanges the two ends of each arc.
:::

The fundamental theorem says that this is the only new thing. Each bijection of a projective space of dimension at least $2$ that maps lines onto lines is a matrix together with an automorphism of the numbers. From it we get the order of the collineation group of a finite space and the stabilizer of a frame. We also get the forms behind correlations and polarities, and the affine version. On a line, von Staudt's harmonic quadruples take the place of the lines.

## Goals

After this chapter you can:

- compute with semilinear maps, and say when two of them give the same collineation;
- prove the fundamental theorem of projective geometry, also over $\mathbb{F}_2$ and in infinite dimension;
- give the order of the group of all collineations of $\mathbf{P}^{n-1}(\mathbb{F}_q)$;
- find the stabilizer of a frame, also over the quaternions;
- write each elation as a matrix $I + u\varphi$, and prove that these matrices generate the special linear group;
- prove von Staudt's theorem on the projective line;
- write a correlation as a form, and sort the polarities into alternating and Hermitian ones.

## Prerequisites

The chapter uses the spaces $\mathbf{P}(V)$ of Chapter 3 with their subspaces (@prop:vebl-linear, @prop:vebl-linear-dimension, @thm:vebl-basis, @lem:vebl-join) and the central collineations of a space (@def:vebl-central, @lem:vebl-determined). From Chapter 2 it uses linear algebra over a [[division-ring|division ring]] (@sec:dsrg-plane). From G2 it uses projective transformations, frames and the cross ratio (@sec:pmap-transformations, @sec:pmap-frames, @sec:pmap-cross-ratio), and the affine theorem over $\mathbb{R}$ (@thm:afg-fundamental). From A2 it uses alternating forms (@thm:form-symplectic-basis). From A5 it uses the automorphisms of a finite field (@thm:ffld-galois-cyclic), and from A6 the opposite ring (@prop:lmod-right-is-left) and Wedderburn's little theorem (@thm:csa-little-wedderburn).
