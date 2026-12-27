---
title: Two statisticians and one coin
---

A coin with an unknown chance $\theta$ of heads shows $30$ percent heads in $n$ tosses. Ann takes the uniform prior and has the posterior law $\operatorname{Beta}(0.3n + 1, 0.7n + 1)$ (@thm:conj-beta-binomial). For her $\theta$ is random and the data are fixed. Bob uses the normal law $N(0.3, 0.21/n)$ of the maximum likelihood estimator. For him the data are random and $\theta$ is fixed. For $n = 100$ the interval of Ann between the quantiles $0.025$ and $0.975$ is $(0.219, 0.396)$. The interval of Bob is $(0.210, 0.390)$.

We measure the difference of the two laws by the total variation distance
$$ d_{TV}(P, Q) = \sup_A \lvert P(A) - Q(A) \rvert = \tfrac12 \int \lvert p - q \rvert \, d\mu $$
of @eq:pexp-total-variation. If it is $0.024$, then the two persons give to each set chances that differ by at most $0.024$.

| $n$ | $10$ | $100$ | $1000$ | $10{,}000$ |
| --- | --- | --- | --- | --- |
| uniform prior | $0.0843$ | $0.0243$ | $0.0074$ | $0.0023$ |
| prior $\operatorname{Beta}(20, 5)$ | $0.8890$ | $0.7365$ | $0.3237$ | $0.1071$ |

In the first row the distance falls by a factor near $\sqrt{10}$ for ten times the data (@fig:brvm-coin). The second row belongs to Carl, who is sure that the coin prefers heads. His prior has the mean $0.8$. It has the same end in view, but with $10{,}000$ tosses one still sees it.

::: figure fig:brvm-coin {fig=p7-brvm-coin width=0.98 panels=3}
Posterior densities for the uniform prior (solid) and the densities of $N(0.3, 0.21/n)$ (dashed), with $30$ percent heads. (a) $n = 10$. (b) $n = 100$. (c) $n = 1000$. The horizontal axis is $\theta$, and its range is shorter in each panel.
:::

Does this happen for every prior and for every model? This chapter gives an answer with exact conditions.

- *When the truth is found.* Sections 11.2 and 11.3 show when the posterior law puts nearly all its mass near the true parameter.
- *The normal limit.* Section 11.4 proves the theorem for smooth models with finitely many parameters. Section 11.5 shows which statements of Ann then are true for Bob.
- *Other sides.* Section 11.6 has a wrong model, Section 11.7 the comparison of two models, and Section 11.8 the cases in which the theorem fails.

::: check chk:brvm-opening
1. Ann and Bob give chances to the event $\theta \le 0.25$ after $1000$ tosses. How far apart can the two chances be?
2. How many tosses does Carl need so that his distance is about $0.034$, if the factor $\sqrt{10}$ holds from now on?
3. For which of the persons is the sentence "$\theta$ is in $(0.210, 0.390)$ with the chance $0.95$" a statement about $\theta$?
:::
