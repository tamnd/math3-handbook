---
title: Closed testing
---

A rule for many tests must work whatever set of hypotheses is true. The closure principle reduces this demand to one test for each intersection of hypotheses.

## Hypotheses that may be true together

Let $\mathcal{P}$ be the set of all laws that the data may have. The hypotheses $H_1, \ldots, H_m$ are subsets of $\mathcal{P}$, and $H_i$ is true if the law $P$ of the data lies in it. Several can be true together. Let $I_0$ be the set of the indices of the true ones and $m_0$ its size. Both depend on $P$, and we do not know them.

For each $i$ let $p_i$ be a [[p-value]] with values in $[0, 1]$. It is *valid* if $P(p_i \le t) \le t$ for all $t \in [0, 1]$ and all $P \in H_i$. The p-values of P2 are valid (@thm:hyt-p-uniform). We say "true p-value" for the p-value of a true hypothesis. The other p-values can have any law.

A *rule* chooses from the data a set of hypotheses and rejects them. Let $R$ be the number of the rejected hypotheses and $V$ the number of the true ones among them. The [[family-wise-error-rate|family-wise error rate]] of @def:hyt-fwer is $P(V \ge 1)$. A rule *controls* it at the level $\alpha$ if $P(V \ge 1) \le \alpha$ for every $P \in \mathcal{P}$.

## The closure principle

For a nonempty set $I$ of indices let $H_I = \bigcap_{i \in I} H_i$. This hypothesis says that all $H_i$ with $i \in I$ are true; the others may be true or false. For each $I$ take a test $\phi_I$ with values $0$ and $1$ and the level $\alpha$, so $P(\phi_I = 1) \le \alpha$ for every $P \in H_I$. By the **closed testing principle** these $2^m - 1$ tests give a rule for the single hypotheses [@marcus1976].

::: theorem thm:mltp-closed (Closed testing) {lean="none: a finite case is an exercise"}
Reject $H_i$ if $\phi_I = 1$ for all sets $I$ that contain $i$. This rule controls the family-wise error rate at the level $\alpha$.
:::

::: proof
If $I_0$ is empty, no false rejection is possible. Otherwise $P \in H_{I_0}$. Suppose that the rule rejects a true hypothesis $H_i$. Then $i \in I_0$, so $I_0$ is one of the sets that contain $i$, and $\phi_{I_0} = 1$. Hence $P(V \ge 1) \le P(\phi_{I_0} = 1) \le \alpha$.
:::

The proof uses only $\phi_{I_0}$. We need all the other tests because we do not know $I_0$. If no law satisfies $H_I$, the condition on $\phi_I$ is empty, and we may take $\phi_I = 1$.

Every rule that controls the family-wise error rate is contained in a closure. Let $\phi_I = 1$ if the rule rejects some $H_i$ with $i \in I$. Then $\phi_I$ has the level $\alpha$, and the closure of these tests rejects everything that the rule rejects.

## Holm's rule is a closure

Take for $\phi_I$ the test of Bonferroni: reject $H_I$ if the smallest $p_i$ with $i \in I$ is at most $\frac{\alpha}{\lvert I \rvert}$. For valid p-values it has the level $\alpha$ (@thm:union-bound). The closure looks at $2^m - 1$ sets, but [[holm-procedure|Holm's procedure]] (@alg:hyt-holm) gets the same result in $m$ steps.

::: proposition prop:mltp-holm (Holm's rule is the closure of Bonferroni's test) {lean="none: not in Mathlib"}
For all values $p_1, \ldots, p_m$, equal values included, the closure of the tests $\phi_I$ of Bonferroni rejects the same hypotheses as Holm's procedure with the level $\alpha$.
:::

::: proof
Number the hypotheses such that $p_1 \le \cdots \le p_m$, with any order of equal values.

*Holm rejects, so the closure rejects.* Let Holm's procedure reject $H_j$. Then $p_l \le \frac{\alpha}{m - l + 1}$ for all $l \le j$. Let $I$ contain $j$, and let $l$ be the least index in $I$. Then $l \le j$, and $I$ is a subset of $\{l, \ldots, m\}$. So $\lvert I \rvert \le m - l + 1$, and
$$ \min_{i \in I} p_i = p_l \le \frac{\alpha}{m - l + 1} \le \frac{\alpha}{\lvert I \rvert} . $$
Hence $\phi_I = 1$ for each $I$ that contains $j$.

*Holm keeps, so the closure keeps.* If Holm's procedure does not reject $H_j$, it stops at some step $l \le j$ with $p_l > \frac{\alpha}{m - l + 1}$. The set $I = \{l, \ldots, m\}$ contains $j$, has $m - l + 1$ elements, and its smallest p-value is $p_l$. So $\phi_I = 0$, and the closure does not reject $H_j$.
:::

With @thm:mltp-closed this proves again that Holm's procedure controls the family-wise error rate (@prop:hyt-holm).

::: example ex:mltp-closure (Three hypotheses)
In @fig:mltp-closure the closure rejects $H_1$, because the tests of all four sets that contain $1$ reject. It does not reject $H_2$ or $H_3$, because the test of $\{2, 3\}$ does not. Holm's procedure compares $0.01$ with $0.0167$, then $0.03$ with $0.025$, and it stops.
:::

::: figure fig:mltp-closure {fig=p7-mltp-closure width=1.0}
The closure of Bonferroni's tests for $p_1 = 0.01$, $p_2 = 0.03$, $p_3 = 0.04$ and $\alpha = 0.05$. Each box compares the smallest p-value of a set $I$ with $\frac{0.05}{\lvert I \rvert}$. All tests reject (tinted) but the one of the dashed box $\{2, 3\}$.
:::

A better test $\phi_I$ gives a better rule. In $\{2, 3\}$ the smallest p-value is a little too large, but *both* are below $0.05$. The test of the next section uses this.

::: check chk:mltp-closed
1. For $m = 4$, how many tests must reject so that the closure rejects $H_1$?
2. The hypotheses are $\theta \le 0$ and $\theta \ge 1$ for one real $\theta$. Which test may we take for the intersection? What does the closure do?
3. In the first part of the proof of @prop:mltp-holm, where do we use that the p-values are sorted?
:::
