---
title: The share of true hypotheses
---

By @thm:mltp-bh the rule of Benjamini and Hochberg has the rate $\frac{q m_0}{m}$, not $q$. If half of the hypotheses are false, half of the level is unused. John Storey proposed to estimate $\frac{m_0}{m}$ from the large p-values [@storey2002].

## An estimate from the large p-values

Fix a number $0 < \lambda < 1$. Above $\lambda$ most p-values belong to true hypotheses, and a uniform p-value lies there with the chance $1 - \lambda$. So we estimate $\frac{m_0}{m}$ by
$$ \hat\pi = \frac{1 + \#\{i : p_i > \lambda\}}{m (1 - \lambda)} . $$ {#eq:mltp-share}
The added $1$ keeps the estimate away from $0$.

**Storey's procedure** is @alg:mltp-bh with the level $\frac{q}{\hat\pi}$ in place of $q$. If $\hat\pi \le q$, the last critical number is at least $1$, and the rule rejects everything. If $\hat\pi > 1$, it is stricter than @alg:mltp-bh.

For the fifteen p-values and $\lambda = \frac12$ four values are above $\frac12$. So $\hat\pi = \frac{5}{7.5} = 0.667$, and the level rises from $0.05$ to $0.075$. The rule compares $p_{(k)}$ with $\frac{0.075 k}{15} = 0.005 k$. Since $p_{(9)} = 0.0459 > 0.045$ and $p_{(8)} = 0.0344 \le 0.04$, it keeps eight results.

## The rate is still controlled

The level depends now on $p_i$ itself. If $p_i > \lambda$ falls to $0$, then $\hat\pi$ falls too, and $R$ can change even if $H_i$ was rejected before. So the claim @eq:mltp-leave-one is false here, and we need a new argument.

::: theorem thm:mltp-storey (Control with an estimated share) {lean="none: not in Mathlib"}
Let $0 < q \le 1$ and $0 < \lambda < 1$. Let the $m_0$ true p-values be valid, independent of each other, and as a vector independent of the others. Then the false discovery rate of Storey's procedure is at most $q \, (1 - \lambda^{m_0})$.
:::

::: proof
For $m_0 = 0$ the rate is $0$. Let $i \in I_0$, and fix all other p-values. Let $R(x)$ and $\hat\pi(x)$ be the number of rejections and the estimate for $p_i = x$. If $x$ grows, $\hat\pi(x)$ does not decrease, and $R(x)$ does not increase. So the cut
$$ c(x) = \frac{q \, R(x)}{m \, \hat\pi(x)} $$
is nonincreasing. The hypothesis $H_i$ is rejected exactly when $R(x) \ge 1$ and $x \le c(x)$. In this case
$$ \frac{1}{R(x)} = \frac{q}{m \, \hat\pi(x) \, c(x)} \le \frac{q}{m \, \hat\pi(0)} \cdot \frac{1}{c(x)} . $$ {#eq:mltp-storey-step}

*One p-value.* Let $S$ be the set of all $x \in [0, 1]$ with $c(x) > 0$ and $x \le c(x)$, and let $x^*$ be its least upper bound. If $S$ is empty or $x^* = 0$, then $H_i$ is rejected with the chance $0$, because $P(p_i = 0) = 0$. Let $x^* > 0$ and $x \in S$. For each $z \in S$ we have $z \le c(x)$: if $z \le x$, then $z \le x \le c(x)$, and if $z > x$, then $z \le c(z) \le c(x)$. So $c(x) \ge x^*$. Hence
$$ E \Big[ \frac{1}{c(p_i)} \, \mathbf{1} \{p_i \in S\} \Big] \le \frac{P(p_i \le x^*)}{x^*} \le 1 . $$
So by @eq:mltp-storey-step the part of $H_i$ in the rate, given the others, is at most $\frac{q}{m \, \hat\pi(0)}$.

*The mean over the others.* Let $B'$ be the number of true p-values above $\lambda$ without $p_i$. Then $m \hat\pi(0) \ge \frac{1 + B'}{1 - \lambda}$. The variable $B'$ counts $m_0 - 1$ independent events, each with a chance of at least $1 - \lambda$. So on a suitable space $B' \ge B$, where $B$ is binomial with $m_0 - 1$ trials and the chance $1 - \lambda$. With $n = m_0 - 1$ and $\frac{1}{b + 1} \binom{n}{b} = \frac{1}{n + 1} \binom{n + 1}{b + 1}$ we get
$$ \begin{aligned} E \, \frac{1}{1 + B} &= \sum_{b = 0}^{n} \frac{1}{b + 1} \binom{n}{b} (1 - \lambda)^b \lambda^{n - b} \\ &= \frac{1}{m_0 (1 - \lambda)} \sum_{b = 0}^{n} \binom{m_0}{b + 1} (1 - \lambda)^{b + 1} \lambda^{m_0 - (b + 1)} = \frac{1 - \lambda^{m_0}}{m_0 (1 - \lambda)} . \end{aligned} $$
So the part of $H_i$ is at most $q \, (1 - \lambda) \cdot \frac{1 - \lambda^{m_0}}{m_0 (1 - \lambda)}$, and there are $m_0$ of them.
:::

Storey, Taylor and Siegmund proved the control for a version that rejects only p-values up to $\lambda$, and others without this cut; the history is in [@blanchardroquain2009].

::: pitfall pit:mltp-storey (Independence matters more here)
With one common factor many true p-values can be small together. Then few are above $\lambda$, the estimate $\hat\pi$ is too small, and the level rises exactly when it should not. In the simulation of Section 9.10 with the correlation $0.5$ and $q = 0.05$ the false discovery rate of Storey's procedure is $0.121$. So it has no theorem like @thm:mltp-prds.
:::

::: check chk:mltp-storey
1. All $m$ p-values are above $\lambda$. Which level does Storey's procedure use?
2. Compute the bound of @thm:mltp-storey for $m_0 = 1$, $\lambda = \frac12$ and $q = 0.05$.
3. What is wrong with $\lambda$ near $0$, and with $\lambda$ near $1$?
:::
