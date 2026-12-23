---
title: Summary
---

- A function of independent variables has $\operatorname{Var} Z \le \sum \mathbb{E} \operatorname{Var}^{(i)} Z$ (@thm:lsi-efron-stein). In Gauss space this becomes $\operatorname{Var} f(g) \le \mathbb{E} \lvert \nabla f(g) \rvert^2$ (@thm:lsi-poincare).
- The entropy $\operatorname{Ent}(Y) = \mathbb{E}[Y \log Y] - \mathbb{E}Y \log \mathbb{E}Y$ has a dual formula (@thm:lsi-entropy-dual), and it is also at most the sum over the coordinates (@thm:lsi-tensorization).
- Relative entropy controls total variation, $d_{TV}(\nu, \mu)^2 \le \frac12 D(\nu \Vert \mu)$ (@thm:lsi-pinsker).
- $\operatorname{Ent}(f(g)^2) \le 2 \, \mathbb{E}\lvert \nabla f(g) \rvert^2$ (@thm:lsi-gauss), with a form for the cube (@thm:lsi-cube).
- For an $L$-Lipschitz $f$ in Gauss space each tail is at most $e^{-t^2/(2L^2)}$ (@thm:lsi-herbst). For differences bounded by $c_i$ the bound is $e^{-2t^2/\sum c_i^2}$ (@thm:lsi-bounded-differences).
- A self-bounding function with the mean $m$ has the tail bounds of a Poisson variable with the mean $m$ (@thm:lsi-self-bounding).
- A bound $W_1(\nu, \mu)^2 \le 2v D(\nu \Vert \mu)$ for all $\nu$ gives the tails $e^{-t^2/(2v)}$ for $1$-Lipschitz functions (@prop:lsi-transport-concentration). It holds for products and weighted Hamming distances (@thm:lsi-marton).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{E}^{(i)}$, $\operatorname{Var}^{(i)}$, $\operatorname{Ent}^{(i)}$ | mean, variance and entropy over the coordinate $X_i$ | @sec:lsi-opening |
| $\varepsilon^{(i)}$ | $\varepsilon$ with the $i$-th sign flipped | @sec:lsi-poincare |
| $\operatorname{Ent}(Y)$, $\operatorname{Ent}_\mu(h)$ | the entropy functional | @sec:lsi-entropy |
| $D(\nu \Vert \mu)$ | the Kullback-Leibler divergence of $\nu$ from $\mu$, or relative entropy | @sec:lsi-relative |
| $h(u)$ | $(1 + u)\log(1 + u) - u$ for $u \ge -1$ | @sec:lsi-self-bounding |
| $W_1$, $W_2$ | the least costs for the distance and its square | @sec:lsi-transport |
