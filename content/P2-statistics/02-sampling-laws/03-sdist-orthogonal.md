---
title: Orthogonal maps of normal vectors
---

The density of a standard normal vector $\mathbf{Z}$ in $\mathbb{R}^n$ is
$$ \prod_{i=1}^n \frac{1}{\sqrt{2\pi}} e^{-z_i^2/2} = (2\pi)^{-n/2} e^{-\lVert \mathbf{z} \rVert^2 / 2} . $$
It depends on the point $\mathbf{z}$ only through its length. So the law has no preferred direction: a rotation of the space does not change it. This section turns this remark into a tool. In the coordinates of any orthonormal basis, a standard normal vector still has independent standard normal coordinates. This is the fact behind every result of the next two sections.

## Rotations keep the standard normal law

::: proposition prop:sdist-orthogonal-invariance (Orthogonal invariance)
Let $\mathbf{Z}$ be a standard normal vector in $\mathbb{R}^n$ and let $Q$ be an orthogonal $n \times n$ matrix. Then $Q\mathbf{Z}$ is a standard normal vector. More generally, if $\mathbf{X} \sim \mathcal{N}_n(\boldsymbol{\mu}, \sigma^2 I)$, then $Q\mathbf{X} \sim \mathcal{N}_n(Q\boldsymbol{\mu}, \sigma^2 I)$.
:::

::: proof
By @thm:sdist-mvn-affine, $Q\mathbf{X}$ is normal with the mean $Q\boldsymbol{\mu}$ and the covariance matrix $Q(\sigma^2 I)Q^{\mathsf T} = \sigma^2 QQ^{\mathsf T} = \sigma^2 I$, since $Q$ is orthogonal (@def:orthogonal-matrix). The first statement is the case $\boldsymbol{\mu} = \mathbf{0}$, $\sigma = 1$.
:::

@fig:sdist-rotation shows the proposition on a cloud of points. The rotated cloud has the same circular shape, and no test can tell it from a fresh sample. The proposition needs a covariance matrix of the form $\sigma^2 I$. For another $\Sigma$, the covariance matrix $Q\Sigma Q^{\mathsf T}$ of $Q\mathbf{X}$ is in general not $\Sigma$, and a rotation turns the axes of the ellipses of @fig:sdist-mvn-contours.

::: figure fig:sdist-rotation {fig=p2-sdist-rotation width=1}
Left: 1500 draws of a standard normal vector $\mathbf{Z}$ in the plane, with three points marked. Right: the same draws after the rotation $Q$ by $50^\circ$, with the three marked points moved along circular arcs. The two clouds have the same law. For each cloud, the sample variances of the two coordinates and their sample correlation are within 0.08 of 1, 1 and 0.
:::

Let $\mathbf{u}_1, \ldots, \mathbf{u}_n$ be an orthonormal basis of $\mathbb{R}^n$ (@def:orthonormal). The coordinates of $\mathbf{Z}$ in this basis are the numbers $\mathbf{u}_i^{\mathsf T}\mathbf{Z}$, and they are the components of $Q\mathbf{Z}$, where $Q$ is the matrix with the rows $\mathbf{u}_i^{\mathsf T}$. This $Q$ is orthogonal, so the proposition gives:

$$ \text{the coordinates } \mathbf{u}_1^{\mathsf T}\mathbf{Z}, \ldots, \mathbf{u}_n^{\mathsf T}\mathbf{Z} \text{ are independent and } \mathcal{N}(0, 1) . $$ {#eq:sdist-coordinates}

::: example ex:sdist-sum-difference (The sum and the difference of two measurements)
Sara measures a length twice. Her two readings $X_1$ and $X_2$ are independent and $\mathcal{N}(\mu, \sigma^2)$. Take the orthonormal basis $\mathbf{u}_1 = \frac{1}{\sqrt 2}(1, 1)^{\mathsf T}$, $\mathbf{u}_2 = \frac{1}{\sqrt 2}(1, -1)^{\mathsf T}$, the axes turned by $45^\circ$ and one of them reversed. By @prop:sdist-orthogonal-invariance the two coordinates
$$ \frac{X_1 + X_2}{\sqrt 2} \sim \mathcal{N}(\sqrt 2 \, \mu, \sigma^2) , \qquad \frac{X_1 - X_2}{\sqrt 2} \sim \mathcal{N}(0, \sigma^2) $$
are independent. So the mean $\overline{X} = \frac{X_1 + X_2}{2}$ is independent of the difference $X_1 - X_2$, and so of the sample variance $S^2 = \frac{(X_1 - X_2)^2}{2}$. This is the case $n = 2$ of the main theorem of @sec:sdist-normal-sample. The law of $S^2$ is also visible: $\frac{S^2}{\sigma^2} = \big(\frac{X_1 - X_2}{\sqrt 2 \, \sigma}\big)^2$ is the square of a standard normal variable.
:::

## Projections onto orthogonal subspaces

The coordinates of @eq:sdist-coordinates can be grouped. Let $L_1, \ldots, L_m$ be subspaces of $\mathbb{R}^n$ that are pairwise orthogonal and together span $\mathbb{R}^n$, so that $\mathbb{R}^n = L_1 \oplus \cdots \oplus L_m$. Let $P_j$ be the projection matrix onto $L_j$ (@prop:orth-projection-matrix). It is symmetric with $P_j^2 = P_j$, and $P_iP_j = 0$ for $i \ne j$, since the image of $P_j$ is orthogonal to $L_i$. A vector splits as $\mathbf{z} = P_1\mathbf{z} + \cdots + P_m\mathbf{z}$, with orthogonal parts.

::: corollary cor:sdist-independent-projections (Projections onto orthogonal subspaces are independent)
Let $\mathbf{Z}$ be a standard normal vector in $\mathbb{R}^n$ and let $P_1, \ldots, P_m$ be the projection matrices onto pairwise orthogonal subspaces $L_1, \ldots, L_m$. Then the vectors $P_1\mathbf{Z}, \ldots, P_m\mathbf{Z}$ are independent, and $P_j\mathbf{Z} \sim \mathcal{N}_n(\mathbf{0}, P_j)$.
:::

::: proof
Stack the vectors into one vector $B\mathbf{Z}$ of length $mn$, where $B$ is the $mn \times n$ matrix with the blocks $P_1, \ldots, P_m$ on top of each other. By @thm:sdist-mvn-affine, $B\mathbf{Z}$ is normal with the covariance matrix $BB^{\mathsf T}$, whose block $(i, j)$ is $P_iP_j^{\mathsf T} = P_iP_j$. For $i \ne j$ this block is 0, so the blocks $P_j\mathbf{Z}$ are independent by @thm:sdist-mvn-independence. The block $(j, j)$ is $P_j^2 = P_j$.
:::

In the language of statistics, $P_1\mathbf{Z}$ and $P_2\mathbf{Z}$ are uncorrelated pieces of the data, and for normal data uncorrelated pieces carry independent information. For a sample with the mean $\mu\mathbf{1}$, the vector $\mathbf{1} = (1, \ldots, 1)^{\mathsf T}$ spans the line where the mean lives. The projection onto this line holds $\overline{X}$, and the projection onto its orthogonal complement holds the deviations $X_i - \overline{X}$. @sec:sdist-normal-sample uses exactly this split.

## The Helmert matrix

An orthonormal basis that starts with the direction of $\mathbf{1}$ makes the split concrete. Friedrich Robert Helmert, a geodesist, used the following one in 1876 to find the law of the sample variance of normal errors [@helmert1876; @miller2026h].

::: definition def:sdist-helmert-matrix (Helmert matrix)
The **Helmert matrix** of order $n \ge 2$ is the $n \times n$ matrix $H$ with the first row $\frac{1}{\sqrt n}(1, 1, \ldots, 1)$ and, for $k = 1, \ldots, n - 1$, the row $k + 1$
$$ \mathbf{h}_{k+1}^{\mathsf T} = \frac{1}{\sqrt{k(k + 1)}} (\underbrace{1, \ldots, 1}_{k}, -k, 0, \ldots, 0) . $$
:::

The matrix is orthogonal. The first row has the length 1. The row $k + 1$ has the squared length $\frac{k + k^2}{k(k + 1)} = 1$, and its entries add to $k - k = 0$, so it is orthogonal to the first row. For $k < l$, the row $l + 1$ is constant, equal to $\frac{1}{\sqrt{l(l + 1)}}$, on the first $k + 1$ places, which hold all the nonzero entries of the row $k + 1$. So their product is that constant times $k - k = 0$. For $n = 4$:
$$ H = \begin{pmatrix} \frac12 & \frac12 & \frac12 & \frac12 \\ \frac{1}{\sqrt 2} & -\frac{1}{\sqrt 2} & 0 & 0 \\ \frac{1}{\sqrt 6} & \frac{1}{\sqrt 6} & -\frac{2}{\sqrt 6} & 0 \\ \frac{1}{\sqrt{12}} & \frac{1}{\sqrt{12}} & \frac{1}{\sqrt{12}} & -\frac{3}{\sqrt{12}} \end{pmatrix} . $$

Let $\mathbf{Y} = H\mathbf{x}$ for a data vector $\mathbf{x}$. The first coordinate is $Y_1 = \frac{1}{\sqrt n}\sum_i x_i = \sqrt n \, \overline{x}$. The coordinate $Y_{k+1}$ compares $x_{k+1}$ with the mean of $x_1, \ldots, x_k$: it is a multiple of $\overline{x}_k - x_{k+1}$. An orthogonal matrix keeps lengths (@prop:orthogonal-matrix), so $\sum_i Y_i^2 = \sum_i x_i^2$, and
$$ Y_2^2 + \cdots + Y_n^2 = \sum_{i=1}^n x_i^2 - n\overline{x}^2 = \sum_{i=1}^n (x_i - \overline{x})^2 . $$ {#eq:sdist-helmert-split}
The sum of squared deviations is a sum of $n - 1$ squares of coordinates that do not involve $\overline{x}$. @fig:sdist-helmert shows the geometry for $n = 3$.

::: figure fig:sdist-helmert {fig=p2-sdist-helmert width=0.8}
The data vector $\mathbf{x} = (1, 2, 6)^{\mathsf T}$ in $\mathbb{R}^3$, its projection $\overline{x}\mathbf{1} = (3, 3, 3)^{\mathsf T}$ onto the line of $\mathbf{1}$, and the residual $\mathbf{x} - \overline{x}\mathbf{1} = (-2, -1, 3)^{\mathsf T}$, which is orthogonal to $\mathbf{1}$. The squared lengths are $41 = 27 + 14$, and $14$ is the sum of the squared deviations, $2S^2$. The residual lies in the plane $x_1 + x_2 + x_3 = 0$, drawn as a light disc.
:::

Apply $H$ to a normal sample $\mathbf{X} \sim \mathcal{N}_n(\mu\mathbf{1}, \sigma^2 I)$. By @prop:sdist-orthogonal-invariance, $\mathbf{Y} = H\mathbf{X} \sim \mathcal{N}_n(H\mu\mathbf{1}, \sigma^2 I)$. The rows $2, \ldots, n$ of $H$ are orthogonal to $\mathbf{1}$, so $H\mathbf{1} = \sqrt n \, \mathbf{e}_1$. Hence $Y_1, \ldots, Y_n$ are independent, $Y_1 \sim \mathcal{N}(\sqrt n \, \mu, \sigma^2)$, and $Y_2, \ldots, Y_n$ are $\mathcal{N}(0, \sigma^2)$. Together with @eq:sdist-helmert-split, this is Helmert's proof of the theorem of @sec:sdist-normal-sample, which @exr:sdist-normal-sample-helmert asks you to finish.

::: check chk:sdist-orthogonal
1. Let $Z_1, Z_2$ be independent standard normal. Find the law of $(0.6Z_1 + 0.8Z_2, \, 0.8Z_1 - 0.6Z_2)$.
2. Compute $H\mathbf{x}$ for the Helmert matrix of order 4 and $\mathbf{x} = (2, 4, 4, 6)^{\mathsf T}$, and check @eq:sdist-helmert-split.
3. Let $\mathbf{X} \sim \mathcal{N}_2(\mathbf{0}, \Sigma)$ with $\Sigma$ diagonal with the entries 1 and 4. Is the law of $Q\mathbf{X}$ the same as the law of $\mathbf{X}$ for the rotation $Q$ by $90^\circ$?
:::
