---
title: "Image processing"
---

A picture has 64 rows and 64 columns. It shows a disc of radius 20 with the gray value $1$ on a ground of $0$, and each value carries noise with the standard deviation $0.2$. How does a program find the outline of the disc in @fig:imgp-edges?

::: figure fig:imgp-edges {fig=c6-imgp-edges width=0.95}
From left to right: the disc with noise, the size of the gradient after smoothing, the points where this size is largest along the direction of the gradient, and the outline that remains. Many of the points come from the noise. In the first two pictures white is large.
:::

The program finds $149$ points, and each of them lies less than $0.8$ from the circle. It first smooths the picture, because a difference of neighbors would mostly show the noise. Then it looks for the places where the gray value changes fastest.

In this chapter we smooth pictures, find edges, undo a blur and remove noise without moving the edges. Then we store a picture with few numbers. At the end we compute the section through a body from its shadows in many directions.

## Goals

After this chapter you can:

- filter an image with a mask, and split the mask into two filters in one direction when that is possible;
- explain why the Gaussian filter is special, and what smoothing does at different widths;
- find edges with a gradient and two thresholds;
- choose between a mean and a median, and say what each does to an edge;
- restore a blurred image with a filter that respects the noise;
- remove noise by total variation denoising, and compute the answer for a step;
- describe the steps of JPEG, and measure how much a basis helps;
- compute the projections of simple shapes, and rebuild an image from them.

## Prerequisites

From N8 you need the Fourier transform (@def:ftr-fourier-transform) with its convolution theorem (@thm:ftr-convolution, @thm:tgi-convolution), the Gaussian (@thm:ftr-gaussian) and the inversion formula (@thm:ftr-inversion). From N6 you need @thm:fub-fubini and @thm:cvar-polar. From C4 you need Fenchel duality (@thm:ldual-fenchel) and the accelerated proximal method (@def:prox-fista). From C3 you need Tikhonov's method (@def:svdc-tikhonov), and from A1 the spectral theorem (@thm:spectral-real). Random vectors and covariances are in P1 (@def:random-vector, @def:covariance).

In the plane, $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$. The norm $\lVert \cdot \rVert$ of an image is the Euclidean one, the root of the sum of the squares of its entries. The variable $x$ runs to the right along a row. On the grid of an image $y$ runs downward, as the numbers of the rows do.
