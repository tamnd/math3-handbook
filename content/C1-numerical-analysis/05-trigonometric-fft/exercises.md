---
title: Exercises
---

::: exercise exr:tgi-dft-four {level=1}
Let $N = 4$ and $f = (2, 1, 0, 1)$.

1. Compute the unscaled transform $F_0, \dots, F_3$ of @eq:tgi-coefficients by hand, with $\omega = i$.
2. Write the trigonometric interpolant $p$ and check that it takes the four values.
3. Check $\sum_k \lvert F_k \rvert^2 = N \sum_j \lvert f_j \rvert^2$.
:::

::: exercise exr:tgi-three-points {level=1}
Find the trigonometric interpolant of the samples $(1, 2, 0)$ at the points $0, \frac{2\pi}{3}, \frac{4\pi}{3}$, and write it with cosines and sines.
:::

::: exercise exr:tgi-bit-reverse-13 {level=1}
1. Find the bit reversal $r(13)$ for $N = 16$ and for $N = 32$.
2. Show that $r(r(j)) = j$ for every $j$.
3. How many fixed points does the bit-reversal permutation have for $N = 16$ and for $N = 32$?
:::

::: exercise exr:tgi-circular-four {level=1}
1. Compute $(1, 2, 3, 4) \circledast (1, 1, 0, 0)$ from @def:tgi-circular-convolution.
2. Compute the transforms of both vectors, multiply them entrywise and transform back with @eq:tgi-inverse. Check that you get the same vector.
3. Compute the linear convolution of the two lists $(1, 2, 3, 4)$ and $(1, 1)$, and explain the difference.
:::

::: exercise exr:tgi-alias-trapezoid {level=2}
Let $f(x) = 1/(2 - \cos x)$, with $c_k = r^{\lvert k \rvert}/\sqrt{3}$ and $r = 2 - \sqrt{3}$.

1. Use @eq:tgi-aliasing to show $\tilde{c}_0 = \frac{1}{\sqrt{3}} \frac{1 + r^{N}}{1 - r^{N}}$.
2. Deduce the error of the trapezoidal rule $T_N$ for $\int_0^{2\pi} f \, dx = 2\pi/\sqrt{3}$, and check it against the values $3.8 \cdot 10^{-2}$ and $1.9 \cdot 10^{-4}$ for $N = 4$ and $8$ in @sec:tgi-aliasing.
3. How large must $N$ be for an error below $10^{-12}$?
:::

::: exercise exr:tgi-cos5 {level=2}
Find the trigonometric interpolant on $N = 8$ points of each function:

1. $\cos 5x$;
2. $\sin 4x$;
3. $\cos 4x$;
4. $\cos 12x + \sin 9x$.
:::

::: exercise exr:tgi-count-1024 {level=2}
For $N = 1024$:

1. How many butterflies does the radix-2 FFT use, and how many of them have a twiddle factor different from 1?
2. Estimate the number of real floating point operations, with 6 for a complex multiplication and 2 for a complex addition.
3. Compare with the direct sum, and with the measured ratio of times in @sec:tgi-fft.
:::

::: exercise exr:tgi-padding {level=2}
A signal of length 100 is smoothed by a kernel of length 50.

1. What is the least $N$ for which @prop:tgi-zero-padding gives the linear convolution, and which power of 2 does the Go function choose?
2. Suppose we use $N = 128$. Show that the result is $c_j = l_j + l_{j + 128}$, where $l$ is the linear convolution, and find the indices $j$ that are wrong.
:::

::: exercise exr:tgi-sin-exact {level=2}
Let $N = 2n$ be even.

1. Show that for $n \ge 2$ the spectral derivative of the samples of $\sin x$ is exactly $\cos x_j$.
2. For which integers $k \ge 1$ is the spectral derivative of the samples of $\sin kx$ exactly $k \cos kx_j$?
3. What does the method return for $\sin nx$, and why?
:::

::: exercise exr:tgi-multiply {level=2 compute=true}
Use the Go function `Multiply` of the package `fourier`.

1. Multiply two random integers of 10,000 digits and compare the product with the one computed by the package `math/big`.
2. Print the largest distance between an entry of the floating point convolution and the nearest integer.
3. Time `Multiply` for 10,000 and 100,000 digits, and compare with the cost $O(n^2)$ of the school method.
:::

::: exercise exr:tgi-strip {level=3}
Let $f$ be $2\pi$-periodic and analytic in the strip $\lvert \operatorname{Im} z \rvert < a$, with $\lvert f(z) \rvert \le M$ there. Prove $\lvert c_k \rvert \le M e^{-a \lvert k \rvert}$, which is the first part of @thm:tgi-geometric. Use Cauchy's theorem on a rectangle with the sides $[0, 2\pi]$ and $[0, 2\pi] \mp ib$, $0 < b < a$.
:::

::: exercise exr:tgi-radix-3 {level=3}
Let $N = 3M$.

1. Split the sum for $F_k$ by $j \bmod 3$ and show $F_k = A_k + \omega_N^{-k} B_k + \omega_N^{-2k} C_k$, where $A$, $B$ and $C$ are transforms of length $M$.
2. Write $F_k$, $F_{k + M}$ and $F_{k + 2M}$ for $0 \le k < M$ in terms of $A_k$, $\omega_N^{-k} B_k$, $\omega_N^{-2k} C_k$ and $\zeta = e^{-2\pi i/3}$.
3. For $N = 3^{q}$ count the multiplications by twiddle factors, and show that the total cost is $O(N \log N)$.
:::

::: exercise exr:tgi-dct-half-length {level=3}
Let $g$ be a real vector of length $2n$, and put $z_l = g_{2l} + i g_{2l + 1}$ for $l = 0, \dots, n - 1$. Let $Z$, $E$ and $O$ be the transforms of length $n$ of $z$, of the even samples and of the odd samples of $g$.

1. Show that $E_k = \frac{1}{2}(Z_k + \overline{Z_{n - k}})$ and $O_k = \frac{1}{2i}(Z_k - \overline{Z_{n - k}})$, with $Z_n = Z_0$.
2. Deduce that the transform $G$ of length $2n$ of $g$, and so the cosine transform of @prop:tgi-chebyshev-dct, costs one complex FFT of length $n$ and $O(n)$ more operations.
:::

::: exercise exr:tgi-skew {level=3}
Let $D$ be the spectral differentiation matrix of @prop:tgi-spectral-derivative for even $N$. Without using @eq:tgi-spectral-matrix, prove from @eq:tgi-spectral-transform that

1. $D$ is real;
2. $D$ is skew-symmetric, $D^{\mathsf T} = -D$;
3. the eigenvalues of $D$ are $ik$ for $\lvert k \rvert < N/2$ and $0$, and $D$ has rank $N - 2$.
:::

::: exercise exr:tgi-gauss {level=4 source=heideman1984}
Follow Heideman, Johnson and Burrus. Describe how Gauss in 1805 computed the trigonometric interpolant of 12 observations of the asteroid Juno by splitting them into groups, and write his method as a splitting $N = N_1 N_2$ of @eq:tgi-split.
:::

::: exercise exr:tgi-fft-accuracy {level=4 source=higham2002}
Follow Higham. Prove the bound @eq:tgi-fft-error for the radix-2 FFT in the standard model, with computed twiddle factors of error at most $\mu$.
:::

## Talk about it

- Equispaced points are the worst choice for polynomial interpolation and the best for trigonometric interpolation. What is different about the two problems?
- The FFT made the Fourier transform cheap in 1965. Which computations of today would not be possible with the direct sum?
- Aliasing cannot be undone after sampling. What should a device that records sound do before it samples?
- Small project: write a Go program that reads the hourly temperatures of one week, computes the trigonometric interpolant, prints the size of the coefficients, and finds the time of the highest temperature between the samples. Test it on data made from a known function.
