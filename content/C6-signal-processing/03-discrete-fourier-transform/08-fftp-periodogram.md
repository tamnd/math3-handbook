---
title: Noise in a spectrum
---

A real recording has noise, and noise has a spectrum too. What does it look like, and when is a peak in it a tone?

::: definition def:fftp-periodogram (Periodogram)
Let $x[0], \dots, x[N-1]$ be a real record with the transform $X$. Its **periodogram** is the list
$$ I[k] = \frac{1}{N} \lvert X[k] \rvert^2 , \qquad 0 \le k \le \tfrac N2 . $$
The numbers $I[k]$ are its [ordinates]{.idx}.
:::

::: lean def:fftp-periodogram
:::

With the factor $\frac1N$ the size of $I[k]$ for noise does not depend on $N$. Let the $x[n]$ be white noise with the variance $\sigma^2$. Then $\mathbb{E}\, \lvert X[k] \rvert^2 = \sum_{n, m} \mathbb{E}(x[n]\, x[m])\, e^{-2\pi i k(n - m)/N} = N\sigma^2$, because only the terms with $n = m$ remain. So $\mathbb{E}\, I[k] = \sigma^2$ at every bin. For the law of $I[k]$ we need more than the variance. We take [Gaussian white noise]{.idx}: the $x[n]$ are independent with the law $\mathcal{N}(0, \sigma^2)$.

::: lemma lem:fftp-rotation (Rotated normal vectors)
Let $Z = (Z_1, \dots, Z_N)$ have independent standard normal entries, and let $Q$ be an orthogonal $N \times N$ matrix. Then the entries of $QZ$ are again independent and standard normal.
:::

::: lean lem:fftp-rotation
:::

You prove this in @exr:fftp-rotation. The reason is that the joint density depends only on the distance from the origin.

::: theorem thm:fftp-periodogram (Periodogram of Gaussian white noise) {lean="none: the independence and the exponential laws of the periodogram ordinates need the rotation of a Gaussian vector and the chi-squared law with two degrees, which Mathlib does not combine"}
Let $N$ be even, and let $x[0], \dots, x[N-1]$ be independent with the law $\mathcal{N}(0, \sigma^2)$, $\sigma > 0$. Then

(a) the $\frac N2 + 1$ ordinates $I[0], \dots, I[\frac N2]$ are independent;

(b) for $0 < k < \frac N2$ the ordinate $I[k]$ has the exponential law with the mean $\sigma^2$, so $\mathbb{P}(I[k] > s\sigma^2) = e^{-s}$ for $s \ge 0$, and its variance is $\sigma^4$;

(c) $I[0]$ and $I[\frac N2]$ have the law of $\sigma^2 Y$, where $Y$ has the law $\chi^2(1)$. The mean is $\sigma^2$, and the variance is $2\sigma^4$.
:::

::: proof
The vectors $e^{2\pi i jk/N}$, $0 \le k < N$, are orthogonal in $\mathbb{C}^N$ with the square norm $N$ (@prop:cip-dft-unitary). Take real and imaginary parts. The $N$ real vectors with the entries
$$ \tfrac{1}{\sqrt N} , \quad \tfrac{(-1)^n}{\sqrt N} , \quad \sqrt{\tfrac 2N} \cos \tfrac{2\pi kn}{N} , \quad \sqrt{\tfrac 2N} \sin \tfrac{2\pi kn}{N} \qquad \big( 0 < k < \tfrac N2 \big) $$ {#eq:fftp-real-basis}
are an orthonormal basis of $\mathbb{R}^N$. For example, with $e_k$ for the vector of the exponentials, $\cos$ is $\frac12 (e_k + e_{N-k})$, with the square norm $\frac14 (N + N) = \frac N2$. Vectors in the list with different $k$ use different exponentials, so they are orthogonal. For the cosine and the sine of the same $k$, use $(e_k + e_{N-k}) \perp (e_k - e_{N-k})$.

Let $Q$ be the orthogonal matrix with these rows, and $Z = \frac1\sigma Qx$. By @lem:fftp-rotation the entries of $Z$ are independent and standard normal. Call them $A_0$, $A_{N/2}$, $A_k$ and $B_k$ in the order of @eq:fftp-real-basis. Then $X[0] = \sigma \sqrt N A_0$, $X[\frac N2] = \sigma \sqrt N A_{N/2}$ and $X[k] = \sigma \sqrt{\frac N2}\, (A_k - i B_k)$. So
$$ I[0] = \sigma^2 A_0^2 , \qquad I[\tfrac N2] = \sigma^2 A_{N/2}^2 , \qquad I[k] = \frac{\sigma^2}{2} \big( A_k^2 + B_k^2 \big) . $$ {#eq:fftp-ordinates}
Different ordinates use different entries of $Z$, and functions of separate groups of independent variables with densities are independent (@prop:jd-functions-independent, with the remark after its proof). This is (a). The sum $A_k^2 + B_k^2$ has the law $\chi^2(2)$, which is the exponential law with the mean 2 (@def:cl-chi-squared). Half of it has the mean 1. This gives (b), with the variance from @prop:cl-exponential-moments, and (c) with the mean 1 and the variance 2 of $\chi^2(1)$.
:::

The number $N$ does not appear in the law of (b). A record that is 16 times longer has 16 times as many ordinates, and each of them is as uncertain as before: its standard deviation equals its mean. A longer record does not make the spectrum of noise smoother (@fig:fftp-periodogram).

## Averaging

To get a smooth spectrum we give up resolution. Cut the record into $K$ segments of length $N$ and take the mean of their periodograms.

::: proposition prop:fftp-averaging (Averages of separate segments) {lean="none: the mean and variance of an averaged periodogram need the laws of thm:fftp-periodogram, which the Lean files do not state"}
Let $x[0], \dots, x[KN - 1]$ be independent with the law $\mathcal{N}(0, \sigma^2)$ and $N$ even. Let $I_j$ be the periodogram of the segment $x[jN], \dots, x[jN + N - 1]$, and $P[k] = \frac1K \sum_{j=0}^{K-1} I_j[k]$. For $0 < k < \frac N2$ the number $P[k]$ has the mean $\sigma^2$ and the variance $\frac{\sigma^4}{K}$, and $\frac{2K}{\sigma^2} P[k]$ has the law $\chi^2(2K)$.
:::

::: proof
The segments have no sample in common, so by the same fact $I_0[k], \dots, I_{K-1}[k]$ are independent, each with the mean $\sigma^2$ and the variance $\sigma^4$ by @thm:fftp-periodogram. The variance of the sum is $K\sigma^4$ by @thm:variance-of-sum, and the factor $\frac1K$ gives $\frac{\sigma^4}{K}$. By @eq:fftp-ordinates $\frac{2K}{\sigma^2} P[k]$ is a sum of $2K$ squares of independent standard normal variables.
:::

With a window the samples at the ends of each segment hardly count. So Welch proposed in 1967 to let the segments overlap. **Welch's method** is the mean of the periodograms of overlapping segments, each with a window.

::: algorithm alg:fftp-welch (Welch's method)
Input: a record $x$, a window $w$ of length $N$, a step $S$ with $1 \le S \le N$.

1. $U \leftarrow \sum_n w[n]^2$, and $P[k] \leftarrow 0$ for $0 \le k \le \frac N2$
2. for each $j = 0, 1, \dots, K - 1$, as long as the segment $x[jS], \dots, x[jS + N - 1]$ is in the record
3. | $X \leftarrow$ the transform of $w[n]\, x[jS + n]$, $0 \le n < N$
4. | $P[k] \leftarrow P[k] + \lvert X[k] \rvert^2$
5. return $\frac{P[k]}{KU}$
:::

```go file=examples/C6/fft/periodogram.go region=welch
N, K := len(w), 0.0
P := make([]float64, N/2+1)
for s := 0; s+N <= len(x); s += step {
    X := Mixed(complexes(Times(x[s:s+N], w), N))
    for k := range P {
        P[k] += real(X[k])*real(X[k]) + imag(X[k])*imag(X[k])
    }
    K++
}
for k := range P {
    P[k] /= K * dot(w, w)
}
return P
```

For white noise the division by $U$ gives the mean $\sigma^2$ again (@exr:fftp-noise-bandwidth). With $S = N$ and the rectangular window this is @prop:fftp-averaging. With $S < N$ the segments share samples, their ordinates are dependent, and the proposition does not apply. For the Hann window and $S = \frac N2$ the dependence is weak. In our simulation with 15 such segments the variance is about $1.05 \cdot \frac{\sigma^4}{15}$, away from the ends of the spectrum. The same record has only 8 separate segments. So the overlap almost halves the variance.

::: figure fig:fftp-periodogram {fig=c6-fftp-periodogram width=1}
White noise with $\sigma = 1$. Left: the periodogram of 256 samples. Middle: of 4096 samples, with more ordinates but no less scatter. Right: the mean of the periodograms of 16 separate segments with 256 samples each, taken from the same 4096 samples. The horizontal axis is the frequency as a part of the sampling rate. The dashed line is the mean $\sigma^2 = 1$ of all ordinates.
:::

## Is there a tone?

A pure tone of the amplitude $A$ at a bin $k$ with $0 < k < \frac N2$ raises the mean of $I[k]$ by $\frac{A^2 N}{4}$. This term grows with $N$, and the noise does not. So a longer record does help to find a tone. But how high must a peak be? A single ordinate exceeds $3.00\, \sigma^2$ with the probability $0.05$. Among 511 ordinates some will do so almost certainly, so we must ask for the largest one.

::: proposition prop:fftp-largest-ordinate (The largest ordinate) {lean="none: the law of the largest ordinate needs the independence and the exponential laws of thm:fftp-periodogram, which the Lean files do not state"}
Let $x$ be as in @thm:fftp-periodogram, let $m = \frac N2 - 1 \ge 1$, and let $\sigma^2$ be known. For $s \ge 0$,
$$ \mathbb{P}\Big( \max_{0 < k < N/2} I[k] > s \sigma^2 \Big) = 1 - (1 - e^{-s})^m . $$ {#eq:fftp-largest}
This probability is $\alpha \in (0, 1)$ for $s = s_\alpha = -\log\big( 1 - (1 - \alpha)^{1/m} \big)$.
:::

You prove this in @exr:fftp-largest-ordinate. For $N = 1024$ we have $m = 511$, and $s_\alpha = 9.207$ for $\alpha = 0.05$ and $10.84$ for $\alpha = 0.01$. The number $s_\alpha$ grows only like $\log m$.

This gives a test. Look at the bins between $0$ and $\frac N2$, and report a tone if the largest ordinate exceeds $s_\alpha \sigma^2$. If the record is noise with the variance $\sigma^2$, this false alarm has the probability $\alpha$. The variance must be known, for example from a long record without the tone. If we estimate it from the same ordinates, we need another law, which Fisher found in 1929 [@fisher1929].

::: example ex:fftp-hidden-tone (A tone hidden in noise)
We take $N = 1024$ values of noise with $\sigma = 1$ from our generator with the seed 1. The largest ordinate is $6.62$, at bin 52. It is below $9.207$, and we report nothing.

Now we add the tone of 440 Hz with the amplitude $A = 0.3$. In a plot of the samples you do not see it: its mean power $\frac{A^2}{2} = 0.045$ is 13.5 dB below the power 1 of the noise. The largest ordinate is now $21.34$, at bin 56. By @eq:fftp-largest noise reaches this height with the probability $2.8 \cdot 10^{-7}$. The next largest ordinate is $6.03$. From the opening we know the part of the tone: $\frac{A^2 N}{4} \cdot 0.840^2 = 16.26$.

The test makes errors of both kinds. Among the seeds from 1 to 8, the noise of seed 4 has an ordinate of $9.47$ without any tone, a false alarm. With seed 6 the record with the tone reaches only $9.02$, and we miss the tone.
:::

If the noise is not white, the mean of $I[k]$ depends on the frequency, and one level for all bins is wrong. Chapter 4 takes this up.

::: check chk:fftp-periodogram
1. A record of noise has 2048 samples. You cut it into 8 separate segments. What are the mean and the standard deviation of $P[k]$ for $\sigma = 1$, and how many bins are left between $0$ and the folding frequency?
2. Someone finds an ordinate of $5\sigma^2$ at bin 100, and there are 511 ordinates. What is the probability of such a value at this bin? What is the probability that the largest one is so high?
3. Why must bins $0$ and $\frac N2$ stay out of @eq:fftp-largest?
:::
