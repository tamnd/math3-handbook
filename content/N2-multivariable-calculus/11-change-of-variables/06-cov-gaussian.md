---
title: Gaussian integrals in n dimensions
---

The normal distributions of probability have densities of the form $e^{-q(\mathbf{x})}$, where $q$ is a quadratic form. To make a density, we must divide by the integral of $e^{-q}$ over $\mathbb{R}^n$. This section computes that integral with a linear change of variables. The same idea, to choose coordinates in which a quadratic form is a sum of squares, appeared in A1 as the diagonal form of a symmetric matrix.

## The standard case

Improper integrals over $\mathbb{R}^n$ of functions that are not negative are limits over the cubes $Q_a = [-a, a]^n$, as in @sec:mult-improper. Any other increasing family of Jordan measurable sets that fills $\mathbb{R}^n$ gives the same limit, as long as each set of one family lies in a set of the other family. The proof is the same as for squares and discs in the plane.

On the cube $Q_a$ the function $e^{-\lVert \mathbf{x} \rVert^2} = e^{-x_1^2} \cdots e^{-x_n^2}$ is a product, so by Fubini's theorem (@cor:mult-iterated)
$$ \int_{Q_a} e^{-\lVert \mathbf{x} \rVert^2} \, d\mathbf{x} = \Big( \int_{-a}^a e^{-t^2} \, dt \Big)^n \to \pi^{n/2} , $$
by @prop:gaussian-integral-polar. So
$$ \int_{\mathbb{R}^n} e^{-\lVert \mathbf{x} \rVert^2} \, d\mathbf{x} = \pi^{n/2} . $$ {#eq:cov-gauss-standard}

## Positive definite forms

Let $A$ be a symmetric $n \times n$ matrix. The quadratic form $\mathbf{x} \cdot A\mathbf{x}$ is positive definite if $\mathbf{x} \cdot A\mathbf{x} > 0$ for each $\mathbf{x} \ne \mathbf{0}$. By the spectral theorem of A1 (@thm:spectral-real), $A = Q \Lambda Q^{\mathsf{T}}$ with an orthogonal matrix $Q$ and a diagonal matrix $\Lambda$ of eigenvalues $\lambda_1, \dots, \lambda_n$. The form is positive definite exactly when all $\lambda_i > 0$, and then $\det A = \lambda_1 \cdots \lambda_n > 0$.

::: proposition prop:gaussian-integral-rn (The Gaussian integral in $\mathbb{R}^n$) {lean="none: this library has only the case where the matrix is a positive multiple of the identity, not of each positive definite matrix"}
Let $A$ be a symmetric positive definite $n \times n$ matrix. Then
$$ \int_{\mathbb{R}^n} e^{-\mathbf{x} \cdot A\mathbf{x}} \, d\mathbf{x} = \frac{\pi^{n/2}}{\sqrt{\det A}} . $$ {#eq:cov-gauss-rn}
:::

::: proof
Let $\Lambda^{-1/2}$ be the diagonal matrix with the entries $1/\sqrt{\lambda_i}$, and let $B = Q \Lambda^{-1/2}$. Then
$$ B^{\mathsf{T}} A B = \Lambda^{-1/2} Q^{\mathsf{T}} Q \Lambda Q^{\mathsf{T}} Q \Lambda^{-1/2} = \Lambda^{-1/2} \Lambda \Lambda^{-1/2} = I , $$
so for $\mathbf{x} = B\mathbf{u}$ we get $\mathbf{x} \cdot A\mathbf{x} = \mathbf{u} \cdot B^{\mathsf{T}} A B \mathbf{u} = \lVert \mathbf{u} \rVert^2$. The determinant of $Q$ is $\pm 1$, so $|\det B| = 1/\sqrt{\lambda_1 \cdots \lambda_n} = 1/\sqrt{\det A}$. By @thm:linear-change-volume,
$$ \int_{B(Q_a)} e^{-\mathbf{x} \cdot A\mathbf{x}} \, d\mathbf{x} = \frac{1}{\sqrt{\det A}} \int_{Q_a} e^{-\lVert \mathbf{u} \rVert^2} \, d\mathbf{u} . $$
The parallelepipeds $B(Q_a)$ grow with $a$ and fill $\mathbb{R}^n$. Each of them lies in a cube $Q_b$, and each cube $Q_b$ lies in some $B(Q_a)$, because $B$ and $B^{-1}$ change lengths by at most the factors $\lVert B \rVert$ and $\lVert B^{-1} \rVert$. So as $a \to \infty$ the left side tends to the integral over $\mathbb{R}^n$, and the right side tends to $\pi^{n/2} / \sqrt{\det A}$ by @eq:cov-gauss-standard.
:::

@fig:cov-ellipse-area shows the change of variables for $n = 2$. The level sets of $\mathbf{x} \cdot A\mathbf{x}$ are ellipses, with axes along the eigenvectors of $A$. The map $B$ sends circles to these ellipses, and the factor $1/\sqrt{\det A}$ is the area of the ellipse $\mathbf{x} \cdot A\mathbf{x} \le 1$ divided by $\pi$.

::: figure fig:cov-ellipse-area {fig=n2-ellipse-area width=0.85}
The form $x^2 + xy + y^2 = \mathbf{x} \cdot A\mathbf{x}$ with $A = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1 \end{bmatrix}$. (a) The circles $\lVert \mathbf{u} \rVert = 0.5, 1, 1.5$ in the $\mathbf{u}$-plane. (b) Their images under $B = Q\Lambda^{-1/2}$ are the level curves $x^2 + xy + y^2 = 0.25, 1, 2.25$. The eigenvalues are $\frac32$ along $(1, 1)$ and $\frac12$ along $(1, -1)$, so the ellipses are long in the direction $(1, -1)$. The shaded ellipse $x^2 + xy + y^2 \le 1$ has the area $\pi/\sqrt{\det A} = 2\pi/\sqrt3 \approx 3.628$.
:::

::: example ex:cov-gauss-2d (A Gaussian in the plane)
For $q(x, y) = x^2 + xy + y^2$ the matrix is $A = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1 \end{bmatrix}$ with $\det A = \frac34$. So
$$ \iint_{\mathbb{R}^2} e^{-(x^2 + xy + y^2)} \, dA = \frac{\pi}{\sqrt{3/4}} = \frac{2\pi}{\sqrt3} \approx 3.6276 . $$
To check this without eigenvectors, complete the square: $x^2 + xy + y^2 = (x + y/2)^2 + \frac34 y^2$. The inner integral over $x$ is $\sqrt\pi$ for each $y$, and the outer one is $\int e^{-3y^2/4} \, dy = \sqrt{4\pi/3}$. The product is $\pi \cdot 2/\sqrt3$.
:::

## The normal distribution

Let $\Sigma$ be a symmetric positive definite matrix and $\boldsymbol{\mu}$ a vector in $\mathbb{R}^n$. Apply @eq:cov-gauss-rn with $A = \frac12 \Sigma^{-1}$, which has $\det A = 2^{-n} / \det\Sigma$, and move the centre to $\boldsymbol{\mu}$, which does not change the integral. The result is
$$ \int_{\mathbb{R}^n} \exp\Big( -\frac12 (\mathbf{x} - \boldsymbol{\mu}) \cdot \Sigma^{-1} (\mathbf{x} - \boldsymbol{\mu}) \Big) \, d\mathbf{x} = (2\pi)^{n/2} \sqrt{\det\Sigma} . $$
So the function
$$ \frac{1}{(2\pi)^{n/2} \sqrt{\det\Sigma}} \exp\Big( -\frac12 (\mathbf{x} - \boldsymbol{\mu}) \cdot \Sigma^{-1} (\mathbf{x} - \boldsymbol{\mu}) \Big) $$
has the integral 1. It is the density of the normal distribution on $\mathbb{R}^n$ with the mean $\boldsymbol{\mu}$ and the covariance matrix $\Sigma$. For $n = 1$ and $\Sigma = (\sigma^2)$ it is the density $\frac{1}{\sigma\sqrt{2\pi}} e^{-(x - \mu)^2 / (2\sigma^2)}$ of P1. The factor $\sqrt{\det\Sigma}$ is the volume factor of the linear map that turns a standard normal vector into this one.

::: pitfall pit:cov-gauss-positive
The formula needs a positive definite $A$. If an eigenvalue is 0 or negative, the integrand does not tend to 0 along the eigenvector, and the integral is infinite. For example, $x^2 + 3xy + y^2$ has the matrix with $\det A = 1 - \frac94 < 0$, and @eq:cov-gauss-rn would take the square root of a negative number. Along the line $y = -x$ the form is $-x^2$, and the integrand grows.
:::

::: check chk:cov-gaussian
1. Compute $\iint_{\mathbb{R}^2} e^{-(2x^2 + 3y^2)} \, dA$.
2. Compute $\int_{\mathbb{R}^3} e^{-(x^2 + y^2 + z^2 + 2xy)} \, d\mathbf{x}$ if it is finite, or explain why it is not.
:::
