---
title: The FFT in floating point
---

The FFT does far fewer operations than the direct sum. Does it pay for its speed with accuracy? Each output of the FFT passes through $\log_2 N$ butterflies, while each output of the direct sum is a sum of $N$ products. Chapter 1 showed that the error of recursive summation can grow with the number of terms (@thm:flp-recursive-sum). So we expect the FFT to be the more accurate of the two, and it is.

## The bound

Each stage of the radix-2 FFT applies $N/2$ butterflies. Written as a matrix, a butterfly with $\lvert w \rvert = 1$ is $\sqrt{2}$ times a unitary map of $\mathbb{C}^{2}$, so each stage is $\sqrt{2}$ times a unitary matrix, and it does not magnify relative errors in the 2-norm. In the standard model of @def:flp-standard-model one computed butterfly has a relative error of a few units of $u$, together with the error $\mu$ of the computed twiddle factor. Over $\log_2 N$ stages these relative errors add. Higham [@higham2002] makes this precise. If the computed twiddle factors have errors at most $\mu$, the computed transform $\hat{y}$ of $x$ satisfies
$$ \frac{\lVert \hat{y} - y \rVert_2}{\lVert y \rVert_2} \le \frac{\eta \log_2 N}{1 - \eta \log_2 N}, \qquad \eta = \mu + \gamma_4 (\sqrt{2} + \mu), \qquad \gamma_4 = \frac{4u}{1 - 4u} . $$ {#eq:tgi-fft-error}
With accurate twiddle factors, $\mu$ is a small multiple of $u$, and the bound is about $10 u \log_2 N$. For $N = 2^{20}$ this is $200 u \approx 2 \cdot 10^{-14}$. The test of the Go package checks the round trip against $10 u \log_2 N$.

For the direct sum, @thm:flp-recursive-sum bounds the error of each output by about $N u \sum_j \lvert x_j \rvert \le N^{3/2} u \lVert x \rVert_2$. Summing the squares over the $N$ outputs and dividing by $\lVert y \rVert_2 = \sqrt{N} \lVert x \rVert_2$, which holds by @prop:cip-dft-unitary, gives a relative bound of order $N^{3/2} u$. So the worst-case bound of the direct sum grows like a power of $N$, and that of the FFT like $\log N$.

## A measurement

Bounds of this kind are pessimistic, because rounding errors have random signs and partly cancel. @fig:tgi-rounding measures the error of a transform followed by its inverse for random complex vectors.

::: figure fig:tgi-rounding {fig=c1-tgi-rounding width=0.95}
The relative error $\lVert x' - x \rVert_2/\lVert x \rVert_2$, in units of $u$, of a transform followed by its inverse for a random complex vector $x$ of length $N$, on scales of powers of ten. The FFT (accent, $N = 4, \dots, 2^{16}$) has errors from $0.8u$ to $4.4u$, growing like $\log N$. The direct sum (black, $N$ up to $2^{12}$) reaches $13.9u$ at $N = 4096$, growing like $\sqrt{N}$.
:::

The measured error of the FFT is far below the bound @eq:tgi-fft-error and grows about as slowly as $\log_2 N$: it is $2.1u$ at $N = 64$ and $4.4u$ at $N = 65536$. The direct sum grows like $\sqrt{N}$, the typical growth of a sum of $N$ terms with random rounding errors, and at $N = 4096$ it is already 4 times worse than the FFT. The speed and the accuracy go together.

The bound is normwise. A non-example shows that it says nothing about small entries. In @fig:tgi-coefficients the coefficients of $e^{\sin x}$ for $k \ge 16$ are below $10^{-18}$ in exact arithmetic, but the computed ones scatter near $10^{-16}$. Their relative error is 100 percent or more, while the error of the whole vector, measured against its largest entries, is a few units of $u$. In the same way the computed spectral derivative of @sec:tgi-spectral cannot go below $10^{-14}$, and the error then rises slowly with $N$, as @fig:tgi-spectral shows.

## The twiddle factors

The Go function computes each factor $e^{-2\pi i k/m}$ from a cosine and a sine, which gives $\mu$ of order $u$ in @eq:tgi-fft-error. A tempting shortcut uses the recurrence $w^{k + 1} = w \cdot w^{k}$.

::: pitfall pit:tgi-twiddle-recurrence
Do not compute the twiddle factors by repeated multiplication. The error of $w^{k}$ computed by the recurrence grows like $k u$. Measured over $k < N/2$, it reaches $1.8 \cdot 10^{-14}$ for $N = 2^{10}$, $6.8 \cdot 10^{-13}$ for $N = 2^{16}$ and $2.3 \cdot 10^{-11}$ for $N = 2^{20}$, about $2 \cdot 10^{5} u$. Then $\mu$ dominates @eq:tgi-fft-error and the FFT loses its accuracy. Compute each factor directly, or with a recurrence that restarts from a direct value every few steps.
:::

::: check chk:tgi-rounding
1. Evaluate the bound $10 u \log_2 N$ for $N = 2^{30}$ in double precision.
2. Why does a stage of $N/2$ butterflies not magnify relative errors in the 2-norm?
3. A transform has the entries $F_0 = 10^{3}$ and $F_5 = 10^{-12}$. About how many correct digits can you expect in the computed $F_5$?
:::
