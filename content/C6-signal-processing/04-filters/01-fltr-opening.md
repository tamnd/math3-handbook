---
title: What a filter must do
---

The record of the call has 8000 samples in a second. A tone of $f$ Hz has the frequency $\omega = \frac{2\pi f}{8000}$, so the voice fills the interval from $0.075\pi$ to $0.85\pi$. The hum lies at $0.0125\pi$ and $0.025\pi$.

The difference filter $h = (1, -1)$ has the gain $\lvert 1 - e^{-i\omega} \rvert = 2 \sin \frac{\omega}{2}$ for $0 \le \omega \le \pi$. This is $0.039$ at 50 Hz, $0.235$ at 300 Hz and $1.945$ at 3400 Hz. The hum is gone, but the voice sounds thin, because its low tones have become weak. We need a gain close to $1$ on the whole band of the voice.

No filter with finitely many taps has the gain $1$ on one interval and $0$ on the next one: its gain is continuous. So we ask for less.

::: definition def:fltr-specification (Specification of a low-pass filter)
Let $0 < \omega_p < \omega_s < \pi$ and $\delta_p, \delta_s > 0$. A filter with the real impulse response $h \in \ell^1$ meets this specification if
$$ \big\lvert \lvert \hat h(\omega) \rvert - 1 \big\rvert \le \delta_p \ \text{ for } 0 \le \omega \le \omega_p , \qquad \lvert \hat h(\omega) \rvert \le \delta_s \ \text{ for } \omega_s \le \omega \le \pi . $$ {#eq:fltr-specification}
The interval $[0, \omega_p]$ is the **passband**, $[\omega_s, \pi]$ is the [stopband]{.idx}, and $(\omega_p, \omega_s)$ is the [transition band]{.idx}. A filter that passes the low frequencies and stops the high ones is a **low-pass filter**.
:::

For real $h$ the gain at $-\omega$ is the gain at $\omega$, so the interval $[0, \pi]$ says everything. In the transition band we ask for nothing.

A [high-pass filter]{.idx} has its passband at the end $\pi$ and its stopband at $0$. A [band-pass filter]{.idx} has a passband between two stopbands. Their specifications are the same up to the names of the intervals. The filter for the telephone is a high-pass filter with the stopband $[0, 0.025\pi]$ and the passband $[0.075\pi, \pi]$. Its transition band has the width $0.05\pi$.

::: figure fig:fltr-specification {fig=c6-fltr-specification width=1}
(a) The gain of a low-pass filter with 11 taps. It stays in the two shaded regions: within $\delta_p$ of $1$ on the passband, and at most $\delta_s$ on the stopband. (b) The gain of another filter with 11 taps. In @exr:fltr-read you read its bands and errors.
:::

Errors in the stopband are usually given in decibels. The [attenuation]{.idx} of a filter is $-20 \log_{10} \delta_s$ for the smallest possible $\delta_s$. An attenuation of 40 dB is a factor of $100$, and 6 dB more is again a factor close to $2$.

When a design treats both bands in the same way, we use one number for both. We then call $-20 \log_{10} \delta$ the attenuation, where $\delta$ is the larger of the two errors.

::: example ex:fltr-average (Three averages against one specification)
Let the passband end at $\omega_p = 0.1\pi$ and the stopband start at $\omega_s = 0.6\pi$. The average of three neighbors has the gain $\frac13 \lvert 1 + 2 \cos \omega \rvert$. On the passband its largest error is $\frac23 (1 - \cos 0.1\pi) = 0.033$. On the stopband the gain is $0.127$ at $0.6\pi$, $0$ at $\frac{2\pi}{3}$ and $\frac13$ at $\pi$. So $\delta_s = \frac13$, an attenuation of only $9.5$ dB.

The weights $\frac14, \frac12, \frac14$ have the gain $\cos^2 \frac{\omega}{2}$. The error is $0.024$ on the passband and $0.345$ on the stopband, at its start $0.6\pi$. Now apply the average of three and then these weights. The gains multiply, and the five taps $\frac{1}{12} (1, 3, 4, 3, 1)$ give $\delta_p = 0.056$ and $\delta_s = 0.044$, which is $27$ dB.
:::

The example shows the price: more taps give a smaller error in the stopband. We want to know how small the errors can be for a given number of taps. We begin with the filter that has no errors at all.

::: check chk:fltr-opening
1. A record has 44100 samples in a second. Which frequency $\omega$ belongs to a tone of 1000 Hz?
2. A tone of 200 Hz lies in the transition band of the telephone filter. What does the specification say about it?
3. A filter meets a specification with $\delta_s = 0.01$. You apply it twice. Which attenuation do you get, and what happens to $\delta_p$?
:::
