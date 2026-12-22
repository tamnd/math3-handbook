---
title: Exercises
---

::: exercise exr:cip-inner-c2 {level=1}
Let $z = (2 - i, 3i)$ and $w = (1 + i, 1)$ in $\mathbb{C}^2$.

1. Compute $\langle z, w \rangle$, $\langle w, z \rangle$, $\lVert z \rVert$ and $\lVert w \rVert$, and check the Cauchy-Schwarz inequality.
2. Compute $\langle iz, w \rangle$ and $\langle z, iw \rangle$, and compare with part 1.
:::

::: exercise exr:cip-conjugate-transpose {level=1}
Let $A = \begin{pmatrix} 1 & 2i & 0 \\ 3 & 1 - i & i \end{pmatrix}$. Find $A^*$, compute $AA^*$, and check that $AA^*$ is Hermitian.
:::

::: exercise exr:cip-unitary-check {level=1}
Which of these matrices are unitary? Use test 6 of @thm:cip-unitary-equivalent.

1. $\frac12\begin{pmatrix} 1 + i & 1 - i \\ 1 - i & 1 + i \end{pmatrix}$
2. $\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$
3. $\frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ i & -i \end{pmatrix}$
4. $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$

For the matrix of part 2, find the eigenvalues and check that they lie on the unit circle.
:::

::: exercise exr:cip-orthonormal-coords {level=1}
Show that $e_1 = (1, i)/\sqrt2$ and $e_2 = (i, 1)/\sqrt2$ form an orthonormal basis of $\mathbb{C}^2$. Find the coordinates of $v = (3, 1 + i)$ with two inner products, check Parseval's identity @eq:cip-parseval, and rebuild $v$ from its coordinates.
:::

::: exercise exr:cip-adjoint-poly {level=2}
Let $V$ be the space of the polynomials $a + bx$ with complex coefficients, with $\langle p, q \rangle = \int_0^1 \overline{p(x)}\,q(x)\,dx$, and let $Dp = p'$.

1. Check that $e_1 = 1$ and $e_2 = \sqrt3\,(2x - 1)$ form an orthonormal basis of $V$.
2. Find the matrix of $D$ in this basis, then the matrix of $D^*$, and the polynomial $D^*1$.
3. Check your answer: $\langle D^*1, p \rangle = \langle 1, Dp \rangle$ for every $p$ in $V$.
4. @ex:cip-derivative found $D^* = -D$ on trigonometric polynomials. Explain why this fails here.
:::

::: exercise exr:cip-hermitian-skew {level=2}
1. Show that $A^*A$ and $AA^*$ are Hermitian for every complex matrix $A$, and that $A - A^*$ is skew-Hermitian.
2. Find the Cartesian decomposition $T = A + iB$ of $T = \begin{pmatrix} i & 2 \\ 0 & 1 \end{pmatrix}$.
3. Show that the diagonal entries of a skew-Hermitian matrix lie on the imaginary axis.
:::

::: exercise exr:cip-dft-four {level=2 compute=true}
Find the discrete Fourier transform of order 4 of each vector, and explain each answer with the Fourier basis $f_0, f_1, f_2, f_3$.

1. $(1, 0, 0, 0)$
2. $(0, 1, 0, 0)$
3. $(1, -1, 1, -1)$
4. $(1, i, -1, -i)$
:::

::: exercise exr:cip-riesz-functional {level=2}
1. Find the Riesz vector $u$ of the functional $\varphi(z) = z_1 + (1 + i)z_2 - iz_3$ on $\mathbb{C}^3$. Find the largest value of $|\varphi(z)|$ on the unit vectors $z$, and a unit vector where it occurs.
2. On the space of @exr:cip-adjoint-poly, find the Riesz vector of $\varphi(p) = p(1)$. Relate it to @ex:cip-riesz-poly by the change $x \mapsto 1 - x$.
:::

::: exercise exr:cip-gram-schmidt-c3 {level=2 compute=true}
Run @alg:cip-gram-schmidt by hand on $a_1 = (1, 0, i)$, $a_2 = (i, 1, 0)$ and $a_3 = (0, 0, 1)$. Write the result as $A = QR$, check $Q^*Q = I$, and check your numbers with the function `GramSchmidt` of the package `cqr`.
:::

::: exercise exr:cip-parallelogram {level=2}
1. Prove the parallelogram law $\lVert u + v \rVert^2 + \lVert u - v \rVert^2 = 2\lVert u \rVert^2 + 2\lVert v \rVert^2$ in a complex inner product space.
2. On $\mathbb{C}^2$ put $\lVert z \rVert_\infty = \max(|z_1|, |z_2|)$. Show that the parallelogram law fails for $u = (1, 0)$ and $v = (0, 1)$. Explain why no Hermitian inner product has $\lVert \cdot \rVert_\infty$ as its length.
:::

::: exercise exr:cip-polarization-real {level=3 lean=true}
1. In a real inner product space, prove $\langle u, v \rangle = \frac14\left(\lVert u + v \rVert^2 - \lVert u - v \rVert^2\right)$.
2. In a complex inner product space, show that the same right side equals $\operatorname{Re}\langle u, v \rangle$, and that $\operatorname{Im}\langle u, v \rangle = \operatorname{Re}\langle iu, v \rangle$.
3. Use part 2 to give a second proof of @prop:cip-polarization.
:::

::: lean exr:cip-polarization-real
:::

::: exercise exr:cip-kernel-range {level=3 lean=true}
Let $T : V \to W$ be a linear map between finite-dimensional complex inner product spaces.

1. Prove $\operatorname{range} T^* = (\ker T)^{\perp}$ from the first equation of @eq:cip-kernel-range.
2. Show that $T$ is injective if and only if $T^*$ is surjective.
3. Show that $\ker T^*T = \ker T$, and deduce that $T^*T$ and $T$ have the same rank.
:::

::: lean exr:cip-kernel-range
:::

::: exercise exr:cip-gram-psd {level=3}
Let $v_1, \dots, v_m$ be vectors of a complex inner product space, and let $G$ be the $m \times m$ matrix with the entries $G_{jk} = \langle v_j, v_k \rangle$, the Gram matrix of the list.

1. Show that $G$ is Hermitian.
2. Show that $c^*Gc = \lVert c_1v_1 + \dots + c_mv_m \rVert^2$ for every $c$ in $\mathbb{C}^m$, so $c^*Gc \ge 0$.
3. Show that $G$ is invertible if and only if $v_1, \dots, v_m$ are linearly independent.
4. For $m = 2$, show that $\det G \ge 0$ is the Cauchy-Schwarz inequality.
:::

::: exercise exr:cip-unitary-hermitian {level=3}
1. Let $P$ be the orthogonal projection on a subspace $U$ of $V$. Show that $P^* = P$ and that $U_P = 2P - I$ is both unitary and self-adjoint. Describe $U_P$ in words.
2. Conversely, let $S$ be both unitary and self-adjoint. Show that $S^2 = I$, that the eigenvalues of $S$ are among $1$ and $-1$, and that $P = (S + I)/2$ is an orthogonal projection.
:::

::: exercise exr:cip-convolution {level=3 compute=true}
For $x$ and $y$ in $\mathbb{C}^N$ the cyclic convolution is the vector $x \ast y$ with the entries $(x \ast y)_j = \sum_{m=0}^{N-1} x_m\,y_{(j - m) \bmod N}$.

1. Let $X$, $Y$ and $Z$ be the discrete Fourier transforms of $x$, $y$ and $x \ast y$. Show that $Z_k = \sqrt N\,X_kY_k$.
2. A circulant matrix $C$ has the entries $C_{jm} = c_{(j - m) \bmod N}$, so $Cy = c \ast y$. Deduce that each Fourier vector $f_k$ is an eigenvector of $C$, and find its eigenvalue.
3. Check part 1 in Go with the function `DFT` for random vectors of order 16.
:::

::: exercise exr:cip-numerical-range {level=4 source=toeplitz1918}
Prove the theorem of Toeplitz [@toeplitz1918] and Hausdorff [@hausdorff1919]: the numerical range $W(T)$ of an operator $T$ on a finite-dimensional complex inner product space is convex. Take two points $\alpha = \langle u, Tu \rangle$ and $\beta = \langle v, Tv \rangle$ of $W(T)$, with unit vectors $u$ and $v$, and show that the segment from $\alpha$ to $\beta$ lies in $W(T)$.
:::

::: exercise exr:cip-fft {level=4 compute=true source=cooley1965}
Let $N$ be even, and let $E$ and $O$ be the unitary discrete Fourier transforms of order $N/2$ of the vectors $(x_0, x_2, \dots, x_{N-2})$ and $(x_1, x_3, \dots, x_{N-1})$.

1. Show that for $0 \le k < N/2$, with $\omega = e^{2\pi i/N}$,
$$ X_k = \frac{E_k + \omega^{-k}O_k}{\sqrt2}, \qquad X_{k + N/2} = \frac{E_k - \omega^{-k}O_k}{\sqrt2} . $$
2. Use part 1 again and again to compute the transform of order $N = 2^p$ with about $N\log_2 N$ complex multiplications.
3. Write the method in Go, test it against `DFT` for $N$ up to 1024, and compare the running times.
:::

## Talk about it

- Explain to a friend, with the vector $(1, i)$, why the dot product of A1 cannot measure complex lengths.
- Discuss why the adjoint needs an inner product while the dual map of Chapter 3 does not.
- A small project: take the discrete Fourier transform of a short sound with the package `fourier`, keep the largest tenth of the coefficients, and transform back. Use @eq:cip-parseval to explain what you lose.
