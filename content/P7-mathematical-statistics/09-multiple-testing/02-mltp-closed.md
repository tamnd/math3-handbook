---
title: Closed testing
---

A rule for many tests must work whatever set of hypotheses is true. The closure principle reduces this demand to tests of single hypotheses.

## Hypotheses that may be true together

Let $\mathcal{P}$ be the set of all laws that the data may have. A hypothesis $H_i$ is a subset of $\mathcal{P}$, and it is true if the law $P$ of the data lies in it. Let $H_1, \ldots, H_m$ be $m$ hypotheses. Several of them can be true together. Let $I_0$ be the set of the indices of the true ones and $m_0$ its size. Both depend on $P$, and we do not know them.

For each $i$ let $p_i$ be a [[p-value]], a function of the data with values in $[0, 1]$. We call it *valid* if
$$ P(p_i \le t) \le t \qquad \text{for all } t \in [0, 1] \text{ and all } P \in H_i . $$ {#eq:mltp-valid}
The p-values of P2 are valid, and they are uniform if the hypothesis is one law and the statistic has a continuous distribution function (@thm:hyt-p-uniform). We say "true p-value" for the p-value of a true hypothesis. The other p-values can have any law.

A *rule* chooses from the data a set of hypotheses and rejects them. Let $R$ be the number of the rejected hypotheses and $V$ the number of the true ones among them. The [[family-wise-error-rate|family-wise error rate]] of @def:hyt-fwer is $P(V \ge 1)$. A rule *controls* it at the level $\alpha$ if $P(V \ge 1) \le \alpha$ for every $P \in \mathcal{P}$.

## The closure principle

For a nonempty set $I$ of indices let $H_I = \bigcap_{i \in I} H_i$ be the hypothesis that all $H_i$ with $i \in I$ are true. The other hypotheses may be true or false. For each $I$ take a test $\phi_I$ with values $0$ and $1$ and the level $\alpha$ for $H_I$. So $P(\phi_I = 1) \le \alpha$ for every $P \in H_I$. By the **closed testing principle** these $2^m - 1$ tests together give a rule for the single hypotheses.

::: theorem thm:mltp-closed (Closed testing) {lean="none: Mathlib has no families of tests; the exercise on Lean has the finite case"}
Reject $H_i$ if $\phi_I = 1$ for all sets $I$ that contain $i$. This rule controls the family-wise error rate at the level $\alpha$.
:::

::: proof
Let $P \in \mathcal{P}$, and let $I_0$ be the set of the true hypotheses under $P$. If $I_0$ is empty, no false rejection is possible. Otherwise $P \in H_{I_0}$. Suppose that the rule rejects a true hypothesis $H_i$. Then $i \in I_0$, so $I_0$ is one of the sets that contain $i$, and $\phi_{I_0} = 1$. Hence $P(V \ge 1) \le P(\phi_{I_0} = 1) \le \alpha$.
:::

The proof uses the one test $\phi_{I_0}$. We need all the others because we do not know $I_0$. If no law satisfies $H_I$, the condition on $\phi_I$ is empty, and we may take $\phi_I = 1$.

No other method exists, in the following sense. Let a rule control the family-wise error rate at $\alpha$. Let $\phi_I = 1$ if the rule rejects some $H_i$ with $i \in I$. Then $\phi_I$ has the level $\alpha$ for $H_I$, and the closure of these tests rejects everything that the rule rejects.

## Holm's rule is a closure

Take for $\phi_I$ the test of Bonferroni: reject $H_I$ if the smallest $p_i$ with $i \in I$ is at most $\frac{\alpha}{\lvert I \rvert}$. For valid p-values it has the level $\alpha$, because the chance is at most the sum of the $\lvert I \rvert$ chances $\frac{\alpha}{\lvert I \rvert}$ (@thm:union-bound). The closure looks at $2^m - 1$ sets. [[holm-procedure|Holm's procedure]] (@alg:hyt-holm) gets the same result in $m$ steps.

::: proposition prop:mltp-holm (Holm's rule is the closure of Bonferroni's test) {lean="none: Mathlib has no rules for many tests"}
For all values $p_1, \ldots, p_m$, equal values included, the closure of the tests $\phi_I$ of Bonferroni rejects the same hypotheses as Holm's procedure with the level $\alpha$.
:::

::: proof
Number the hypotheses such that $p_1 \le \cdots \le p_m$, with any order of equal values.

*Holm rejects, so the closure rejects.* Let Holm's procedure reject $H_j$. Then $p_l \le \frac{\alpha}{m - l + 1}$ for all $l \le j$. Let $I$ contain $j$, and let $l$ be the least index in $I$. Then $l \le j$, and $I$ is a subset of $\{l, \ldots, m\}$. So $\lvert I \rvert \le m - l + 1$, and
$$ \min_{i \in I} p_i = p_l \le \frac{\alpha}{m - l + 1} \le \frac{\alpha}{\lvert I \rvert} . $$
Hence $\phi_I = 1$ for each $I$ that contains $j$.

*Holm keeps, so the closure keeps.* If Holm's procedure does not reject $H_j$, it stops at some step $l \le j$ with $p_l > \frac{\alpha}{m - l + 1}$. The set $I = \{l, \ldots, m\}$ contains $j$, has $m - l + 1$ elements, and its smallest p-value is $p_l$. So $\phi_I = 0$, and the closure does not reject $H_j$.
:::

The closure does not depend on the numbering, so Holm's result does not depend on the order of equal values. With @thm:mltp-closed we get a second proof of @prop:hyt-holm.

::: figure fig:mltp-closure {fig=p7-mltp-closure width=1.0}
The closure of Bonferroni's tests for $p_1 = 0.01$, $p_2 = 0.03$, $p_3 = 0.04$ and $\alpha = 0.05$. Each box shows a set $I$ and compares its smallest p-value with $\frac{0.05}{\lvert I \rvert}$. The tests of the tinted boxes reject. The test of the dashed box $\{2, 3\}$ does not.
:::

::: example ex:mltp-closure (Three hypotheses)
In @fig:mltp-closure the closure rejects $H_1$, because all four sets that contain $1$ are rejected. It does not reject $H_2$ or $H_3$, although the tests of $\{2\}$ and $\{3\}$ reject: the set $\{2, 3\}$ stands in the way. Holm's procedure has the same result. It compares $0.01$ with $0.0167$, then $0.03$ with $0.025$, and it stops.
:::

A better test $\phi_I$ gives a better rule. The smallest p-value of $\{2, 3\}$ is a little too large, but *both* p-values are below $0.05$. A test that uses this is the subject of the next section.

::: check chk:mltp-closed
1. For which sets $I$ must $\phi_I$ reject so that the closure of tests for $m = 4$ hypotheses rejects $H_1$? How many are there?
2. The hypotheses are $\theta \le 0$ and $\theta \ge 1$ for one real parameter $\theta$. Which test is allowed for the intersection? What does the closure do?
3. In the first part of the proof of @prop:mltp-holm, where do we use that the p-values are sorted?
:::
