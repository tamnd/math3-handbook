---
title: Curvature
---

In this chapter $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$ for the Levi-Civita connection $\nabla$, and with this sign the unit sphere has curvature $+1$. The question is how much of a metric is left when you may choose the coordinates. At one point you can give the matrix $(g_{ij})$ the form of the unit matrix, and you can make its first derivatives zero. The second derivatives are too many. @fig:rcur-count counts them.

::: figure fig:rcur-count {fig=g8-rcur-count width=1.0}
The numbers that describe a metric at one point, for $n = 2$ to $6$. (a) The values $g_{ij}$, their first derivatives and their second derivatives (bars), and the part of each that a change of coordinates can remove (grey). (b) What remains after the best change: nothing in the first two groups, and $\frac{1}{12} n^2(n^2 - 1)$ numbers in the third.
:::

For $n = 2$ one number remains, and it is the Gauss curvature. For $n = 3$ there are $6$ numbers, and for $n = 4$ there are $20$. They are the components of a tensor.

Section 4.1 does the count, and Section 4.2 studies the tensor and its symmetries. Section 4.3 gives a number to each plane in a tangent space, and Section 4.4 takes averages of these numbers. Section 4.5 reads the curvature from volumes of small balls, and Section 4.6 from surfaces inside the manifold. Section 4.7 has three ways to compute, and Section 4.8 treats Lie groups and Riemannian submersions. Section 4.9 proves the theorem of Gauss and Bonnet for each compact surface with a metric, also if it does not lie in $\mathbb{R}^3$.

## Goals

After this chapter you can:

- use the symmetries of the curvature tensor, and decide whether a metric is flat;
- compute sectional, Ricci and scalar curvature of products, warped products and conformal metrics;
- split the curvature tensor into its scalar part, its Ricci part and its Weyl part;
- find the scalar curvature from the volumes of small balls;
- compute the curvature of a submanifold from its second fundamental form;
- compute the curvature of bi-invariant metrics and of the base of a Riemannian submersion;
- prove the theorem of Gauss and Bonnet for an abstract compact surface.

## Prerequisites

Chapters 1 and 2: orthonormal frames, warped products, the [[riemannian-submersion|Riemannian submersion]], the [[levi-civita-connection|Levi-Civita connection]], and the [[curvature-of-connection|curvature of a connection]]. Sections 3.3 and 3.4: the exponential map and normal coordinates. From G3: the [[gauss-curvature|Gauss curvature]] and the [[second-fundamental-form|second fundamental form]] of a surface in $\mathbb{R}^3$. From G4: the theorem of Stokes, partitions of unity and triangulations. From A2: the exterior square of a vector space.
