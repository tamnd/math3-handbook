---
title: Summary
---

- Finitely many brackets in $L_1(P)$ for each $\varepsilon$ (@thm:dnkc-gc-bracketing), or finite uniform covering numbers and an integrable envelope (@thm:dnkc-gc-vc), give a uniform law of large numbers.
- If the subgraphs have the VC dimension $d$, then the covering numbers are at most $(4/\varepsilon)^{7d}$ (@prop:dnkc-vc-subgraph).
- Convergence of the vectors and asymptotic equicontinuity give weak convergence in $\ell^\infty(T)$ (@thm:dnkc-criterion).
- The uniform entropy condition and a square integrable envelope make a class Donsker (@thm:dnkc-donsker).
- For a continuous law $\sqrt n \, \sup_t \lvert F_n(t) - F(t) \rvert \Rightarrow \sup \lvert B \rvert$, with the distribution function $K$ (@thm:dnkc-kolmogorov). For two samples of one size the law is exact (@thm:dnkc-two-samples).
- A Hadamard derivative carries a limit law through a map (@thm:dnkc-functional-delta), for example to quantiles (@thm:dnkc-quantile-process).
- A Lipschitz criterion with corners gives the rate $\sqrt n$ and a normal limit (@thm:dnkc-lipschitz). In general the size of the process on small balls gives the rate (@thm:dnkc-rate). For the best interval it is $n^{1/3}$ (@prop:dnkc-cube-root).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert z \rVert_{\mathcal{F}}$, $\lVert f \rVert_{Q,2}$ | $\sup_f \lvert z(f) \rvert$, norm in $L_2(Q)$ | @sec:dnkc-glivenko |
| $N(\mathcal{F}, L_2(Q), \varepsilon)$, $N_{[\,]}(\mathcal{F}, L_1(P), \varepsilon)$ | covering and bracketing number | @sec:dnkc-glivenko |
| $\ell^\infty(T)$, $E^*$, $P^*$ | bounded functions, outer expectation and probability | @sec:dnkc-weak |
| $G_P$ | the $P$-bridge, a Gaussian process with the covariance $P f g - P f \, P g$ | @sec:dnkc-donsker |
| $J(a)$ | entropy integral up to $a$ | @sec:dnkc-donsker |
| $K(x)$ | $P(\sup \lvert B \rvert \le x)$ for a Brownian bridge $B$ | @sec:dnkc-kolmogorov |
| $\varphi_\theta'$ | Hadamard derivative | @sec:dnkc-functional-delta |
