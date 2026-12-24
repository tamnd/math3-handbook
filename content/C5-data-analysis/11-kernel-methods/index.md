---
title: Kernel methods
---

@fig:krn-opening shows two simulated rings, the rings of Chapter 7 if you have read it: 150 points on a circle of radius 1 and 150 on a circle of radius 3. This time each point has a label, inner or outer. No line in the plane separates the two labels. Add the squared distance from the origin as a third coordinate, and a plane separates them.

::: figure fig:krn-opening {fig=c5-krn-opening width=0.95}
The simulated rings with their labels (seed 20261223). (a) The inner ring as filled dots and the outer ring as hollow dots in the plane. No line separates them, but the dashed circle of radius 2 does. (b) The map $(x_1, x_2) \mapsto (x_1, x_2, x_1^2 + x_2^2)$ lifts the points onto a paraboloid, drawn with the height scaled by 1/3. The inner ring lies below height 1.75 and the outer ring above height 7.31, so the plane at height 4 separates them. The plane meets the paraboloid in the circle of radius 2.
:::

A linear method on new coordinates is a nonlinear method on the old ones. If the method uses the data only through inner products, we can replace each inner product by a kernel $k(x, y)$ and never build the new coordinates, which can be infinitely many.

The theory gives the positive definite kernels, the reproducing kernel Hilbert spaces in which the fitted functions live, and the representer theorem, which reduces a fit to $n$ numbers. With them we fit fuel economy against horsepower, classify the rings and the tumours of Chapter 5, and find the rings by kernel principal components without their labels. The last section trades the exact kernel for random features, which scale to large data.

The programs are in `examples/C5/kernel/`.

## Goals

After this chapter you can:

- decide whether a function is a positive definite kernel, and prove that the Gaussian kernel is one;
- build the reproducing kernel Hilbert space of a kernel and bound a function by its norm;
- prove the representer theorem and solve kernel ridge regression in closed form;
- derive the kernel support vector machine and its dual from C4, and solve the dual by sequential minimal optimization;
- compute kernel principal components from the centred Gram matrix;
- approximate the Gaussian kernel by random Fourier features and bound the error by Hoeffding's inequality.

## Prerequisites

From A1 you need an [[inner-product-space|inner product space]] (@def:inner-product-space), the Cauchy-Schwarz inequality (@thm:orth-cauchy-schwarz), Pythagoras (@prop:orth-pythagoras), [[orthogonal-projection|orthogonal projections]] (@def:orthogonal-projection, @prop:orth-projection-formula, @thm:best-approximation), [[positive-semidefinite|positive semidefinite]] matrices (@def:positive-semidefinite) and the spectral theorem (@thm:spectral-real). From N3 you need the [[completion]] of a metric space (@def:cmpl-completion, @thm:cmpl-completion-exists). From C4 you need the [[support-vector-machine|support vector machine]] with its soft margin and its dual (@eq:ldual-soft-margin, @prop:ldual-svm-dual), [[strong-duality|strong duality]] (@thm:ldual-strong-duality), the KKT theorem for convex programs (@thm:kkt-convex-slater) and the pairwise method @alg:ldual-svm-coordinate. From P1 you need Hoeffding's inequality (@thm:hoeffding). From this volume you need the Gram matrix of Chapter 1 (@def:dmx-gram), the regression splines of Chapter 2 (@def:linm-regression-spline) and the principal components of Chapter 3 (@alg:eym-pca, @prop:eym-gram-trick).
