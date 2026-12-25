---
title: Summary
---

- A tempered distribution is a linear functional on $\mathcal{S}(\mathbb{R}^n)$ with a bound by one $q_N$ (@def:tdis-tempered). Functions with polynomial bounds, measures and $\operatorname{pv} \frac1x$ are examples (@prop:tdis-examples), and $e^x$ is not.
- Derivatives, products and translations move to the test function (@prop:tdis-operations), and $T * \varphi$ is a function of temperate growth (@prop:tdis-convolution-smooth).
- The transform $\hat T(\varphi) = T(\hat \varphi)$ agrees with those on $L^1$ and $L^2$ (@prop:tdis-agreement). It is a weak-star homeomorphism of $\mathcal{S}'(\mathbb{R}^n)$ (@thm:tdis-isomorphism), and unitary on $L^2$ (@thm:tdis-l2-restriction).
- $\hat \delta_a = e^{-2\pi i a \cdot \xi}$ and $\hat 1 = \delta$ (@prop:tdis-delta-transform), and $\widehat{\operatorname{sgn}} = \frac{1}{\pi i} \operatorname{pv} \frac1\xi$ (@prop:tdis-principal-value).
- The comb of $L$ has the transform $\frac{1}{\operatorname{vol}(L)} \delta_{L^*}$ (@thm:tdis-comb). The periodic distributions are the Fourier series with coefficients of polynomial growth (@prop:tdis-periodic).
- $H^s(\mathbb{R}^n)$ is defined by the weight $(1 + |\xi|^2)^s$. It contains $\delta$ exactly for $s < -\frac n2$ (@prop:tdis-delta-sobolev), and its elements are $C^k$ for $s > \frac n2 + k$ (@thm:tdis-sobolev-embedding).
- Division by $P(\xi)$ gives fundamental solutions, such as $\frac{e^{-|x|}}{4\pi|x|}$ for $1 - \Delta$ on $\mathbb{R}^3$ (@prop:tdis-helmholtz). Every tempered distribution is a derivative of a continuous function of polynomial growth (@thm:tdis-structure).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{S}'(\mathbb{R}^n)$ | the space of tempered distributions | @sec:tdis-definition |
| $q_N$ | the sum of the Schwartz seminorms up to $N$ | @sec:tdis-definition |
| $T * \varphi$ | the convolution with a Schwartz function | @sec:tdis-operations |
| $\hat T$ | the Fourier transform of $T$ | @sec:tdis-fourier |
| $\delta_L$ | the Dirac comb of the lattice $L$ | @sec:tdis-comb |
| $c_n(T)$ | the Fourier coefficient of a periodic distribution | @sec:tdis-comb |
| $H^s(\mathbb{R}^n)$ | the Sobolev space of order $s$ | @sec:tdis-sobolev |
