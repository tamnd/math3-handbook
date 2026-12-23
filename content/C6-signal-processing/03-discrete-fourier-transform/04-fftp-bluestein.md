---
title: Any length in order N log N
---

For a prime length @thm:fftp-cooley-tukey has nothing to split. But sometimes the length is given: 1009 samples may hold a whole number of turns of a machine, and a longer record would leak. In 1970 Bluestein found a way with one line of algebra:
$$ 2kn = k^2 + n^2 - (k - n)^2 . $$ {#eq:fftp-square}
It turns the product $kn$ in the exponent into a difference $k - n$, and a sum over differences is a convolution.

::: theorem thm:fftp-bluestein (Bluestein) {lean="none: the chirp identity with a circular convolution of length L needs a reindexing of sums modulo L that has no short proof from Mathlib"}
Let $N \ge 1$ and $c[n] = e^{-\pi i n^2/N}$ for $n \in \mathbb{Z}$. Let $L \ge 2N - 1$, and let $a$ and $b$ be the signals of length $L$ with
$$ a[n] = x[n]\, c[n] \ (0 \le n < N) , \qquad b[n] = \overline{c[n]} \ (0 \le n < N) , \qquad b[L - n] = \overline{c[n]} \ (0 < n < N) $$
and all other values $0$. Then
$$ X[k] = c[k]\, (a \circledast b)[k] , \qquad 0 \le k < N , $$ {#eq:fftp-bluestein}
where $\circledast$ is the [[circular-convolution|circular convolution]] of length $L$. So a transform of any length $N$ costs of the order of $N \log N$ operations.
:::

::: proof
By @eq:fftp-square, $e^{-2\pi i kn/N} = c[k]\, c[n]\, \overline{c[k - n]}$. Therefore
$$ X[k] = c[k] \sum_{n=0}^{N-1} a[n]\, \overline{c[k - n]} . $$
Here $k - n$ lies between $-(N-1)$ and $N - 1$. The two parts of $b$ do not overlap, because $L - (N - 1) \ge N$. Since $c[-m] = c[m]$, the value of $b$ at the rest of $m$ modulo $L$ is $\overline{c[m]}$ for every $\lvert m \rvert \le N - 1$. So the sum is $(a \circledast b)[k]$.

For the cost, take for $L$ the smallest power of 2 with $L \ge 2N - 1$. Then $L < 4N$. By @thm:tgi-convolution the convolution needs three transforms of length $L$ and $L$ products, and $a$ and the factors $c[k]$ need $2N$ more products.
:::

The signal $c$ is a [chirp]{.idx}: its frequency grows with time. Does it repeat after $N$ steps, so that a convolution of length $N$ would do? We have
$$ c[n + N] = e^{-\pi i (n^2 + 2nN + N^2)/N} = (-1)^N c[n] . $$
For even $N$ the chirp has the period $N$, and @eq:fftp-bluestein holds also with $L = N$ and $b = \overline{c}$. For odd $N$ it has the period $2N$ only. A convolution of length $N$ is no easier than the transform. The point of the method is that $L \ge 2N - 1$ lets us choose a power of 2.

::: algorithm alg:fftp-bluestein (Bluestein's algorithm)
Input: $x[0], \dots, x[N-1]$ with any $N \ge 1$.

1. $L \leftarrow$ the smallest power of 2 with $L \ge 2N - 1$
2. for $n = 0, \dots, N - 1$: $c[n] \leftarrow e^{-2\pi i s/(2N)}$, where $s$ is the rest of $n^2$ modulo $2N$
3. fill $a$ and $b$ of length $L$ as in @thm:fftp-bluestein
4. $A, B \leftarrow$ the transforms of $a$ and $b$ by radix 2
5. $y \leftarrow$ the inverse transform of $A[k] B[k]$
6. return $X[k] = c[k]\, y[k]$ for $k = 0, \dots, N - 1$
:::

```go file=examples/C6/fft/fft.go region=bluestein
N := len(x)
L := PowerOfTwo(2*N - 1)
c := make([]complex128, N)
a, b := make([]complex128, L), make([]complex128, L)
for n := range c {
    c[n] = root(n*n, 2*N)
    a[n] = x[n] * c[n]
    b[n] = cmplx.Conj(c[n])
    b[(L-n)%L] = b[n]
}
X := CircularConvolve(a, b)[:N]
for k := range X {
    X[k] *= c[k]
}
return X
```

This is **Bluestein's algorithm**. For $N = 1009$ it works with $L = 2048$. If the transform $B$ is stored, there are two transforms with $\frac L2 \log_2 L = 11264$ products each, then $2048$ products for $AB$ and $2018$ for the chirp. The sum is $26594$, against $1018081$ for the definition. Here a product with $\pm 1$ in a transform of length 2 is not counted. With the rule of @eq:fftp-cost the sum is $135138$.

::: figure fig:fftp-costs {fig=c6-fftp-costs width=1}
Complex products for the lengths $N = 2, \dots, 200$, on a logarithmic vertical axis. Dots: the mixed-radix transform, @eq:fftp-cost. Dashed line: the definition, $N^2$, which the dots reach at the prime lengths and at 6 and 8, and pass at 4. Solid line: Bluestein's algorithm with $B$ stored and $\frac L2 \log_2 L$ products for each transform. It jumps where $L$ doubles. For the prime 199 it takes 5518 products instead of 39601.
:::

::: example ex:fftp-length-five (Length 5)
Let $x = (0, 1, 2, 3, 4)$. The squares $0, 1, 4, 9, 16$ have the rests $0, 1, 4, 9, 6$ modulo 10, so the chirp is
$$ c = \big( 1,\ e^{-\pi i/5},\ e^{-4\pi i/5},\ e^{-9\pi i/5},\ e^{-6\pi i/5} \big) . $$
We take $L = 16 \ge 9$. The signal $b$ has $\overline{c[0]}, \dots, \overline{c[4]}$ at the places $0, \dots, 4$, then seven zeros, and $\overline{c[4]}, \dots, \overline{c[1]}$ at the places $12, \dots, 15$. For $k = 1$ the convolution is
$$ (a \circledast b)[1] = a[0]\, \overline{c[1]} + a[1]\, \overline{c[0]} + a[2]\, \overline{c[1]} + a[3]\, \overline{c[2]} + a[4]\, \overline{c[3]} , $$
where the first term uses $b[1]$ and the third uses $b[15]$. Times $c[1]$ this is $X[1] = -2.5 + 3.4410\, i$. The definition gives the same number, $-\frac52 + \frac52 \cot(\frac\pi5)\, i$. No transform of length 5 was needed.
:::

::: pitfall pit:fftp-chirp-angle (The angle of the chirp)
For $N = 10^6$ the number $\frac{\pi n^2}{N}$ grows to about $3 \cdot 10^6$. Its rounding error is then of the size $3 \cdot 10^6\, u$, and all of it goes into the angle. So reduce $n^2$ modulo $2N$ with integers first, as in step 2. Do not reduce modulo $N$: this changes the sign of $c[n]$ whenever $\lfloor n^2/N \rfloor$ is odd.
:::

There is a second way for prime lengths, found by Rader two years earlier. It orders the bins by the powers of a primitive root, a number whose powers give all classes modulo $N$ except $0$. It also ends in a convolution (@exr:fftp-rader).

::: check chk:fftp-bluestein
1. Which $L$ does the algorithm take for $N = 500$, and which for $N = 520$?
2. Write the chirp for $N = 3$. Is $c[3] = c[0]$?
3. Why would you still pad a record to a length $2^t$ when you are free to do so?
:::
