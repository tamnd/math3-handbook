---
title: Factoring the length
---

@eq:fftp-dft takes $N^2$ products. The fast transform of @thm:fagr-fft splits the record into its even and odd samples, and this needs an even length. The same idea works for every factor of $N$.

Let $N = N_1 N_2$. Write the time and the bin with two digits each, but in opposite orders:
$$ n = n_1 + N_1 n_2 , \qquad k = k_2 + N_2 k_1 , \qquad 0 \le n_1, k_1 < N_1 , \quad 0 \le n_2, k_2 < N_2 . $$ {#eq:fftp-digits}
Division with rest shows that each $n$ and each $k$ from $0$ to $N - 1$ has exactly one such form.

::: theorem thm:fftp-cooley-tukey (Cooley and Tukey)
Let $N = N_1 N_2$ with any integers $N_1, N_2 \ge 1$, and use the digits @eq:fftp-digits. Then
$$ X[k_2 + N_2 k_1] = \sum_{n_1 = 0}^{N_1 - 1} e^{-2\pi i n_1 k_1/N_1} \bigg( e^{-2\pi i n_1 k_2/N} \sum_{n_2 = 0}^{N_2 - 1} x[n_1 + N_1 n_2]\, e^{-2\pi i n_2 k_2/N_2} \bigg) . $$ {#eq:fftp-split}
So one transform of length $N$ consists of $N_1$ transforms of length $N_2$, then $N$ products with the numbers $e^{-2\pi i n_1 k_2/N}$, then $N_2$ transforms of length $N_1$.
:::

::: proof
The product of the two indices is
$$ nk = (n_1 + N_1 n_2)(k_2 + N_2 k_1) = n_1 k_2 + N_2 n_1 k_1 + N_1 n_2 k_2 + N n_2 k_1 . $$
Divide by $N$. The last term becomes an integer and contributes the factor 1. The other three give $\frac{n_1 k_2}{N}$, $\frac{n_1 k_1}{N_1}$ and $\frac{n_2 k_2}{N_2}$. Insert this in @eq:fftp-dft and sum over $n_2$ first. For each $n_1$ the inner sum is a transform of length $N_2$ in $k_2$. For each $k_2$ the outer sum is a transform of length $N_1$ in $k_1$.
:::

::: lean thm:fftp-cooley-tukey
:::

The factors $e^{-2\pi i n_1 k_2/N}$ are the [twiddle factors]{.idx}. The theorem does not ask that $N_1$ and $N_2$ have no common divisor, so it splits $1024$ and $9$ as well as $12$. Forget the twiddle factors, and you get two sets of transforms with no relation between them: the result is wrong for all $N_1, N_2 \ge 2$. @thm:fagr-fft is the case $N_1 = 2$. @fig:fftp-factoring shows the two orders for $N = 12$.

::: figure fig:fftp-factoring {fig=c6-fftp-factoring width=0.95}
The indices for $N = 12 = 3 \cdot 4$. Left: the time $n = n_1 + 3n_2$. Each row is transformed, with length 4. Middle: the exponents $n_1 k_2$ of the twiddle factors $e^{-2\pi i n_1 k_2/12}$. Right: the bins $k = k_2 + 4k_1$ after the transforms of the columns, with length 3. Shaded: one row, and one column of the result.
:::

In the figure the time runs down the columns, and the bins run along the rows.

::: example ex:fftp-length-six (Length 6 from lengths 2 and 3)
Let $x = (0, 1, 2, 3, 4, 5)$, $N_1 = 2$ and $N_2 = 3$. The even samples $(0, 2, 4)$ have the transform $E = (6, -3 + \sqrt3\, i, -3 - \sqrt3\, i)$. The odd samples are larger by 1, so only the entry at bin 0 changes: $O = (9, -3 + \sqrt3\, i, -3 - \sqrt3\, i)$.

The twiddle factors for $n_1 = 1$ are $1$, $e^{-\pi i/3} = \frac{1 - \sqrt3\, i}{2}$ and $e^{-2\pi i/3} = \frac{-1 - \sqrt3\, i}{2}$. The products with $O$ are $9$ and
$$ (-3 + \sqrt3\, i)\, \tfrac{1 - \sqrt3\, i}{2} = 2\sqrt3\, i , \qquad (-3 - \sqrt3\, i)\, \tfrac{-1 - \sqrt3\, i}{2} = 2\sqrt3\, i . $$
A transform of length 2 is a sum and a difference. So $X[k_2]$ and $X[k_2 + 3]$ are $6 \pm 9$, $-3 + \sqrt3\, i \pm 2\sqrt3\, i$ and $-3 - \sqrt3\, i \pm 2\sqrt3\, i$. In order,
$$ X = (15,\ -3 + 3\sqrt3\, i,\ -3 + \sqrt3\, i,\ -3,\ -3 - \sqrt3\, i,\ -3 - 3\sqrt3\, i) . $$
The entries $k$ and $6 - k$ are conjugate, as @prop:fftp-bins (c) demands.
:::

## All prime factors

The transforms of length $N_2$ can be split again, and so on down to the primes. This is the **mixed-radix fast Fourier transform**: the factors, the radices, may differ.

::: algorithm alg:fftp-mixed (Mixed-radix transform)
Input: $x[0], \dots, x[N-1]$ with $N \ge 1$.

1. if $N$ is $1$ or prime, return the sums @eq:fftp-dft; let $p$ be the smallest prime factor of $N$
2. $m \leftarrow N/p$
3. for $a = 0, \dots, p - 1$: transform $x[a], x[a + p], \dots, x[a + p(m-1)]$ by this algorithm, result $Y_a$
4. for $k = 0, \dots, m - 1$
5. | $c_a \leftarrow e^{-2\pi i ak/N}\, Y_a[k]$ for $a = 0, \dots, p - 1$
6. | $X[k], X[k + m], \dots, X[k + (p-1)m] \leftarrow$ the transform of $c_0, \dots, c_{p-1}$ by @eq:fftp-dft
7. return $X$
:::

```go file=examples/C6/fft/fft.go region=mixed
N, p := len(x), factor(len(x))
if p == N {
    return DFT(x)
}
m := N / p
parts := make([][]complex128, p)
for a := range parts {
    s := make([]complex128, m)
    for b := range s {
        s[b] = x[a+p*b]
    }
    parts[a] = Mixed(s)
}
X, c := make([]complex128, N), make([]complex128, p)
for k := range m {
    for a := range c {
        c[a] = root(a*k, N) * parts[a][k]
    }
    for j, v := range DFT(c) {
        X[k+m*j] = v
    }
}
return X
```

What does it cost? Let $C(N)$ be the number of complex products, those with the factor 1 included. A prime length has $C(p) = p^2$. The split gives $C(N) = p\, C(m) + N + m p^2$, so $\frac{C(N)}{N} = \frac{C(m)}{m} + 1 + p$. For $N = p_1 p_2 \cdots p_r$ with primes $p_i$ we get
$$ C(N) = N (p_1 + p_2 + \dots + p_r + r - 1) . $$ {#eq:fftp-cost}
The number of additions is $N \sum_i (p_i - 1)$ by the same recursion. So the cost is of the order $N(p_1 + \dots + p_r)$. For $N = 1000 = 2^3 \cdot 5^3$ this is $26000$ products instead of a million. For the prime $1009$ it is $1009^2 = 1018081$, and nothing is gained. @fig:fftp-costs shows how the cost jumps from one length to the next.

## Real signals and split radix

A real record has half as many numbers as a complex one, and the work can be halved too.

::: proposition prop:fftp-real (Real signals) {lean="none: the two half-length transforms for a real signal need the discrete Fourier transform on Fin N with a split into even and odd indices, which Mathlib does not have in this form"}
Let $N$ be even and $x$ real. Put $z[n] = x[2n] + i\, x[2n+1]$ for $0 \le n < \frac N2$, with the transform $Z$ of length $\frac N2$, and $Z[\frac N2] = Z[0]$. For $0 \le k < \frac N2$ let
$$ E[k] = \tfrac12 \big( Z[k] + \overline{Z[\tfrac N2 - k]} \big) , \qquad O[k] = \tfrac{1}{2i} \big( Z[k] - \overline{Z[\tfrac N2 - k]} \big) . $$
Then $X[k] = E[k] + e^{-2\pi i k/N}\, O[k]$ and $X[k + \frac N2] = E[k] - e^{-2\pi i k/N}\, O[k]$.
:::

You prove this in @exr:fftp-real. One complex transform of half the length and of the order $N$ further operations are enough.

For powers of 2 the count can fall further. Count real operations, with six for a complex product and two for a complex sum. The radix-2 transform with $\frac N2 \log_2 N$ products and $N \log_2 N$ sums has $5N \log_2 N$ of them, which is $51200$ for $N = 1024$. Some products are with $1$ or $-i$ and need no work, and those with $\frac{\pm 1 \pm i}{\sqrt2}$ need four operations. With these savings radix 2 needs $5N \log_2 N - 10N + 16$ operations for $N \ge 4$, here $40976$.

The [split radix]{.idx} transform splits the even samples off as one part and the odd samples as two parts of length $\frac N4$. It needs $4N \log_2 N - 6N + 8$ operations for $N = 2^t \ge 2$ [@duhamelhollmann1984]. For $N = 1024$ this is $34824$, less by 15 percent than radix 2 with the same savings. The derivation is @exr:fftp-split-radix.

::: check chk:fftp-factoring
1. How many complex products does @eq:fftp-cost give for $N = 12$? Compare with $N^2$.
2. In @eq:fftp-split let $N_1 = 4$ and $N_2 = 2$. Which twiddle factors are not $1$?
3. A record has $N = 1009$ samples. What does the transform show if you drop the last sample and use $N = 1008 = 2^4 \cdot 3^2 \cdot 7$ instead? How many products does it take?
:::
