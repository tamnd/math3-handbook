---
title: Gain, phase and delay
---

## The gain in decibels

Write $\hat h(\omega) = g(\omega)\, e^{i\theta(\omega)}$ with $g(\omega) = \lvert \hat h(\omega) \rvert$. The function $g$ is the [gain]{.idx} of the filter, and $\theta$, defined up to multiples of $2\pi$ where $g \ne 0$, is its [phase]{.idx}. The power of a tone, the mean of the squared samples, is multiplied by $g^2$. So the gain in [[decibel|decibels]] (@def:lsc-decibel) is $10 \log_{10} g^2 = 20 \log_{10} g$. A gain of $\frac{1}{10}$ is $-20$ dB, and half the power is $-3.01$ dB. In a chain of filters the decibels add. @fig:ltis-responses shows the gains of the three smoothers.

::: figure fig:ltis-responses {fig=c6-ltis-responses width=1}
The gains of the three smoothers. (a) As plain numbers. (b) In decibels. The first two have a zero, at $\frac{2\pi}{3}$ and at $\pi$. The lowest gain of the recursion is $-25.575$ dB, at $\pi$.
:::

The recursion halves the power already at $\omega = 0.105$, a period of about 60 samples.

## Two delays

A tone $e^{i\omega n}$ comes out as $g\, e^{i(\omega n + \theta)} = g\, e^{i\omega(n + \theta/\omega)}$. So for $\omega \ne 0$ it is late by $-\theta(\omega)/\omega$ samples, the [phase delay]{.idx}. We take the $\theta$ that is continuous from $\theta(0) = 0$. In @ex:ltis-smoothers this was $0.507/\omega = 8.07$ samples. But a tone never starts and never ends. To send a message, we must change something, for instance its size. When does the change arrive?

Take two tones with the close frequencies $\omega_0 \pm \varepsilon$. Their sum is $2 \cos(\varepsilon n)\, e^{i\omega_0 n}$: a fast tone, the [carrier]{.idx}, inside the slow [envelope]{.idx} $2 \cos \varepsilon n$. If the gain is $1$ near $\omega_0$, the filter adds the phases $\theta(\omega_0 \pm \varepsilon) \approx \theta(\omega_0) \pm \varepsilon\, \theta'(\omega_0)$. So the envelope becomes about $2 \cos\big( \varepsilon (n + \theta'(\omega_0)) \big)$. It is late by $-\theta'(\omega_0)$ samples.

::: definition def:ltis-group-delay (Group delay)
Let $\sum_n \lvert n\, h[n] \rvert < \infty$ and $\hat h(\omega) \ne 0$. The **group delay** of the filter $h$ at $\omega$ is
$$ \tau(\omega) = \operatorname{Re} \frac{i\, \hat h'(\omega)}{\hat h(\omega)} = \operatorname{Re} \frac{\sum_n n\, h[n]\, e^{-in\omega}}{\hat h(\omega)} . $$ {#eq:ltis-group-delay}
:::

::: lean def:ltis-group-delay
:::

The condition on $h$ allows us to differentiate the series term by term, which gives the second form. Near $\omega$ we have $\hat h = g\, e^{i\theta}$ with differentiable $g > 0$ and $\theta$. Then $\frac{i\hat h'}{\hat h} = \frac{i g'}{g} - \theta'$. So $\tau = -\theta'$, and the imaginary part is $0$ exactly where $g'(\omega) = 0$.

::: proposition prop:ltis-group-delay (The filter delays the envelope) {lean="none: the envelope bound needs a Taylor expansion of the frequency response and of a twice differentiable envelope inside the convolution sum, which has no short proof from Mathlib"}
Let $\sum_n n^2 \lvert h[n] \rvert < \infty$, $\hat h(\omega_0) \ne 0$ and $\lvert \hat h \rvert'(\omega_0) = 0$. Let $a \colon \mathbb{R} \to \mathbb{C}$ be twice continuously differentiable with $\lvert a'' \rvert \le M$, and let $\varepsilon > 0$. The input $x[n] = a(\varepsilon n)\, e^{i\omega_0 n}$ gives an output $y$ with
$$ \Big\lvert y[n] - \hat h(\omega_0)\, e^{i\omega_0 n}\, a\big( \varepsilon (n - \tau(\omega_0)) \big) \Big\rvert \le \frac{\varepsilon^2 M}{2} \Big( \sum_k k^2 \lvert h[k] \rvert + \lvert \hat h(\omega_0) \rvert\, \tau(\omega_0)^2 \Big) $$ {#eq:ltis-envelope-error}
for all $n \in \mathbb{Z}$.
:::

::: proof
Put $t = \varepsilon n$ and $\tau = \tau(\omega_0)$. The output is $y[n] = e^{i\omega_0 n} \sum_k h[k]\, e^{-ik\omega_0}\, a(t - \varepsilon k)$. By Taylor's formula with the remainder as an integral, $a(t - s) = a(t) - s\, a'(t) + R(s)$ with $\lvert R(s) \rvert \le \frac{M s^2}{2}$. With $s = \varepsilon k$ the sum becomes
$$ \hat h(\omega_0)\, a(t) - \varepsilon\, a'(t) \sum_k k\, h[k]\, e^{-ik\omega_0} + \sum_k h[k]\, e^{-ik\omega_0} R(\varepsilon k) . $$
The last sum is at most $\frac{\varepsilon^2 M}{2} \sum_k k^2 \lvert h[k] \rvert$. The middle sum is $i \hat h'(\omega_0)$. Since the gain is stationary at $\omega_0$, the quotient $i\hat h'(\omega_0)/\hat h(\omega_0)$ is real, so it is $\tau$. The first two terms are therefore $\hat h(\omega_0) \big( a(t) - \varepsilon \tau a'(t) \big)$. By Taylor's formula with $s = \varepsilon \tau$ this differs from $\hat h(\omega_0)\, a(t - \varepsilon\tau)$ by at most $\lvert \hat h(\omega_0) \rvert \frac{M \varepsilon^2 \tau^2}{2}$.
:::

::: example ex:ltis-recursion-delay (The delay of the recursion)
Let $\hat h(\omega) = \frac{0.1}{1 - 0.9\, e^{-i\omega}}$. Then $i\hat h'(\omega) = \frac{0.1 \cdot 0.9\, e^{-i\omega}}{(1 - 0.9\, e^{-i\omega})^2}$, and
$$ \tau(\omega) = \operatorname{Re} \frac{0.9\, e^{-i\omega}}{1 - 0.9\, e^{-i\omega}} = \frac{0.9 \cos \omega - 0.81}{1.81 - 1.8 \cos \omega} . $$
At $\omega = 0$ the gain is stationary and $\tau(0) = \frac{0.09}{0.01} = 9$. At the frequency $\frac{2\pi}{100}$ of @ex:ltis-smoothers the group delay has already fallen to $6.51$, while the phase delay is $8.07$. At $\omega = \pi$ the group delay is $-\frac{0.9}{1.9} \approx -0.47$.
:::

To see the delay on a carrier, multiply $h[n]$ by $e^{i\omega_0 n}$. This moves the frequency response by $\omega_0$, so at $\omega_0$ the new filter has the gain $1$, the phase $0$ and the group delay $9$ (@fig:ltis-delay). The largest error of the shifted envelope is $0.026$. The bound of @prop:ltis-group-delay, with $\varepsilon = \frac{1}{40}$, $M = 1$ and $\sum_k k^2 \lvert h[k] \rvert = 171$, is $\frac{171 + 81}{3200} \approx 0.079$.

::: figure fig:ltis-delay {fig=c6-ltis-delay width=1}
A slow envelope on a carrier, before and after a filter with the group delay 9 there. The input is $x[n] = e^{-(n/40)^2/2}\, e^{i\omega_0 n}$ with $\omega_0 = \frac{2\pi}{10}$, and the filter is the recursion $y[n] = 0.9\, e^{i\omega_0} y[n-1] + 0.1\, x[n]$. The panels show the real parts. The envelope moves by 9 samples, and the carrier inside it does not move.
:::

## Filters that delay all tones equally

Let $h$ be a real FIR filter with the taps $h[0], \dots, h[M]$ and $h[n] = h[M - n]$. Combine the taps $n$ and $M - n$:
$$ \hat h(\omega) = e^{-i\omega M/2} A(\omega), \qquad A(\omega) = \sum_{n=0}^M h[n] \cos\big( \omega (n - \tfrac{M}{2}) \big) . $$ {#eq:ltis-linear-phase}
The function $A$ is real. Where $A(\omega) \ne 0$, the phase is $-\frac{\omega M}{2}$, or this plus $\pi$. So the group delay is exactly $\frac{M}{2}$ samples. Such a filter has [linear phase]{.idx}.

::: check chk:ltis-delay
1. A filter has the gain $0.5$ at some frequency. How many decibels is that? What is the gain of $-40$ dB?
2. What are the phase delay and the group delay of $y[n] = x[n-3]$?
:::
