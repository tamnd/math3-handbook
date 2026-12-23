---
title: Convolution
---

Multiply $a(x) = 1 + 2x + 3x^2$ by $b(x) = 4 + 5x$. The coefficient of $x^{j}$ in the product is $\sum_m a_m b_{j - m}$, a sum over all ways to write $j$ as $m + (j - m)$:
$$ (1 + 2x + 3x^2)(4 + 5x) = 4 + 13x + 22x^2 + 15x^3 . $$
With the kernel $b = (\frac{1}{4}, \frac{1}{4}, \frac{1}{4}, \frac{1}{4})$ the same sum is a moving average of a signal $a$. It is the convolution of $a$ and $b$. For lists of lengths $L$ and $M$ it has length $L + M - 1$ and costs $LM$ multiplications. This section computes it with three FFTs.

## Circular convolution

The transform treats its input as periodic, so its natural partner is a periodic form of the sum.

::: definition def:tgi-circular-convolution (Circular convolution)
The **circular convolution** of $a, b \in \mathbb{C}^{N}$ is the vector $a \circledast b \in \mathbb{C}^{N}$ with the entries
$$ (a \circledast b)_j = \sum_{m = 0}^{N - 1} a_m \, b_{(j - m) \bmod N}, \qquad j = 0, \dots, N - 1 . $$
:::

::: lean def:tgi-circular-convolution
:::

The index of $b$ wraps around the end of the vector. For $N = 4$, $(a \circledast b)_0 = a_0 b_0 + a_1 b_3 + a_2 b_2 + a_3 b_1$. The product is commutative, since the substitution $m \mapsto j - m$ swaps the roles of $a$ and $b$. In matrix form $a \circledast b = C b$, where $C$ is the circulant matrix whose column $m$ is $a$ shifted down cyclically by $m$ places.

We write $\hat{a}$ for the unscaled transform of $a$, as in @eq:tgi-coefficients.

::: theorem thm:tgi-convolution (Convolution theorem)
For $a, b \in \mathbb{C}^{N}$, the transform of the circular convolution is the entrywise product of the transforms:
$$ \widehat{a \circledast b}_k = \hat{a}_k \, \hat{b}_k, \qquad k = 0, \dots, N - 1 . $$ {#eq:tgi-convolution}
:::

::: proof
Put $l = (j - m) \bmod N$. As $j$ runs over $0, \dots, N - 1$ for a fixed $m$, so does $l$, and $\omega^{-jk} = \omega^{-mk} \omega^{-lk}$ because $j \equiv m + l \pmod N$. So
$$ \widehat{a \circledast b}_k = \sum_{j} \sum_{m} a_m b_{(j - m) \bmod N} \, \omega^{-jk} = \sum_{m} a_m \omega^{-mk} \sum_{l} b_l \, \omega^{-lk} = \hat{a}_k \hat{b}_k . $$
:::

::: lean thm:tgi-convolution
:::

This result is the **convolution theorem**. With @prop:tgi-inverse it gives an algorithm: transform $a$ and $b$, multiply the transforms entrywise, and transform back. For $N = 2^{p}$ that is three FFTs and $N$ products, about $\frac{3}{2} N \log_2 N + N$ complex multiplications against $N^{2}$ for the sum. In the language of matrices, the Fourier basis diagonalizes every circulant matrix, and $\hat{a}$ lists its eigenvalues.

## Linear convolution by zero padding

The polynomial product is a linear convolution, with no wrap. The circular one mixes the end of the result into its beginning. @fig:tgi-convolution shows both for a signal of 16 samples and the moving average.

::: figure fig:tgi-convolution {fig=c1-tgi-convolution width=0.95}
(a) A signal $a$ of length 16, with $a_j = 1$ for $j = 10, \dots, 15$, and the kernel $b = (\frac{1}{4}, \frac{1}{4}, \frac{1}{4}, \frac{1}{4})$ (accent). (b) The circular convolution of length 16: the last three values of the smoothed signal, $\frac{3}{4}, \frac{1}{2}, \frac{1}{4}$, have wrapped around to $j = 0, 1, 2$. (c) The linear convolution of length 19, computed by zero padding to 32: the same values stand at $j = 16, 17, 18$.
:::

The cure is to make the vectors long enough that nothing reaches the end.

::: proposition prop:tgi-zero-padding (Zero padding)
Let $a$ have length $L$ and $b$ length $M$, and let $N \ge L + M - 1$. Extend both with zeros to length $N$; this is **zero padding**. Then the first $L + M - 1$ entries of the circular convolution of the padded vectors are the linear convolution $\sum_m a_m b_{j - m}$ of $a$ and $b$, and the other entries are zero.
:::

::: proof
Fix $j$ with $0 \le j \le N - 1$. A term $a_m b_{(j - m) \bmod N}$ with $m \ge L$ is zero. For $m < L$ and $m > j$ the index $(j - m) \bmod N = N + j - m$ is at least $N - L + 1 \ge M$, so the padded $b$ is zero there. The remaining terms have $0 \le j - m$, with no wrap, and they are the terms of the linear convolution. For $j \ge L + M - 1$ each of them has $j - m \ge M$, so all vanish.
:::

::: lean prop:tgi-zero-padding
:::

The Go function pads to the least power of 2 that is at least $L + M - 1$ and calls the circular convolution:

```go file=examples/C1/fourier/fourier.go region=convolve
m := len(a) + len(b) - 1
n := 1
for n < m {
    n *= 2 // the padded length: a power of 2 that is at least m
}
pa, pb := make([]float64, n), make([]float64, n)
copy(pa, a)
copy(pb, b)
return Circular(pa, pb)[:m]
```

For two lists of length 1000 the sum needs $10^{6}$ multiplications, and the FFT route about $3.6 \cdot 10^{4}$. For a kernel of 4 values the direct sum is cheaper.

## Long integers

An integer is a polynomial evaluated at its base: $123 = 3 + 2 \cdot 10 + 1 \cdot 10^{2}$. To multiply integers, convolve their digits, least significant first, and then carry. For $123 \times 45$, the convolution of $(3, 2, 1)$ and $(5, 4)$ is $(15, 22, 13, 4)$. Carrying from the left gives the digits $5$, $22 + 1 = 23 \to 3$, $13 + 2 = 15 \to 5$ and $4 + 1 = 5$, so $123 \times 45 = 5535$.

The Go function `Multiply` uses blocks of 3 decimal digits, base 1000, convolves the blocks with the FFT, rounds each entry to the nearest integer and carries. For numbers of $n$ digits the school method costs $O(n^{2})$ digit products, and the FFT method $O(n \log n)$ floating point operations. The test of the package compares it with the package `math/big` of Go for numbers up to 10,000 digits. Schönhage and Strassen [@schonhage1971] made the method exact with arithmetic modulo $2^{K} + 1$ in place of complex numbers, at the cost $O(n \log n \log \log n)$ bit operations. Harvey and van der Hoeven [@harvey2021] reached $O(n \log n)$.

::: pitfall pit:tgi-convolution-rounding
The FFT computes the convolution of integers in floating point, and the method is exact only if every entry is rounded to the right integer, that is, if its error is below $\frac{1}{2}$. The entries grow like $n B^{2}$ for $n$ blocks in base $B$, and their rounding errors grow with them. For two random numbers of 10,000 digits in base 1000, with $3334$ blocks each, the entries reach about $8 \cdot 10^{8}$ and the measured errors are about $2 \cdot 10^{-7}$. In base $10^{6}$ the same numbers give entries near $4 \cdot 10^{14}$ and errors of $0.14$, too close to $\frac{1}{2}$, and somewhat longer numbers make the rounding fail. Check the size before you choose the base.
:::

::: check chk:tgi-convolution
1. Compute $(1, 0, 0, 0) \circledast b$ and $(0, 1, 0, 0) \circledast b$ for $b = (b_0, b_1, b_2, b_3)$.
2. What is the transform of $(1, 0, \dots, 0)$, and what does @eq:tgi-convolution say about it?
3. Which $N$ does the Go function choose for lists of lengths 100 and 29?
:::
