---
title: Design by a window
---

The ripples of a cut filter come from the sudden end of its taps. In Chapter 3 the sudden end of a record had the same effect, and a window helped. It also helps here.

## A window blurs the response

::: proposition prop:fltr-window (Response of a filter times a window)
Let $h \in \ell^2$, and let $w$ be a finite signal. The filter $g[n] = w[n]\, h[n]$ has the response
$$ \hat g(\omega) = \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat h(\nu)\, \hat w(\omega - \nu)\, d\nu . $$ {#eq:fltr-window}
:::

The new response is a circular mean of the old one, with the transform of the window as weight. The integral is the convolution on the circle of N8, and only finitely many terms are not $0$. You prove the formula in @exr:fltr-window.

Let $h$ be the ideal filter with the cutoff $\omega_c$, and let $w$ be symmetric about $0$. Then $\hat w$ is real, and @eq:fltr-window is the integral of $\frac{1}{2\pi} \hat w$ over the interval from $\omega - \omega_c$ to $\omega + \omega_c$. When $\omega$ crosses the cutoff, one end of this interval moves over the main lobe of $\hat w$. So the transition band is about as wide as the main lobe. The side lobes make the ripples in both bands.

The rectangular window has high side lobes, and we get the 21 dB of @ex:fltr-gibbs. A window with low side lobes gives small ripples and a wide transition band. More taps make the main lobe narrow. So we choose the shape of the window for the attenuation, and then the number of taps for the width. This is the **window design method**.

## Kaiser's rule

The Kaiser window has a parameter $\beta$ for this choice (@def:fftp-window). For $M + 1$ taps we use its symmetric form
$$ w[n] = \frac{I_0\big( \beta \sqrt{1 - (\tfrac{2n}{M} - 1)^2} \big)}{I_0(\beta)} , \qquad 0 \le n \le M , $$ {#eq:fltr-kaiser-window}
which is the window of length $M$ in Chapter 3 with the value for $n = M$ added.

::: algorithm alg:fltr-kaiser (Low-pass filter with a Kaiser window)
**Input:** the ends $\omega_p < \omega_s$ of the bands and an attenuation $\alpha$ in decibels for both bands.

1. $\Delta\omega \leftarrow \omega_s - \omega_p$ and $\omega_c \leftarrow \frac12 (\omega_p + \omega_s)$
2. $\beta \leftarrow 0.1102\, (\alpha - 8.7)$ if $\alpha > 50$. For $21 \le \alpha \le 50$, $\beta \leftarrow 0.5842\, (\alpha - 21)^{0.4} + 0.07886\, (\alpha - 21)$. Otherwise $\beta \leftarrow 0$
3. $M \leftarrow \big\lceil \frac{\alpha - 8}{2.285\, \Delta\omega} \big\rceil$; add $1$ if you need type I and $M$ is odd
4. for $n = 0, \dots, M$: $h[n] \leftarrow w[n]\, \frac{\sin \omega_c (n - M/2)}{\pi (n - M/2)}$ with $w$ from @eq:fltr-kaiser-window, and with the factor $\frac{\omega_c}{\pi}$ at $n = \frac M2$

**Output:** the taps $h[0], \dots, h[M]$.
:::

The two formulas in steps 2 and 3 are not theorems. J. F. Kaiser fitted them to the results of many computed designs [@oppenheimschafer2010, Chapter 7]. In the Go package they are a few lines:

```go file=examples/C6/filters/kaiser.go region=rule
switch {
case A > 50:
	beta = 0.1102 * (A - 8.7)
case A >= 21:
	beta = 0.5842*math.Pow(A-21, 0.4) + 0.07886*(A-21)
}
M = int(math.Ceil((A - 8) / (2.285 * dw)))
return beta, M
```

::: example ex:fltr-kaiser (Attenuation 60 dB)
We want a passband up to $0.45\pi$, a stopband from $0.55\pi$, and errors of at most $\delta = 0.001$ in both. This is our specification for the rest of the chapter. Here $\alpha = 60$ and $\Delta\omega = 0.1\pi$. The rule gives $\beta = 0.1102 \cdot 51.3 = 5.65326$ and $M = \lceil 52/0.71785 \rceil = \lceil 72.44 \rceil = 73$, so 74 taps.

This filter has type II, and its measured attenuation is $59.26$ dB. The next odd number is 75. With the same $\beta$ the attenuation is $59.62$ dB (@fig:fltr-kaiser). The rule is close, but it does not promise the last decibel. With $\beta = 5.777$, the shape for $61.1$ dB, 75 taps reach $60.60$ dB.
:::

::: figure fig:fltr-kaiser {fig=c6-fltr-kaiser width=1}
The design with 75 taps and $\beta = 5.65326$. (a) The window. (b) The gain in decibels (solid), and the gain of the ideal filter cut to 75 taps without a window (dotted). The thin line is at $-59.62$ dB.
:::

::: example ex:fltr-telephone (The hum and the voice)
We can now answer the question of the opening with a number. The low-pass filter for the hum has $\Delta\omega = 0.05\pi$ and the cutoff $0.05\pi$, which is 200 Hz. Its high-pass partner $S^{M/2} \delta - h$ keeps the voice. For $\alpha = 40$ the rule gives $\beta = 3.395$ and $M = 90$, so 91 taps. The measured attenuation is only $37.5$ dB. The two jumps of the ideal response at $\pm\omega_c$ are close to each other here, and their ripples add.

So we ask for 43 dB. The rule gives $\beta = 3.746$ and 99 taps, and the measured errors are at most $0.0096$ in both bands. The factor for the 50 Hz tone is $-0.005$ and the factor for 440 Hz is $1.003$. The output comes $49$ samples late, which is $6.1$ milliseconds. Nobody hears this delay.
:::

Is 99 the best number for the telephone? Is 75 the best number for our specification? The window is a good idea, but nothing in it says that the errors are as small as possible. The next two sections begin with the error.

::: check chk:fltr-window
1. Which window $w$ belongs to the filter that is only cut to $\lvert n \rvert \le K$? What does @eq:fltr-window say for it?
2. You double the number of taps and keep $\beta$. What happens to the transition band and to the attenuation?
3. Compute $\beta$ and the number of taps for 30 dB and $\Delta\omega = 0.1\pi$.
:::
