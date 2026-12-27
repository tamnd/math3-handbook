---
title: Two groups and the local rate
---

A rate is a mean over a whole list. The chance that one result on it is false has a meaning if the truth of the hypotheses is random too.

## The model

In the **two-groups model** [@efron2001] there are $m$ independent pairs $(\theta_i, T_i)$ with the same law. The hypothesis $H_i$ is true if $\theta_i = 0$, and this has the chance $\pi_0 \in (0, 1)$. Given $\theta_i = 0$ the statistic $T_i$ has the density $f_0$, otherwise the density $f_1$. So $T_i$ has the density $f = \pi_0 f_0 + (1 - \pi_0) f_1$. The **local false discovery rate** is the chance that a hypothesis is true, given its statistic:
$$ \ell(t) = P(\theta_i = 0 \mid T_i = t) = \frac{\pi_0 f_0(t)}{f(t)} . $$
We set $\ell(t) = 1$ where $f(t) = 0$. The *tail rate* $Q(z) = P(\theta_i = 0 \mid T_i \ge z)$ is the mean of $\ell(T_i)$, given $T_i \ge z$.

::: example ex:mltp-two-groups (Rate at the edge)
Let $\pi_0 = 0.95$, and let $f_0$ and $f_1$ be the densities of $N(0, 1)$ and $N(3, 1)$. The tail rate is $0.1$ at $z = 2.683$, and such a test finds an effect with the chance $0.625$. But a result with $T_i = 2.683$ is false with the chance $\ell(2.683) = 0.354$ (@fig:mltp-two-groups). If we want $\ell(T_i) \le 0.2$ for each result, the cut is $2.944$, and the tail rate there is $0.056$.
:::

::: figure fig:mltp-two-groups {fig=p7-mltp-two-groups width=1.0 panels=2}
The model of @ex:mltp-two-groups. Panel (a) shows $0.95 f_0$ and $0.05 f_1$; the tinted areas to the right of $2.683$ are in the ratio $1$ to $9$. Panel (b) shows the tail rate $Q(z)$ (black) and the local rate $\ell(z)$ (colored), $0.1$ and $0.354$ at the marked cut.
:::

## The rule that finds the most effects

In this section a rule may use all statistics $T = (T_1, \ldots, T_m)$ and chance: it rejects $H_i$ with the chance $\delta_i(T) \in [0, 1]$. The pairs are independent, so $P(\theta_i = 0 \mid T) = \ell(T_i)$. Hence
$$ E V = E \sum_i \delta_i(T) \, \ell(T_i) , \qquad E(R - V) = E \sum_i \delta_i(T) \, (1 - \ell(T_i)) . $$
The second number is the mean number of effects found. The *marginal rate* $\frac{E V}{E R}$ is a ratio of means, not the mean of $\frac{V}{R}$.

::: theorem thm:mltp-local-fdr (The best rule cuts the local rate) {lean="none: not in Mathlib"}
Let $0 < q < \pi_0$ and $P(\ell(T_1) < q) > 0$.

1. There are $c \in (q, 1]$ and $\gamma \in [0, 1]$ such that the following rule has $E R > 0$ and $E V = q \, E R$: $\delta_i$ is $1$ for $\ell(T_i) < c$, $\gamma$ for $\ell(T_i) = c$, and $0$ for $\ell(T_i) > c$.
2. Among all rules with $E V \le q \, E R$ this rule has the largest mean number of effects found.
:::

::: proof
*Part 1.* Let $H(a) = E \big[ (\ell(T_1) - q) \, \mathbf{1}\{\ell(T_1) < a\} \big]$ for $q \le a \le 1$. This function is nondecreasing and continuous from the left, and $H(q) < 0$. Let $c$ be the least upper bound of all $a \in [q, 1]$ with $H(a) \le 0$. Then $H(c) \le 0$. For $a \downarrow q$ the values $H(a)$ go to $H(q) < 0$, so $c > q$. Put $h = (c - q) \, P(\ell(T_1) = c)$. Then $H(c) + h \ge 0$: for $c < 1$ this is the limit of $H(a) > 0$ for $a \downarrow c$, and for $c = 1$ it is $E \ell(T_1) - q = \pi_0 - q > 0$. So some $\gamma \in [0, 1]$ gives $H(c) + \gamma h = 0$. This equation is $E V - q \, E R = 0$, divided by $m$. And $E R > 0$, because $\ell < q$ has a positive chance.

*Part 2.* For a rule $\delta$ let $\psi(t) = \frac1m \sum_i E[\delta_i(T) \mid T_i = t]$. This is a test for one statistic, and
$$ \begin{aligned} E V - q \, E R &= m \int \psi \, (\ell - q) f \, dt , \\ E(R - V) &= m \int \psi \, (1 - \ell) f \, dt . \end{aligned} $$
So we look for the largest $\int \psi g_0 \, dt$ under the condition $\int \psi g_1 \, dt \le 0$, with $g_0 = (1 - \ell) f$ and $g_1 = (\ell - q) f$. By @thm:umpt-generalized, part 2, with one condition and $c_1 = 0$, it is enough that the rule of part 1 rejects where $g_0 > k g_1$ and keeps where $g_0 < k g_1$, for some $k \ge 0$. Take $k = \frac{1 - c}{c - q}$. Where $f > 0$,
$$ (1 - \ell)(c - q) > (1 - c)(\ell - q) \iff c \, (1 - q) > \ell \, (1 - q) \iff \ell < c , $$
and the same holds with $<$ in place of $>$. Where $f = 0$ both functions are $0$.
:::

The best rule looks at each statistic alone, although all rules were allowed. If $q \ge \pi_0$, rejecting everything satisfies the condition and finds all effects. If $\ell \ge q$ almost everywhere, a rule with $E V \le q \, E R$ can reject only where $\ell = q$.

In @ex:mltp-two-groups $\ell$ decreases in $t$, so the best rule is a cut of $T_i$. In general it need not be.

## In practice

We do not know $f$ and $\pi_0$. For large $m$ we can estimate $f$ from all statistics together, by a smooth curve through their histogram, and $\pi_0$ by @eq:mltp-share or by the bound $1$. The center of the histogram may not fit $N(0, 1)$. Then Bradley Efron proposes an *empirical null*: a law fitted to the central part takes the place of $f_0$ [@efron2004c]. This can correct for small common errors of all tests, but it can also hide many small effects.

::: check chk:mltp-two-groups
1. Show that $Q(z)$ is at least $\pi_0 \, (1 - F_0(z))$, where $F_0$ is the distribution function of $f_0$.
2. In @ex:mltp-two-groups compute $\ell(3)$.
3. Why does the rule "reject if $\ell(T_i) \le 0.2$" have $E V \le 0.2 \, E R$? Is it the best rule for $q = 0.2$?
:::
