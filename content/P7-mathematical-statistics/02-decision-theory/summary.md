---
title: Summary
---

- A decision problem has a model, a set of actions and a loss. The risk function is the mean loss of a rule at each $\theta$ (@def:dcsn-problem, @def:dcsn-risk). An admissible rule has no better rule (@def:dcsn-admissible).
- For a convex loss the conditional mean given a sufficient statistic is at least as good (@thm:dcsn-rao-blackwell). For every loss a randomized rule that uses only $T$ has the same risk (@prop:dcsn-sufficient-rules).
- A Bayes rule minimizes the posterior loss (@thm:dcsn-bayes). If it is unique up to null sets of the whole model, it is admissible (@prop:dcsn-bayes-admissible).
- A Bayes rule whose risk is nowhere above its Bayes risk is minimax (@thm:dcsn-minimax). An example is $(X + \frac12 \sqrt n)/(n + \sqrt n)$ for a proportion. The mean of normal data is minimax in every dimension (@prop:dcsn-mean-minimax).
- Blyth's method proves admissibility with a sequence of measures (@thm:dcsn-blyth). The mean is admissible for $d = 1$ (@thm:dcsn-mean-admissible).
- For $d \ge 3$ the James-Stein rule has a smaller total squared error than $X$ for every $\theta$ (@thm:dcsn-james-stein). The error of one coordinate can grow.
- For a finite $\Theta$ the smallest largest risk is the largest $r(\pi)$ (@thm:dcsn-minimax-finite), and every admissible rule with finite risks is a Bayes rule (@thm:dcsn-complete-class).
- In a location family the Pitman estimator is the best equivariant one (@thm:dcsn-pitman). Repeated play finds a least favorable prior up to $\sqrt{\ln k/(2N)}$ (@prop:dcsn-play).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R(\theta, \delta)$ | risk of the rule $\delta$ at $\theta$ | @sec:dcsn-risk |
| $r(\pi, \delta)$, $r(\pi)$ | Bayes risk of $\delta$, and its infimum over all rules | @sec:dcsn-bayes |
| $\rho(a \mid x)$ | posterior loss of the action $a$ | @sec:dcsn-bayes |
| $\delta_{JS}$, $\delta_+$ | James-Stein rule and its positive part | @sec:dcsn-stein |
| $S$, $V$ | risk set and minimax value for a finite $\Theta$ | @sec:dcsn-finite |
| $\delta_P$ | Pitman estimator | @sec:dcsn-equivariance |
