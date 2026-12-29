---
title: Summary
---

- A halfspace of Gaussian measure $a$ has the stability $\Lambda_\rho(a, a)$, and $\Lambda_\rho(\frac{1}{2}, \frac{1}{2}) = \frac{1}{4} + \frac{\arcsin \rho}{2\pi}$ (@prop:mjst-lambda).
- Borell's theorem: $\mathbb{E}[\Lambda_\rho(f(G), g(G'))] \le \Lambda_\rho(\mathbb{E} f, \mathbb{E} g)$ for $0 \le \rho < 1$, so halfspaces are the most stable sets (@thm:mjst-borell, @cor:mjst-borell-stability).
- Majority is stablest: $\operatorname{Stab}_\rho[f] \le \Lambda_\rho(\mu, \mu) + C_\rho \psi(\varepsilon)$ with $C_\rho = 9 + 3/(1 - \rho)$ (@thm:mjst-majority-stablest). Low-degree influences suffice, and for $\rho < 0$ the inequality turns round (@cor:mjst-low-degree, @cor:mjst-negative).
- A rule with small influences is rational for three candidates with probability at most $0.91226 + \eta$ (@cor:mjst-condorcet).
- The cut test accepts functions without influential coordinates with probability at most $\arccos(\rho)/\pi + \eta$; with the unique games conjecture this makes $q^* = 0.87857$ the limit for the maximum cut (@thm:mjst-cut-test, @thm:mjst-kkmo).
- A halfspace has the smallest Gaussian boundary measure among sets of its measure (@cor:mjst-isoperimetry).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi$ | the density of $N(0, 1)$ | @sec:mjst-halfspaces |
| $\Lambda_\rho$, $\varphi_\rho$ | the quadrant function and the bivariate normal density | @sec:mjst-halfspaces |
| $\operatorname{Inf}_i^{\le k}$, $k(\varepsilon)$ | the low-degree influence and its degree | @sec:mjst-theorem |
| $\psi(\varepsilon)$, $C_\rho$ | the rate and the constant of @eq:mjst-rate | @sec:mjst-theorem |
| $q$, $q^*$ | the quotient of Goemans and Williamson and its minimum | @sec:mjst-max-cut |
| $\gamma_n^+$, $I$ | the Gaussian boundary measure and $\varphi \circ \Phi^{-1}$ | @sec:mjst-isoperimetry |
