---
title: The radix-2 algorithm
---

One photograph has millions of pixels. For $N = 2^{20}$ samples the direct sum of @eq:tgi-coefficients costs $10^{12}$ complex multiplications, and the fast Fourier transform of this section about $10^{7}$: hours against seconds.

## Splitting into even and odd samples

Let $N$ be even, and split the sum for $F_k$ into the terms with even $j = 2l$ and odd $j = 2l + 1$. Since $\omega_N^{2} = \omega_{N/2}$,
$$ F_k = \sum_{l = 0}^{N/2 - 1} f_{2l} \, \omega_{N/2}^{-lk} + \omega_N^{-k} \sum_{l = 0}^{N/2 - 1} f_{2l + 1} \, \omega_{N/2}^{-lk} = E_k + \omega_N^{-k} O_k , $$ {#eq:tgi-split}
where $E$ and $O$ are the transforms of length $N/2$ of the even samples and of the odd samples. Both have period $N/2$ in $k$, and $\omega_N^{-(k + N/2)} = -\omega_N^{-k}$. So for $k = 0, \dots, N/2 - 1$,
$$ F_k = E_k + \omega_N^{-k} O_k, \qquad F_{k + N/2} = E_k - \omega_N^{-k} O_k . $$ {#eq:tgi-butterfly}
One product $\omega_N^{-k} O_k$ serves two outputs.

::: definition def:tgi-butterfly (Butterfly)
A **butterfly** with the twiddle factor $w$ is the map $(a, b) \mapsto (a + wb, \; a - wb)$ of $\mathbb{C}^{2}$. It costs one complex multiplication and two complex additions.
:::

::: lean def:tgi-butterfly
:::

The name comes from the shape of its diagram, two lines that cross. The Go function `FFTRecursive` follows @eq:tgi-butterfly:

```go file=examples/C1/fourier/fourier.go region=fft-recursive
n := len(f)
if n == 1 {
    return []complex128{f[0]}
}
even := make([]complex128, n/2)
odd := make([]complex128, n/2)
for j := 0; j < n/2; j++ {
    even[j], odd[j] = f[2*j], f[2*j+1]
}
E, O := FFTRecursive(even), FFTRecursive(odd)
F := make([]complex128, n)
for k := 0; k < n/2; k++ {
    t := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(n)) * O[k]
    F[k], F[k+n/2] = E[k]+t, E[k]-t // the butterfly
}
return F
```

::: theorem thm:tgi-fft-count (Cost of the radix-2 FFT)
Let $N = 2^{p}$. The recursion @eq:tgi-butterfly, applied down to transforms of length 1, computes the transform $F$ of $f$ with $\frac{N}{2} \log_2 N$ butterflies, that is, $\frac{N}{2} \log_2 N$ complex multiplications and $N \log_2 N$ complex additions.
:::

::: proof
The transform of length 1 is $F_0 = f_0$, with no operation. For $N = 2^{p}$ with $p \ge 1$, @eq:tgi-butterfly is correct by @eq:tgi-split, and it uses two transforms of length $N/2$ and $N/2$ butterflies. So the number $B(N)$ of butterflies satisfies $B(1) = 0$ and $B(N) = 2B(N/2) + N/2$. Then $B(N)/N = B(N/2)/(N/2) + \frac{1}{2}$, so $B(N)/N = p/2$ and $B(N) = \frac{N}{2} p$.
:::

::: lean thm:tgi-fft-count
:::

The count includes the butterflies with $w = 1$. There are $N - 1$ of them, one in each of the $N - 1$ transforms of length at least 2 in the recursion, so the number of nontrivial multiplications is $\frac{N}{2} \log_2 N - N + 1$. A complex multiplication costs 4 real multiplications and 2 real additions, so the FFT costs about $5 N \log_2 N$ real operations. @fig:tgi-cost compares the counts.

::: figure fig:tgi-cost {fig=c1-tgi-cost width=0.95}
The number of complex multiplications against $N = 2, 4, \dots, 2^{21}$, on scales of powers of ten: $N^{2}$ for the direct sum (black) and $\frac{N}{2} \log_2 N$ for the radix-2 FFT (accent). Their ratio $2N/\log_2 N$ is 205 at $N = 1024$ and $2 \cdot 10^{5}$ at $N = 2^{21}$.
:::

Measured times follow the counts. On one core of a server the Go functions `DFT` and `FFT` took $27.5$ ms and $0.31$ ms for $N = 1024$, and $6.94$ s and $14.7$ ms for $N = 16384$, ratios of 89 and 472.

## The iterative form

The recursion allocates new arrays at each level, and production programs work in place instead. Unroll the recursion for $N = 8$. The first split sorts the samples by the last bit of the index: $(f_0, f_2, f_4, f_6)$ and $(f_1, f_3, f_5, f_7)$. The second split sorts each half by the next bit, and so on. At the bottom the samples stand in the order $f_0, f_4, f_2, f_6, f_1, f_5, f_3, f_7$. Written in binary, $4 = 100_2$ stands at position $1 = 001_2$, and $6 = 110_2$ at position $3 = 011_2$: each index stands at the position given by its bits read backwards.

::: definition def:tgi-bit-reversal (Bit-reversal permutation)
Let $N = 2^{p}$, and write $j = b_{p - 1} 2^{p - 1} + \dots + b_1 2 + b_0$ with bits $b_i \in \{0, 1\}$. Its bit reversal is $r(j) = b_0 2^{p - 1} + b_1 2^{p - 2} + \dots + b_{p - 1}$. The **bit-reversal permutation** of a vector of length $N$ moves the entry with index $j$ to the index $r(j)$.
:::

::: lean def:tgi-bit-reversal
:::

Since $r(r(j)) = j$, the permutation is its own inverse. It is done in place by swapping $f_j$ and $f_{r(j)}$ for each $j < r(j)$. @fig:tgi-bit-reversal shows it for $N = 16$.

::: figure fig:tgi-bit-reversal {fig=c1-tgi-bit-reversal width=0.95}
The bit-reversal permutation for $N = 16$. Each index $j$ in the top row, with its four bits, is joined to $r(j)$ in the bottom row. The pairs $1 \leftrightarrow 8$, $3 \leftrightarrow 12$ and so on are swapped; the indices $0$, $6$, $9$ and $15$, whose bits read the same both ways, stay in place (accent).
:::

After the permutation the algorithm runs the levels of the recursion from the bottom up. In stage $s = 1, \dots, p$ it combines neighbouring blocks of length $m/2$, with $m = 2^{s}$, into transforms of length $m$ by butterflies with the factors $\omega_m^{-k}$, $k = 0, \dots, m/2 - 1$. @fig:tgi-butterfly draws the whole computation for $N = 8$.

::: figure fig:tgi-butterfly {fig=c1-tgi-butterfly width=0.95}
The butterfly diagram of the FFT of length 8. The samples enter on the left in bit-reversed order, and the transform $F_0, \dots, F_7$ leaves on the right in natural order. Stage 1 combines neighbours, stage 2 rows two apart with the factors $1$ and $w_4^{1} = \omega_4^{-1}$, and stage 3 rows four apart. The butterfly of stage 3 that joins rows 1 and 5 with the factor $w_8^{1} = \omega_8^{-1}$ is in the accent colour.
:::

The Go functions do the permutation with the bit reversal of a machine word and then the stages:

```go file=examples/C1/fourier/fourier.go region=bit-reverse
n := len(f)
shift := 64 - bits.Len(uint(n-1))
for j := 0; j < n; j++ {
    r := int(bits.Reverse64(uint64(j)) >> shift)
    if j < r {
        f[j], f[r] = f[r], f[j]
    }
}
```

```go file=examples/C1/fourier/fourier.go region=fft-iterative
n := len(f)
if n <= 1 {
    return
}
BitReverse(f)
for m := 2; m <= n; m *= 2 { // the length of the transforms built in this stage
    for k := 0; k < m/2; k++ {
        w := cmplx.Rect(1, -2*math.Pi*float64(k)/float64(m))
        for s := 0; s < n; s += m {
            t := w * f[s+k+m/2]
            f[s+k], f[s+k+m/2] = f[s+k]+t, f[s+k]-t
        }
    }
}
```

The inverse transform is the function `IFFT`. By @prop:tgi-inverse it conjugates its input, calls `FFT`, conjugates again and divides by $N$, so it costs one more FFT and $O(N)$ operations. The tests of the package compare `FFT` with `DFT` and check that `IFFT` undoes `FFT`.

## Other lengths

The split @eq:tgi-split works for every factor of $N$. If $N = N_1 N_2$, the sum splits into $N_1$ transforms of length $N_2$, which are then combined by small transforms of length $N_1$ with twiddle factors. This is the general algorithm of Cooley and Tukey [@cooley1965], and @exr:tgi-radix-3 works out the case $N_1 = 3$. For a prime $N$ other methods turn the transform into a convolution, so libraries transform any length in $O(N \log N)$ operations, fastest when $N$ has only small prime factors.

A non-example: an algorithm that splits $N$ into two halves and computes each half of the outputs by its own direct sum still costs $2 \cdot N \cdot \frac{N}{2} = N^{2}$ multiplications. The saving of the FFT comes from @eq:tgi-butterfly, where each product $\omega_N^{-k} O_k$ is used twice, and from repeating this in each level.

::: pitfall pit:tgi-pad-length
Do not pad samples with zeros to reach a power of 2 when you want the interpolant or the Fourier coefficients. The padded vector has a different transform, with other frequencies and a jump at the end of the data. Padding is right for convolutions, as @sec:tgi-convolution shows.
:::

::: check chk:tgi-fft
1. Write the bit reversal of every index for $N = 8$, and list the fixed points.
2. How many butterflies does the radix-2 FFT of length 16 use, and how many of them have $w = 1$?
3. Apply @eq:tgi-butterfly once to compute the transform of $(1, 2, 3, 4)$ from the transforms of $(1, 3)$ and $(2, 4)$.
:::
