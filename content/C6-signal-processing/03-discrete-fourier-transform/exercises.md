---
title: Exercises
---

::: exercise exr:fftp-bin-distance {level=1}
A record has $4096$ samples at $44100$ Hz. How far apart are the bins? At which position does a tone of $440$ Hz lie? How long is the record in seconds?
:::

::: exercise exr:fftp-half-ones {level=1}
Compute the transform of $(1, 1, 1, 1, 0, 0, 0, 0)$. Which entries are $0$, and what do they say about the curve @eq:fftp-kernel for $N = 4$?
:::

::: exercise exr:fftp-circulant {level=1}
Write the circulant matrix with the first column $(4, 1, 0, 1)$. Find its eigenvalues and its determinant.
:::

::: exercise exr:fftp-counts {level=1}
Find the number of products of the mixed-radix transform for $N = 360$, $1000$, $1009$ and $1024$ with @eq:fftp-cost. You have $1009$ samples and may drop some or add zeros. What do you do, and what changes in the spectrum?
:::

::: exercise exr:fftp-bins {level=2}
Prove @prop:fftp-bins. Then show that the values $X[0], \dots, X[N-1]$ determine the whole curve $\hat x$, so that zero padding adds no information.
:::

::: exercise exr:fftp-hann {level=2}
Prove @prop:fftp-cosine-windows.

1. Write the Hann window with $e^{\pm 2\pi i n/N}$, and find (a) and (c) for it. The general case is the same.
2. Prove (b) from the zeros of @eq:fftp-kernel.
3. Apply the Hann window to the constant record $x[n] = 1$. Which bins are not $0$?
:::

::: exercise exr:fftp-real {level=2}
Prove @prop:fftp-real. Then test it with $x = (0, 1, 2, 3, 4, 5)$ and compare with @ex:fftp-length-six.
:::

::: exercise exr:fftp-block-length {level=2}
A filter has $33$ taps. Find the power of 2 that makes @eq:fftp-block-cost least, and prove that no larger power of 2 is better. Compare with the direct sum in real products, for one and for two blocks in one transform.
:::

::: exercise exr:fftp-padding {level=2}
A complex tone has the position $p$ in a record of length $N$. We add zeros up to the length $L \ge N$ and read the frequency from the largest entry.

1. Show that $\frac{\lvert \sin \pi d \rvert}{\sin(\pi d/N)}$ falls for $0 < d < 1$, and that for $1 \le d \le \frac N2$ it is smaller than at $d = \frac12$.
2. Deduce that the error of the reading is at most $\frac{F}{2L}$.
3. How far can the reading move at most, compared with $L = N$? What happens for our tone of 440 Hz with $L = 4096$?
:::

::: exercise exr:fftp-noise-bandwidth {level=2}
Let $x[n]$ be white noise with the variance $\sigma^2$, and let $w$ be a window function of length $N$.

1. Show that the transform $Y$ of $w[n]\, x[n]$ has $\mathbb{E}\, \lvert Y[k] \rvert^2 = \sigma^2 \sum_n w[n]^2$ for every $k$.
2. A tone $A e^{2\pi i kn/N}$ lies on the bin $k$. Show that the ratio of its $\lvert Y[k] \rvert^2$ to the noise is $\frac{A^2 N}{\sigma^2 b}$, where $b$ is the noise bandwidth of @sec:fftp-windows.
3. Show that $b \ge 1$. When is $b = 1$? Compute $b$ in decibels for the Hann window.
:::

::: exercise exr:fftp-toeplitz-product {level=3}
Prove @prop:fftp-toeplitz-product. Then show that all circulant $N \times N$ matrices commute, and that the inverse of an invertible circulant matrix is circulant.
:::

::: exercise exr:fftp-rotation {level=3}
Prove @lem:fftp-rotation with densities (@prop:cvar-density). Then show that the lemma needs the normal law: let $Z_1$ and $Z_2$ be independent and equal to $\pm 1$ with probability $\frac12$ each, and look at $\frac{Z_1 + Z_2}{\sqrt2}$ and $\frac{Z_1 - Z_2}{\sqrt2}$.
:::

::: exercise exr:fftp-largest-ordinate {level=3}
1. Prove @prop:fftp-largest-ordinate.
2. Show that $\mathbb{P}(\max I[k] > (\log m + v)\, \sigma^2) \to 1 - e^{-e^{-v}}$ as $m \to \infty$, for every real $v$.
3. What does part 2 give for $m = 511$ and $\alpha = 0.05$? Compare with $9.207$.
:::

::: exercise exr:fftp-toeplitz-inverse {level=3}
Find an invertible symmetric Toeplitz matrix of size $3 \times 3$ whose inverse is not a Toeplitz matrix. Then show that the inverse $S$ of an invertible Toeplitz matrix of any size $N$ satisfies $S_{jk} = S_{N-1-k,\, N-1-j}$.
:::

::: exercise exr:fftp-rader {level=4 source=rader1968}
Let $p$ be an odd prime and $g$ a primitive root modulo $p$, so that the powers $g^0, \dots, g^{p-2}$ are the numbers $1, \dots, p - 1$ modulo $p$ in some order.

1. Put $n = g^{-q}$ and $k = g^r$ in @eq:fftp-dft, and show that $X[g^r] - x[0]$ is a circular convolution of length $p - 1$.
2. Write the two signals of the convolution for $p = 5$, $g = 2$ and $x = (0, 1, 2, 3, 4)$, and compute $X[1]$.
3. For which primes is this better than @alg:fftp-bluestein? Read in the source how Rader computes the convolution.
:::

::: exercise exr:fftp-split-radix {level=4 source=duhamelhollmann1984}
Let $N = 2^t \ge 8$. Let $E$ be the transform of $x[2n]$, $A$ that of $x[4n + 1]$ and $B$ that of $x[4n + 3]$.

1. With $w = e^{-2\pi i/N}$, $S = w^k A[k] + w^{3k} B[k]$ and $D = w^k A[k] - w^{3k} B[k]$, show for $0 \le k < \frac N4$ that $X[k] = E[k] + S$, $X[k + \frac N2] = E[k] - S$, $X[k + \frac N4] = E[k + \frac N4] - iD$ and $X[k + \frac{3N}{4}] = E[k + \frac N4] + iD$.
2. Count real operations as in @sec:fftp-factoring. Show that $T(N) = T(\frac N2) + 2T(\frac N4) + 6N - 16$ and deduce $T(N) = 4N \log_2 N - 6N + 8$.
3. Explain in words where the saving comes from.
:::

::: exercise exr:fftp-toeplitz-steps {level=2 compute=true}
Solve $T_N x = b$ with the entries $0.9^{\lvert j-k \rvert}$ for $N = 64$, $256$ and $1024$ by @alg:pcd-pcg, with products by transforms. Take $b = (1, \dots, 1)$ and stop at the relative residual $10^{-10}$. Print the steps without a preconditioner and with Strang's matrix. Then try the entries $\frac{1}{1 + \lvert j - k \rvert^2}$.
:::

::: exercise exr:fftp-lean {level=2 lean=true}
In Mathlib the transform of `x : ZMod N → ℂ` is `ZMod.dft x`, the sum @eq:fftp-dft without a factor. Prove in Lean that the transform of the transform is $N\, x[-n]$, by the lemma `ZMod.dft_dft`. Deduce that four transforms in a row give $N^2 x$. What are the possible eigenvalues of the matrix of the transform?
:::

## Talk about it

- A friend adds zeros to a record until it is 16 times longer and says: "Now my resolution is 16 times better." What is true in this sentence, and what is not?
- Your record of noise gives a ragged periodogram. Someone proposes to record for one more hour. When does this help, and what must you change in the analysis?
- The bound for the rounding error holds for each signal, the measured error is 30 times smaller. Which of the two numbers would you put in the manual of a program?
- Project: record a sustained note of an instrument or your voice for some seconds. Choose a window and a length, find the frequencies of the largest peaks, and test with @prop:fftp-largest-ordinate which peaks rise above the noise of a silent record from the same room.
