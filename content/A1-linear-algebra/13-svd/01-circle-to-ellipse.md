---
title: The circle and the ellipse
---

Apply $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ to the unit vectors $\mathbf{x} = (\cos t, \sin t)$. The length $\lVert A\mathbf{x} \rVert$ changes with $t$, and @fig:circle-ellipse (c) draws it. It is largest at $t = \pi/4$ and smallest at $t = 3\pi/4$, and these two directions are at a right angle. The largest length is $3\sqrt5 \approx 6.71$, and the smallest is $\sqrt5 \approx 2.24$.

::: figure fig:circle-ellipse {fig=a1-circle-ellipse width=0.98}
(a) The unit circle with $\mathbf{v}_1 = (1, 1)/\sqrt2$ and $\mathbf{v}_2 = (-1, 1)/\sqrt2$. (b) Its image under $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, an ellipse with the semi-axes $A\mathbf{v}_1 = \sigma_1\mathbf{u}_1$ and $A\mathbf{v}_2 = \sigma_2\mathbf{u}_2$; the grey circle is the unit circle at the scale of (b). (c) The length $\lVert A\mathbf{x} \rVert$ along the circle: its maximum $\sigma_1 = 3\sqrt5$ is at $\mathbf{v}_1$ and its minimum $\sigma_2 = \sqrt5$ at $\mathbf{v}_2$.
:::

To find these directions without a picture, square the length. By the rule $(A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y})$ of @eq:transpose-dot,
$$ \lVert A\mathbf{x} \rVert^2 = (A\mathbf{x}) \cdot (A\mathbf{x}) = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} . $$ {#eq:svd-length-squared}
The squared length is the quadratic form of the matrix $A^{\mathsf T}A$. This matrix is symmetric, because $(A^{\mathsf T}A)^{\mathsf T} = A^{\mathsf T}A$, and it is positive semidefinite, because its quadratic form is a squared length. So Chapter 12 applies. On unit vectors, the quadratic form is the Rayleigh quotient, and by @thm:rayleigh its largest value is the largest eigenvalue of $A^{\mathsf T}A$, reached at an eigenvector.

For our matrix,
$$ A^{\mathsf T}A = \begin{bmatrix} 3 & 4 \\ 0 & 5 \end{bmatrix}\begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix} = \begin{bmatrix} 25 & 20 \\ 20 & 25 \end{bmatrix} , $$
with the eigenvalues $45$ and $5$ and the unit eigenvectors $\mathbf{v}_1 = (1, 1)/\sqrt2$ and $\mathbf{v}_2 = (-1, 1)/\sqrt2$. The largest length of $A\mathbf{x}$ is $\sqrt{45} = 3\sqrt5$, at $\mathbf{v}_1$, and the smallest is $\sqrt5$, at $\mathbf{v}_2$. The square roots of the eigenvalues of $A^{\mathsf T}A$ get a name.

::: definition def:singular-value (Singular values)
Let $A$ be a real $m \times n$ matrix, let $p = \min(m, n)$, and let $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n \ge 0$ be the eigenvalues of $A^{\mathsf T}A$. The **singular values** of $A$ are the $p$ numbers
$$ \sigma_i = \sqrt{\lambda_i} , \qquad i = 1, \dots, p , $$
in the order $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_p \ge 0$.
:::

::: lean def:singular-value
:::

The eigenvalues are real and at least 0 by the spectral theorem and @exr:sym-ata, so the square roots exist. When $n > m$, the matrix $A^{\mathsf T}A$ of order $n$ has rank at most $m$, so its last $n - m$ eigenvalues are 0, and the definition leaves them out. @exr:svd-transpose shows that $A$ and $A^{\mathsf T}$ have the same singular values.

::: example ex:svd-first-values
For a diagonal matrix the singular values are the sizes of the diagonal entries. If $D = \begin{bmatrix} 2 & 0 \\ 0 & -3 \end{bmatrix}$, then $D^{\mathsf T}D = \operatorname{diag}(4, 9)$, so $\sigma_1 = 3$ and $\sigma_2 = 2$. The sign of $-3$ disappears in the square, and the order puts 3 first.

For the column $\mathbf{a} = (1, 2, 2)$, viewed as a $3 \times 1$ matrix, $\mathbf{a}^{\mathsf T}\mathbf{a} = 9$ is a $1 \times 1$ matrix. There is one singular value, $\sigma_1 = 3 = \lVert \mathbf{a} \rVert$.
:::

## The image of the circle

In the example the images $A\mathbf{v}_1 = (3, 9)/\sqrt2$ and $A\mathbf{v}_2 = (-3, 1)/\sqrt2$ are perpendicular, since $-9 + 9 = 0$. This is not an accident. By @eq:transpose-dot, for any two eigenvectors $\mathbf{v}_i$, $\mathbf{v}_j$ of $A^{\mathsf T}A$,
$$ (A\mathbf{v}_i) \cdot (A\mathbf{v}_j) = \mathbf{v}_i^{\mathsf T}A^{\mathsf T}A\mathbf{v}_j = \lambda_j\,\mathbf{v}_i \cdot \mathbf{v}_j . $$ {#eq:svd-images-orthogonal}
For orthonormal eigenvectors the right side is $0$ when $i \neq j$, and it is $\lambda_i = \sigma_i^2$ when $i = j$. So the images $A\mathbf{v}_i$ are perpendicular with the lengths $\sigma_i$. When $\sigma_i > 0$ we write $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$ with a unit vector $\mathbf{u}_i$. In the example, $\mathbf{u}_1 = (1, 3)/\sqrt{10}$ and $\mathbf{u}_2 = (-3, 1)/\sqrt{10}$.

::: proposition prop:ellipse (The image of the unit sphere)
Let $A$ be an invertible $n \times n$ matrix with singular values $\sigma_1 \ge \dots \ge \sigma_n$. There are orthonormal bases $\mathbf{v}_1, \dots, \mathbf{v}_n$ and $\mathbf{u}_1, \dots, \mathbf{u}_n$ of $\mathbb{R}^n$ with $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$. The image of the unit sphere under $A$ is the ellipsoid
$$ \frac{z_1^2}{\sigma_1^2} + \frac{z_2^2}{\sigma_2^2} + \dots + \frac{z_n^2}{\sigma_n^2} = 1 , $$
where $z_1, \dots, z_n$ are the coordinates in the basis $\mathbf{u}_1, \dots, \mathbf{u}_n$. Its semi-axes are $\sigma_1\mathbf{u}_1, \dots, \sigma_n\mathbf{u}_n$.
:::

::: proof
By the spectral theorem (@thm:spectral-real), the symmetric matrix $A^{\mathsf T}A$ has an orthonormal basis of eigenvectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ with the eigenvalues $\sigma_1^2 \ge \dots \ge \sigma_n^2$. If some $\sigma_i$ were 0, then $\lVert A\mathbf{v}_i \rVert = 0$ by @eq:svd-images-orthogonal, and $A$ would not be invertible. So every $\sigma_i > 0$, and $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$ are $n$ orthonormal vectors by @eq:svd-images-orthogonal, a basis of $\mathbb{R}^n$.

A unit vector is $\mathbf{x} = y_1\mathbf{v}_1 + \dots + y_n\mathbf{v}_n$ with $y_1^2 + \dots + y_n^2 = 1$, by @prop:orth-parseval. Its image is
$$ A\mathbf{x} = y_1\sigma_1\mathbf{u}_1 + \dots + y_n\sigma_n\mathbf{u}_n , $$
with the coordinates $z_i = \sigma_iy_i$ in the basis of the $\mathbf{u}_i$. Then $\sum z_i^2/\sigma_i^2 = \sum y_i^2 = 1$. Conversely, a point with coordinates $z_i$ on the ellipsoid is the image of the unit vector with $y_i = z_i/\sigma_i$.
:::

::: lean prop:ellipse
:::

The proposition works in every dimension. @fig:svd-sphere-3d draws it in $\mathbb{R}^3$: three perpendicular unit vectors on the sphere go to the three axes of an ellipsoid. For a matrix that is not invertible, some $\sigma_i$ are 0, and the ellipsoid is flat in those directions: the sphere goes to a filled ellipse, a segment or a point.

::: figure fig:svd-sphere-3d {fig=a1-svd-sphere-3d width=0.95}
A $3 \times 3$ matrix $A$ with the singular values $2.2$, $1.3$ and $0.5$. (a) The unit sphere with the right singular vectors $\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3$. (b) Its image, an ellipsoid with the semi-axes $\sigma_1\mathbf{u}_1, \sigma_2\mathbf{u}_2, \sigma_3\mathbf{u}_3$. Lines on the back are lighter.
:::

::: pitfall pit:svd-not-eigenvalues
The singular values are not the sizes of the eigenvalues. The matrix $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ has the eigenvalues 3 and 5, but the singular values $3\sqrt5 \approx 6.71$ and $\sqrt5 \approx 2.24$. Eigenvalues describe the directions that a square matrix keeps, and singular values describe the directions it stretches most and least. For a symmetric matrix the singular values are the sizes $\lvert \lambda_i \rvert$ of the eigenvalues, as @exr:svd-symmetric shows.
:::

::: check chk:svd-circle
1. Find the singular values of $\begin{bmatrix} 0 & 2 \\ 3 & 0 \end{bmatrix}$ and the unit vectors $\mathbf{x}$ at which $\lVert A\mathbf{x} \rVert$ is largest.
2. Find the singular values of the row $\begin{bmatrix} 3 & 4 \end{bmatrix}$.
3. The singular values of an invertible $2 \times 2$ matrix are 4 and 1. What is the area of the image of the unit disc?
:::
