---
title: Rotations and toral maps
---

The torus $\mathbb{T}^d$ is the cube $[0, 1)^d$ with addition modulo $1$ in each coordinate, and its measure is Lebesgue measure $m$. For $d = 1$ it is the circle $\mathbb{T}$. In this section $A$ is a matrix, and in all others it is a set.

::: example ex:mps-rotation (Rotations and translations)
For $\alpha \in \mathbb{R}^d$ the map $R_\alpha x = x + \alpha \bmod 1$ on $\mathbb{T}^d$ is a *translation*, and for $d = 1$ it is the *rotation* by $\alpha$. It keeps $m$. To see this, extend $f \ge 0$ on $\mathbb{T}^d$ to a periodic function on $\mathbb{R}^d$. The integral of such a function is the same over each cube of side $1$, so
$$ \int_{[0,1)^d} f(x + \alpha) \, dx = \int_{\alpha + [0,1)^d} f(x) \, dx = \int_{[0,1)^d} f(x) \, dx . $$
The inverse is $R_{-\alpha}$, so the system is invertible.
:::

A matrix can fold the torus several times over itself, and then this argument is not enough. Fourier coefficients do the work. For $k \in \mathbb{Z}^d$ let
$$ e_k(x) = e^{2 \pi i \, k \cdot x} , \qquad x \in \mathbb{T}^d . $$ {#eq:mps-waves}
We call these functions waves. They satisfy $\int e_0 \, dm = 1$ and $\int e_k \, dm = 0$ for $k \ne 0$, since the integral over a coordinate $x_j$ with $k_j \ne 0$ is $0$.

::: lemma lem:mps-fourier (Fourier coefficients fix a measure)
Let $\nu$ be a probability on the Borel sets of $\mathbb{T}^d$ with $\int e_k \, d\nu = 0$ for each $k \in \mathbb{Z}^d$ with $k \ne 0$. Then $\nu = m$. The waves $e_k$ form an orthonormal basis of $L^2(\mathbb{T}^d, m)$.
:::

::: proof
The finite linear combinations of waves form an algebra of continuous functions on the compact space $\mathbb{T}^d$. It contains the constants and the complex conjugates of its elements, and it separates points. By @thm:sw-complex it is dense in $C(\mathbb{T}^d, \mathbb{C})$ for the maximum norm. The probabilities $\nu$ and $m$ give the same integral to each wave, so to each combination, and by uniform limits to each continuous function. By @thm:rmk-riesz they are equal.

The waves are orthonormal, since $e_k \overline{e_l} = e_{k - l}$. The continuous functions are dense in $L^2$ (@thm:rmk-cc-dense), and a limit in the maximum norm is a limit in $L^2$. So the combinations of waves are dense in $L^2$.
:::

Let $A$ be a $d \times d$ matrix of integers. If $x \in \mathbb{R}^d$ changes by an integer vector, then $Ax$ changes by an integer vector. So
$$ T \colon \mathbb{T}^d \to \mathbb{T}^d , \qquad T x = Ax \bmod 1 $$ {#eq:mps-toral}
is well defined and continuous. It is the **toral endomorphism** of $A$. For $d = 1$ and $A = (2)$ it is the doubling map.

::: theorem thm:mps-toral (Toral maps)
Let $T$ be the toral endomorphism of a $d \times d$ matrix $A$ of integers.

1. $T$ keeps $m$ exactly if $\det A \ne 0$.
2. If $\det A \ne 0$, the system $(\mathbb{T}^d, m, T)$ is invertible exactly if $\lvert \det A \rvert = 1$.
:::

::: proof
1. From $k \cdot Ax = A^{\mathsf T} k \cdot x$ we get
$$ e_k \circ T = e_{A^{\mathsf T} k} . $$ {#eq:mps-wave-toral}
Let $\det A \ne 0$ and $k \ne 0$. Then $A^{\mathsf T} k \ne 0$, so $\int e_k \, d(T_*m) = \int e_{A^{\mathsf T} k} \, dm = 0$. By @lem:mps-fourier the image measure is $m$. If $\det A = 0$, the system $A^{\mathsf T} k = 0$ has a rational solution $k \ne 0$, and a multiple of it is an integer vector. For this $k$ we have $e_k \circ T = 1$. So $\int e_k \circ T \, dm = 1$, but $\int e_k \, dm = 0$, and $T$ does not keep $m$.
2. If $\lvert \det A \rvert = 1$, the inverse matrix has integer entries by the formula with cofactors. So $x \mapsto A^{-1} x \bmod 1$ is well defined, and it is a continuous inverse of $T$. Let $\lvert \det A \rvert \ge 2$. The matrix $A^{-1}$ has the determinant $1 / \det A$, which is not an integer. So a column $h$ of $A^{-1}$ is not an integer vector, but $Ah$ is a column of the unit matrix. This gives $h \ne 0$ in $\mathbb{T}^d$ and $T(x + h) = T x$ for each $x$. If $X'$ has the measure $1$, then so has $X' \cap (X' - h)$. For a point $x$ of this set, $x$ and $x + h$ are two points of $X'$ with the same image. So $T$ is not one-to-one on $X'$.
:::

::: example ex:mps-toral (One preimage and six)
The [[hyperbolic-toral-automorphism|cat map]] of @def:sst-cat-map has the matrix with the rows $(2, 1)$ and $(1, 1)$ and the determinant $1$. So it keeps $m$ and is invertible, and each point has one preimage. @fig:mps-cat shows how it works: the matrix shears the unit square into a long parallelogram of area $1$, and the pieces of it go back into the square and fill it without overlap.

The matrix $\operatorname{diag}(2, 3)$ has the determinant $6$. Its map keeps $m$ and is not invertible. The preimages of $(u, v)$ are the points $\left( \frac{u + i}{2}, \frac{v + j}{3} \right)$ with $i \in \{0, 1\}$ and $j \in \{0, 1, 2\}$. These are $6$ points. @exr:mps-det-preimages shows that $T$ takes each value $\lvert \det A \rvert$ times.
:::

::: figure fig:mps-cat {fig=n16-mps-cat width=0.95}
The cat map. Left: the image of the unit square under the matrix, cut by the lines of the integer grid into four pieces. Right: the same pieces after reduction modulo $1$. They fill the unit square, and each point is covered once.
:::

::: check chk:mps-torus
1. Why does @thm:mps-toral need integer entries?
2. For which matrices $A$ is the toral map the identity, and for which is it constant?
3. Compute $\int \cos(2 \pi (3x + 5y)) \, d(T_*m)$ for the cat map $T$.
:::
