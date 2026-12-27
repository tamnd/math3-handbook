---
title: Two statisticians and one coin
---

A coin with the unknown chance $\theta$ of heads shows $30$ percent heads in $n$ tosses. Ann takes the uniform prior and has the posterior law $\operatorname{Beta}(0.3n + 1, 0.7n + 1)$ (@thm:conj-beta-binomial). For her $\theta$ is random and the data are fixed. Bob uses the normal law $N(0.3, 0.21/n)$ of the maximum likelihood estimator. For him the data are random and $\theta$ is fixed. For $n = 100$ the interval of Ann between the quantiles $0.025$ and $0.975$ is $(0.219, 0.396)$, and the interval of Bob is $(0.210, 0.390)$.

We measure the difference of two laws by the total variation distance
$$ d_{TV}(P, Q) = \sup_A \lvert P(A) - Q(A) \rvert = \tfrac12 \int \lvert p - q \rvert \, d\mu $$
of @eq:pexp-total-variation. This is the largest difference of the chances that the two persons give to one set.

| $n$ | $10$ | $100$ | $1000$ | $10{,}000$ |
| --- | --- | --- | --- | --- |
| uniform prior | $0.0843$ | $0.0243$ | $0.0074$ | $0.0023$ |
| prior $\operatorname{Beta}(20, 5)$ | $0.8890$ | $0.7365$ | $0.3237$ | $0.1071$ |

In the first row the distance falls by a factor near $\sqrt{10}$ for ten times the data (@fig:brvm-coin). The second row belongs to Carl, who is sure that the coin prefers heads. After $10{,}000$ tosses one still sees his prior.

::: figure fig:brvm-coin {fig=p7-brvm-coin width=0.98 panels=3}
Posterior densities for the uniform prior (solid) and the densities of $N(0.3, 0.21/n)$ (dashed), with $30$ percent heads. (a) $n = 10$. (b) $n = 100$. (c) $n = 1000$. The horizontal axis is $\theta$, and its range is shorter in each panel.
:::

Does this happen for every prior and every model? Sections 11.2 and 11.3 show when the posterior law gathers near the true parameter. Section 11.4 proves the normal limit for smooth models with finitely many parameters, and Section 11.5 says which statements of Ann are then true for Bob. The rest of the chapter has wrong models, the comparison of models, and the cases in which the theorem fails.

::: check chk:brvm-opening
1. Ann and Bob give chances to the event $\theta \le 0.25$ after $1000$ tosses. How far apart can the two chances be?
2. How many tosses does Carl need for the distance $0.034$, if the factor $\sqrt{10}$ holds from now on?
3. For which person is "$\theta$ is in $(0.210, 0.390)$ with the chance $0.95$" a statement about $\theta$?
:::
