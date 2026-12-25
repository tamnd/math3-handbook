---
title: Positive definite kernels
---

An inner product of features gives Gram matrices that are positive semidefinite. This section takes that property as the definition, finds rules that make new kernels from old ones, and proves that the Gaussian kernel has the property. @sec:krn-rkhs proves that the property is enough: each such function is an inner product of a feature map.

## The definition

Throughout, $\mathcal{X}$ is a nonempty set, the set of possible data points. Often $\mathcal{X} = \mathbb{R}^p$, but it can also be a set of strings or of graphs.

::: definition def:krn-kernel (Positive definite kernel)
A function $k \colon \mathcal{X} \times \mathcal{X} \to \mathbb{R}$ is a **positive definite kernel** on $\mathcal{X}$ if $k(x, y) = k(y, x)$ for all $x, y$, and if for every $n \ge 1$ and all points $x_1, \dots, x_n \in \mathcal{X}$ the Gram matrix $K \in \mathbb{R}^{n \times n}$ with $K_{ij} = k(x_i, x_j)$ is positive semidefinite (@def:positive-semidefinite). That is, for all $c \in \mathbb{R}^n$,
$$ c^{\mathsf T} K c = \sum_{i = 1}^n \sum_{j = 1}^n c_i c_j \, k(x_i, x_j) \ge 0 . $$ {#eq:krn-psd}
:::

::: lean def:krn-kernel
:::

The name is a tradition. The Gram matrices need only be positive semidefinite, and some authors say positive semidefinite kernel for the same notion. With $n = 1$ the definition gives $k(x, x) \ge 0$. With $n = 2$ the matrix has a nonnegative determinant, so $k(x, y)^2 \le k(x, x) \, k(y, y)$, the Cauchy-Schwarz inequality of the kernel.

Not every symmetric function is a kernel. The squared distance $k(x, y) = \lVert x - y \rVert^2$ has the Gram matrix $\begin{pmatrix} 0 & d \\ d & 0 \end{pmatrix}$ at two points with $d = \lVert x - y \rVert^2 > 0$. Its determinant is $-d^2 < 0$, so it has a negative eigenvalue.

## New kernels from old

The basic example is an inner product of features. The rest come from it by sums, products and limits. Products need a theorem of Schur on the entrywise product $(A \circ B)_{ij} = A_{ij} B_{ij}$ of two matrices of the same size.

::: theorem thm:krn-schur (Schur product theorem)
If $A, B \in \mathbb{R}^{n \times n}$ are positive semidefinite, then so is $A \circ B$.
:::

::: proof
By the spectral theorem (@thm:spectral-real), $B = \sum_{l = 1}^n \mu_l v_l v_l^{\mathsf T}$ with eigenvalues $\mu_l \ge 0$ and orthonormal eigenvectors $v_l$. Then $B_{ij} = \sum_l \mu_l v_{li} v_{lj}$, and for $c \in \mathbb{R}^n$
$$ c^{\mathsf T} (A \circ B) c = \sum_{l = 1}^n \mu_l \sum_{i, j} (c_i v_{li}) A_{ij} (c_j v_{lj}) = \sum_{l = 1}^n \mu_l \, (c \circ v_l)^{\mathsf T} A \, (c \circ v_l) \ge 0 , $$
since each $\mu_l \ge 0$ and each quadratic form of $A$ is nonnegative.
:::

::: lean thm:krn-schur
:::

::: proposition prop:krn-closure (Rules for kernels)
Let $k_1$ and $k_2$ be positive definite kernels on $\mathcal{X}$.

1. If $\varphi$ maps $\mathcal{X}$ into an inner product space $V$, then $k(x, y) = \langle \varphi(x), \varphi(y) \rangle$ is a positive definite kernel.
2. For $a, b \ge 0$, the function $a k_1 + b k_2$ is a positive definite kernel.
3. The product $k_1(x, y) \, k_2(x, y)$ is a positive definite kernel.
4. If positive definite kernels $k_m$ converge to $k(x, y)$ at each pair $(x, y)$, then $k$ is a positive definite kernel.
5. If $q(t) = \sum_m a_m t^m$ is a polynomial with all $a_m \ge 0$, then $q(k_1(x, y))$ is a positive definite kernel, and so is $\exp(k_1(x, y))$.
6. For each function $f \colon \mathcal{X} \to \mathbb{R}$, the function $f(x) \, k_1(x, y) \, f(y)$ is a positive definite kernel.
:::

::: proof
Symmetry is clear in each part. Fix points $x_1, \dots, x_n$, a vector $c \in \mathbb{R}^n$, and let $K_1$ and $K_2$ be the Gram matrices of $k_1$ and $k_2$.

1. $\sum_{i, j} c_i c_j \langle \varphi(x_i), \varphi(x_j) \rangle = \big\lVert \sum_i c_i \varphi(x_i) \big\rVert^2 \ge 0$, by the linearity of the inner product in each slot.
2. $c^{\mathsf T} (a K_1 + b K_2) c = a \, c^{\mathsf T} K_1 c + b \, c^{\mathsf T} K_2 c \ge 0$.
3. The Gram matrix of the product is $K_1 \circ K_2$, which is positive semidefinite by @thm:krn-schur.
4. Each quadratic form $\sum_{i, j} c_i c_j k_m(x_i, x_j)$ is at least 0, and a limit of numbers that are at least 0 is at least 0.
5. The constant function 1 is a kernel by part 1, with $\varphi(x) = 1 \in \mathbb{R}$. By part 3 and induction, each power $k_1^m$ is a kernel, and by part 2 so is $q(k_1)$. The partial sums of $\exp(t) = \sum_m t^m / m!$ have nonnegative coefficients and converge at each $t$, so part 4 gives $\exp(k_1)$.
6. Let $F$ be the diagonal matrix with the entries $f(x_i)$. The Gram matrix is $F K_1 F$, and $c^{\mathsf T} F K_1 F c = (F c)^{\mathsf T} K_1 (F c) \ge 0$.
:::

::: lean prop:krn-closure
:::

Part 1 with $\varphi(x) = x$ shows that the linear kernel $\langle x, y \rangle$ on $\mathbb{R}^p$ is positive definite. Its Gram matrix is the Gram matrix $X X^{\mathsf T}$ of Chapter 1 (@def:dmx-gram). With parts 2 and 5, the polynomial kernel $(\langle x, y \rangle + r)^d$ is positive definite for $r \ge 0$ and each degree $d$. For $r = 0$ and $d = 2$ in the plane it is the inner product of the features $(x_1^2, \sqrt2 \, x_1 x_2, x_2^2)$, as @exr:krn-square-features shows.

## The Gaussian kernel

For a width $\sigma > 0$, the **Gaussian kernel** on $\mathbb{R}^p$ is
$$ k(x, y) = \exp\Big( -\frac{\lVert x - y \rVert^2}{2 \sigma^2} \Big) . $$ {#eq:krn-gaussian}
It depends only on the distance of the two points. It equals 1 when $x = y$ and decreases to 0 as the points move apart, on the scale $\sigma$.

::: proposition prop:krn-gaussian (The Gaussian kernel is positive definite)
For each $\sigma > 0$, the Gaussian kernel @eq:krn-gaussian is a positive definite kernel on $\mathbb{R}^p$.
:::

::: proof
Expand the square, $\lVert x - y \rVert^2 = \lVert x \rVert^2 - 2 \langle x, y \rangle + \lVert y \rVert^2$. Then
$$ k(x, y) = f(x) \, \exp\Big( \frac{\langle x, y \rangle}{\sigma^2} \Big) \, f(y) , \qquad f(x) = \exp\Big( -\frac{\lVert x \rVert^2}{2 \sigma^2} \Big) . $$
The function $\langle x, y \rangle / \sigma^2$ is a positive multiple of the linear kernel, so it is a kernel by parts 1 and 2 of @prop:krn-closure. Its exponential is a kernel by part 5, and the factors $f(x)$ and $f(y)$ keep this by part 6.
:::

::: lean prop:krn-gaussian
:::

The proof gives a feature map of infinite dimension. The series of the exponential has the term $\langle x, y \rangle^m / (\sigma^{2m} m!)$ for each degree $m$, an inner product of the monomials of degree $m$, with weights that fall fast with the degree.

@fig:krn-kernels draws the functions $k(\cdot, y)$ of three kernels on the line. A sum $\sum_i \alpha_i k(\cdot, x_i)$ of linear functions is again linear, while a sum of bumps can take almost any shape. This is why the Gaussian kernel can fit curved boundaries and curved trends.

::: figure fig:krn-kernels {fig=c5-krn-kernels width=0.95}
The functions $x \mapsto k(x, y)$ on $[-2, 2]$ for $y = -1$, $0.5$ and $1$. (a) The linear kernel $xy$. (b) The polynomial kernel $(1 + xy)^2$, which equals 1 at $x = 0$. The curves for $y = -1$ and $y = 1$ reach 9 at one end. (c) The Gaussian kernel of width 1, a bump of height 1 centred at $y$.
:::

## The width

The width sets what counts as near. For a feature map $\varphi$ of the Gaussian kernel, $k(x, x) = 1$ puts the features on the unit sphere, and
$$ \lVert \varphi(x) - \varphi(y) \rVert^2 = k(x, x) + k(y, y) - 2 k(x, y) = 2 - 2 k(x, y) . $$
Two points at distance much less than $\sigma$ have features close together. Two points at distance much more than $\sigma$ have nearly orthogonal features.

@fig:krn-gram shows the Gram matrix of 40 points of the rings for three widths. As $\sigma \to 0$ it tends to the identity, and as $\sigma \to \infty$ to the matrix of all ones. Neither limit holds information about the data. A useful width lies between the distances within a group and the distances between groups.

::: figure fig:krn-gram {fig=c5-krn-gram width=0.95}
The Gaussian Gram matrix of 40 points of the simulated rings, 20 of each ring, sorted by angle, for the widths $\sigma = 0.3$, 1 and 3. A cell is dark when the entry is near 1 and white when it is near 0. (a) $\sigma = 0.3$: a band along the diagonal, with all entries between the rings below $10^{-4}$. (b) $\sigma = 1$: the inner ring forms a darker block than the entries between the rings, and the largest entry between the rings is 0.285. (c) $\sigma = 3$: every entry between the rings is at least 0.377.
:::

::: check chk:krn-kernels
1. Show that $k(x, y) = \min(x, y)$ on $\{1, 2\}$ has a positive semidefinite Gram matrix at the points 1 and 2.
2. Is $k(x, y) = \langle x, y \rangle - 1$ a positive definite kernel on $\mathbb{R}^p$? Try one point.
3. For the Gaussian kernel of width $\sigma$, at what distance is $k(x, y) = 1/2$?
:::
