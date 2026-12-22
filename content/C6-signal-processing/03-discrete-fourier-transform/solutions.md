---
title: Solutions
---

## Check yourself

::: answer chk:fftp-opening
1. The distance is $\frac{48000}{2000} = 24$ Hz. Since $\frac{440}{24} = 18.33$, the nearest bin is 18, at 432 Hz.
2. $X[7] = 2 + i$ and $X[5] = -4i$. For a real record $X[0]$ and $X[4]$ are real, but you do not know their values.
3. At least one second, better two. The distance $\frac FN$ is one divided by the time of the record in seconds, so a higher rate alters nothing.
:::

::: answer chk:fftp-windows
1. With the rectangular window only bin 10. With the Hann window the bins 9, 10 and 11, by @prop:fftp-cosine-windows (c).
2. The rectangular window. Its main lobe ends one bin from the peak, and that of the others ends two bins or more from it. Side lobes do little harm when the two amplitudes are equal.
3. $\hat w(0) = \frac N2$, and $\sum w[n]^2 = N(\frac14 + \frac18) = \frac{3N}{8}$ for $N \ge 3$. The noise bandwidth is $N \cdot \frac{3N}{8} \cdot \frac{4}{N^2} = \frac32$.
:::

::: answer chk:fftp-factoring
1. $12 = 2 \cdot 2 \cdot 3$ gives $12 \cdot (7 + 2) = 108$ products, against $144$. For such a short length the gain is small.
2. $N = 8$, and $k_2$ is $0$ or $1$. For $k_2 = 1$ and $n_1 = 1, 2, 3$ the factors are $e^{-\pi i/4}$, $-i$ and $e^{-3\pi i/4}$. The others are $1$.
3. It shows the transform of a shorter record. The bins are $\frac{F}{1008}$ apart, and a tone that was on a bin before is now between two bins. The number of products is $1008 \cdot (21 + 7 - 1) = 27216$.
:::

::: answer chk:fftp-bluestein
1. For $N = 500$ we need $L \ge 999$, so $L = 1024$. For $N = 520$ we need $L \ge 1039$, so $L = 2048$.
2. $c = (1, e^{-\pi i/3}, e^{-4\pi i/3})$. Then $c[3] = e^{-3\pi i} = -1$, which is not $c[0]$, since $N$ is odd.
3. One transform of length $2^t$ needs about a quarter of the work or less, since Bluestein's algorithm takes at least two transforms of length $L \ge 2N - 1$. There are also fewer rounding errors.
:::

::: answer chk:fftp-overlap
1. Here $M = 2$. The block $j$ gives outputs at $4j \le n \le 4j + 5$. So $n = 4j$ and $n = 4j + 1$ get two contributions for $j \ge 1$.
2. The circular convolution of length $B$ puts the last $M$ outputs of the block on top of its first $M$ outputs. These sums cannot be separated.
3. $B = 4096 - 128 = 3968$ samples, which is $0.496$ seconds.
:::

::: answer chk:fftp-toeplitz
1. Yes, $(j - k) \bmod N$ depends only on $j - k$. The product is circulant too: $C_c C_d x = c \circledast (d \circledast x) = (c \circledast d) \circledast x$.
2. $\hat t(\omega) = 2 - 2\cos \omega$, which is $0$ at $\omega = 0$. So $\hat t > 0$ fails. The rows of $C_N$ have the sum $2 - 1 - 1 = 0$, so $C_N \cdot (1, \dots, 1) = 0$, and $C_N$ is singular.
3. At most $2K$. The tail @eq:fftp-tail is $0$, so the theorem holds for each $\varepsilon > 0$.
:::

::: answer chk:fftp-rounding
1. By the factor 2. The denominator is near 1, so its effect is small.
2. The errors add to first order. The division by $N = 2^t$ is exact in binary arithmetic, so the bound is $2 \cdot 4.83\, u \log_2 N$.
3. No. The norm of $X$ is $N = 65536$, so the theorem allows errors of up to $4.6 \cdot 10^{-6} \cdot 65536 = 0.30$ in the norm.
:::

::: answer chk:fftp-periodogram
1. The segments have 256 samples. The mean is $1$, and the standard deviation is $\frac{1}{\sqrt8} = 0.354$. There are $127$ bins between $0$ and the folding frequency.
2. At this bin $e^{-5} = 0.0067$. For the largest one $1 - (1 - e^{-5})^{511} = 0.968$. So such a peak is what noise does almost always.
3. They have another law, $\sigma^2 \chi^2(1)$ in place of the exponential law. It has more weight at large values. A constant part of the signal also appears at bin 0.
:::

## Solutions

::: solution exr:fftp-bin-distance
The distance is $\frac{44100}{4096} = 10.7666$ Hz, and the position is $\frac{440 \cdot 4096}{44100} = 40.87$. The record lasts $\frac{4096}{44100} = 0.0929$ seconds, which is one divided by the distance.
:::

::: solution exr:fftp-half-ones
$X[0] = 4$. For $k \ne 0$ the geometric sum is
$$ X[k] = \frac{1 - e^{-\pi i k}}{1 - e^{-\pi i k/4}} . $$
For even $k \ne 0$ this is $0$. For odd $k$ the numerator is $2$, and $\frac{2}{1 - e^{-i\theta}} = 1 - i \cot \frac\theta2$ with $\theta = \frac{\pi k}{4}$. Since $\cot \frac\pi8 = 1 + \sqrt2$ and $\cot \frac{3\pi}{8} = \sqrt2 - 1$,
$$ X = \big( 4,\ 1 - 2.4142\, i,\ 0,\ 1 - 0.4142\, i,\ 0,\ 1 + 0.4142\, i,\ 0,\ 1 + 2.4142\, i \big) . $$
The sizes at $k = 1$ and $k = 3$ are $2.6131$ and $1.0824$. The record is the constant record of length $4$ with four zeros added. So the even entries are the bins of the length 4, where a constant shows only at bin 0. The odd ones show the curve $\lvert \hat r \rvert$ between its zeros.
:::

::: solution exr:fftp-circulant
$$ C = \begin{pmatrix} 4 & 1 & 0 & 1 \\ 1 & 4 & 1 & 0 \\ 0 & 1 & 4 & 1 \\ 1 & 0 & 1 & 4 \end{pmatrix} . $$
The eigenvalues are the transform of the first column, $4 + (-i)^k + i^k = 4 + 2\cos \frac{\pi k}{2}$, that is $6, 4, 2, 4$. The determinant is their product, $192$.
:::

::: solution exr:fftp-counts
$360 = 2^3 \cdot 3^2 \cdot 5$ gives $360 \cdot (6 + 6 + 5 + 5) = 7920$. $1000 = 2^3 \cdot 5^3$ gives $1000 \cdot (21 + 5) = 26000$. The prime $1009$ gives $1009^2 = 1018081$. $1024 = 2^{10}$ gives $1024 \cdot (20 + 9) = 29696$.

If the exact bins do not matter, add 15 zeros and use $1024$. The curve $\hat x$ stays the same, and you see it at other points, $\frac{F}{1024}$ apart. If you drop 9 samples, the curve itself changes a little. If the bins of $1009$ matter, for example because the record holds whole turns, use Bluestein's algorithm with $26594$ products.
:::

::: solution exr:fftp-bins
(a) Put $\omega = \frac{2\pi k}{N}$ in $\hat x(\omega) = \sum_{n=0}^{N-1} x[n]\, e^{-in\omega}$. (b) The zeros add nothing to the sum, so $Y[k] = \sum_{n=0}^{N-1} x[n]\, e^{-2\pi i kn/L}$. (c) Since $e^{-2\pi i Nn/N} = 1$, we have $X[N - k] = \sum_n x[n]\, e^{2\pi i kn/N}$, and for real $x$ this is the conjugate of $X[k]$. Each index above $\frac N2$ is $N - k$ for some $k$ below $\frac N2$.

The inverse transform gives $x$ from $X[0], \dots, X[N-1]$, and $x$ gives $\hat x$. Written out with @eq:fftp-kernel,
$$ \hat x(\omega) = \frac1N \sum_{k=0}^{N-1} X[k]\, \hat r\big( \omega - \tfrac{2\pi k}{N} \big) . $$
So each padded value is a combination of the $N$ values that we had.
:::

::: solution exr:fftp-hann
1. The Hann window is $w[n] = \frac12 - \frac14 e^{2\pi i n/N} - \frac14 e^{-2\pi i n/N}$ for $0 \le n < N$. A factor $e^{2\pi i jn/N}$ replaces $\omega$ by $\omega - \frac{2\pi j}{N}$ in the transform. So
$$ \hat w(\omega) = \tfrac12 \hat r(\omega) - \tfrac14 \hat r\big( \omega - \tfrac{2\pi}{N} \big) - \tfrac14 \hat r\big( \omega + \tfrac{2\pi}{N} \big) , $$
which is @eq:fftp-cosine for $J = 1$ and $a_0 = a_1 = \frac12$. The same step on $x[n]\, w[n]$ at the bin $k$ gives $\frac12 X[k] - \frac14 X[k-1] - \frac14 X[k+1]$. The indices are taken modulo $N$ because $e^{-2\pi i kn/N}$ has the period $N$ in $k$. For a general $J$ write each term $(-1)^j a_j \cos \frac{2\pi jn}{N}$ as $\frac{(-1)^j a_j}{2} (e^{2\pi i jn/N} + e^{-2\pi i jn/N})$ and add.
2. $\hat r(\frac{2\pi \ell}{N})$ is $0$ unless $\ell$ is a multiple of $N$. In $\hat w(\frac{2\pi k}{N})$ the arguments have $\ell = k$ and $\ell = k \pm j$ with $j \le J$. For $J < k < N - J$ all of them lie strictly between $0$ and $N$, so all terms are $0$.
3. $X = (N, 0, \dots, 0)$. So the entries are $\frac N2$ at bin 0 and $-\frac N4$ at the bins $1$ and $N - 1$. All others are $0$.
:::

::: solution exr:fftp-real
Let $E$ and $O$ be the transforms of length $\frac N2$ of $x[2n]$ and $x[2n+1]$. By linearity $Z = E + iO$. Both parts are real, so @prop:fftp-bins (c) gives $\overline{E[\frac N2 - k]} = E[k]$ and the same for $O$, where the index is taken modulo $\frac N2$. Hence $\overline{Z[\frac N2 - k]} = E[k] - iO[k]$. The sum and the difference with $Z[k]$ give the two formulas. The last step is @thm:fftp-cooley-tukey with $N_1 = 2$: the outer sum has the two terms $E[k]$ and $\pm e^{-2\pi i k/N} O[k]$.

For $x = (0, \dots, 5)$ we have $z = (i, 2 + 3i, 4 + 5i)$. Then $Z[0] = 6 + 9i$, so $E[0] = 6$ and $O[0] = 9$, as in the example. From $E[1] = O[1] = -3 + \sqrt3\, i$ we get $Z[1] = (-3 + \sqrt3\, i)(1 + i)$ and $Z[2] = (-3 - \sqrt3\, i)(1 + i)$, and the formulas return $E[1]$ and $O[1]$.
:::

::: solution exr:fftp-block-length
Here $M = 32$. The cost $\frac{L(\log_2 L + 1)}{L - 32}$ is $14.00$, $10.67$, $10.29$ and $10.67$ for $L = 64, 128, 256, 512$. For $L \ge 1024$ it is more than $\log_2 L + 1 \ge 11$. So the best is $L = 256$ with $B = 224$.

In real products this is $4 \cdot 10.29 = 41.1$ for one block in each transform, which is worse than the $33$ of the direct sum. With two blocks in one transform it is $20.6$, and this is better. For short filters the direct sum is hard to beat.
:::

::: solution exr:fftp-padding
1. Let $f(d)$ be the quotient. For $0 < d < 1$ the derivative of $\log f$ is $\pi \cot \pi d - \frac\pi N \cot \frac{\pi d}{N} = \frac1d \big( g(\pi d) - g(\tfrac{\pi d}{N}) \big)$ with $g(v) = v \cot v$. On $(0, \pi)$ we have $g'(v) = \frac{\sin 2v - 2v}{2 \sin^2 v} < 0$, so $g(\pi d) < g(\frac{\pi d}{N})$ for $N \ge 2$, and $f$ falls. For $1 \le d \le \frac N2$ we have $f(d) \le \frac{1}{\sin(\pi/N)} < \frac{1}{\sin(\pi/(2N))} = f(\frac12)$.
2. The entry $j$ of the padded transform is the curve at the position $\frac{jN}{L}$ in old bins. By @prop:fftp-leakage its size is $\lvert A \rvert f(d)$, where $d$ is the distance from $\frac{jN}{L}$ to $p$ around the circle of length $N$, and $f(0) = N$. The nearest entry has $d \le \frac{N}{2L} \le \frac12$. By part 1 every entry with a larger distance is smaller. So the largest entry is a nearest one, and the error is at most $\frac{N}{2L}$ bins, which is $\frac{N}{2L} \cdot \frac FN = \frac{F}{2L}$.
3. The old reading is wrong by at most $\frac{F}{2N}$ and the new one by at most $\frac{F}{2L}$. So the reading moves by at most $\frac{F}{2N} + \frac{F}{2L}$. For 440 Hz the positions are $56.32$ and $4 \cdot 56.32 = 225.28$. The reading moves from bin 56 to bin 225, from $437.5$ to $439.45$ Hz, that is by $1.95$ Hz. Our tone is a cosine and not a complex tone, but the part at $-440$ Hz is small here, and the program finds the same bins.
:::

::: solution exr:fftp-noise-bandwidth
1. $\mathbb{E}\, \lvert Y[k] \rvert^2 = \sum_{n,m} w[n]\, w[m]\, \mathbb{E}(x[n]\, x[m])\, e^{-2\pi i k(n-m)/N}$. For white noise the mean is $\sigma^2$ for $n = m$ and $0$ otherwise.
2. The tone gives $Y[k] = A \sum_n w[n]$. The ratio is $\frac{A^2 (\sum w[n])^2}{\sigma^2 \sum w[n]^2} = \frac{A^2 N}{\sigma^2 b}$ with $b = \frac{N \sum w[n]^2}{(\sum w[n])^2}$.
3. By the Cauchy-Schwarz inequality $(\sum_n w[n] \cdot 1)^2 \le N \sum_n w[n]^2$, so $b \ge 1$. Equality holds only if $w$ is constant on $0, \dots, N - 1$, which is the rectangular window up to a factor. For the Hann window $b = 1.5$, and $10 \log_{10} 1.5 = 1.76$ dB. So the tone stands $1.76$ dB lower above the noise. This is the price of low side lobes.
:::

::: solution exr:fftp-toeplitz-product
(a) $(Cx)[j] = \sum_k c[(j - k) \bmod N]\, x[k] = (c \circledast x)[j]$. For the vector $x[k] = e^{2\pi i k\ell/N}$ put $n = (j - k) \bmod N$. As $k$ runs through $0, \dots, N - 1$, so does $n$, and $x[k] = e^{2\pi i (j - n)\ell/N}$. So $(Cx)[j] = e^{2\pi i j\ell/N} \sum_n c[n]\, e^{-2\pi i n\ell/N}$, and the sum is the entry $\ell$ of the transform of $c$.

(b) The places $0, \dots, N - 1$ and $L - N + 1, \dots, L - 1$ are different because $L - N + 1 \ge N$. So $c$ is well defined. Let $0 \le j, k < N$. If $j \ge k$, the entry of the circulant matrix is $c[j - k] = t[j - k]$. If $j < k$, it is $c[L - (k - j)] = t[-(k - j)] = t[j - k]$. So the block is $T$. In the product with $(x, 0)$ only the first $N$ columns count, and the first $N$ rows give $Tx$.

The $N$ vectors in (a) are a basis of $\mathbb{C}^N$ and do not depend on $c$. In this basis all circulant matrices are diagonal, and diagonal matrices commute. If $C$ is invertible, no eigenvalue is $0$. Let $d$ be the signal whose transform has the entries one divided by the eigenvalues. The circulant matrix of $d$ is the inverse in this basis, so it is $C^{-1}$.
:::

::: solution exr:fftp-rotation
By @thm:independence-product-density, $Z$ has the joint density $f(z) = (2\pi)^{-N/2} e^{-\lVert z \rVert^2/2}$. The map $z \mapsto Qz$ has the inverse $y \mapsto Q^{\mathsf T} y$ with $\lvert \det Q^{\mathsf T} \rvert = 1$ and $\lVert Q^{\mathsf T} y \rVert = \lVert y \rVert$. By @prop:cvar-density, $QZ$ has the density $f(Q^{\mathsf T} y) = f(y)$. This is again the product of $N$ standard normal densities, so the entries of $QZ$ are independent and standard normal.

For the signs, let $U = \frac{Z_1 + Z_2}{\sqrt2}$ and $V = \frac{Z_1 - Z_2}{\sqrt2}$. If $Z_1 = Z_2$, then $V = 0$ and $\lvert U \rvert = \sqrt2$. Otherwise $U = 0$ and $\lvert V \rvert = \sqrt2$. So $\mathbb{P}(U = 0, V = 0) = 0$, while $\mathbb{P}(U = 0)\, \mathbb{P}(V = 0) = \frac14$. They are uncorrelated but not independent.
:::

::: solution exr:fftp-largest-ordinate
1. The maximum is at most $s\sigma^2$ exactly when all $m$ ordinates are. They are independent, and each satisfies $\mathbb{P}(I[k] \le s\sigma^2) = 1 - e^{-s}$, by @thm:fftp-periodogram. So the probability is $(1 - e^{-s})^m$, and @eq:fftp-largest is the complement. It falls from $1$ at $s = 0$ to $0$, continuously and strictly. Solve $1 - (1 - e^{-s})^m = \alpha$: $e^{-s} = 1 - (1 - \alpha)^{1/m}$.
2. For $s = \log m + v$, which is positive for large $m$, we have $e^{-s} = \frac{e^{-v}}{m}$. And $\big( 1 - \frac{e^{-v}}{m} \big)^m \to e^{-e^{-v}}$.
3. Set $1 - e^{-e^{-v}} = 0.05$. Then $v = -\log(-\log 0.95) = 2.970$, and $\log 511 = 6.236$. The sum is $9.207$, equal to the exact value in all printed places.
:::

::: solution exr:fftp-toeplitz-inverse
Take $t[0] = 1$, $t[\pm 1] = \frac12$ and $t[\pm 2] = 0$. Then
$$ T = \begin{pmatrix} 1 & \frac12 & 0 \\ \frac12 & 1 & \frac12 \\ 0 & \frac12 & 1 \end{pmatrix} , \qquad T^{-1} = \frac12 \begin{pmatrix} 3 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 3 \end{pmatrix} . $$
Multiply to check: the first row of $T$ times the first column of $T^{-1}$ is $\frac12 (3 - 1) = 1$, and the other products are as simple. The diagonal of $T^{-1}$ is not constant.

Let $J$ be the matrix that reverses the order of the entries, $J_{jk} = 1$ for $j + k = N - 1$ and $0$ otherwise. Then $J^2 = I$, and $(JT^{\mathsf T}J)_{jk} = T_{N-1-k,\, N-1-j} = t[j - k] = T_{jk}$. Take inverses: $S = J S^{\mathsf T} J$, which is the claim. So the inverse keeps one symmetry of $T$, the reflection in the second diagonal.
:::

::: solution exr:fftp-rader
1. For $k = 0$ the entry is the sum of $x$. For $k = g^r$, the terms with $n \ne 0$ can be ordered by $n = g^{-q}$, $0 \le q \le p - 2$, with the powers taken modulo $p$. The exponent $kn$ is $g^{r - q}$ modulo $p$. So
$$ X[g^r] = x[0] + \sum_{q=0}^{p-2} x[g^{-q}]\, e^{-2\pi i g^{r-q}/p} = x[0] + (a \circledast b)[r] , $$
with $a[q] = x[g^{-q}]$ and $b[q] = e^{-2\pi i g^q/p}$. Both have the period $p - 1$ in $q$ by Fermat's theorem.
2. The powers of $2$ modulo $5$ are $1, 2, 4, 3$, and those of $2^{-1} = 3$ are $1, 3, 4, 2$. So $a = (1, 3, 4, 2)$, and $b = (w, w^2, w^4, w^3)$ with $w = e^{-2\pi i/5}$. For $r = 0$ we get $a[0] b[0] + a[1] b[3] + a[2] b[2] + a[3] b[1] = w + 3w^3 + 4w^4 + 2w^2 = -2.5 + 3.4410\, i$, as in @ex:fftp-length-five.
3. The convolution has the length $p - 1$, which is never prime for $p \ge 5$. If $p - 1$ has only small factors, as for $p = 257$ or $p = 1009$ with $1008 = 2^4 \cdot 3^2 \cdot 7$, two transforms of length $p - 1$ by @alg:fftp-mixed are enough. They are shorter than the length $L \ge 2p - 1$ of Bluestein. If $p - 1$ has a large prime factor, for example $p = 2p' + 1$ with a prime $p'$, one pads this convolution too or uses Bluestein's algorithm.
:::

::: solution exr:fftp-split-radix
1. Split the sum @eq:fftp-dft by the rest of $n$ modulo $4$, with the two even rests together: $X[k] = E[k] + w^k A[k] + w^{3k} B[k]$, where $E$ has the period $\frac N2$ in $k$ and $A$, $B$ have the period $\frac N4$. This is the first formula. For $k + \frac N2$ both $w^k$ and $w^{3k}$ change the sign. For $k + \frac N4$ they get the factors $w^{N/4} = -i$ and $w^{3N/4} = i$, so $S$ becomes $-iD$. For $k + \frac{3N}{4}$ the factors are $i$ and $-i$.
2. For each $k$ there are two products with twiddle factors, $12$ operations, and six complex sums, $12$ operations: $S$, $D$ and the four outputs. The product with $i$ exchanges two numbers and costs nothing. For $\frac N4$ values of $k$ this is $6N$. At $k = 0$ the two products are free, which saves $12$. At $k = \frac N8$ the factors are $\frac{1 - i}{\sqrt2}$ and $\frac{-1 - i}{\sqrt2}$ with four operations each, which saves $4$. This gives the recursion for $N \ge 8$. The start values are $T(1) = 0$, $T(2) = 4$ and $T(4) = T(2) + 2T(1) + 24 - 12 = 16$. The formula gives $4$ and $16$ for $N = 2$ and $N = 4$. If it holds for $\frac N2$ and $\frac N4$, then with $t = \log_2 N$
$$ T(N) = \big( 2N(t-1) - 3N + 8 \big) + 2 \big( N(t-2) - \tfrac{3N}{2} + 8 \big) + 6N - 16 = 4Nt - 6N + 8 . $$
3. Radix 2 applied twice multiplies the samples of $B$ first with $w^{2k}$ and later with $w^k$. The split radix puts both in one product with $w^{3k}$. The even part has no twiddle factors in this step, so there radix 2 is already the better choice.
:::

::: solution exr:fftp-toeplitz-steps
The program is `SolveToeplitz` in `examples/C6/fft/toeplitz.go`. It takes $L = 2N$ for the products with $T_N$. The steps are about $40$, $92$ and $144$ without a preconditioner, and $3$, $3$ and $2$ with Strang's matrix. The first three can change by one or two on another machine, since rounding has an effect on plain conjugate gradients.

For $t[k] = \frac{1}{1 + k^2}$ the sum of the entries is finite, and $\hat t(\omega) = \frac{\pi \cosh(\pi - \omega)}{\sinh \pi}$ on $[0, 2\pi]$ has the minimum $\frac{\pi}{\sinh \pi} = 0.272$ at $\omega = \pi$ and the maximum $\pi \coth \pi = 3.153$ at $0$. So the condition number stays below $11.6$. Both counts stay bounded: about $26$, $32$ and $32$ steps without a preconditioner, and $5$ with it for all three lengths. The preconditioner gains less when the condition number is small to begin with.
:::

::: solution exr:fftp-lean
The lemma is the first statement. The second uses it twice.

```lean
import Mathlib

theorem fftp_dft_dft (N : ℕ) [NeZero N] (x : ZMod N → ℂ) :
    ZMod.dft (ZMod.dft x) = fun n ↦ (N : ℂ) • x (-n) :=
  ZMod.dft_dft x

theorem fftp_dft_four (N : ℕ) [NeZero N] (x : ZMod N → ℂ) :
    ZMod.dft (ZMod.dft (ZMod.dft (ZMod.dft x))) = fun n ↦ (N : ℂ) ^ 2 • x n := by
  rw [ZMod.dft_dft, ZMod.dft_dft]
  funext n
  simp [pow_two, mul_assoc]
```

If $\lambda$ is an eigenvalue of the transform, then $\lambda^4 = N^2$. So $\lambda$ is one of $\sqrt N$, $-\sqrt N$, $i\sqrt N$ and $-i\sqrt N$.
:::
