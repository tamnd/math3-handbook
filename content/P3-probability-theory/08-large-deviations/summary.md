---
title: Summary
---

- The probability that a fair coin shows at least $xn$ heads in $n$ tosses, for $x > \frac12$, decays like $e^{-nI(x)}$ with $I(x) = x \log(2x) + (1 - x)\log(2(1 - x))$ (@eq:ldev-coin-bounds). The normal approximation gets the exponent wrong far from the mean (@pit:ldev-clt-tails).
- The cumulant generating function $\Lambda(\theta) = \log \mathbb{E}[e^{\theta X}]$ is convex (@def:ldev-cumulant, @prop:ldev-convex). Its Legendre transform $I(x) = \sup_\theta (\theta x - \Lambda(\theta))$ is the rate function (@def:ldev-rate). It is convex, lower semicontinuous, and $0$ only at the mean (@prop:ldev-rate-properties). @prop:ldev-rate-table lists it for the Bernoulli, Poisson, normal and exponential laws, and @alg:ldev-rate computes it.
- Cramér's upper bound (@thm:ldev-upper): $\mathbb{P}(S_n \ge nx) \le e^{-nI(x)}$ for $x \ge m$, for every $n$. Hoeffding's inequality is the same bound with the smaller rate @eq:ldev-hoeffding-rate.
- The tilted law $\mu_\theta(dy) = e^{\theta y - \Lambda(\theta)} \mu(dy)$ has the mean $\Lambda'(\theta)$ and the variance $\Lambda''(\theta)$ (@def:ldev-tilted, @prop:ldev-tilted-mean). It makes a rare event typical, and the weight $e^{-\theta S_n + n\Lambda(\theta)}$ corrects for the change.
- Cramér's theorem (@thm:ldev-cramer): the laws of $S_n/n$ satisfy the large deviation principle with the rate $I$ (@def:ldev-ldp), and $\frac1n \log \mathbb{P}(S_n \ge nx) \to -I(x)$. The lower bound tilts to the mean $x$ and applies the weak law.
- The relative entropy $H(\nu \mid \mu) = \sum_a \nu_a \log(\nu_a/\mu_a)$ is at least $0$, with equality only for $\nu = \mu$ (@def:ldev-relative-entropy, @prop:ldev-gibbs). The method of types bounds the probability of each empirical law by $e^{-nH(\nu \mid \mu)}$, up to the factor $(n + 1)^k$ (@prop:ldev-types-count).
- Sanov's theorem (@thm:ldev-sanov): the empirical law on a finite alphabet satisfies the large deviation principle with the rate $H(\cdot \mid \mu)$. By the contraction principle, Cramér's rate is the smallest relative entropy of a law with the mean $x$, attained at the tilted law (@thm:ldev-contraction).
- The tilted estimate of a rare probability has a relative variance at most $e^{-nI(x)}/p - 1$, which for the coin grows at most like $n + 1$ (@prop:ldev-importance, @alg:ldev-tilted). Lundberg's inequality bounds the ruin probability by $e^{-Ru}$ (@prop:ldev-lundberg). The Chernoff information @eq:ldev-chernoff-information is the error exponent of the likelihood ratio test between two laws.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Lambda(\theta)$ | the cumulant generating function $\log \mathbb{E}[e^{\theta X}]$ | @sec:ldev-legendre |
| $D_\Lambda$ | the set of $\theta$ with $\Lambda(\theta) < \infty$ | @sec:ldev-legendre |
| $I(x)$ | the rate function, the Legendre transform of $\Lambda$ | @sec:ldev-rare |
| $\mu_\theta$, $\mathbb{P}_\theta$ | the tilted law and the tilted probability | @sec:ldev-tilting |
| $W$ | the weight $e^{-\theta S_n + n\Lambda(\theta)}$ | @sec:ldev-tilting |
| $r$ | the essential infimum of $X_1$ | @sec:ldev-cramer |
| $s$ | the essential supremum of $X_1$ | @sec:ldev-cramer |
| $H(\nu \mid \mu)$ | the relative entropy of $\nu$ with respect to $\mu$ | @sec:ldev-sanov |
| $h(\nu)$ | the entropy $-\sum_a \nu_a \log \nu_a$ | @sec:ldev-sanov |
| $L_n$, $T_n(\nu)$ | the empirical law and the type class of $\nu$ | @sec:ldev-sanov |
| $\Delta$ | the simplex of laws on a finite alphabet | @sec:ldev-sanov |
| $\psi(u)$, $R$ | the ruin probability and Lundberg's exponent | @sec:ldev-uses |
| $C$ | the Chernoff information of two laws | @sec:ldev-uses |
