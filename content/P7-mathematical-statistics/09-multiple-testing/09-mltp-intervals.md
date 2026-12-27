---
title: Intervals after a choice
---

A report often gives confidence intervals only for the parameters that look interesting. Then the level is not what it seems (@pit:cint-selected).

## What the choice does

Let $X \sim N(\theta, 1)$, and report the interval $X \pm 1.96$ only if $\lvert X \rvert > 1.96$. Given that we report it, the interval contains $\theta$ with a chance that depends on $\theta$:

| $\theta$ | 0 | 0.5 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- | --- |
| Chance | 0 | 0.596 | 0.844 | 0.951 | 0.971 | 0.970 |

For $\theta = 0$ we report the interval exactly when it is wrong. We cannot promise a level for each interval, given its choice, but we can control the mean share of the wrong ones.

::: definition def:mltp-fcr (False coverage rate)
Let a rule choose $R$ of $m$ parameters and give an interval for each chosen one. Let $W$ be the number of the chosen parameters that lie outside their intervals. The **false coverage rate** is $E \big[ \frac{W}{\max(R, 1)} \big]$.
:::

## Wider intervals for the chosen parameters

Let $T_i$ be the estimator of $\theta_i$, and let the rule of choice depend on $T_1, \ldots, T_m$. For $0 \le a \le 1$ let $C_i(T_i; a)$ be an interval of the level $1 - a$, so $P(\theta_i \notin C_i(T_i; a)) \le a$. We call the rule *simple* if for each $i$ and for fixed values of the other estimators the number $R$ is the same for all values of $T_i$ for which $i$ is chosen.

::: theorem thm:mltp-fcr (Benjamini and Yekutieli, false coverage rate) {lean="none: not in Mathlib"}
Let $T_1, \ldots, T_m$ be independent, let the rule of choice be simple, and let $0 < q \le 1$. If $R \ge 1$ parameters are chosen, give each of them the interval $C_i(T_i; \frac{q R}{m})$. Then the false coverage rate is at most $q$.
:::

::: proof
Fix $i$ and the values of the other estimators. Let $R_i$ be the value that $R$ has whenever $i$ is chosen, and $R_i = 1$ if $i$ is never chosen. The part of $i$ in the rate is the mean of
$$ \frac1R \, \mathbf{1} \Big\{ i \text{ chosen}, \ \theta_i \notin C_i \big( T_i; \tfrac{q R}{m} \big) \Big\} \le \frac{1}{R_i} \, \mathbf{1} \Big\{ \theta_i \notin C_i \big( T_i; \tfrac{q R_i}{m} \big) \Big\} . $$
The estimator $T_i$ is independent of the others and so of $R_i$. Given the others, the mean of the right side is at most $\frac{1}{R_i} \cdot \frac{q R_i}{m} = \frac{q}{m}$. The sum over the $m$ parameters is at most $q$.
:::

The theorem is from [@benjaminiyekutieli2005]. A fixed cut, like $\lvert T_i \rvert > 1.96$, is a simple rule (@fig:mltp-chosen-intervals): if $i$ is chosen, $R$ is $1$ plus the number of the others above the cut. @alg:mltp-bh with p-values $p_i$ that depend on $T_i$ only is simple too, by @eq:mltp-leave-one. The rule "choose all estimates above the mean of all estimates" is not simple for $m \ge 3$, because $T_i$ moves the mean.

Let $p_i$ be the p-value of $\theta_i = 0$, and let $C_i(T_i; a)$ be the set of the values that the test with the level $a$ does not reject (@thm:hyt-duality). If @alg:mltp-bh chooses $i$, then $p_i \le \frac{q R}{m}$, and the interval of @thm:mltp-fcr does not contain $0$. So the intervals agree with the tests.

::: figure fig:mltp-chosen-intervals {fig=p7-mltp-chosen-intervals width=0.9 panels=2}
Twenty estimates with the standard error $1$. The fixed cut $\lvert T_i \rvert > 1.96$ chooses seven of them (thick colored intervals). Dots are the true values, filled for the chosen parameters. Panel (a) shows all intervals of the level $0.95$; those chosen at $4$ and $9$ miss their dots. Panel (b) shows the chosen intervals with the level $0.9825$. All seven contain their dots, but those at $4$ and $16$ contain $0$, which cannot happen with @alg:mltp-bh.
:::

::: example ex:mltp-chosen (Seven and eight chosen parameters)
In @fig:mltp-chosen-intervals the level is $1 - \frac{0.05 \cdot 7}{20} = 0.9825$ and the half width is $2.376$ in place of $1.960$. If a study with fifteen independent estimates reports the eight with $p_i \le 0.04$, the level is $1 - \frac{0.05 \cdot 8}{15} = 0.9733$. Bonferroni's intervals protect against every choice (@prop:cint-bonferroni), with the level $0.9967$.
:::

::: check chk:mltp-intervals
1. All $m$ parameters are chosen. Which level do the intervals of @thm:mltp-fcr have?
2. Is the rule "choose the $k$ largest estimates" with a fixed $k$ simple?
3. In the table the chance for $\theta = 3$ is above $0.95$. Why?
:::
