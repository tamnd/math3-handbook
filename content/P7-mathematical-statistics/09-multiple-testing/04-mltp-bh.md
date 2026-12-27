---
title: The false discovery rate
---

In a large study a few false results among many true ones do little harm. The rate of this section measures the mean share of false results, and a step-up procedure controls it.

## The share of false results

::: definition def:mltp-fdr (False discovery rate)
Let a rule reject $R$ hypotheses, and let $V$ of them be true. The **false discovery proportion** is
$$ \frac{V}{\max(R, 1)} . $$ {#eq:mltp-fdp}
It is $0$ if nothing is rejected. Its mean is the **false discovery rate** of the rule.
:::

The proportion is a random variable that nobody sees, because $V$ is unknown. The rate is a number that depends on $P$. The proportion is at most $\mathbf{1}\{V \ge 1\}$, so the false discovery rate is at most the family-wise error rate. If all hypotheses are true, the two rates are equal (@exr:mltp-all-true).

## The rule of Benjamini and Hochberg

::: algorithm alg:mltp-bh (Benjamini-Hochberg)
Input: p-values $p_1, \ldots, p_m$ and a level $0 < q \le 1$. Output: the set of the rejected hypotheses.

1. Sort the p-values: $p_{(1)} \le \cdots \le p_{(m)}$.
2. Find the largest $k$ with $p_{(k)} \le \frac{q k}{m}$. If there is none, reject nothing.
3. Reject the hypotheses of the $k$ smallest p-values.
:::

The **Benjamini-Hochberg procedure** is the step-up procedure with $c_k = \frac{q k}{m}$, the numbers in the test of Simes. So it rejects at least one hypothesis exactly when the test of Simes with the level $q$ rejects. By @eq:mltp-cut it rejects the hypotheses with $p_i \le \frac{q R}{m}$.

::: figure fig:mltp-fifteen {fig=p7-mltp-fifteen width=0.8}
The nine smallest of the fifteen p-values of @eq:mltp-fifteen against their rank $k$. The solid line is $\frac{0.05 k}{15}$, the numbers of Benjamini and Hochberg. The dashed curve is $\frac{0.05}{16 - k}$, the numbers of Holm and Hochberg. The gray horizontal line is Bonferroni's $\frac{0.05}{15}$. The fourth point is below the solid line only.
:::

For the fifteen p-values and $q = 0.05$ the fourth critical number is $0.0133$, and $0.0095$ is below it. The next five critical numbers are $0.0167$, $0.0200$, $0.0233$, $0.0267$ and $0.0300$, and the p-values $0.0201$, $0.0278$, $0.0298$, $0.0344$ and $0.0459$ are all above them. So the rule keeps four results.

::: theorem thm:mltp-bh (Benjamini and Hochberg) {lean="none: Mathlib has no rules for many tests"}
Let the $m_0$ true p-values be independent of each other, and let the vector of the true ones be independent of the vector of the others. Let $0 < q \le 1$.

1. If the true p-values are uniform on $[0, 1]$, then the false discovery rate of @alg:mltp-bh is equal to $\frac{q \, m_0}{m}$.
2. If they satisfy only $P(p_i \le t) \le t$ for all $t \in [0, 1]$, then it is at most $\frac{q \, m_0}{m}$.
:::

The other p-values may have any joint law. So the rate is at most $q$, whatever hypotheses are true and however large the effects are. The value $\frac{q m_0}{m}$ does not depend on the effects at all.

::: proof
Let $i \in I_0$, and let $R_i$ be the number of rejections if we replace $p_i$ by $0$ and leave the others. Then $R_i \ge 1$, and $R_i$ is a function of the other p-values. We claim that
$$ H_i \text{ is rejected} \iff p_i \le \frac{q R_i}{m} , \qquad \text{and then } R = R_i . $$ {#eq:mltp-leave-one}

Let $H_i$ be rejected. The change to $0$ can only increase $R$, so $R \le R_i$ and $p_i \le \frac{q R}{m} \le \frac{q R_i}{m}$. Now let $p_i \le \frac{q R_i}{m}$. With $p_i$ replaced by $0$ there are $R_i$ p-values that are at most $\frac{q R_i}{m}$. With the true value of $p_i$ there are still $R_i$ of them. So $R \ge R_i$, hence $R = R_i$, and $H_i$ is rejected. This proves the claim.

By the claim the false discovery proportion is
$$ \frac{V}{\max(R, 1)} = \sum_{i \in I_0} \frac{1}{R_i} \, \mathbf{1} \Big\{ p_i \le \frac{q R_i}{m} \Big\} . $$ {#eq:mltp-fdp-sum}
The variable $p_i$ is independent of $R_i$, and $\frac{q R_i}{m} \le 1$. So for uniform $p_i$ the mean of one term, given $R_i$, is $\frac{1}{R_i} \cdot \frac{q R_i}{m} = \frac{q}{m}$. In part 2 it is at most $\frac{q}{m}$. The sum over the $m_0$ terms gives the theorem.
:::

## A second proof, with a martingale

For a cut $t$ let $R(t)$ be the number of p-values that are at most $t$, and $V(t)$ the number of true ones among them. For uniform p-values we expect $m_0 t \le m t$ false ones. So
$$ \frac{m t}{\max(R(t), 1)} $$ {#eq:mltp-estimated-rate}
is a cautious estimate of the share of false results at the cut $t$. The rule rejects all p-values up to $T = \frac{q}{m} \max(R, 1)$, and there the estimate is equal to $q$ if $R \ge 1$. For larger $t$ it is above $q$ (@fig:mltp-process).

::: figure fig:mltp-process {fig=p7-mltp-process width=1.0 panels=2}
One simulated study with $100$ tests on one side, $80$ true hypotheses and $20$ effects of three standard errors, for $q = 0.1$. Panel (a) shows the number $R(t)$ of rejections (upper steps) and the number $V(t)$ of false ones (lower steps). The dashed line marks the cut $T = 0.022$ with $R = 22$ and $V = 2$. Panel (b) shows the estimated rate @eq:mltp-estimated-rate (saw-toothed), the true share of false results (black) and the level $q$ (dashed).
:::

::: proof
We prove part 1 of @thm:mltp-bh again. Let $u_0 = 1$ and $u_n = \frac{q (m + 1 - n)}{m}$ for $1 \le n \le m$, so the cut runs down through the critical numbers. Let $\mathcal{F}_n$ be the σ-algebra generated by all $p_i$ with $i \notin I_0$ and all $\max(p_i, u_n)$ with $i \in I_0$. It increases with $n$, and it knows $R(u_n)$ and $V(u_n)$.

Let $M_n = \frac{V(u_n)}{u_n}$. Given $\mathcal{F}_n$, a true p-value that is at most $u_n$ is uniform on $[0, u_n]$, so it is at most $u_{n+1}$ with the chance $\frac{u_{n+1}}{u_n}$. Hence
$$ E[V(u_{n+1}) \mid \mathcal{F}_n] = \frac{u_{n+1}}{u_n} \, V(u_n) , \qquad E[M_{n+1} \mid \mathcal{F}_n] = M_n . $$
So $(M_n)$ is a martingale. Let $\tau$ be the first $n \ge 1$ with $R(u_n) \ge m + 1 - n$, and $\tau = m$ if there is none. This is a stopping time with $\tau \le m$.

If $R \ge 1$, then $\tau = m + 1 - R$ and $u_\tau = \frac{q R}{m}$, by the definition of the step-up procedure. So $V = V(u_\tau)$ and
$$ \frac{V}{\max(R, 1)} = \frac{q}{m} \cdot \frac{V(u_\tau)}{u_\tau} = \frac{q}{m} \, M_\tau . $$
If $R = 0$, no p-value is at most $u_m = \frac{q}{m}$, and both sides are $0$. By @thm:mart-optional-stopping, part 1, $E M_\tau = E M_0 = m_0$.
:::

The decision to stop at a cut uses only what happens at this cut and above it. A fair game that stops by such a rule is still fair.

## What the rate does not say

::: pitfall pit:mltp-one-result (The level is not a statement about one result)
The rate is a mean over all results and over all repetitions of the study. For the one result with the largest p-value on the list, the chance of an error can be far above $q$. In the example of @ex:mltp-two-groups the rate is $0.1$, and for a result at the edge the chance is $0.354$.
:::

::: example ex:mltp-subset (A chosen part of the list)
Let $m = 20$ and $q = 0.05$. Ten hypotheses are false, and their p-values are always $0$. The ten others are true, with independent uniform p-values. By @thm:mltp-bh the false discovery rate is $0.05 \cdot \frac{10}{20} = 0.025$. A reader looks only at the ten true hypotheses, perhaps the ten genes that interest him. In this part every result is false. The rule always rejects at least ten hypotheses. So a true one is rejected if its p-value is below $\frac{0.05 \cdot 11}{20} = 0.0275$. The chance that this happens at least once is $1 - 0.9725^{10} = 0.243$ or more. The bound for the full list says nothing about a part of it.
:::

::: check chk:mltp-bh
1. Apply @alg:mltp-bh with $q = 0.05$ to $0.01$, $0.03$, $0.04$. Compare with Holm's procedure.
2. A study rejects $40$ hypotheses with $q = 0.1$. A reader says: "At most four of them are false." What is wrong?
3. In the first proof, where do we use that $p_i$ is independent of the other p-values?
:::
