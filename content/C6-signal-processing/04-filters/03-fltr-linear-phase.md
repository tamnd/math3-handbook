---
title: Linear phase
---

A filter has a gain and a delay. If the delay is not the same for all frequencies, the tones of a voice drift apart, and a sharp click becomes a small chirp. Symmetric taps avoid this.

::: definition def:fltr-linear-phase (Linear-phase filter)
Let $h$ be a real signal with $h[n] = 0$ outside $0 \le n \le M$. The filter is a **linear-phase filter** if $h$ is symmetric, $h[M - n] = h[n]$ for all $n$, or antisymmetric, $h[M - n] = -h[n]$ for all $n$. It has $M + 1$ taps. We speak of [linear phase]{.idx}, and distinguish four types:

| | $M$ even | $M$ odd |
| --- | --- | --- |
| symmetric | type I | type II |
| antisymmetric | type III | type IV |
:::

::: lean def:fltr-linear-phase
:::

Take the factor $e^{-i\omega M/2}$ out of the response. For symmetric taps the terms $n$ and $M - n$ join to cosines, and for antisymmetric taps to sines:
$$ \hat h(\omega) = e^{-i\omega M/2} A(\omega), \quad A(\omega) = \sum_{n=0}^{M} h[n] \cos \big( (n - \tfrac M2)\, \omega \big) \qquad \text{(symmetric)}, $$ {#eq:fltr-symmetric}
$$ \hat h(\omega) = i\, e^{-i\omega M/2} A(\omega), \quad A(\omega) = \sum_{n=0}^{M} h[n] \sin \big( (\tfrac M2 - n)\, \omega \big) \qquad \text{(antisymmetric)}. $$ {#eq:fltr-antisymmetric}
The real function $A$ is the [amplitude]{.idx} of the filter. Its size is the gain, and it can be negative. Where $A(\omega) \ne 0$ we have $\frac{\hat h'}{\hat h} = -\frac{iM}{2} + \frac{A'}{A}$. So by @def:ltis-group-delay the group delay is $\frac M2$ at every such frequency.

Let $h$ have type I, let $\hat x = 0$ outside the passband, and let $\lvert A - 1 \rvert \le \delta_p$ there. The transforms of $h * x$ and of the delayed signal $S^{M/2} x$ differ by the factor $A - 1$. So Parseval's identity gives
$$ \lVert h * x - S^{M/2} x \rVert_2 \le \delta_p\, \lVert x \rVert_2 . $$ {#eq:fltr-delay-error}
The output is the input, $\frac M2$ steps later, with a relative error of at most $\delta_p$.

::: proposition prop:fltr-four-types (The four types and their zeros) {lean="none: the four types of linear-phase filters with their polynomials in cos and their forced zeros need trigonometric identities and the Chebyshev polynomials in a form that Mathlib does not give as a short proof"}
Let $h$ be a linear-phase filter with $M + 1$ taps and the amplitude $A$. There is a real polynomial $p$ with the following properties.

(a) Type I: $A(\omega) = p(\cos \omega)$ with $\deg p \le \frac M2$. Every such $p$ occurs.

(b) Type II: $A(\omega) = \cos \frac{\omega}{2} \cdot p(\cos \omega)$, so $A(\pi) = 0$.

(c) Type III: $A(\omega) = \sin \omega \cdot p(\cos \omega)$, so $A(0) = A(\pi) = 0$.

(d) Type IV: $A(\omega) = \sin \frac{\omega}{2} \cdot p(\cos \omega)$, so $A(0) = 0$.
:::

::: proof
(a) Let $K = \frac M2$. The terms $n = K \pm k$ of @eq:fltr-symmetric are equal, so
$$ A(\omega) = \sum_{k=0}^{K} a_k \cos k\omega , \qquad a_0 = h[K], \quad a_k = 2h[K - k] \ (k \ge 1). $$ {#eq:fltr-type-one}
Here $\cos k\omega = T_k(\cos \omega)$ with the Chebyshev polynomial $T_k$ of degree $k$. The polynomials $T_0, \dots, T_K$ are a basis of the polynomials of degree at most $K$. So every $p$ of this degree belongs to exactly one list $a_0, \dots, a_K$, and to exactly one symmetric $h$.

(c) In the same way $h[K] = 0$ and $A(\omega) = \sum_{k=1}^{K} 2h[K - k] \sin k\omega$. The quotient $\frac{\sin k\omega}{\sin \omega}$ is a polynomial in $\cos \omega$. This holds for $k = 1$ and $k = 2$, and $\sin (k+1)\omega = 2 \cos \omega \sin k\omega - \sin (k-1)\omega$ gives the next $k$.

(d) Now the numbers $\frac M2 - n$ are $\pm(k + \frac12)$ with integers $k \ge 0$, and $A$ is a combination of the functions $\sin (k + \frac12)\omega$. From
$$ \sin (k + \tfrac12)\omega - \sin (k - \tfrac12)\omega = 2 \cos k\omega \, \sin \tfrac{\omega}{2} $$
we see by induction that each of them is $\sin \frac{\omega}{2}$ times a polynomial in $\cos \omega$.

(b) The same argument works with cosines, and it is @exr:fltr-type-two.
:::

The zeros do not depend on the values of the taps. A low-pass filter must have $A(0) \approx 1$, so it has type I or II. A high-pass filter needs $A(\pi) \approx 1$, so it has type I or IV. The filter for the telephone therefore has an odd number of taps, if we want symmetry. Type III fits the Hilbert filter of @prop:ltis-hilbert-filter, whose response changes its sign at $0$ and at $\pi$.

::: example ex:fltr-types (One filter of each type)
@fig:fltr-types shows four short filters, all with the largest gain $1$.

| Type | Taps | Amplitude | Forced zeros |
| --- | --- | --- | --- |
| I | $\frac16 (1, 4, 1)$ | $\frac13 (2 + \cos \omega)$ | none |
| II | $\frac18 (1, 3, 3, 1)$ | $\cos^3 \frac{\omega}{2}$ | $\pi$ |
| III | $\frac12 (1, 0, -1)$ | $\sin \omega$ | $0$ and $\pi$ |
| IV | $\frac18 (-1, 3, -3, 1)$ | $\sin^3 \frac{\omega}{2}$ | $0$ |

For type II the sum @eq:fltr-symmetric is $\frac14 \cos \frac{3\omega}{2} + \frac34 \cos \frac{\omega}{2}$, and $\cos 3t = 4 \cos^3 t - 3 \cos t$ gives the third column.
:::

::: figure fig:fltr-types {fig=c6-fltr-types width=1}
The taps (a) to (d) of the four filters in @ex:fltr-types and their amplitudes (e) to (h). The large dots mark the zeros that the type forces.
:::

A low-pass filter $h$ of type I has a partner. The filter $S^{M/2} \delta - h$ has the amplitude $1 - A$, so it is a high-pass filter with the two errors exchanged.

::: check chk:fltr-linear-phase
1. Which type is the filter $(1, -1)$? Which zero is forced?
2. A type I filter has 91 taps and runs at 8000 samples in a second. How many milliseconds is the output late?
3. Let $h$ and $g$ be symmetric with $M + 1$ and $N + 1$ taps. Why is $h * g$ symmetric? What is the type of $h * h$ for $h$ of type IV?
:::
