---
title: Long convolutions
---

A filter with $M + 1$ taps acts on a signal by $y[n] = \sum_{m=0}^{M} h[m]\, x[n - m]$. That costs $M + 1$ products per sample. One transform of the whole signal would be cheaper, but a telephone call has no last sample yet. We cut the signal into blocks.

::: proposition prop:fftp-overlap-add (Overlap and add) {lean="none: the block decomposition of a convolution with the overlaps of the blocks is a bookkeeping of finite sums with no short proof from Mathlib"}
Let $h$ be a filter with $h[n] = 0$ for $n < 0$ and for $n > M$. Let $x$ be a signal with $x[n] = 0$ for $n < 0$, let $B \ge 1$, and let
$$ x_j[n] = \begin{cases} x[n] & \text{if } jB \le n < (j+1)B , \\ 0 & \text{otherwise,} \end{cases} \qquad j = 0, 1, 2, \dots $$

(a) $y = h * x$ is $\sum_{j \ge 0} h * x_j$, and at each $n$ only finitely many terms are not zero.

(b) $h * x_j$ is zero outside of $jB \le n < (j+1)B + M$.

(c) Let $L \ge B + M$. Then the values of $h * x_j$ from $n = jB$ to $jB + L - 1$ are the circular convolution of length $L$ of the filter $h[0], \dots, h[M]$ and the block $x[jB], \dots, x[jB + B - 1]$, both continued by zeros.
:::

::: proof
(a) $x = \sum_j x_j$ with one nonzero term at most for each $n$, and $y[n]$ is a finite sum of $h[m]\, x[n - m]$.

(b) If $h[m]\, x_j[n - m] \ne 0$, then $0 \le m \le M$ and $jB \le n - m \le (j+1)B - 1$. Add the two.

(c) This is @prop:tgi-zero-padding for two finite signals of the lengths $M + 1$ and $B$, whose convolution has the length $B + M \le L$.
:::

The outputs of two neighboring blocks overlap in $M$ places, and there we add them. This is the **overlap-add method**, and @fig:fftp-overlap shows it for three blocks.

::: algorithm alg:fftp-overlap-add (Overlap-add method)
Input: a signal $x$ with $x[n] = 0$ for $n < 0$, a filter $h[0], \dots, h[M]$, a length $L > M$.

1. $B \leftarrow L - M$, and $H \leftarrow$ the transform of $h$ continued by zeros to the length $L$
2. $y \leftarrow 0$
3. for $j = 0, 1, 2, \dots$ while the signal lasts
4. | $V \leftarrow$ the transform of $x[jB], \dots, x[jB + B - 1]$ continued by zeros to the length $L$
5. | $v \leftarrow$ the inverse transform of $H[k] V[k]$
6. | $y[jB + n] \leftarrow y[jB + n] + v[n]$ for $n = 0, \dots, L - 1$
7. | the values $y[jB], \dots, y[jB + B - 1]$ are final
:::

```go file=examples/C6/fft/overlap.go region=overlap
B := L - len(h) + 1
H := Mixed(complexes(h, L))
y := make([]float64, len(x)+len(h)-1)
for s := 0; s < len(x); s += B {
    Y := Mixed(complexes(x[s:min(s+B, len(x))], L))
    for k := range Y {
        Y[k] *= H[k]
    }
    for n, v := range Inverse(Y) {
        if s+n < len(y) {
            y[s+n] += real(v)
        }
    }
}
return y
```

::: figure fig:fftp-overlap {fig=c6-fftp-overlap width=1}
A signal of 60 samples is filtered with the 9 taps $h[n] = \frac19$ in blocks of $B = 20$. Upper part: the signal and the cuts. Middle: the three outputs $h * x_j$, each with 28 values, one under the other (solid, dashed and dotted). Lower part: their sum, which is $h * x$. In the shaded places two outputs overlap.
:::

How long should the blocks be? Each block needs two transforms of length $L$ and $L$ products, and it yields $B = L - M$ final values. With radix 2 the number of complex products per output sample is
$$ \frac{L \log_2 L + L}{L - M} . $$ {#eq:fftp-block-cost}
A small $L$ wastes the overlap, and a large $L$ pays for the logarithm. For a filter with 129 taps, so $M = 128$, the count is this:

| $L$ | 256 | 512 | 1024 | 2048 | 4096 |
| --- | --- | --- | --- | --- | --- |
| $B$ | 128 | 384 | 896 | 1920 | 3968 |
| products per sample | 18.00 | 13.33 | 12.57 | 12.80 | 13.42 |

The best power of 2 is $L = 1024$, and the minimum is flat. A complex product has four real ones, so this is $50.3$ real products per sample against $129$ for the direct sum. The signal and the filter are real, so one complex transform can carry two blocks, one in the real part and one in the imaginary part. Then the count falls to $25.1$.

The price is a delay. The value $y[jB]$ can leave only after the whole block $j$ has arrived. At 8000 samples per second, a block of 896 samples takes $0.112$ seconds. For a call this is a long time, and a shorter block may be better although it costs more.

::: check chk:fftp-overlap
1. A filter has 3 taps and $B = 4$. Which outputs $y[n]$ get contributions from two blocks?
2. What goes wrong if you use $L = B$ in step 4?
3. How long is the delay for $129$ taps and $L = 4096$ at 8000 samples per second?
:::
