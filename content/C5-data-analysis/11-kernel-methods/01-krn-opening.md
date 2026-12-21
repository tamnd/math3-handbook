---
title: A curved boundary
---

The rings of @fig:krn-opening are simulated data, made by the same program and the same seed as the rings of Chapter 7 in @fig:kmc-rings, if you have read it. Each ring has 150 points at the radius 1 or 3, with normal noise of standard deviation 0.1 in the radius. We give the label $y_i = +1$ to the points $x_i \in \mathbb{R}^2$ of the inner ring and $y_i = -1$ to those of the outer ring. A second draw of 300 points with the seed 20261224 serves as test data.

## No line separates the rings

A linear classifier predicts the label of $x$ by the sign of $\langle w, x \rangle + \beta$. The points of the outer ring lie all around the inner ring, with no gap in angle wider than 0.2. So the convex hull of the outer ring contains the disc of radius 2.69 about the origin, and with it the whole inner ring. Suppose that a line had all outer points on one side. That side is a convex set, so it would contain the convex hull of the outer ring, and the inner ring with it. So no line separates the rings, and every linear classifier misplaces many points. The soft-margin support vector machine of C4 (@eq:ldual-soft-margin) with $C = 10$ makes 104 errors on the 300 test points.

## A third coordinate

Map each point to three coordinates,
$$ \varphi(x_1, x_2) = (x_1, \; x_2, \; x_1^2 + x_2^2) . $$ {#eq:krn-lift}
The third coordinate is the squared distance from the origin. On the simulated data it is at most 1.75 on the inner ring and at least 7.31 on the outer ring. So the plane at height 4 separates the lifted rings: the linear function $4 - z_3$ of $z = \varphi(x)$ is positive on the inner ring and negative on the outer ring. In the plane it reads $4 - x_1^2 - x_2^2$, and its zero set is the circle of radius 2 in @fig:krn-opening.

A map such as $\varphi$, from the data to an inner product space, is called a **feature map**, and the space is the feature space. A linear method in the feature space is a nonlinear method in the plane. The price is the dimension. The monomials of degree at most 2 in $p$ variables already give $(p + 1)(p + 2)/2$ coordinates, and the monomials of degree at most $d$ give $\binom{p + d}{d}$.

## Only inner products

The dual of the support vector machine in @prop:ldual-svm-dual uses the points only through their inner products $\langle x_k, x_l \rangle$, and so does its classifier, $\sum_k \lambda_k y_k \langle x_k, x \rangle + \beta$. The principal components of Chapter 3 can be computed from the Gram matrix of the centred points (@prop:eym-gram-trick). Run either method on $\varphi(x_1), \dots, \varphi(x_n)$ in place of the points, and the method needs only the numbers
$$ k(x, y) = \langle \varphi(x), \varphi(y) \rangle . $$
For the map @eq:krn-lift this is $k(x, y) = \langle x, y \rangle + \lVert x \rVert^2 \lVert y \rVert^2$, which costs about as much as $\langle x, y \rangle$. The coordinates of $\varphi$ never appear.

The use of a function $k$ in place of the inner product, so that a linear method runs in a feature space without its coordinates, is called the **kernel trick**. The trick allows a feature space of high or infinite dimension, as long as $k$ is cheap. The Gaussian kernel $\exp(-\lVert x - y \rVert^2 / (2 \sigma^2))$ of @sec:krn-kernels is such a function. Its feature space has infinite dimension, and its support vector machine makes no error on the test rings (@sec:krn-svm). @sec:krn-kernels and @sec:krn-rkhs find which functions $k$ are inner products of a feature map, and @sec:krn-representer shows that a method in an infinite-dimensional space still needs only finitely many numbers.

::: check chk:krn-opening
1. Find $\varphi(x)$ for $x = (1, 2)$ and $y = (0, -1)$, and check that $\langle \varphi(x), \varphi(y) \rangle = \langle x, y \rangle + \lVert x \rVert^2 \lVert y \rVert^2$.
2. Which circle in the plane is the zero set of the linear function $6 - z_3$ of $z = \varphi(x)$? Does it also separate the simulated rings?
3. How many monomials of degree at most 3 are there in 10 variables?
:::
