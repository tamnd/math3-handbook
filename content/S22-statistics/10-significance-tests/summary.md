---
title: Summary
---

1. A test starts with a null hypothesis $H_0$, which says that only chance acts, and an alternative $H_a$. Both are about the population, and both are fixed before we see the data.
2. A test statistic measures how far the data are from what $H_0$ predicts. In the tea test with 8 cups, a person who guesses finds all 4 milk-first cups with the chance $\frac{1}{70}$.
3. The p-value is the chance of getting a result at least as extreme as ours, if the null hypothesis is true. It is not the chance that $H_0$ is true.
4. A result is statistically significant at the level $\alpha$ when its p-value is below $\alpha$. The usual level 0.05 is a habit that goes back to Fisher.
5. For a proportion, $z = \frac{\hat{p} - p_0}{\sqrt{p_0(1 - p_0)/n}}$; for a mean, $z = \frac{\bar{x} - \mu_0}{s/\sqrt{n}}$. For large $n$ the p-value is $1 - \Phi(z)$ or $\Phi(z)$ for a one-sided test and $2\bigl(1 - \Phi(|z|)\bigr)$ for a two-sided test.
6. A two-sided test at the level 5% rejects $\mu_0$ exactly when $\mu_0$ is outside the 95% interval $\bar{x} \pm 1.96\operatorname{SE}$. For a proportion the agreement is close but not exact.
7. A Type I error rejects a true $H_0$, and its chance is $\alpha$. A Type II error keeps a false $H_0$. The power is the chance of rejecting $H_0$ at a given value of the parameter, and it grows with $n$.
8. With a large sample even a small difference can be significant. Report the size of an effect with a confidence interval.
9. With $k$ independent tests at the level $\alpha$ and every $H_0$ true, the chance of at least one significant result is $1 - (1 - \alpha)^k$, about 0.64 for 20 tests at 0.05.
10. A test measures only chance error. It does not repair a biased sample, and it does not find the cause of a difference.

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $H_0$ | the null hypothesis of a test | @sec:tst-hypotheses |
| $H_a$ | the alternative hypothesis of a test | @sec:tst-hypotheses |
| $\alpha$ | the significance level of a test | @sec:tst-pvalue |
