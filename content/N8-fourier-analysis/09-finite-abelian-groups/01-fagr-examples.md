---
title: The discrete transform again
---

A2 defined the discrete Fourier transform of a vector $x$ in $\mathbb{C}^N$ (@def:cip-dft) by
$$ X_k = \frac{1}{\sqrt N} \sum_{j=0}^{N-1} e^{-2\pi i jk/N} x_j , \qquad k = 0, \dots, N - 1 . $$ {#eq:fagr-unitary}
With the factor $\frac{1}{\sqrt N}$ it is a unitary map (@prop:cip-dft-unitary). For $x = (1, 2, 3, 4)$ it gives $X = (5, -1 + i, -1, -1 - i)$, and both vectors have the squared length $30$ (@ex:cip-dft-four).

The indices $j$ are best seen as residue classes modulo $N$, because $e^{-2\pi i jk/N}$ does not change when $j$ or $k$ grows by $N$. So a vector in $\mathbb{C}^N$ is a function on $\mathbb{Z}/N\mathbb{Z}$, and @eq:fagr-unitary compares it with the waves $e^{2\pi i jk/N}$. Such waves have appeared three times in this book:

- on the circle, $e^{in\theta}$ for each integer $n$;
- on the line, $e^{2\pi i x\xi}$ for each real $\xi$;
- on $\mathbb{Z}/N\mathbb{Z}$, $e^{2\pi i jk/N}$ for each class $k$.

In each case the wave has modulus $1$ and turns a sum into a product, as in $e^{in(\theta + \eta)} = e^{in\theta} e^{in\eta}$. The first question of this chapter is how far this property goes. Section 9.2 takes it as the definition of a wave on any finite abelian group. Section 9.3 proves that there are always enough waves to write every function as their sum. Sections 9.4 and 9.5 use this for prime numbers, for matrices and for random walks. Section 9.5 also explains the cosines of the JPEG format, which A1 mentioned in Section 13.7.

The second question is how to compute. The definition @eq:fagr-unitary asks for $N$ products for each of the $N$ values of $k$.

::: algorithm alg:fagr-dft (The direct transform)
1. input: complex numbers $a_0, \dots, a_{N-1}$.
2. Store the powers $w_r = e^{-2\pi i r/N}$ for $r = 0, \dots, N - 1$.
3. For each $k = 0, \dots, N - 1$ add up the products $a_j w_r$ with $r = jk \bmod N$ for $j = 0, \dots, N - 1$, and call the sum $A_k$.
4. output: $A_0, \dots, A_{N-1}$, after $N^2$ complex multiplications.
:::

```go file=examples/N8/fft/fft.go region=dft
A := make([]complex128, N)
for k := range N {
    for j := range N {
        A[k] += a[j] * w[j*k%N]
        count++
    }
}
return A, count
```

For one second of sound with $44100$ samples this is about $1.9 \cdot 10^9$ multiplications. Section 9.6 finds a method with about $\frac N2 \log_2 N$ of them, and Section 9.7 uses it to multiply polynomials and integers.

Three factors in front of the sum are in use, so we fix our own now. The algorithms, as Mathlib does, compute the plain sum $A_k$. A2 takes $X_k = \frac{1}{\sqrt N} A_k$. From Section 9.3 on, the transform of a function is a mean, $\frac1N A_k$, as for the Fourier coefficients on the circle.

::: check chk:fagr-examples
1. For $x = (1, 2, 3, 4)$, what are the plain sums $A_k$ and the means $\frac14 A_k$?
2. Which two properties do the waves on the circle, on the line and on $\mathbb{Z}/N\mathbb{Z}$ share?
3. How many multiplications does @alg:fagr-dft take for $N = 1024$?
:::
