---
title: Confidence sets from the best tests
---

A confidence interval should cover the true value, and it should not cover many wrong ones. By the duality of @thm:hyt-duality the second wish is a wish for power.

## Accurate confidence sets

Let $\gamma = \gamma(\theta)$ be the number that we want to know, with values in a Borel set $\Gamma \subseteq \mathbb{R}$. For each data $x$ let $C(x) \subseteq \Gamma$ be a set, such that $\{(x, \gamma') : \gamma' \in C(x)\}$ is measurable. It is a confidence set with the level $1 - \alpha$ if $P_\theta(\gamma(\theta) \in C(X)) \ge 1 - \alpha$ for all $\theta$.

::: definition def:umpt-accurate (Accurate confidence sets)
A confidence set $C$ with the level $1 - \alpha$ is a **uniformly most accurate confidence set**, if for every other one $C'$ with this level
$$ P_\theta \big( \gamma' \in C(X) \big) \le P_\theta \big( \gamma' \in C'(X) \big) \qquad \text{for all } \theta \text{ and all } \gamma' \in \Gamma , \ \gamma' \ne \gamma(\theta) . $$ {#eq:umpt-accurate}
It is *unbiased* if $P_\theta(\gamma' \in C(X)) \le 1 - \alpha$ for these $\theta$ and $\gamma'$. It is *most accurate among the unbiased sets* if it is unbiased and @eq:umpt-accurate holds for every unbiased $C'$.
:::

For one-sided bounds one asks for @eq:umpt-accurate only for $\gamma'$ on one side of $\gamma(\theta)$.

::: theorem thm:umpt-accurate (Best tests give the most accurate sets) {lean="none: Mathlib has no optimal tests"}
Let $0 < \alpha < 1$. For each $\gamma' \in \Gamma$ let $\phi_{\gamma'}$ be a test with values $0$ and $1$ of $\gamma(\theta) = \gamma'$ against $\gamma(\theta) \ne \gamma'$, and let $C(x) = \{\gamma' : \phi_{\gamma'}(x) = 0\}$ be measurable as above. If each $\phi_{\gamma'}$ is UMPU with the level $\alpha$, then $C$ is most accurate among the unbiased sets with the level $1 - \alpha$. If each $\phi_{\gamma'}$ is UMP, then $C$ is uniformly most accurate.
:::

::: proof
The event $\gamma' \in C(X)$ says that $\phi_{\gamma'}$ does not reject. So its chance is $1 - E_\theta \phi_{\gamma'}$. The level of the tests gives the level of $C$, and $C$ is unbiased because the tests are unbiased. Let $C'$ be an unbiased set with the level $1 - \alpha$. For each $\gamma'$ the test that rejects for $\gamma' \notin C'(x)$ has the level $\alpha$ and is unbiased. So its power is at most the power of $\phi_{\gamma'}$ at each $\theta$ with $\gamma(\theta) \ne \gamma'$. This is @eq:umpt-accurate. For UMP tests leave out the word unbiased.
:::

For normal data with an unknown variance and $\gamma(m, \sigma) = m$ the tests of @prop:umpt-t give the interval $\bar X \pm t_{n - 1, \alpha/2} \, s/\sqrt n$. It is most accurate among the unbiased sets.

## The mean length

::: proposition prop:umpt-pratt (Pratt's identity) {lean="none: a use of Tonelli's theorem, MeasureTheory.lintegral_lintegral_swap"}
Let $\lvert C(x) \rvert$ be the length, that is, the Lebesgue measure of $C(x)$. Then for every $\theta$
$$ E_\theta \lvert C(X) \rvert = \int_{\Gamma \setminus \{\gamma(\theta)\}} P_\theta \big( \gamma' \in C(X) \big) \, d\gamma' , $$ {#eq:umpt-pratt}
where both sides may be $\infty$.
:::

::: proof
The length is $\int_\Gamma \mathbf{1}\{\gamma' \in C(x)\} \, d\gamma'$. The integrand is measurable in $(x, \gamma')$ and at least $0$. So Tonelli's theorem (@thm:fub-tonelli) lets us exchange the integral and the mean, also if the value is $\infty$. The one point $\gamma(\theta)$ has the measure $0$.
:::

So a set that covers wrong values rarely is short on average [@pratt1961]. A more accurate set has a mean length that is at most as large, at *every* $\theta$, since the integrand is smaller for each $\gamma'$. For the t interval this says: at each pair $(m, \sigma)$ it has the least mean length among all unbiased confidence sets for $m$ with the same level. Without the word unbiased this is false. To see this, fix one $m_0$. For each $m' \ne m_0$ use the one-sided t test of $m'$ with the size $\alpha$ that rejects in the direction of $m_0$. This gives a set with the same level. If the true mean is $m_0$, it covers each wrong value less often than the t interval, so its mean length there is smaller.

::: example ex:umpt-empty (A most accurate set can be empty)
Let $X$ have the law $N(\theta, 1)$, and suppose that we know $\theta \ge 0$, as for the mass of a particle. For each $\theta_0 \ge 0$ the test that rejects for $X < \theta_0 - 1.645$ is UMP with the level $0.05$ for $\theta \ge \theta_0$ against $\theta < \theta_0$. The accepted values form the set $C(x) = \{\theta_0 \ge 0 : \theta_0 \le x + 1.645\}$. No other set with the level $0.95$ covers any value above the true one with a smaller chance. The proof of @thm:umpt-accurate works for these one-sided tests too. But for $x = -2$ the set is empty. For $\theta = 0$ this happens with the chance $0.05$. If we always add the value $0$, the set is never empty, and it covers each value above the true one as often as before, because $0$ is never above the true value.
:::

::: check chk:umpt-confidence
1. For $\sigma = 1$ and the interval $\bar X \pm 1.96/\sqrt n$, what is the integrand in @eq:umpt-pratt near $m$ and far from $m$? What is the integral?
2. For normal data let $C$ be the interval $[m_0 - 1, m_0 + 1]$ with the chance $1 - \alpha$ and empty otherwise, without a look at the data. Why is $C$ not a confidence set?
3. Which tests belong to the set $C$ of @ex:umpt-empty after the value $0$ is added?
:::
