---
title: Dependent p-values
---

In the trial every patient gives data to all fifteen comparisons, so the p-values are dependent. The proofs of @thm:mltp-bh do not cover this case. For one kind of positive dependence the bound still holds, and for any dependence a smaller level repairs it.

## Positive dependence

A set $D \subset [0, 1]^m$ is *increasing* if $x \in D$ and $x \le y$ in each coordinate imply $y \in D$. If all p-values are large, then the vector $p = (p_1, \ldots, p_m)$ is in such a set more easily.

::: definition def:mltp-prds (Positive regression dependence)
The p-values have **positive regression dependence** on the true ones if for each $i \in I_0$ and each increasing Borel set $D \subset [0, 1]^m$ there is a nondecreasing function $h \colon [0, 1] \to [0, 1]$ with $P(p \in D \mid p_i) = h(p_i)$ almost surely.
:::

In words: if a true p-value becomes larger, the others tend to become larger too. The condition is due to Benjamini and Yekutieli [@benjaminiyekutieli2001]. It says nothing about the dependence of the false hypotheses on each other. Independent p-values satisfy it, because then the chance that $(p_1, \ldots, u, \ldots, p_m) \in D$ increases with $u$.

The proof needs the condition $p_i \le u$ in place of a given value of $p_i$.

::: lemma lem:mltp-below (From a value to an upper bound) {lean="none: Mathlib has the pieces, but not this statement"}
Let the p-values satisfy @def:mltp-prds, let $D$ be increasing and $i \in I_0$. If $u \le v$ and $P(p_i \le u) > 0$, then $P(p \in D \mid p_i \le u) \le P(p \in D \mid p_i \le v)$.
:::

::: proof
The left side is $a = E[h(p_i) \mid p_i \le u]$, so $a \le h(u)$. Let $P(u < p_i \le v) > 0$; otherwise both sides are equal. Then $b = E[h(p_i) \mid u < p_i \le v] \ge h(u) \ge a$. The right side is a weighted mean of $a$ and $b$, so it is at least $a$.
:::

::: theorem thm:mltp-prds (Benjamini and Yekutieli, positive dependence) {lean="none: Mathlib has no rules for many tests"}
Let the true p-values be valid, and let the p-values have positive regression dependence on the true ones. Then the false discovery rate of @alg:mltp-bh with the level $q$ is at most $\frac{q \, m_0}{m}$.
:::

::: proof
Let $t_k = \frac{q k}{m}$ and $D_k = \{R \le k\}$ for $0 \le k \le m$. If a p-value increases, $R$ does not increase. So $D_k$ is an increasing set of values of $p$. Let $i \in I_0$. If $R = k$, then $H_i$ is rejected exactly when $p_i \le t_k$. So the part of $H_i$ in the rate is
$$ e_i = \sum_{k = 1}^m \frac1k \, P(R = k, \, p_i \le t_k) . $$ {#eq:mltp-part}
Let $k_0$ be the least $k$ with $P(p_i \le t_k) > 0$. If there is none, then $e_i = 0$. The terms with $k < k_0$ are $0$. For $k \ge k_0$ we have $P(p_i \le t_k) \le t_k = \frac{q k}{m}$, and therefore
$$ e_i \le \frac{q}{m} \sum_{k = k_0}^m \Big( P(D_k \mid p_i \le t_k) - P(D_{k - 1} \mid p_i \le t_k) \Big) . $$
By @lem:mltp-below we have $P(D_{k-1} \mid p_i \le t_k) \ge P(D_{k - 1} \mid p_i \le t_{k - 1})$ for $k > k_0$. After this replacement the sum telescopes. Its value is at most $P(D_m \mid p_i \le t_m) = 1$. So $e_i \le \frac{q}{m}$, and the sum over $I_0$ is at most $\frac{q m_0}{m}$.
:::

## Normal statistics

::: proposition prop:mltp-gaussian-prds (Normal statistics, tests on one side) {lean="none: Mathlib has Gaussian vectors, but not this kind of dependence"}
Let $X \sim N(\mu, \Sigma)$ in $\mathbb{R}^m$ with $\Sigma_{ii} = 1$ for all $i$. Let $H_i$ say that $\mu_i \le 0$, and let $p_i = 1 - \Phi(X_i)$. If $\Sigma_{ij} \ge 0$ for each $i \in I_0$ and each $j$, then the p-values have positive regression dependence on the true ones.
:::

::: proof
Let $i \in I_0$, and let $W_j = X_j - \mu_j - \Sigma_{ij} (X_i - \mu_i)$ for all $j$. The vector $(X_i, W)$ is Gaussian (@prop:lind-gaussian-linear), and $\operatorname{Cov}(W_j, X_i) = \Sigma_{ij} - \Sigma_{ij} = 0$. So $W$ is independent of $X_i$ (@prop:lind-uncorrelated-independent).

Let $D$ be increasing. The event $p \in D$ says that $X$ lies in a set $D'$ with the property: $x \in D'$ and $y \le x$ imply $y \in D'$. By @thm:cexp-disintegration a version of $P(X \in D' \mid X_i = x)$ is
$$ P \big( (\mu_j + \Sigma_{ij} (x - \mu_i) + W_j)_{j \le m} \in D' \big) . $$
All coordinates are nondecreasing in $x$, because $\Sigma_{ij} \ge 0$. So this chance is nonincreasing in $x$. Since $p_i = 1 - \Phi(X_i)$ is decreasing in $X_i$, the chance is a nondecreasing function of $p_i$.
:::

The covariances between two false hypotheses may be negative. An example is a trial that compares several new treatments with one control group of patients. An unusually bad result of the control group makes all treatments look good at once, so the statistics have positive correlations.

::: figure fig:mltp-dependence {fig=p7-mltp-dependence width=0.8}
The chance that the false discovery proportion exceeds $x$, for $q = 0.05$ and $100$ tests on one side, $80$ of them true, in $20{,}000$ simulated studies. The black curve belongs to independent statistics, the colored curve to statistics with all correlations $0.5$.
:::

The bound is a bound for a mean. In @fig:mltp-dependence the two means are $0.040$ and $0.035$. But with the correlation $0.5$ the proportion is above $0.2$ with the chance $0.053$, and for independent statistics with the chance $0.005$. Dependence gives many studies without any false result and a few with a large share of them.

## Any dependence

The **Benjamini-Yekutieli procedure** is @alg:mltp-bh with the level $\frac{q}{s_m}$ in place of $q$, where $s_m = 1 + \frac12 + \cdots + \frac1m$.

::: theorem thm:mltp-by (Benjamini and Yekutieli, any dependence) {lean="none: Mathlib has no rules for many tests"}
Let the true p-values be valid, and let the joint law of all p-values be arbitrary. Then the false discovery rate of the Benjamini-Yekutieli procedure with the level $q$ is at most $\frac{q \, m_0}{m}$.
:::

::: proof
Let $\alpha = \frac{q}{s_m}$, and let $g$ be the function of @eq:mltp-weight. If $R = k \ge 1$, then each rejected $p_i$ is at most $\frac{k \alpha}{m}$, so $\frac1R \le g(p_i)$. Therefore
$$ \frac{V}{\max(R, 1)} \le \sum_{i \in I_0} g(p_i) , $$
and by @eq:mltp-weight-mean the mean of the right side is at most $m_0 \cdot \frac{\alpha s_m}{m} = \frac{q \, m_0}{m}$.
:::

The same proof with $\alpha = q$ shows that @alg:mltp-bh with the level $q$ has the rate at most $\frac{q \, m_0 s_m}{m}$ for any dependence. The factor $s_m$ can occur: if $q s_m \le 1$, take all hypotheses true with the law of @prop:mltp-simes-worst. For the trial the level $\frac{0.05}{3.3182} = 0.0151$ leaves three results.

## Tests on two sides

Let $X \sim N(\mu, \Sigma)$ as before, but let $H_i$ say that $\mu_i = 0$, with $p_i = 2 \Phi(-\lvert X_i \rvert)$. A large $X_i$ and a very negative one both give a small p-value. So @def:mltp-prds fails in general, even for positive correlations. Benjamini and Yekutieli left this case open [@benjaminiyekutieli2001]. In simulations the rate stayed below $q$, and for about twenty years it was a common conjecture that $q$ is a bound for all $\Sigma$ [@dobriban2026].

In 2026 Edgar Dobriban showed that this conjecture is false. In his example the level is $q = 0.01$, and one common normal factor joins the statistics, which fall into a few groups of equal means and correlations. For all large $m$ the false discovery rate is above $0.0104$. The program of @exr:mltp-factor computes its limit.

Two preprints of the same year measure the excess for small $q$. Lihua Lei considers one common factor [@lei2026]. He constructs examples with two-sided tests whose rate is
$$ \frac{q \sqrt{\ln (1 / q)}}{2 \sqrt{\pi}} + 0.649 \, q + o(q) \qquad (q \to 0) , $$ {#eq:mltp-lei}
and the leading term is the largest possible one for a single common factor. Zijian Wei proves an upper bound of the order $q \ln \frac1q$ for all $\Sigma$, where only the statistics of the true hypotheses must be jointly normal [@wei2026]. He also shows that this order cannot be improved if the other statistics have an arbitrary joint law. If all statistics are jointly normal, with a fixed number of common factors and independent rest terms, the worst rate has the leading term of @eq:mltp-lei.

Lei conjectures that this leading term is right for all correlations. On 27 December 2026 this was open: Wei lists it as open in the version of his preprint of 13 December [@wei2026], and we found no later paper that settles it.

::: check chk:mltp-dependence
1. All $m$ p-values are equal to one uniform variable. Do they satisfy @def:mltp-prds if all hypotheses are true? What is the false discovery rate of @alg:mltp-bh?
2. Which critical numbers does the Benjamini-Yekutieli procedure use for $m = 3$ and $q = 0.05$?
3. Why does the proof of @prop:mltp-gaussian-prds not work for $p_i = 2 \Phi(-\lvert X_i \rvert)$?
:::
