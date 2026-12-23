---
title: The Thue-Morse sequence, by proof and by computing
---

Let $X_\zeta$ be the system of the Thue-Morse substitution with the shift $T$ (@ex:uqe-thue-morse), and let $f(x) = (-1)^{x_0}$. By @eq:uqe-any-place each word has a frequency in the parity sequence $s_0, s_1, \dots$, equal to its measure in $X_\zeta$. So the limits @eq:kpm-correlation exist, and $\gamma(n) = \hat\sigma(n)$ with $\sigma = \sigma_f$.

We compute $\gamma(2n)$ from $s_{2k+2n}s_{2k} = s_{k+n}s_k = s_{2k+1+2n}s_{2k+1}$. For $\gamma(2n+1)$ the products at the places $2k$ and $2k + 1$ are $-s_{k+n}s_k$ and $-s_{k+n+1}s_k$. So
$$ \gamma(2n) = \gamma(n) , \qquad \gamma(2n + 1) = -\tfrac12 \big( \gamma(n) + \gamma(n + 1) \big) \qquad (n \ge 0) . $$ {#eq:kpm-morse-rules}
For $n = 0$ the second rule says $3\gamma(1) = -1$.

::: algorithm alg:kpm-morse (Correlations of the Thue-Morse sequence)
Input: a number $N \ge 1$. Output: the fractions $\gamma(0), \dots, \gamma(N)$.

1. Set $\gamma(0) = 1$ and $\gamma(1) = -\frac13$.
2. For $i = 2, \dots, N$ let $k = \lfloor \frac i2 \rfloor$. If $i$ is even, set $\gamma(i) = \gamma(k)$. If $i$ is odd, set $\gamma(i) = -\frac12(\gamma(k) + \gamma(k + 1))$.
:::

For odd $i \ge 3$ we have $k + 1 < i$, so step 2 uses known values. For $n = 9, \dots, 17$ the values are $\frac16, 0, -\frac16, \frac13, -\frac16, 0, \frac16, -\frac13, \frac1{12}$. For $N = 16, 64, 256, 1024, 4096$ the means of $\gamma(n)^2$ over $0 \le n < N$ are $0.11806$, $0.04384$, $0.01685$, $0.00663$ and $0.00265$. They seem to tend to $0$. These numbers cannot prove it, but the rules can.

::: theorem thm:kpm-morse (The spectral measure of the Thue-Morse sequence)
The measure $\sigma$ has no atoms, and it is singular to Lebesgue measure.
:::

::: proof
*No atoms.* Let $S(N) = \sum_{n<N} \gamma(n)^2$ and $C(N) = \sum_{n<N} \gamma(n)\gamma(n + 1)$. By @eq:kpm-morse-rules
$$ S(2N) = S(N) + \tfrac14 \sum_{n<N} \big( \gamma(n) + \gamma(n + 1) \big)^2 = \tfrac32 S(N) + \tfrac12 C(N) + \tfrac14 \big( \gamma(N)^2 - 1 \big) $$ {#eq:kpm-morse-sum}
and $C(2N) = \sum_{n<N} \gamma(2n + 1) (\gamma(n) + \gamma(n + 1)) = -\frac12 \sum_{n<N} (\gamma(n) + \gamma(n + 1))^2 \le 0$. Since $\lvert \gamma(N) \rvert \le 1$, we get $S(2N) \le \frac32 S(N)$ for each even $N$. So the mean $\frac1N S(N)$ falls at least by the factor $\frac34$ from $N$ to $2N$, and it tends to $0$ along the powers of $2$. By @thm:kpm-wiener there are no atoms.

*Two rules for the measure.* Let $D(x) = 2x$ on $\mathbb{T}$. The coefficients of $D_*\sigma$ are $\hat\sigma(2n) = \hat\sigma(n)$, so $D_*\sigma = \sigma$ by @thm:kpm-herglotz. Let $\tau_i(x) = \frac{x + i}{2}$ for $x \in [0, 1)$ and $i = 0, 1$, and let $\rho = \frac12 \big( (\tau_0)_*\sigma + (\tau_1)_*\sigma \big)$. Then $\hat\rho(2n) = \hat\sigma(n)$ and $\hat\rho(2n + 1) = 0$. The measure $(1 - \cos 2\pi x)\rho$ has the coefficients $\hat\rho(k) - \frac12 ( \hat\rho(k - 1) + \hat\rho(k + 1) )$. By @eq:kpm-morse-rules these are the numbers $\hat\sigma(k)$, so
$$ \sigma = (1 - \cos 2\pi x) \cdot \tfrac12 \big( (\tau_0)_*\sigma + (\tau_1)_*\sigma \big) . $$ {#eq:kpm-morse-measure}

*Singular.* Let $\sigma = \sigma_a + \sigma_s$ with $\sigma_a \ll m$ and $\sigma_s \perp m$ (@thm:radn-lebesgue-decomposition). The map $D$ sends null sets of $m$ into null sets, so $D_*\sigma_s \perp m$. It keeps $m$, so $D_*\sigma_a \ll m$, and by uniqueness $D_*\sigma_a = \sigma_a$. Lebesgue measure is ergodic for $D$ (@prop:mps-doubling), so $\sigma_a = cm$ with a number $c \ge 0$, by @lem:uqe-continuous. The right side of @eq:kpm-morse-measure also sends measures $\ll m$ to such measures, and measures $\perp m$ to such measures. So $\sigma_a$ satisfies the same equation. For $\sigma_a = cm$ it says $cm = (1 - \cos 2\pi x)cm$. Hence $c = 0$.
:::

So $\sigma$ is neither a sum of point masses nor a density. It is the measure of one function, and we do not claim that it is the maximal spectral type. The numbers $\gamma(n)$ do not tend to $0$ (@exr:kpm-morse-limit).

## Measures from data

How can we see the measure of a given sequence? For numbers $s_0, \dots, s_{N-1}$ the *periodogram* is
$$ I_N(x) = \frac1N \Big\lvert \sum_{k<N} s_k e^{-2\pi i k x} \Big\rvert^2 . $$ {#eq:kpm-periodogram}

::: proposition prop:kpm-periodogram (Periodograms converge)
Let $(s_k)$ be a bounded real sequence whose correlations @eq:kpm-correlation exist for all $n \ge 0$. There is one measure $\sigma$ on $\mathbb{T}$ with $\hat\sigma(n) = \gamma(n)$, and $\int \varphi I_N \, dm \to \int \varphi \, d\sigma$ for each $\varphi \in C(\mathbb{T})$.
:::

::: proof
For $n \ge 0$ the integrals of $e_n I_N$ and $e_{-n}I_N$ are $\frac1N \sum_{k<N-n} s_{k+n}s_k$, which tends to $\gamma(n)$. By @eq:kpm-square the coefficients of $I_N m$ are positive definite, so the list $\gamma(\lvert n \rvert)$ is so too, and @thm:kpm-herglotz gives $\sigma$. The convergence holds for trigonometric polynomials, and by @cor:sw-trigonometric for each $\varphi$, since the masses are bounded.
:::

For the Thue-Morse sequence and $N = 2^n$ the sum in @eq:kpm-periodogram is a product of $n$ factors, since $s_{k + 2^j} = -s_k$ for $k < 2^j$:
$$ \sum_{k<2^n} s_k e^{-2\pi i k x} = \prod_{j=0}^{n-1} \Big( 1 - e^{-2\pi i 2^j x} \Big) , \qquad I_{2^n}(x) = \prod_{j=0}^{n-1} 2 \sin^2(\pi 2^j x) . $$ {#eq:kpm-morse-product}
At $x = \frac13$ and at $x = \frac23$ the density is $(\frac32)^n$, while its mass stays $1$ (@fig:kpm-morse-density).

::: figure fig:kpm-morse-density {fig=n16-kpm-morse-density width=0.95}
The densities $I_{2^n}$ of the Thue-Morse sequence for $n = 3$, $6$ and $9$. The scales of the heights are different.
:::

::: algorithm alg:kpm-periodogram (Periodogram)
Input: numbers $s_0, \dots, s_{N-1}$ and a power of two $K \ge N$. Output: $I_N(\frac jK)$ for $0 \le j < K$.

1. Put $s_k = 0$ for $N \le k < K$.
2. Compute $A_j = \sum_{k<K} s_k e^{-2\pi i jk/K}$ by halves: with the sums $E_j$ and $O_j$ of length $\frac K2$ for the even and the odd places, $A_j = E_j + e^{-2\pi i j/K}O_j$ and $A_{j + K/2} = E_j - e^{-2\pi i j/K}O_j$.
3. Return $\frac1N \lvert A_j \rvert^2$.
:::

This is the fast Fourier transform. It has $\log_2 K$ levels with $K$ additions each. The function `Transform` is step 2.

```go file=examples/N16/spectral/spectral.go region=transform
// Transform returns the sums of a[k] e^(-2 pi i j k / n) over k, for
// 0 <= j < n. The length n of a must be a power of 2.
func Transform(a []complex128) []complex128 {
    n := len(a)
    if n == 1 {
        return []complex128{a[0]}
    }
    even := make([]complex128, n/2)
    odd := make([]complex128, n/2)
    for k := range n / 2 {
        even[k], odd[k] = a[2*k], a[2*k+1]
    }
    e, o := Transform(even), Transform(odd)
    out := make([]complex128, n)
    for j := range n / 2 {
        w := cmplx.Rect(1, -2*math.Pi*float64(j)/float64(n)) * o[j]
        out[j], out[j+n/2] = e[j]+w, e[j]-w
    }
    return out
}
```

The mean of the $K$ values is $\frac1N \sum s_k^2$. The table shows the three sequences of @fig:kpm-opening with $K = 2N$. The first number is the largest value. The second is the share of the sum in the largest one percent of the values, rounded down to a whole number of values. @fig:kpm-periodogram shows the periodograms for $N = 2^{10}$.

| $N$ | rotation | coin | parity |
| --- | --- | --- | --- |
| $2^6$ | $25.9$, $0.203$ | $4.77$, $0.037$ | $10.8$, $0.084$ |
| $2^{10}$ | $391$, $0.860$ | $5.78$, $0.052$ | $55.0$, $0.255$ |
| $2^{14}$ | $6273$, $0.980$ | $9.91$, $0.056$ | $279$, $0.451$ |

::: figure fig:kpm-periodogram {fig=n16-kpm-periodogram width=0.95}
The periodograms of the three sequences for $N = 1024$ at the points $\frac{j}{2048}$ in $[0, \frac12]$. The scales of the heights are different.
:::

For the rotation the largest value grows like $N$, as for a point mass. For the coin it grows slowly, and the share stays small. Here the periodogram converges to the density $1$ in the integrals of @prop:kpm-periodogram. At a point this can fail: for independent fair signs $I_N(0)$ has the mean $1$ and the second moment $3 - \frac2N$, so it does not tend to $1$ in mean square. For the parity sequence the largest value grows more slowly than $N$, and the share grows. This agrees with @thm:kpm-morse. But a table of finitely many terms cannot exclude a small atom or a small density.

## The systems of the chapter

The table collects what we have found. Here $\alpha$ is irrational.

| System | $U$ unitary | Eigenvalues | Measures $\sigma_f$ on $L^2_0(\mu)$ | Kronecker factor |
| --- | --- | --- | --- | --- |
| rotation by $\alpha$ | yes | $e^{2\pi i k\alpha}$ | sums of point masses | the system |
| doubling map | no | $1$ | densities | one point |
| two-sided Bernoulli shift | yes | $1$ | densities, countable Lebesgue spectrum | one point |
| cat map | yes | $1$ | densities, countable Lebesgue spectrum | one point |
| skew product of @ex:kpm-skew | yes | $e^{2\pi i k\alpha}$ | point masses plus densities | rotation by $\alpha$ |

::: check chk:kpm-morse
1. Compute $\gamma(18)$ and $\gamma(19)$.
2. Compute $I_4(x)$ of the parity sequence at $x = \frac12$ and at $x = \frac13$.
3. The largest value of a periodogram with $N$ terms $\pm 1$ is at most $N$. Why, and when is it $N$?
:::
