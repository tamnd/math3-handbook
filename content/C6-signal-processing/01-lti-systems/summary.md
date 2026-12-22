---
title: Summary
---

- A linear time-invariant system is a linear map on signals that commutes with the shift $S$ (@def:ltis-signal, @def:ltis-lti). Its impulse response is $h = T\delta$ (@def:ltis-impulse-response).
- For $1 \le p < \infty$ every bounded LTI system on $\ell^p$ is the convolution with $h$. On $\ell^\infty$ this is false: a Banach limit gives a system with the impulse response $0$ that keeps the constants (@thm:ltis-convolution, @prop:ltis-banach-limit).
- Convolution with $h \in \ell^1$ maps $\ell^p$ to $\ell^p$ with $\lVert h * x \rVert_p \le \lVert h \rVert_1 \lVert x \rVert_p$. Outside $\ell^1$ associativity can fail (@def:ltis-convolution, @prop:ltis-convolution-rules). Finite and recursive filters are computed by @alg:ltis-filter (@def:ltis-causal).
- A filter is stable if and only if $h \in \ell^1$, and its largest amplification of a bounded signal is $\lVert h \rVert_1$ (@def:ltis-stable, @thm:ltis-stability).
- Tones are eigenvectors: $h * e_\omega = \hat h(\omega)\, e_\omega$. The bounded LTI systems on $\ell^2$ are the multiplications of $\hat x$ by functions $m \in L^\infty$, with the norm $\lVert m \rVert_\infty$. The Hilbert filter is one of them and is not stable (@def:ltis-frequency-response, @prop:ltis-eigenvectors, @thm:ltis-multiplier, @prop:ltis-hilbert-filter).
- The gain is $\lvert \hat h \rvert$, in decibels $20 \log_{10} \lvert \hat h \rvert$. The group delay $\tau = -\theta'$ is the delay of a slow envelope at a frequency where the gain is stationary. (@def:ltis-group-delay, @prop:ltis-group-delay).
- White noise with the variance $\sigma^2$ leaves a filter with the variance $\sigma^2 \lVert h \rVert_2^2$. The filter $\overline{s[-n]}$ gives the best ratio of signal power to noise, $\lVert s \rVert_2^2/\sigma^2$, and it computes the correlation with $s$ (@def:ltis-correlation, @prop:ltis-autocorrelation, @def:ltis-white-noise, @thm:ltis-matched-filter, @alg:ltis-matched).
- The circuit $RC\,v' + v = u$ has the frequency response $\frac{1}{1 + 2\pi i RC \xi}$. For an input that is constant between samples it is exactly a recursion with the factor $e^{-T/RC}$ (@prop:ltis-rc, @prop:ltis-rc-sampled).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x[n]$ | the sample of the signal $x$ at the time $n \in \mathbb{Z}$ | @sec:ltis-opening |
| $S$ | the shift, $(Sx)[n] = x[n-1]$ | @sec:ltis-opening |
| $\ell^p$, $\lVert x \rVert_p$ | the signals $x$ with a finite sum of $\lvert x[n] \rvert^p$, and the norm | @sec:ltis-opening |
| $e_\omega$ | the tone $e_\omega[n] = e^{i\omega n}$ | @sec:ltis-opening |
| $\delta$ | the unit impulse, $\delta[0] = 1$ and $\delta[n] = 0$ otherwise | @sec:ltis-impulse |
| $h$ | the impulse response of a system | @sec:ltis-impulse |
| $x * h$ | the convolution of sequences, $\sum_k x[k]\, h[n-k]$ | @sec:ltis-convolution |
| $\hat x(\omega)$ | the transform $\sum_n x[n]\, e^{-in\omega}$ | @sec:ltis-frequency |
| $T_m$ | the system on $\ell^2$ that multiplies $\hat x$ by $m$ | @sec:ltis-frequency |
| $\theta(\omega)$ | the phase of a filter, the angle of $\hat h(\omega)$ | @sec:ltis-delay |
| $\tau(\omega)$ | the group delay of a filter in samples | @sec:ltis-delay |
| $r_{xy}$, $r_x$ | the cross-correlation $\sum_n x[n+k]\, \overline{y[n]}$, and the autocorrelation $r_{xx}$ | @sec:ltis-matched |
| $\tilde s$ | the reversed signal $\tilde s[n] = \overline{s[-n]}$ | @sec:ltis-matched |
