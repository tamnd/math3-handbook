---
title: Solutions
---

## Check yourself

::: answer chk:tgi-interpolation
1. $F = (3, 3, 3)$, so $\tilde{c}_{-1} = \tilde{c}_0 = \tilde{c}_1 = 1$ and $p(x) = 1 + e^{ix} + e^{-ix} = 1 + 2 \cos x$. It is $3$ at $0$ and $1 + 2 \cdot (-\frac{1}{2}) = 0$ at the other two points.
2. With $k = N/2$, $\omega^{-jN/2} = e^{-i\pi j} = (-1)^{j}$, so $\tilde{c}_{N/2} = \frac{1}{N} \sum_j (-1)^{j} f_j$.
3. $N = 6$ is even with $n = 3$, so $\mathcal{T}_6$ is spanned by $e^{ikx}$ for $\lvert k \rvert \le 2$ and $\cos 3x$. Its dimension is $5 + 1 = 6$.
:::

::: answer chk:tgi-aliasing
1. The frequencies $k \equiv 3 \pmod 8$: $-13$, $-5$, $3$, $11$ and $19$.
2. $\cos 9x = \frac{1}{2} e^{9ix} + \frac{1}{2} e^{-9ix}$, so $c_9 = c_{-9} = \frac{1}{2}$. Then $\tilde{c}_1 = c_9 = \frac{1}{2}$ and $\tilde{c}_{-1} = c_{-9} = \frac{1}{2}$, and all other $\tilde{c}_k$ vanish. The interpolant is $\cos x$.
3. The error is about $4\pi \lvert c_N \rvert$, and $\lvert c_{12} \rvert / \lvert c_8 \rvert \approx 8! / (2^{4} \cdot 12!) \approx 5 \cdot 10^{-6}$. So the error is about $6 \cdot 10^{-12}$; the measured value is $6.5 \cdot 10^{-12}$.
:::

::: answer chk:tgi-fft
1. In 3 bits: $0 \to 0$, $1 \to 4$, $2 \to 2$, $3 \to 6$, $4 \to 1$, $5 \to 5$, $6 \to 3$, $7 \to 7$. The fixed points are $0$, $2$, $5$ and $7$.
2. $\frac{16}{2} \cdot 4 = 32$ butterflies, and $16 - 1 = 15$ of them have $w = 1$.
3. $E = (4, -2)$ and $O = (6, -2)$. With $\omega_4^{-1} = -i$: $F_0 = 4 + 6 = 10$, $F_1 = -2 + (-i)(-2) = -2 + 2i$, $F_2 = 4 - 6 = -2$ and $F_3 = -2 - 2i$, as in @ex:tgi-four.
:::

::: answer chk:tgi-convolution
1. $(1, 0, 0, 0) \circledast b = b$, and $(0, 1, 0, 0) \circledast b = (b_3, b_0, b_1, b_2)$, the cyclic shift of $b$ by one place.
2. The transform of $(1, 0, \dots, 0)$ is $(1, 1, \dots, 1)$. @eq:tgi-convolution then says that the transform of $(1, 0, \dots, 0) \circledast b$ is $\hat{b}$, which agrees with part 1.
3. $L + M - 1 = 128$, a power of 2, so it chooses $N = 128$.
:::

::: answer chk:tgi-spectral
1. $\tilde{c}_2 = \tilde{c}_{-2} = \frac{1}{2}$ and the other coefficients vanish. Multiplying by $\pm 2i$ gives $i e^{2ix} - i e^{-2ix} = -2 \sin 2x$, so the spectral derivative is $-2 \sin 2x_j$, which is exact.
2. $(-\frac{1}{2}, 0, \frac{1}{2}, 0)$.
3. About $\varepsilon N \approx 10^{-5}$.
:::

::: answer chk:tgi-chebyshev
1. The points are $\cos 0 = 1$, $\cos \frac{\pi}{2} = 0$ and $\cos \pi = -1$, so $g = (1, 0, 1, 0)$. Its transform is $G = (2, 0, 2, 0)$.
2. $c_0 = G_0/4 = \frac{1}{2}$, $c_1 = G_1/2 = 0$ and $c_2 = G_2/4 = \frac{1}{2}$.
3. $\overline{G_k} = \sum_j g_j \omega^{jk}$. Replacing $j$ by $2n - j$, which permutes the indices mod $2n$, and using $g_{2n - j} = g_j$ gives back $\sum_j g_j \omega^{-jk} = G_k$.
:::

::: answer chk:tgi-rounding
1. $10 \cdot 1.1 \cdot 10^{-16} \cdot 30 \approx 3.3 \cdot 10^{-14}$.
2. The matrix $\begin{pmatrix} 1 & w \\ 1 & -w \end{pmatrix}$ with $\lvert w \rvert = 1$ has orthogonal columns of length $\sqrt{2}$, so it is $\sqrt{2}$ times a unitary matrix. A stage acts on disjoint pairs, so it is $\sqrt{2}$ times a unitary matrix too, and it multiplies the norms of the vector and of its error by the same factor.
3. The error of each entry is of the order of $u \lVert F \rVert_2 \ge 10^{3} u \approx 10^{-13}$, which is a tenth of $F_5$. Expect at most one correct digit, and possibly none.
:::

## Exercises

::: hint exr:tgi-dft-four
$F_k = \sum_j f_j (-i)^{jk}$. Expect two of the four values to be equal.
:::

::: solution exr:tgi-dft-four
1. $F_0 = 4$, $F_1 = 2 + (-i) + 0 + i = 2$, $F_2 = 2 - 1 + 0 - 1 = 0$ and $F_3 = 2 + i + 0 - i = 2$.
2. $\tilde{c} = (1, \frac{1}{2}, 0, \frac{1}{2})$, so $p(x) = 1 + \frac{1}{2} e^{ix} + \frac{1}{2} e^{-ix} = 1 + \cos x$. It takes the values $2, 1, 0, 1$.
3. $16 + 4 + 0 + 4 = 24 = 4 \cdot (4 + 1 + 0 + 1)$.
:::

::: hint exr:tgi-three-points
$\omega^{-1} = -\frac{1}{2} - \frac{\sqrt{3}}{2} i$, and $\tilde{c}_{-1} = \overline{\tilde{c}_1}$ for real data.
:::

::: solution exr:tgi-three-points
$\tilde{c}_0 = 1$ and $\tilde{c}_1 = \frac{1}{3}(1 + 2\omega^{-1}) = \frac{1}{3}(-\sqrt{3} \, i) = -\frac{i}{\sqrt{3}}$. Then $p(x) = 1 + 2 \operatorname{Re}(-\frac{i}{\sqrt{3}} e^{ix}) = 1 + \frac{2}{\sqrt{3}} \sin x$. It is $1$ at $0$, $1 + 1 = 2$ at $\frac{2\pi}{3}$ and $1 - 1 = 0$ at $\frac{4\pi}{3}$.
:::

::: hint exr:tgi-bit-reverse-13
$13 = 1101_2$. For $N = 32$ write it with five bits.
:::

::: solution exr:tgi-bit-reverse-13
1. For $N = 16$, $1101 \to 1011$, so $r(13) = 11$. For $N = 32$, $01101 \to 10110$, so $r(13) = 22$.
2. Reversing the list of bits twice gives the list back.
3. A fixed point has bits that read the same both ways, so it is fixed by its first $\lceil p/2 \rceil$ bits. There are $2^{2} = 4$ for $N = 16$ and $2^{3} = 8$ for $N = 32$.
:::

::: hint exr:tgi-circular-four
In part 2, $\hat{b} = (2, 1 - i, 0, 1 + i)$.
:::

::: solution exr:tgi-circular-four
1. $(a \circledast b)_j = a_j + a_{j - 1}$ with indices mod 4, which gives $(1 + 4, 2 + 1, 3 + 2, 4 + 3) = (5, 3, 5, 7)$.
2. $\hat{a} = (10, -2 + 2i, -2, -2 - 2i)$ and $\hat{b} = (2, 1 - i, 0, 1 + i)$, so the product is $(20, 4i, 0, -4i)$. By @eq:tgi-inverse the inverse is $\frac{1}{4}(20 + 4i \cdot i^{j} - 4i \cdot i^{3j})$, which is $5, 3, 5, 7$ for $j = 0, 1, 2, 3$.
3. The linear convolution is $(1, 3, 5, 7, 4)$, of length 5. In the circular one the last entry 4 has wrapped around and been added to the first.
:::

::: hint exr:tgi-alias-trapezoid
Sum the geometric series $\sum_{m \ne 0} r^{\lvert m \rvert N}$.
:::

::: solution exr:tgi-alias-trapezoid
1. $\tilde{c}_0 = \frac{1}{\sqrt{3}} \bigl(1 + 2 \sum_{m \ge 1} r^{mN}\bigr) = \frac{1}{\sqrt{3}} \bigl(1 + \frac{2 r^{N}}{1 - r^{N}}\bigr) = \frac{1}{\sqrt{3}} \frac{1 + r^{N}}{1 - r^{N}}$.
2. $T_N = 2\pi \tilde{c}_0$, so $T_N - \frac{2\pi}{\sqrt{3}} = \frac{4\pi}{\sqrt{3}} \frac{r^{N}}{1 - r^{N}}$. With $r^{4} = 5.16 \cdot 10^{-3}$ and $r^{8} = 2.66 \cdot 10^{-5}$ this gives $3.76 \cdot 10^{-2}$ and $1.93 \cdot 10^{-4}$.
3. We need $7.26 \, r^{N} < 10^{-12}$, that is, $N > \log(1.38 \cdot 10^{-13})/\log r = 22.5$. So $N = 23$.
:::

::: hint exr:tgi-cos5
Reduce each frequency mod 8 to the range $-4, \dots, 4$, and remember the top term.
:::

::: solution exr:tgi-cos5
1. $5 \equiv -3$ and $-5 \equiv 3$, so the samples are those of $\cos 3x$, and the interpolant is $\cos 3x$.
2. $\sin 4x_j = \sin \pi j = 0$, so the interpolant is $0$.
3. $\cos 4x$ lies in $\mathcal{T}_8$, so the interpolant is $\cos 4x$ itself.
4. $12 \equiv 4$ and $9 \equiv 1$, so the interpolant is $\cos 4x + \sin x$.
:::

::: hint exr:tgi-count-1024
Use @thm:tgi-fft-count with $p = 10$, and the count $N - 1$ of trivial butterflies.
:::

::: solution exr:tgi-count-1024
1. $512 \cdot 10 = 5120$ butterflies, of which $5120 - 1023 = 4097$ have $w \ne 1$.
2. A butterfly costs $6 + 2 \cdot 2 = 10$ real operations, so about $5.1 \cdot 10^{4}$.
3. The direct sum needs $N^{2} \approx 1.05 \cdot 10^{6}$ complex multiplications and as many additions, about $8.4 \cdot 10^{6}$ real operations, 164 times more. The measured ratio of times is 89.
:::

::: hint exr:tgi-padding
Follow the proof of @prop:tgi-zero-padding and look at the terms with $j - m < 0$.
:::

::: solution exr:tgi-padding
1. $N \ge 100 + 50 - 1 = 149$, and the Go function chooses $256$.
2. With $N = 128$ the terms with $j - m < 0$ are the terms of $l_{j + 128}$, which wrap around and are added to $l_j$. Since $l$ has length 149, this happens for $j \le 20$: those entries are wrong, and $l_{128}, \dots, l_{148}$ are missing.
:::

::: hint exr:tgi-sin-exact
If the samples are those of a function in $\mathcal{T}_N$, the interpolant is that function.
:::

::: solution exr:tgi-sin-exact
1. For $n \ge 2$, $\sin x = \frac{1}{2i}(e^{ix} - e^{-ix})$ lies in $\mathcal{T}_N$, so by @thm:tgi-interpolant it is its own interpolant, and $p'(x_j) = \cos x_j$.
2. For $1 \le k < n$ the same argument works. For $k > n$ the samples are those of an alias of lower frequency, and the method differentiates the alias, so the result is wrong in general. So exactly for $1 \le k \le n - 1$.
3. The samples of $\sin nx$ are all $0$, so the method returns $0$, while the exact values are $n (-1)^{j}$. The wave $\sin nx$ is invisible on the grid.
:::

::: hint exr:tgi-multiply
Generate the digits with `math/rand`, and convert the decimal strings with `SetString` of `big.Int`.
:::

::: solution exr:tgi-multiply
1. The products agree, as in the test of the package.
2. For random factors of 10,000 digits the entries of the convolution are below about $10^{9}$, and their distance to the nearest integer is of the order of $10^{-7}$, far below $\frac{1}{2}$.
3. The time grows like $n \log n$: a little more than 10 times for 10 times more digits, against 100 times for the school method.
:::

::: hint exr:tgi-strip
For $k > 0$ move the path down to $\operatorname{Im} z = -b$, where $\lvert e^{-ikz} \rvert = e^{-kb}$.
:::

::: solution exr:tgi-strip
Let $k > 0$ and $0 < b < a$. By Cauchy's theorem the integral of $g(z) = f(z) e^{-ikz}$ around the rectangle with the corners $0$, $2\pi$, $2\pi - ib$ and $-ib$ is zero, and the vertical sides cancel since $g(z + 2\pi) = g(z)$. So
$$ \int_0^{2\pi} f(x) e^{-ikx} \, dx = \int_0^{2\pi} f(x - ib) e^{-ik(x - ib)} \, dx . $$
On the lower side $\lvert e^{-ik(x - ib)} \rvert = e^{-kb}$ and $\lvert f \rvert \le M$, so $\lvert c_k \rvert \le \frac{1}{2\pi} \cdot 2\pi M e^{-kb} = M e^{-kb}$. Letting $b \to a$ gives $\lvert c_k \rvert \le M e^{-ak}$. For $k < 0$ move the path up to $\operatorname{Im} z = b$ in the same way. For $k = 0$ the bound is $\lvert c_0 \rvert \le M$.
:::

::: hint exr:tgi-radix-3
$\omega_N^{-M} = \zeta$, and $A$, $B$, $C$ have period $M$.
:::

::: solution exr:tgi-radix-3
1. With $j = 3l + r$, $r = 0, 1, 2$, and $\omega_N^{3} = \omega_M$, the sum splits as $F_k = \sum_r \omega_N^{-rk} \sum_l f_{3l + r} \omega_M^{-lk}$, which is the claim.
2. Put $b = \omega_N^{-k} B_k$ and $c = \omega_N^{-2k} C_k$. Since $\omega_N^{-(k + M)} = \zeta \omega_N^{-k}$, we get $F_k = A_k + b + c$, $F_{k + M} = A_k + \zeta b + \zeta^{2} c$ and $F_{k + 2M} = A_k + \zeta^{2} b + \zeta c$. This is a transform of length 3 of $(A_k, b, c)$.
3. Each level uses $2M = \frac{2N}{3}$ twiddle multiplications and $M$ transforms of length 3, each of a fixed cost. So each level costs $O(N)$, there are $q = \log_3 N$ levels, and the total is $O(N \log N)$, with $\frac{2N}{3} \log_3 N$ twiddle multiplications.
:::

::: hint exr:tgi-dct-half-length
The transform $E$ of a real vector satisfies $\overline{E_{n - k}} = E_k$.
:::

::: solution exr:tgi-dct-half-length
1. By linearity $Z = E + iO$. Since the even and odd samples are real, $\overline{E_{n - k}} = E_k$ and $\overline{O_{n - k}} = O_k$. So $\overline{Z_{n - k}} = E_k - iO_k$, and adding and subtracting this to $Z_k = E_k + iO_k$ gives the two formulas.
2. One FFT of length $n$ gives $Z$, part 1 gives $E$ and $O$ with $O(n)$ operations, and @eq:tgi-butterfly gives $G_k$ and $G_{k + n}$ with $n$ more multiplications. For the cosine transform of @prop:tgi-chebyshev-dct this replaces a complex FFT of length $2n$ by one of length $n$.
:::

::: hint exr:tgi-skew
Write $D = \frac{1}{N} W^{*} \operatorname{diag}(d) W$, where $W$ has the entries $\omega^{-jk}$.
:::

::: solution exr:tgi-skew
By @eq:tgi-coefficients and @prop:tgi-inverse, $D = \frac{1}{N} W^{*} \operatorname{diag}(d) W$, so $D_{jl} = \frac{1}{N} \sum_k d_k \omega^{(j - l)k}$.

1. The $d_k$ are purely imaginary with $d_{N - k} = -d_k$ for $0 < k < N$, and $d_0 = d_n = 0$. So $\overline{d_k} = d_{N - k}$, and $\overline{D_{jl}} = \frac{1}{N} \sum_k d_{N - k} \omega^{-(j - l)k} = D_{jl}$ after the substitution $k \to N - k$.
2. $D$ is real, so $D^{\mathsf T} = D^{*} = \frac{1}{N} W^{*} \operatorname{diag}(\overline{d}) W = -D$, since $\overline{d} = -d$.
3. $\frac{1}{\sqrt{N}} W$ is unitary, so the columns of $W^{*}$ are eigenvectors of $D$ with the eigenvalues $d_k$: $ik$ for $\lvert k \rvert < n$ and $0$ for $k = n$. The eigenvalue 0 belongs to $k = 0$ and $k = n$, and $D$ is diagonalizable, so its rank is $N - 2$.
:::
