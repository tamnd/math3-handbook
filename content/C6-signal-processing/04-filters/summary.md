---
title: Summary
---

- A specification names a passband, a stopband, a transition band and the allowed errors (@def:fltr-specification). An attenuation of $20m$ dB means an error of $10^{-m}$.
- The ideal low-pass filter has the taps $\frac{\sin \omega_c n}{\pi n}$ and is neither causal nor stable (@prop:fltr-ideal). A causal stable filter is not $0$ on any interval of frequencies, unless all its taps are $0$ (@thm:fltr-causal-gap).
- The cut ideal filter has an overshoot of about 9 percent at the jump, for every number of taps (@ex:fltr-gibbs).
- Symmetric and antisymmetric taps delay all frequencies by $\frac M2$. The amplitude of type I is a polynomial in $\cos \omega$. Types II, III and IV have forced zeros at $\pi$, at $0$ and $\pi$, and at $0$ (@prop:fltr-four-types).
- A window blurs the ideal response (@prop:fltr-window). Kaiser's rule chooses the window and the length (@alg:fltr-kaiser).
- The smallest weighted mean square error comes from a linear system (@prop:fltr-least-squares). With equal weight everywhere it gives the cut ideal filter.
- The smallest largest error is reached exactly when the weighted error alternates at $r + 1$ points (@thm:fltr-alternation). Any alternating error gives a lower bound (@prop:fltr-lower-bound), and the exchange method finds the best filter on a grid (@alg:fltr-exchange).
- For our bands and 60 dB the three methods need 75, 83 and 67 taps (@ex:fltr-three-methods).
- A filter multiplies the power spectral density by its squared gain, as in @eq:fltr-filtered-density. The best filter against noise with given taps solves the equations $\sum_j c_y[k-j]\, h[j] = g[k]$ (@thm:fltr-wiener). With all taps its response is $\frac{S_x}{S_x + S_w}$ (@prop:fltr-wiener-infinite).
- The least mean squares algorithm makes one step for each sample (@alg:fltr-lms). The mean of the taps converges for $0 < \mu < \frac{2}{\lambda_{\max}}$ (@prop:fltr-lms-mean), but the mean square needs a smaller step, as @eq:fltr-lms-square shows.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\omega_p, \omega_s$ | the end of the passband and the start of the stopband | @sec:fltr-opening |
| $\delta_p, \delta_s$ | the largest errors in the passband and in the stopband | @sec:fltr-opening |
| $\omega_c$ | the cutoff of the ideal low-pass filter | @sec:fltr-ideal |
| $A(\omega)$ | the amplitude of a linear-phase filter, a real function whose size is the gain | @sec:fltr-linear-phase |
| $W$ | the weight of an error in the design of a filter | @sec:fltr-least-squares |
| $E$ | the smallest largest error of a weighted approximation on a compact set | @sec:fltr-equiripple |
| $c_x[k]$ | the autocovariance of a wide-sense stationary sequence x | @sec:fltr-wiener |
| $S_x(\omega)$ | the power spectral density of a wide-sense stationary sequence x | @sec:fltr-wiener |
| $h_n$ | the taps of the learning filter before the sample n | @sec:fltr-lms |
