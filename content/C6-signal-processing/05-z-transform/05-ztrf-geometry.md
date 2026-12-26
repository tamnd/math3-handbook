---
title: Poles, zeros and shapes
---

An old record hums at 50 Hz, the frequency of the power line. Where do we put zeros and poles to remove this one tone and keep the rest?

## Reading a gain with a ruler

::: proposition prop:ztrf-distances (Gain from distances) {lean="none: the gain and the phase from the distances to the zeros and poles need the factored transfer function on the unit circle, which has no short proof from Mathlib"}
Let $H = B/A$ be a stable recursion in lowest terms, and let $b_K$ be the first tap that is not $0$. Let $\zeta_1, \dots, \zeta_{M-K}$ be the zeros and $p_1, \dots, p_N$ the poles in $\mathbb{C} \setminus \{0\}$, each written as often as its order. Then
$$ |\hat h(\omega)| = |b_K|\, \frac{\prod_i |e^{i\omega} - \zeta_i|}{\prod_j |e^{i\omega} - p_j|} . $$ {#eq:ztrf-distances}
:::

::: proof
Factor $B$ and $A$ as polynomials in $\frac1z$: $H(z) = b_K z^{-K} \prod_i (1 - \zeta_i/z) \big/ \prod_j (1 - p_j/z)$. For $|z| = 1$ we have $|z^{-K}| = 1$ and $|1 - \zeta/z| = |z - \zeta|$.
:::

Walk along the unit circle from $1$ (frequency $0$) to $-1$ (frequency $\pi$). Near a pole the gain is high, near a zero it is low, and a zero on the circle removes its frequency (@fig:ztrf-surface, @fig:ztrf-distances).

::: figure fig:ztrf-surface {fig=c6-ztrf-surface width=1}
(a) Level lines of $20 \log_{10} |H(z)|$ in steps of 6 dB, relative to the value 1, for $H(z) = \frac{1 - 1/z^2}{1 - 1.8 \cos(\pi/4)/z + 0.81/z^2}$. Crosses: the poles $0.9\, e^{\pm i\pi/4}$. Circles: the zeros $\pm 1$. The unit circle is thick, and the line of 0 dB is black. (b) The height along the unit circle is the gain, in decibels relative to 1.
:::

A **digital resonator** is the recursion with one pair of poles close to the circle,
$$ y[n] = b_0\, x[n] + 2r \cos \omega_0\; y[n-1] - r^2\, y[n-2] , \qquad 0 < r < 1 , \; 0 < \omega_0 < \pi . $$ {#eq:ztrf-resonator}
Its poles are $re^{\pm i\omega_0}$, and its impulse response is $b_0\, r^n\, \frac{\sin (n+1)\omega_0}{\sin \omega_0}$, a tone that dies out. Take $r = 0.95$, $\omega_0 = \frac{\pi}{4}$ and $b_0 = 1$. At $\omega_0$ the distances are $1 - r = 0.05$ and $|1 - re^{-2i\omega_0}| = \sqrt{1 + r^2} = 1.3793$. The gain is $\frac{1}{0.05 \cdot 1.3793} = 14.50$. A sharp peak needs $r$ close to $1$, and then the tone dies out slowly.

::: figure fig:ztrf-distances {fig=c6-ztrf-distances width=0.95}
The gain of $H(z) = \frac{1 - 1/z^2}{1 - 1.8 \cos(\pi/4)/z + 0.81/z^2}$ as distances. (a) The point $e^{i\omega}$ at $\omega = 1$ with its distances to the two zeros (dashed) and to the two poles (solid). (b) The product of the dashed lengths divided by the product of the solid lengths is the gain at $\omega = 1$ (dot).
:::

## A notch at 50 Hz

To remove the frequency $\omega_0$ we need the zeros $e^{\pm i\omega_0}$. To keep the other frequencies, put a pole close to each zero. Far from the pair the two distances are almost equal, and they cancel.

::: definition def:ztrf-notch (Notch filter)
Let $0 < \omega_0 < \pi$ and $0 < r < 1$. The **notch filter** at $\omega_0$ with the radius $r$ is the recursion with the transfer function
$$ H(z) = \frac{1 - 2\cos\omega_0\, z^{-1} + z^{-2}}{1 - 2r\cos\omega_0\, z^{-1} + r^2 z^{-2}} . $$ {#eq:ztrf-notch}
:::

::: lean def:ztrf-notch
:::

Its first tap is $1$, so the gain far from $\omega_0$ is only near $1$.

::: example ex:ztrf-notch (The notch at 50 Hz)
At 8000 samples per second the hum has $\omega_0 = 2\pi \cdot \frac{50}{8000} = 0.03927$. Take $r = 0.99$. How strong is the gain at 60 Hz? The point $e^{i\omega}$ lies about $d = 2\pi \cdot \frac{10}{8000} = 0.00785$ from the zero. The pole lies $0.01$ inside the circle, so its distance is about $\sqrt{d^2 + 0.01^2} = 0.01272$. The other zero and the other pole almost cancel. So the gain is about $\frac{0.00785}{0.01272} = 0.618$, and the program gives $0.6178$.

With $r = 0.9$ the gain at 60 Hz is only $0.0523$, and at 200 Hz it is $0.7291$. It also weakens low tones of the voice. The price of the narrow notch is time. After the hum starts, the output contains a part that dies out like $r^n$ (@fig:ztrf-notch). It takes 459 samples (57 ms) for $r^n$ to fall to $1$ percent with $r = 0.99$, and 44 samples with $r = 0.9$.
:::

::: figure fig:ztrf-notch {fig=c6-ztrf-notch width=1}
The notch at 50 Hz for 8000 samples per second. (a) The gain for $r = 0.99$ (solid) and $r = 0.9$ (dashed). The dot marks the gain $0.6178$ at 60 Hz. (b) The output for a hum of 50 Hz that starts at the time 0, for the same two filters.
:::

## Filters that change only the phase

::: definition def:ztrf-all-pass (All-pass filter)
An **all-pass filter** is a stable filter with $|\hat h(\omega)| = 1$ for all $\omega$.
:::

::: lean def:ztrf-all-pass
:::

The delay $z^{-1}$ is one. Others pair a pole $p$ with a zero at $1/\bar p$, the mirror image of $p$ in the unit circle.

::: proposition prop:ztrf-all-pass (All-pass filters) {lean="none: this library has only part (b), not that the filter is all-pass"}
(a) Let $|p| < 1$. The recursion with
$$ H_p(z) = \frac{z^{-1} - \bar p}{1 - p\, z^{-1}} $$ {#eq:ztrf-all-pass}
is a causal all-pass filter. Its pole is $p$, and for $p \ne 0$ its zero is $1/\bar p$. Products of such factors and of constants of modulus $1$ are all-pass filters too.

(b) $|H_p(z)| < 1$ for $|z| > 1$, and $|H_p(z)| > 1$ for $|z| < 1$ with $z \ne 0, p$.

(c) The group delay of $H_p$ is $\tau(\omega) = \dfrac{1 - |p|^2}{|e^{i\omega} - p|^2} > 0$.
:::

The proof is @exr:ztrf-all-pass. On the circle $\bar z = z^{-1}$, so $|z^{-1} - \bar p| = |\bar z - \bar p| = |z - p| = |1 - p z^{-1}|$. By @eq:ltis-inversion an all-pass filter keeps the energy of every signal in $\ell^2$. For $p = 0.5$ the delay is $3$ samples at the frequency $0$ and $\frac13$ sample at $\pi$, so slow waves come later than fast ones.

An all-pass factor also mirrors a zero. If $H$ has the zero $\zeta$ with $0 < |\zeta| < 1$, then $H \cdot H_\zeta$ has the zero $1/\bar\zeta$ in its place, and the same gain.

::: check chk:ztrf-geometry
1. Where are the zeros of the average $\frac14(1 + z^{-1} + z^{-2} + z^{-3})$? Which frequencies does it remove?
2. Which real recursion of order 2 has the gain $0$ at the frequencies $0$ and $\pi$ and the poles $\pm 0.9i$? Where is its gain largest?
3. A stable filter has the zero $3$. Multiply $H$ by an all-pass factor so that the zero moves inside the circle. Which factor is it?
:::
