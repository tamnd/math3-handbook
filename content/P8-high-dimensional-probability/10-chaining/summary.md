---
title: Summary
---

- A process has sub-Gaussian increments if $\lVert X_s - X_t \rVert_{\psi_2} \le K d(s, t)$ (@def:chn-process). If $T$ has a countable dense subset, then the process has a separable version, whose supremum is a random variable (@prop:chn-separable).
- $\mathbb{E} \sup_t X_t \le 8K \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon$ for a centred process, and with $4 \sqrt2$ in place of $8K$ under @eq:chn-exponential (@thm:chn-dudley).
- The largest increment is at most $19 K (I + u \Delta(T))$, up to a probability of $2 e^{-u^2}$ (@thm:chn-tails).
- A finite integral $I$ gives a continuous version, and the integral up to $\delta$ bounds the mean of its modulus of continuity (@thm:chn-continuity). For Brownian motion the order is $\sqrt{\delta \log(e/\delta)}$ (@cor:chn-brownian).
- One sample of $N$ points has an error of at most $20 L/\sqrt N$ in the mean for all $L$-Lipschitz functions on $[0, 1]$ (@thm:chn-lipschitz-law). On $[0, 1]^n$ with $n \ge 3$ the error is at most of the order $N^{-1/n}$, and for the uniform law it has this order (@prop:chn-higher-dimension).
- For a VC class of dimension $d$ the mean error is at most $48 \sqrt{d/N}$ (@thm:chn-vc).
- The entropy integral can be infinite for a bounded Gaussian process (@prop:chn-gap). In $\mathbb{R}^n$ it is too large by at most a factor of the order $\log n$ (@prop:chn-two-sided).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Delta(T)$ | the diameter of $T$ for the distance $d$ | @sec:chn-dudley |
| $\pi_k(s)$ | the parent of the point $s$ of the net $k$ in the net $k - 1$ | @sec:chn-dudley |
| $I$ | the entropy integral | @sec:chn-tails |
| $\omega(\delta)$ | the modulus of continuity on a countable dense set | @sec:chn-continuity |
| $S$ | the largest value of $\varepsilon \sqrt{\log N(T, \varepsilon)}$ | @sec:chn-gap |
