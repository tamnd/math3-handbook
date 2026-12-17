---
title: Summary
---

- A test of $H_0 : \theta \in \Theta_0$ against $H_1 : \theta \in \Theta_1$ rejects $H_0$ when a test statistic falls in a rejection region fixed in advance (@def:hyt-hypotheses, @def:hyt-test). Not rejecting $H_0$ does not prove it (@pit:hyt-accept).
- The size is the largest chance of rejecting a true null, and the power function $\beta(\theta)$ gives the chance of rejection at each $\theta$ (@def:hyt-size, @def:hyt-power-function). For the z test, $\beta(\mu) = \Phi(\sqrt n\, d - z_\alpha)$ (@prop:hyt-power-normal).
- The p-value is the smallest level at which the data reject (@def:hyt-p-value). Under the null it is uniform, or larger for discrete data (@thm:hyt-p-uniform). It is not the probability that the null is true (@pit:hyt-p-not-probability).
- For a simple null against a simple alternative, the test that rejects when $\frac{f_1}{f_0}$ is large is best (@def:hyt-randomized, @thm:hyt-neyman-pearson).
- In a family with a monotone likelihood ratio, the one-sided test that rejects for a large statistic is a UMP test (@def:hyt-ump, @def:hyt-mlr, @thm:hyt-karlin-rubin). Against a two-sided alternative no UMP test exists (@prop:hyt-no-two-sided-ump).
- The t tests, Welch's test and the F test serve normal data (@prop:hyt-t-test, @prop:hyt-two-sample). Choose the side of a test before seeing the data (@pit:hyt-one-sided-after).
- The likelihood ratio test compares the best fit under $H_0$ with the best fit overall (@def:hyt-lrt, @prop:hyt-t-test-lrt). By Wilks's theorem, $-2 \log \Lambda_n$ tends to $\chi^2(r)$, where $r$ is the number of parameters that $H_0$ fixes (@thm:hyt-wilks), but not on the boundary of $\Theta$ (@pit:hyt-wilks-boundary).
- Pearson's statistic approximates the likelihood ratio for counts (@prop:hyt-pearson-lr). Each estimated parameter removes one degree of freedom, and an $r$ by $c$ table has $(r - 1)(c - 1)$ (@prop:hyt-pearson-df, @prop:hyt-independence-test). Group cells with small expected counts (@pit:hyt-small-counts).
- The values that a family of tests accepts form a confidence set, and a confidence set gives a test (@thm:hyt-duality).
- The Bonferroni correction and Holm's procedure control the family-wise error rate under any dependence, and Holm's rejects at least as much (@def:hyt-fwer, @alg:hyt-holm, @prop:hyt-holm). A significant effect may be too small to matter (@pit:hyt-significant-not-important).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H_0$ | the null hypothesis, the statement $\theta \in \Theta_0$ | @sec:hyt-logic |
| $H_1$ | the alternative hypothesis, the statement $\theta \in \Theta_1$ | @sec:hyt-logic |
| $\Theta_0$ | the set of parameter values of the null hypothesis | @sec:hyt-logic |
| $\beta(\theta)$ | the power function, the chance that the test rejects at $\theta$ | @sec:hyt-logic |
| $p(t)$ | the p-value of a test at the observed statistic $t$ | @sec:hyt-p-values |
| $\phi(x)$ | a test function, the chance that a randomized test rejects at $x$ | @sec:hyt-neyman-pearson |
| $\Lambda_n$ | the likelihood ratio statistic of a sample of size $n$ | @sec:hyt-likelihood-ratio |
