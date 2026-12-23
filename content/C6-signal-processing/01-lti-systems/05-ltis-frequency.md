---
title: The frequency response
---

This section computes the number by which a filter multiplies a tone.

## The transform of a signal

::: definition def:ltis-frequency-response (Transform of a signal, frequency response)
The [transform of a signal]{.idx} $x \in \ell^1$ is the function
$$ \hat x(\omega) = \sum_{n \in \mathbb{Z}} x[n]\, e^{-in\omega}, \qquad \omega \in \mathbb{R} . $$ {#eq:ltis-transform}
For $x \in \ell^2$ we use the same formula, where the sum is the limit in $L^2$ over a period of the sums over $\lvert n \rvert \le N$. Then $\hat x$ is determined only outside a null set. The **frequency response** of a filter with the impulse response $h \in \ell^1$ or $h \in \ell^2$ is the function $\hat h$.
:::

::: lean def:ltis-frequency-response
:::

For $x \in \ell^1$ the series converges uniformly by the M-test (@thm:weierstrass-m-test), so $\hat x$ is continuous, and $\lvert \hat x(\omega) \rvert \le \lVert x \rVert_1$. The function has the period $2\pi$, so the interval $[-\pi, \pi]$ contains everything, and the fastest tone has $\omega = \pi$.

The transform is the Fourier series of N8 with the sign of the exponent reversed: $x[n]$ is the [[fourier-coefficient]] of $\hat x$ with the index $-n$. So
$$ x[n] = \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat x(\omega)\, e^{in\omega}\, d\omega, \qquad \sum_{n} \lvert x[n] \rvert^2 = \frac{1}{2\pi} \int_{-\pi}^{\pi} \lvert \hat x(\omega) \rvert^2\, d\omega . $$ {#eq:ltis-inversion}
By @thm:ltwo-riesz-fischer the limit in @def:ltis-frequency-response exists for each $x \in \ell^2$, both formulas hold, and each function in $L^2$ of the circle is the transform of exactly one $x \in \ell^2$. The norm on the circle has the factor $\frac{1}{2\pi}$, so $\lVert x \rVert_2 = \lVert \hat x \rVert_2$.

A delay becomes a factor of size $1$, and a convolution becomes a product:
$$ \widehat{Sx}(\omega) = e^{-i\omega}\, \hat x(\omega), \qquad \widehat{h * x}(\omega) = \hat h(\omega)\, \hat x(\omega) \quad \text{for } h, x \in \ell^1 . $$ {#eq:ltis-product-rule}
For the second rule, write $e^{-in\omega} = e^{-ik\omega} e^{-i(n-k)\omega}$ in the double sum. It converges absolutely, so we may sum over $n$ first.

## Tones are eigenvectors

::: proposition prop:ltis-eigenvectors (Tones as eigenvectors)
For $\omega \in \mathbb{R}$ let $e_\omega[n] = e^{i\omega n}$, and let $h \in \ell^1$.

(a) $h * e_\omega = \hat h(\omega)\, e_\omega$.

(b) If $x \ne 0$ is bounded and $Sx = \lambda x$ with $\lambda \in \mathbb{C}$, then $\lambda = e^{-i\omega}$ and $x = c\, e_\omega$ for some $\omega \in \mathbb{R}$ and $c \ne 0$.

(c) If $h$ is real, then $\hat h(-\omega) = \overline{\hat h(\omega)}$. Write $\hat h(\omega) = \lvert \hat h(\omega) \rvert\, e^{i\theta}$. The input $\cos \omega n$ gives the output $\lvert \hat h(\omega) \rvert \cos(\omega n + \theta)$.
:::

::: lean prop:ltis-eigenvectors
:::

Part (a) is one line: $\sum_k h[k]\, e^{i\omega(n-k)} = e^{i\omega n} \sum_k h[k]\, e^{-ik\omega}$. @exr:ltis-eigenvectors asks for the other two parts. So all stable filters share the tones as eigenvectors, and the eigenvalues form the frequency response. The finite case is @prop:fagr-circulant. On $\ell^2$ the shift has no eigenvectors, because $e_\omega$ has infinite energy.

::: example ex:ltis-recursion-response (The recursive smoother)
For $h[n] = 0.1 \cdot 0.9^n$, $n \ge 0$, the geometric series with the ratio $0.9\, e^{-i\omega}$ gives $\hat h(\omega) = \frac{0.1}{1 - 0.9\, e^{-i\omega}}$, in agreement with @eq:ltis-recursion-factor. So $\lvert \hat h(\omega) \rvert^2 = \frac{0.01}{1.81 - 1.8 \cos \omega}$. The energy of $h$ is $\frac{0.01}{1 - 0.81} = \frac{1}{19}$, which is also the mean of $\lvert \hat h \rvert^2$ over a period.

In general, let the filter of @alg:ltis-filter have $h \in \ell^1$. The transform of $h[n] = \sum_k b_k\, \delta[n-k] + \sum_j a_j\, h[n-j]$ gives
$$ \hat h(\omega) = \frac{\sum_{k=0}^M b_k\, e^{-ik\omega}}{1 - \sum_{j=1}^N a_j\, e^{-ij\omega}} , $$ {#eq:ltis-rational}
wherever the denominator is not $0$.
:::

## All bounded systems on $\ell^2$

A stable filter multiplies $\hat x$ by a continuous function. Which functions are possible when we ask only for a bounded system on $\ell^2$? A function is in $L^\infty$ of the circle if it is measurable, has the period $2\pi$, and is bounded outside a null set. Its norm $\lVert m \rVert_\infty$ is the [[essential-supremum]] of $\lvert m \rvert$.

::: theorem thm:ltis-multiplier (LTI systems on $\ell^2$ are multiplications) {lean="none: Mathlib has the Fourier basis of L^2 of the circle, but not the bounded LTI systems on l^2 as multipliers by L^infinity functions with the equality of norms"}
(a) Let $m \in L^\infty$ of the circle. For $x \in \ell^2$ let $T_m x$ be the signal with the transform $m\, \hat x$. Then $T_m$ is a bounded LTI system on $\ell^2$, and $\lVert T_m \rVert = \lVert m \rVert_\infty$.

(b) Every bounded LTI system $T$ on $\ell^2$ is $T_m$ for exactly one $m \in L^\infty$, namely $m = \hat h$ with $h = T\delta$.
:::

::: proof
(a) If $\hat x \in L^2$, then $m \hat x \in L^2$, so $T_m x$ exists by @thm:ltwo-riesz-fischer. The map is linear. It commutes with $S$, because $m(\omega) e^{-i\omega} \hat x(\omega) = e^{-i\omega} m(\omega) \hat x(\omega)$. By @eq:ltis-inversion, $\lVert T_m x \rVert_2 = \lVert m \hat x \rVert_2 \le \lVert m \rVert_\infty \lVert x \rVert_2$.

The bound is sharp. Let $0 < \varepsilon < \lVert m \rVert_\infty$. The set $E$ of the $\omega \in [-\pi, \pi]$ with $\lvert m(\omega) \rvert > \lVert m \rVert_\infty - \varepsilon$ has positive measure. Let $x$ be the signal whose transform is $1$ on $E$ and $0$ elsewhere. Then $x \ne 0$ and $\lVert T_m x \rVert_2 \ge (\lVert m \rVert_\infty - \varepsilon) \lVert x \rVert_2$.

(b) Let $h = T\delta \in \ell^2$ and $m = \hat h \in L^2$. For a finite $x$ we have $Tx = \sum_k x[k]\, S^k h$. So the transform of $Tx$ is $\sum_k x[k]\, e^{-ik\omega}\, m(\omega) = \hat x(\omega)\, m(\omega)$.

*The function $m$ is bounded.* Put $C = \lVert T \rVert$ and $g = C^2 - \lvert m \rvert^2$, an integrable function. For each finite $x$, $\lVert Tx \rVert_2^2 \le C^2 \lVert x \rVert_2^2$ says
$$ \frac{1}{2\pi} \int_{-\pi}^{\pi} g(\omega)\, \lvert \hat x(\omega) \rvert^2\, d\omega \ge 0 . $$ {#eq:ltis-positive-mean}
Fix $\omega_0$ and take $x[k] = e^{ik\omega_0} / \sqrt{N+1}$ for $0 \le k \le N$ and $x[k] = 0$ otherwise. Then $\lvert \hat x(\omega) \rvert^2 = \frac{1}{N+1} \big\lvert \sum_{k=0}^N e^{-ik(\omega - \omega_0)} \big\rvert^2$ is the Fejér kernel $F_N(\omega_0 - \omega)$, by part 3 of @prop:fejr-fejer-formula. So @eq:ltis-positive-mean says that the Fejér mean $\sigma_N g(\omega_0)$ is at least $0$, for all $N$ and $\omega_0$. By part 2 of @thm:fejr-fejer, $\sigma_N g \to g$ in $L^1$. A subsequence converges almost everywhere (@thm:lsp-riesz-fischer), so $g \ge 0$ almost everywhere. Hence $\lvert m \rvert \le C$ almost everywhere, and $m \in L^\infty$.

*The two systems agree.* $T$ and $T_m$ are bounded on $\ell^2$, and they are equal on the finite signals, which are dense in $\ell^2$. So $T = T_m$. If also $T = T_{m'}$, then $m' = m' \hat\delta$ is the transform of $T\delta$, so $m' = m$.
:::

For $h \in \ell^1$, the norm of the filter on $\ell^2$ is $\max_\omega \lvert \hat h(\omega) \rvert \le \lVert h \rVert_1$. For the response of @fig:ltis-worst-input the two numbers are $2.793$ and $3.525$.

## A bounded system that is not stable

By @thm:ltis-multiplier we may choose any bounded $m$, even one with a jump. Then $h \notin \ell^1$, because the transform of a signal in $\ell^1$ is continuous.

::: proposition prop:ltis-hilbert-filter (The discrete Hilbert filter) {lean="none: the Fourier series of the discrete Hilbert filter and its norm as a system on l^2 need a computation with Fourier coefficients on the circle that Mathlib does not give as a short proof"}
Let $h[n] = \frac{2}{\pi n}$ for odd $n$ and $h[n] = 0$ for even $n$. Then $h \in \ell^2$, and $\hat h(\omega) = -i$ for $0 < \omega < \pi$ and $\hat h(\omega) = i$ for $-\pi < \omega < 0$. The system $x \mapsto x * h$ on $\ell^2$ is bounded with the norm $1$. It keeps the energy of every signal, and applied twice it gives $-x$. It is not stable.
:::

This is the [[hilbert-transform]] of N8 (@def:plch-hilbert) for signals in discrete time. @exr:ltis-hilbert asks for the proof. A machine has to cut the response (@fig:ltis-hilbert).

::: figure fig:ltis-hilbert {fig=c6-ltis-hilbert width=1}
The Hilbert filter cut to $\lvert n \rvert \le N$. (a) The taps $h[n]$ for $\lvert n \rvert \le 15$. (b) The function $i\,\hat h_N(\omega)$, which is real, for the filters cut at $N = 31$ and at $N = 127$. The overshoot near the jumps does not become smaller.
:::

The cut filters are stable. The sum $\lVert h_N \rVert_1$ is $3.02$ for $N = 31$ and $3.90$ for $N = 127$, and it grows without a bound. The largest value of $\lvert \hat h_N \rvert$ stays near $1.18$. This is the [[gibbs-phenomenon|overshoot of Gibbs]].

::: check chk:ltis-frequency
1. Find $\hat h$ for $y[n] = x[n] - x[n-1]$. What are its values at $\omega = 0$ and $\omega = \pi$?
2. A stable filter has $\hat h(\frac{\pi}{2}) = -2i$ and real taps. What is its output for $x[n] = \cos \frac{\pi n}{2}$?
3. What is the norm on $\ell^2$ of the average of three neighbors? What is its norm on $\ell^\infty$?
:::
