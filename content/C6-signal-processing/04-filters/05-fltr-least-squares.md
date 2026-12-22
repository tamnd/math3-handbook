---
title: Design by least squares
---

We fix the number of taps and ask for the best filter. The first meaning of "best" is the one of Fourier series and of data fitting: the smallest mean square error.

Let $M = 2K$. By @eq:fltr-type-one the amplitude of a type I filter is $A(\omega) = \sum_{k=0}^{K} a_k \cos k\omega$, with free real numbers $a_0, \dots, a_K$. Let $D(\omega)$ be the amplitude that we want, and let $W(\omega) \ge 0$ be a weight that says how much an error at $\omega$ counts.

::: proposition prop:fltr-least-squares (Weighted least squares)
Let $D$ and $W \ge 0$ be bounded measurable functions on $[0, \pi]$, with $W > 0$ on a set of positive measure. Put
$$ Q_{jk} = \int_0^\pi W(\omega) \cos j\omega \cos k\omega \, d\omega , \qquad b_j = \int_0^\pi W(\omega)\, D(\omega) \cos j\omega \, d\omega \qquad (0 \le j, k \le K). $$ {#eq:fltr-normal}
The matrix $Q$ is symmetric and positive definite. The error $J(a) = \int_0^\pi W (A - D)^2\, d\omega$ has exactly one minimizer, the solution of $Qa = b$, and its smallest value is $\int_0^\pi W D^2\, d\omega - b^{\mathsf T} a$.
:::

You prove this in @exr:fltr-least-squares. The idea is that $a^{\mathsf T} Q a = \int W A^2$. This number is positive for $a \ne 0$, because a polynomial in $\cos \omega$ has only finitely many zeros in $[0, \pi]$. The equations $Qa = b$ are the [[normal-equations]] of a least squares problem with infinitely many rows, one for each frequency.

## The same weight everywhere

Let $W = 1$, and let $D$ be the box with the cutoff $\omega_c$. The cosines are orthogonal on $[0, \pi]$, so $Q$ is diagonal with the entries $\pi, \frac{\pi}{2}, \frac{\pi}{2}, \dots$. The solution is $a_0 = \frac{\omega_c}{\pi}$ and $a_k = \frac{2 \sin \omega_c k}{\pi k}$. This is @eq:fltr-cut, the cut ideal filter. So the filter with the ugly overshoot is the best one for the mean square error. The overshoot is high but narrow, and the square integral does not see it.

## No weight on the transition band

The box asks for a jump that we do not need. Put $W = 1$ on the two bands and $W = 0$ on the transition band. Now the integrals in @eq:fltr-normal go over $[0, \omega_p]$ and $[\omega_s, \pi]$ only, and $Q$ is not diagonal. The filter is free to fall as it likes between the bands.

::: example ex:fltr-least-squares (What the gap is worth)
We take the bands of @ex:fltr-kaiser and 75 taps. The cut ideal filter with $\omega_c = \frac{\pi}{2}$ has the attenuation $26.2$ dB on these bands. The solution of $Qa = b$ with no weight on the gap has $55.3$ dB. This gain costs nothing at run time, because both filters have the same number of taps.

For an attenuation of 60 dB the least squares design needs 83 taps, 8 more than the window. The errors are largest at the ends of the bands, next to the gap, and they are far smaller elsewhere.
:::

For many taps the matrix $Q$ is badly conditioned. There are amplitudes that are large in the gap and tiny on both bands, and $Q$ hardly sees them. The condition number of $Q$ is $43$ for 33 taps and $4.5 \cdot 10^4$ for 83 taps. It is better not to form $Q$. Choose many frequencies $\omega_i$ in the bands and solve the least squares problem with the rows $\sqrt{W(\omega_i)}\, (1, \cos \omega_i, \dots, \cos K\omega_i)$ by @alg:qrl-lsq. The condition number of this matrix is about the square root of the one of $Q$. For our sizes both ways give the same digits.

::: pitfall pit:fltr-gap (A quiet gap is not a small gap)
A design without weight on the transition band says nothing about the gain there. For a low-pass filter with one gap the gain falls smoothly. With two gaps of different widths the amplitude can rise far above $1$ in the wider one. Plot the whole response before you use a filter.
:::

The specification @eq:fltr-specification limits the largest error, not the mean square. If we care about the largest error, we should make that one small. This is the next section.

::: check chk:fltr-least-squares
1. Compute the best constant amplitude $A = a_0$ for $W = 1$ and the box with the cutoff $\omega_c$.
2. Take $K = 1$, $\omega_p = \frac{\pi}{3}$, $\omega_s = \frac{2\pi}{3}$ and $W = 1$ on the bands, $0$ in the gap. Find $a_0$ and $a_1$. By symmetry $Q_{01} = 0$.
3. Errors in the stopband shall count 100 times as much as errors in the passband. Which weight do you use?
:::
