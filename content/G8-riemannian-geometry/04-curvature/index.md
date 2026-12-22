---
title: Curvature
---

In this chapter $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$ for the Levi-Civita connection $\nabla$, and with this sign the unit sphere has curvature $+1$. The question is how much of a metric is left when you may choose the coordinates. At one point you can give the matrix $(g_{ij})$ the form of the unit matrix, and you can make its first derivatives zero. The second derivatives are too many. @fig:rcur-count counts them.

::: figure fig:rcur-count {fig=g8-rcur-count width=1.0}
The numbers that describe a metric at one point, for $n = 2$ to $6$. (a) The values $g_{ij}$, their first derivatives and their second derivatives (bars), and the part of each that a change of coordinates can remove (grey). (b) What remains after the best change: nothing in the first two groups, and $\frac{1}{12} n^2(n^2 - 1)$ numbers in the third.
:::

For $n = 2$ one number remains, and it is the Gauss curvature. For $n = 3$ there are $6$ numbers, and for $n = 4$ there are $20$. They are the components of a tensor.

Sections 4.1 and 4.2 find this tensor. Section 4.3 gives a number to each plane in a tangent space, and Section 4.4 takes averages of these numbers. Sections 4.5 and 4.6 read the curvature from small balls and from surfaces inside the manifold. Sections 4.7 and 4.8 compute it for warped products, conformal metrics, Lie groups and submersions. Section 4.9 proves the theorem of Gauss and Bonnet for each compact surface with a metric.

## Goals

After this chapter you can:

- decide whether a metric is flat;
- compute sectional, Ricci and scalar curvature of products, warped products and conformal metrics;
- split the curvature tensor into its scalar part, its Ricci part and its Weyl part;
- read curvature from small balls and from a second fundamental form;
- compute the curvature of bi-invariant metrics and of the base of a Riemannian submersion;
- prove the theorem of Gauss and Bonnet for an abstract compact surface.

## Prerequisites

Chapters 1 and 2: warped products, the [[riemannian-submersion|Riemannian submersion]], the [[levi-civita-connection|Levi-Civita connection]], and the [[curvature-of-connection|curvature of a connection]]. Sections 3.3 and 3.4: the exponential map and normal coordinates. From G3: the [[gauss-curvature|Gauss curvature]] and the [[second-fundamental-form|second fundamental form]] of a surface in $\mathbb{R}^3$. From G4: the theorem of Stokes, partitions of unity and triangulations. From A2: the exterior square of a vector space.
