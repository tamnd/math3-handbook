---
title: Solutions
---

## Check yourself

::: answer chk:cip-first-slot
A scalar leaves the first slot conjugated, so $\langle iu, v \rangle = \overline{i}(2 + i) = -i(2 + i) = 1 - 2i$. In the second slot it leaves unchanged: $\langle u, iv \rangle = i(2 + i) = -1 + 2i$. By conjugate symmetry $\langle v, u \rangle = 2 - i$.
:::

::: answer chk:cip-coordinates
$\langle e_1, v \rangle = \frac{1}{\sqrt2}(\overline{1} \cdot 1 + \overline{i} \cdot 0) = \frac{1}{\sqrt2}$, and in the same way $\langle e_2, v \rangle = \frac{1}{\sqrt2}$.
:::

::: answer chk:cip-riesz-c3
By @thm:cip-riesz with the standard basis, $u = (\overline{2}, \overline{0}, \overline{-i}) = (2, 0, i)$.
:::

::: answer chk:cip-adjoint-scalar
By @eq:cip-adjoint-rules, $(3iI)^* = \overline{3i}\,I^* = -3iI$. In general $(cI)^* = \overline{c}\,I$, so $(cI)^* = cI$ exactly when $c$ is real.
:::

::: answer chk:cip-unitary
Yes. The columns are $(1, i)/\sqrt2$ and $(i, 1)/\sqrt2$. Each has length 1, and their inner product is $\frac12(i - i) = 0$. Its eigenvalues are $(1 \pm i)/\sqrt2 = e^{\pm i\pi/4}$, on the unit circle.
:::

::: answer chk:cip-self-adjoint
Only the second. In the first, the entries across the diagonal are $i$ and $i$, which are not conjugates. In the third, the diagonal entry $i$ is not real.
:::

::: answer chk:cip-dft-constant
The constant vector is $\sqrt N\,f_0$, so its coordinates in the Fourier basis are $X = (\sqrt N, 0, \dots, 0)$. A constant signal holds only the wave of frequency 0. As a check, $\lVert X \rVert^2 = N = \lVert x \rVert^2$.
:::

## Exercises

::: solution exr:cip-inner-c2
1. $\langle z, w \rangle = (2 + i)(1 + i) + (-3i) \cdot 1 = (1 + 3i) - 3i = 1$, and $\langle w, z \rangle = \overline{1} = 1$. Next $\lVert z \rVert^2 = 5 + 9 = 14$ and $\lVert w \rVert^2 = 2 + 1 = 3$. Cauchy-Schwarz says $1 \le \sqrt{14}\sqrt3 = \sqrt{42} \approx 6.48$.
2. $\langle iz, w \rangle = \overline{i}\langle z, w \rangle = -i$ and $\langle z, iw \rangle = i\langle z, w \rangle = i$. The two differ, although $iz$ and $iw$ come from the same scalar.
:::

::: solution exr:cip-conjugate-transpose
$$ A^* = \begin{pmatrix} 1 & 3 \\ -2i & 1 + i \\ 0 & -i \end{pmatrix}, \qquad AA^* = \begin{pmatrix} 5 & 1 + 2i \\ 1 - 2i & 12 \end{pmatrix} . $$
The diagonal entries are real and the entries across the diagonal are conjugates, so $AA^*$ is Hermitian.
:::

::: solution exr:cip-unitary-check
1. Unitary. Each column has squared length $\frac14(2 + 2) = 1$, and the columns have inner product $\frac14\left((1 - i)^2 + (1 + i)^2\right) = 0$.
2. Unitary. The columns $(0, i)$ and $(i, 0)$ are unit vectors with inner product 0.
3. Unitary. The columns $(1, i)/\sqrt2$ and $(1, -i)/\sqrt2$ have inner product $\frac12(1 - 1) = 0$.
4. Not unitary. The second column $(1, 1)$ has length $\sqrt2$.

The matrix of part 2 has the characteristic polynomial $\lambda^2 - i^2 = \lambda^2 + 1$, so its eigenvalues are $i$ and $-i$, both of modulus 1.
:::

::: solution exr:cip-orthonormal-coords
Each vector has length 1, and $\langle e_1, e_2 \rangle = \frac12(i - i) = 0$. The coordinates are
$$ \langle e_1, v \rangle = \tfrac{1}{\sqrt2}\left(3 - i(1 + i)\right) = \tfrac{4 - i}{\sqrt2}, \qquad \langle e_2, v \rangle = \tfrac{1}{\sqrt2}\left(-3i + 1 + i\right) = \tfrac{1 - 2i}{\sqrt2} . $$
Parseval: $\frac{17}{2} + \frac52 = 11 = 9 + 2 = \lVert v \rVert^2$.
:::

::: solution exr:cip-adjoint-poly
1. $\lVert e_1 \rVert^2 = 1$, $\lVert e_2 \rVert^2 = 3\int_0^1 (2x - 1)^2\,dx = 3 \cdot \frac13 = 1$, and $\langle e_1, e_2 \rangle = \sqrt3\int_0^1 (2x - 1)\,dx = 0$.
2. $De_1 = 0$ and $De_2 = 2\sqrt3 = 2\sqrt3\,e_1$. So $D$ has the matrix $\begin{pmatrix} 0 & 2\sqrt3 \\ 0 & 0 \end{pmatrix}$, and $D^*$ has its conjugate transpose $\begin{pmatrix} 0 & 0 \\ 2\sqrt3 & 0 \end{pmatrix}$. Thus $D^*1 = 2\sqrt3\,e_2 = 12x - 6$.
3. For $p = a + bx$, $\langle 1, Dp \rangle = \int_0^1 b\,dx = b$, and $\langle 12x - 6, p \rangle = \int_0^1 (12x - 6)(a + bx)\,dx = 6a + 4b - 6a - 3b = b$.
4. Integration by parts leaves the term $\overline{p(1)}q(1) - \overline{p(0)}q(0)$, which is 0 for periodic functions but not here. Indeed $-D1 = 0$ while $D^*1 \neq 0$.
:::

::: solution exr:cip-hermitian-skew
1. By @eq:cip-adjoint-rules, $(A^*A)^* = A^*(A^*)^* = A^*A$, and in the same way $(AA^*)^* = AA^*$. Also $(A - A^*)^* = A^* - A = -(A - A^*)$.
2. $T^* = \begin{pmatrix} -i & 0 \\ 2 & 1 \end{pmatrix}$, so $A = \frac12(T + T^*) = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ and $B = \frac{1}{2i}(T - T^*) = \begin{pmatrix} 1 & -i \\ i & 0 \end{pmatrix}$. Check: $A + iB = \begin{pmatrix} i & 2 \\ 0 & 1 \end{pmatrix}$.
3. $A^* = -A$ gives $\overline{a_{kk}} = -a_{kk}$, so $2\operatorname{Re} a_{kk} = a_{kk} + \overline{a_{kk}} = 0$.
:::

::: solution exr:cip-dft-four
For $N = 4$ the Fourier basis is $f_0 = \frac12(1, 1, 1, 1)$, $f_1 = \frac12(1, i, -1, -i)$, $f_2 = \frac12(1, -1, 1, -1)$ and $f_3 = \frac12(1, -i, -1, i)$.

1. $X = \frac12(1, 1, 1, 1)$. Each $f_k$ has first entry $\frac12$, so the vector holds every wave equally.
2. $X_k = \frac12(-i)^k$, so $X = \frac12(1, -i, -1, i)$. A shift of the signal by one step multiplies $X_k$ by $\omega^{-k} = (-i)^k$.
3. The vector is $2f_2$, so $X = (0, 0, 2, 0)$.
4. The vector is $2f_1$, so $X = (0, 2, 0, 0)$.

In each case $\lVert X \rVert = \lVert x \rVert$. The function `DFT` of the package `fourier` gives the same numbers.
:::

::: solution exr:cip-riesz-functional
1. $u = (1, 1 - i, i)$, the conjugates of the coefficients. By Cauchy-Schwarz $|\varphi(z)| = |\langle u, z \rangle| \le \lVert u \rVert = \sqrt{1 + 2 + 1} = 2$ for unit $z$, with equality at $z = u/2$.
2. The conditions are $\langle u, 1 \rangle = 1$ and $\langle u, x \rangle = 1$. For $u = a + bx$ they read $a + \frac{b}{2} = 1$ and $\frac{a}{2} + \frac{b}{3} = 1$, so $a = -2$, $b = 6$, and $u = 6x - 2$. The change $t = 1 - x$ turns $p(1)$ into $q(0)$ with $q(x) = p(1 - x)$, and it turns $4 - 6x$ into $4 - 6(1 - t) = 6t - 2$.
:::

::: solution exr:cip-gram-schmidt-c3
$q_1 = (1, 0, i)/\sqrt2$. Then $r_{12} = \langle q_1, a_2 \rangle = i/\sqrt2$ and $w_2 = a_2 - r_{12}q_1 = (\frac{i}{2}, 1, \frac12)$, of length $\sqrt{3/2}$, so $q_2 = (i, 2, 1)/\sqrt6$. Next $r_{13} = \langle q_1, a_3 \rangle = -i/\sqrt2$ and $r_{23} = \langle q_2, a_3 \rangle = 1/\sqrt6$, so $w_3 = (0, 0, 1) + \frac{i}{2}(1, 0, i) - \frac16(i, 2, 1) = \frac13(i, -1, 1)$, of length $1/\sqrt3$, and $q_3 = (i, -1, 1)/\sqrt3$. So
$$ Q = \begin{pmatrix} 1/\sqrt2 & i/\sqrt6 & i/\sqrt3 \\ 0 & 2/\sqrt6 & -1/\sqrt3 \\ i/\sqrt2 & 1/\sqrt6 & 1/\sqrt3 \end{pmatrix}, \qquad R = \begin{pmatrix} \sqrt2 & i/\sqrt2 & -i/\sqrt2 \\ 0 & \sqrt{3/2} & 1/\sqrt6 \\ 0 & 0 & 1/\sqrt3 \end{pmatrix} . $$
:::

::: solution exr:cip-parallelogram
1. By @eq:cip-expand, $\lVert u \pm v \rVert^2 = \lVert u \rVert^2 \pm 2\operatorname{Re}\langle u, v \rangle + \lVert v \rVert^2$. Add the two equations.
2. $\lVert u + v \rVert_\infty = \lVert u - v \rVert_\infty = 1$, so the left side is 2, while the right side is $2 + 2 = 4$. By part 1, no Hermitian inner product gives this length.
:::

::: hint exr:cip-polarization-real
1. Expand $\lVert u \pm v \rVert^2 = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2$ and subtract.
2. Over $\mathbb{C}$ the same subtraction leaves $4\operatorname{Re}\langle u, v \rangle$ by @eq:cip-expand. Also $\langle iu, v \rangle = -i\langle u, v \rangle$, and $\operatorname{Re}(-ia) = \operatorname{Im} a$.
3. $\langle u, v \rangle = \operatorname{Re}\langle u, v \rangle + i\operatorname{Re}\langle iu, v \rangle$. Apply part 2 to both real parts and compare with the four terms of @prop:cip-polarization.
:::

::: hint exr:cip-kernel-range
1. Apply the first equation to $T^*$, with $(T^*)^* = T$: $\ker T = (\operatorname{range} T^*)^{\perp}$. Take orthogonal complements and use $(U^{\perp})^{\perp} = U$ in finite dimensions.
2. $\ker T = \{0\}$ if and only if $(\ker T)^{\perp} = V$.
3. If $T^*Tv = 0$, then $0 = \langle v, T^*Tv \rangle = \langle Tv, Tv \rangle$. Then use rank-nullity for $T$ and for $T^*T$, which have the same domain.
:::

::: hint exr:cip-gram-psd
1. $G_{kj} = \langle v_k, v_j \rangle = \overline{\langle v_j, v_k \rangle}$.
2. $c^*Gc = \sum_{j,k} \overline{c_j}\,\langle v_j, v_k \rangle\,c_k = \langle \sum_j c_jv_j, \sum_k c_kv_k \rangle$ by the rules of the two slots.
3. If $Gc = 0$, then $c^*Gc = 0$, so $\sum c_jv_j = 0$. If $\sum c_kv_k = 0$, then $(Gc)_j = \langle v_j, \sum_k c_kv_k \rangle = 0$.
4. $\det G = \lVert v_1 \rVert^2\lVert v_2 \rVert^2 - |\langle v_1, v_2 \rangle|^2$.
:::

::: hint exr:cip-unitary-hermitian
1. Since $v - Pv$ is orthogonal to $U$, $\langle Pu, v \rangle = \langle Pu, Pv \rangle = \langle u, Pv \rangle$. With $P^2 = P$, $U_P^*U_P = (2P - I)^2 = 4P - 4P + I = I$. The map $U_P$ fixes each vector of $U$ and sends each vector of $U^{\perp}$ to its negative: it is the reflection in $U$.
2. $S^2 = S^*S = I$, and $Sv = \lambda v$ gives $\lambda^2 = 1$. Then $P^2 = \frac14(S^2 + 2S + I) = P$ and $P^* = P$, so $\langle Pu, v - Pv \rangle = \langle u, Pv - P^2v \rangle = 0$: the vector $v - Pv$ is orthogonal to the range of $P$.
:::

::: hint exr:cip-convolution
1. In $\sqrt N\,Z_k = \sum_j \omega^{-jk}\sum_m x_my_{j-m}$, put $l = j - m$ modulo $N$ and use $\omega^{-jk} = \omega^{-mk}\omega^{-lk}$. The double sum splits into $\sqrt N X_k$ times $\sqrt N Y_k$.
2. $(Cf_k)_j = \frac{1}{\sqrt N}\sum_l c_l\,\omega^{(j - l)k} = \left(\sum_l c_l\omega^{-lk}\right) f_k(j)$. So $f_k$ is an eigenvector with the eigenvalue $\sum_l c_l\omega^{-lk}$, which is $\sqrt N$ times the transform of $c$ at $k$. In other words, $U^*CU$ is diagonal.
3. Compare the two sides to within $10^{-12}$.
:::

::: hint exr:cip-numerical-range
Let $M$ be the span of $u$ and $v$, and let $S$ be $PT$ restricted to $M$, with $P$ the orthogonal projection on $M$. Then $W(S)$ lies in $W(T)$ and contains $\alpha$ and $\beta$, so it suffices to treat dimension 2. Choose an orthonormal basis of $M$ whose first vector is an eigenvector of $S$. Then $S$ has a matrix $\begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$. Since $W(aS + bI) = aW(S) + b$, you can move $\lambda_1$ to 0 and $\lambda_2$ to 1, or to 0 when $\lambda_1 = \lambda_2$. For $x = (\cos t, e^{is}\sin t)$ compute $\langle x, Sx \rangle$, and show that the values fill an ellipse with foci $\lambda_1$ and $\lambda_2$ and minor axis $|c|$, as in @fig:cip-cartesian. A filled ellipse is convex. This is the route of Toeplitz [@toeplitz1918] and Hausdorff [@hausdorff1919].
:::

::: hint exr:cip-fft
1. Split $X_k = \frac{1}{\sqrt N}\sum_j \omega^{-jk}x_j$ into the terms with $j = 2m$ and $j = 2m + 1$. Use $\omega^2 = e^{2\pi i/(N/2)}$, and $\omega^{-(k + N/2)} = -\omega^{-k}$, with $\sqrt{N} = \sqrt2\sqrt{N/2}$.
2. If $M(N)$ counts the multiplications, then $M(N) = 2M(N/2) + N/2$, so $M(2^p) = \frac{p}{2}2^p$.
3. The package `fourier` does the split without the factors $1/\sqrt2$ and multiplies by $1/\sqrt N$ once at the end:

```go file=examples/A2/fourier/fourier.go region=fft
n := len(x)
if n == 1 {
    return []complex128{x[0]}
}
if n%2 != 0 {
    panic("fourier: FFT needs a power of 2")
}
even, odd := make([]complex128, n/2), make([]complex128, n/2)
for j := 0; j < n/2; j++ {
    even[j], odd[j] = x[2*j], x[2*j+1]
}
e, o := fft(even), fft(odd)
y := make([]complex128, n)
for k := 0; k < n/2; k++ {
    t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * o[k]
    y[k], y[k+n/2] = e[k]+t, e[k]-t
}
return y
```

The count $N^2$ against $\frac12N\log_2 N$ predicts a gain near 200 for $N = 1024$.
:::
