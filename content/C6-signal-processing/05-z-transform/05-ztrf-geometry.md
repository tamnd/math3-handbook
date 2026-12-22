---
title: Poles, zeros and shapes
---

An old record hums at 50 Hz, the frequency of the power line. We want to remove this one tone and keep the rest. Where do we put zeros and poles?

## Reading a gain with a ruler

::: proposition prop:ztrf-distances (Gain from distances)
Let $H = B/A$ be a stable recursion in lowest terms, and let $b_K$ be the first tap that is not $0$. Let $\zeta_1, \dots, \zeta_{M-K}$ be the zeros and $p_1, \dots, p_N$ the poles in $\mathbb{C} \setminus \{0\}$, each written as often as its order. Then
$$ \lvert \hat h(\omega) \rvert = \lvert b_K \rvert\, \frac{\prod_i \lvert e^{i\omega} - \zeta_i \rvert}{\prod_j \lvert e^{i\omega} - p_j \rvert} . $$ {#eq:ztrf-distances}
:::

::: proof
Factor $B$ and $A$ as polynomials in $\frac1z$: $H(z) = b_K z^{-K} \prod_i (1 - \zeta_i/z) \big/ \prod_j (1 - p_j/z)$. For $\lvert z \rvert = 1$ we have $\lvert z^{-K} \rvert = 1$ and $\lvert 1 - \zeta/z \rvert = \lvert z - \zeta \rvert$.
:::

So walk along the unit circle from $1$ (frequency $0$) to $-1$ (frequency $\pi$), and measure. Near a pole the gain is high, near a zero it is low, and a zero on the circle removes its frequency. @fig:ztrf-surface shows the whole function $\lvert H \rvert$, and the gain is its height along the circle. @fig:ztrf-distances reads one value.

::: figure fig:ztrf-surface {fig=c6-ztrf-surface width=1}
(a) Level lines of $20 \log_{10} \lvert H(z) \rvert$ in steps of 6 dB, relative to the value 1, for $H(z) = \frac{1 - 1/z^2}{1 - 1.8 \cos(\pi/4)/z + 0.81/z^2}$. Crosses: the poles $0.9\, e^{\pm i\pi/4}$. Circles: the zeros $\pm 1$. The unit circle is thick. (b) The height along the unit circle is the gain, in decibels relative to 1.
:::

A **digital resonator** is the recursion with one pair of poles close to the circle,
$$ y[n] = b_0\, x[n] + 2r \cos \omega_0\; y[n-1] - r^2\, y[n-2] , \qquad 0 < r < 1 . $$ {#eq:ztrf-resonator}
Its poles are $re^{\pm i\omega_0}$, and its impulse response is $b_0\, r^n\, \frac{\sin (n+1)\omega_0}{\sin \omega_0}$, a tone that dies out. Take $r = 0.95$, $\omega_0 = \frac{\pi}{4}$ and $b_0 = 1$. At $\omega_0$ the distances are $1 - r = 0.05$ and $\lvert 1 - re^{-2i\omega_0} \rvert = \sqrt{1 + r^2} = 1.3793$. The gain is $\frac{1}{0.05 \cdot 1.3793} = 14.50$. At the frequency $0$ it is $1.789$, and at $\pi$ it is $0.308$. At the frequency $\omega_0 + (1 - r)$ the near distance has grown by about the factor $\sqrt2$, so the width of the peak is about $2(1 - r)$. A sharp peak needs $r$ close to $1$, and then the tone dies out slowly.

::: figure fig:ztrf-distances {fig=c6-ztrf-distances width=0.95}
The gain of $H(z) = \frac{1 - 1/z^2}{1 - 1.8 \cos(\pi/4)/z + 0.81/z^2}$ as distances. (a) The point $e^{i\omega}$ at $\omega = 1$ with its distances to the two zeros (dashed) and to the two poles (solid). (b) The product of the dashed lengths divided by the product of the solid lengths is the gain at $\omega = 1$ (dot).
:::

## A notch at 50 Hz

To remove the frequency $\omega_0$ we need the zeros $e^{\pm i\omega_0}$. The finite filter $1 - 2\cos\omega_0/z + 1/z^2$ has them, but it changes every other frequency too. The remedy is a pole close to each zero. Far from the pair the two distances are almost equal, and they cancel.

::: definition def:ztrf-notch (Notch filter)
Let $0 < \omega_0 < \pi$ and $0 < r < 1$. The **notch filter** at $\omega_0$ with the radius $r$ is the recursion with the transfer function
$$ H(z) = \frac{1 - 2\cos\omega_0\, z^{-1} + z^{-2}}{1 - 2r\cos\omega_0\, z^{-1} + r^2 z^{-2}} . $$ {#eq:ztrf-notch}
:::

Its first tap is $1$, so the gain far from $\omega_0$ is near $1$ but not equal to $1$. Some books multiply $H$ by a constant that makes the gain at $0$ or at $\pi$ exactly $1$. We do not.

::: example ex:ztrf-notch (The notch at 50 Hz)
At 8000 samples per second the hum has $\omega_0 = 2\pi \cdot \frac{50}{8000} = 0.03927$. Take $r = 0.99$. How strong is the gain at 60 Hz? The point $e^{i\omega}$ lies $d = 2\pi \cdot \frac{10}{8000} = 0.00785$ from the zero, measured along the circle. The pole lies $0.01$ inside the circle, so its distance is about $\sqrt{d^2 + 0.01^2} = 0.01272$. The other zero and the other pole almost cancel. So the gain is about $\frac{0.00785}{0.01272} = 0.618$, and the program gives $0.6178$. More values:

| Frequency in Hz | 0 | 45 | 50 | 55 | 60 | 100 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| gain for $r = 0.99$ | 0.9480 | 0.3643 | 0 | 0.3649 | 0.6178 | 0.9750 | 1.0051 |
| gain for $r = 0.9$ | 0.1354 | 0.0239 | 0 | 0.0255 | 0.0523 | 0.2890 | 0.7291 |

With $r = 0.9$ the pole is ten times as far away as before, and the filter removes most of a voice's low tones as well. The price of the narrow notch is time. After the hum starts, the output contains a part that dies out like $r^n$. It falls to $1$ percent after 459 samples (57 ms) for $r = 0.99$, and after 44 samples for $r = 0.9$.
:::

::: figure fig:ztrf-notch {fig=c6-ztrf-notch width=1}
The notch at 50 Hz for 8000 samples per second. (a) The gain for $r = 0.99$ (solid) and $r = 0.9$ (dashed). The dot marks the gain $0.6178$ at 60 Hz. (b) The output for a hum of 50 Hz that starts at the time 0, for the same two filters. The narrow notch needs more time.
:::

## Filters that change only the phase

::: definition def:ztrf-all-pass (All-pass filter)
An **all-pass filter** is a stable filter with $\lvert \hat h(\omega) \rvert = 1$ for all $\omega$.
:::

The delay $z^{-1}$ is one. To find others, look for a zero whose distance is always proportional to that of the pole $p$. The point $1/\bar p$, the mirror image of $p$ in the unit circle, has this property.

::: proposition prop:ztrf-all-pass (All-pass filters)
(a) Let $\lvert p \rvert < 1$. The recursion with
$$ H_p(z) = \frac{z^{-1} - \bar p}{1 - p\, z^{-1}} $$ {#eq:ztrf-all-pass}
is a causal all-pass filter. Its pole is $p$, and for $p \ne 0$ its zero is $1/\bar p$. Products of such factors and of constants of modulus $1$ are all-pass filters too.

(b) $\lvert H_p(z) \rvert < 1$ for $\lvert z \rvert > 1$, and $\lvert H_p(z) \rvert > 1$ for $\lvert z \rvert < 1$ with $z \ne 0, p$.

(c) The group delay of $H_p$ is $\tau(\omega) = \dfrac{1 - \lvert p \rvert^2}{\lvert e^{i\omega} - p \rvert^2} > 0$.
:::

@exr:ztrf-all-pass asks for the proof. The idea is one line: on the circle $\bar z = z^{-1}$, so $\lvert z^{-1} - \bar p \rvert = \lvert \bar z - \bar p \rvert = \lvert z - p \rvert = \lvert 1 - p z^{-1} \rvert$. By @thm:ltis-multiplier an all-pass filter keeps the energy of every signal in $\ell^2$. It only moves the energy to later times. For $p = 0.5$ the delay is $3$ samples at the frequency $0$ and $\frac13$ sample at $\pi$, so slow waves come later than fast ones. Such filters repair the unequal delays of a cable or of a recursive filter.

An all-pass factor also mirrors a zero. If $H$ has the zero $\zeta$ with $\lvert \zeta \rvert < 1$, then $H \cdot H_\zeta$ has the zero $1/\bar\zeta$ in its place, and the gain is the same. The next section starts here.

::: check chk:ztrf-geometry
1. Where are the zeros of the average $\frac14(1 + z^{-1} + z^{-2} + z^{-3})$? Which frequencies does it remove?
2. Which real recursion of order 2 has the gain $0$ at the frequencies $0$ and $\pi$ and the poles $\pm 0.9i$? Where is its gain largest?
3. A stable filter has the zero $3$. Multiply $H$ by an all-pass factor so that the zero moves inside the circle. Which factor is it?
:::
