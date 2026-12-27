---
title: The rules by machine
---

Adjusted p-values contain the results of a rule for all levels.

## Adjusted p-values

The *adjusted p-value* of a hypothesis under a rule is the smallest level at which the rule rejects it, or $1$ if there is none below $1$. The step-up rules of this chapter compare $w_k \, p_{(k)}$ with the level, where the factor $w_k$ does not increase in $k$. It is $m$ for Bonferroni, $m - k + 1$ for Hochberg and $\frac mk$ for Benjamini and Hochberg. For Benjamini and Yekutieli it is $\frac{m s_m}{k}$, and for Storey $\frac{\hat\pi m}{k}$.

::: algorithm alg:mltp-adjusted (Adjusted p-values of a step-up rule)
Input: p-values $p_1, \ldots, p_m$ and factors $w_1 \ge \cdots \ge w_m$. Output: the adjusted p-values.

1. Sort the p-values and set $a = 1$.
2. For $k = m, m - 1, \ldots, 1$ replace $a$ by $\min(a, \, w_k \, p_{(k)})$ and give this value to the hypothesis of $p_{(k)}$.
:::

The rule rejects the $k$-th hypothesis exactly when $w_j \, p_{(j)}$ is at most the level for some $j \ge k$, and $a$ is the minimum of these products and $1$. For Holm's procedure the direction changes: the adjusted value is the minimum of $1$ and the largest of $(m - j + 1) \, p_{(j)}$ with $j \le k$.

```go file=examples/P7/manytests/manytests.go region=adjusted
// Adjusted returns the adjusted p-values of the step-up rule that compares
// factor(k) times the k-th smallest p-value with the level.
func Adjusted(p []float64, factor func(k int) float64) []float64 {
    idx, least := Order(p), 1.0
    adj := make([]float64, len(p))
    for k := len(p); k > 0; k-- {
        i := idx[k-1]
        least = math.Min(least, factor(k)*p[i])
        adj[i] = least
    }
    return adj
}
```

Here are adjusted values for five of the fifteen p-values of @eq:mltp-fifteen, with $\lambda = \frac12$:

| p-value | Holm | Hochberg | Benjamini-Hochberg | Benjamini-Yekutieli | Storey |
| --- | --- | --- | --- | --- | --- |
| 0.0001 | 0.0015 | 0.0015 | 0.0015 | 0.0050 | 0.0010 |
| 0.0095 | 0.1140 | 0.1140 | 0.0356 | 0.1182 | 0.0238 |
| 0.0278 | 0.2780 | 0.2682 | 0.0639 | 0.2119 | 0.0426 |
| 0.0298 | 0.2780 | 0.2682 | 0.0639 | 0.2119 | 0.0426 |
| 0.0459 | 0.3213 | 0.3213 | 0.0765 | 0.2538 | 0.0510 |

With $q = 0.05$ the five rules give $3$, $3$, $4$, $3$ and $8$ results. An adjusted value is a level for a list, not the chance that this hypothesis is true.

## A comparison

We simulate $10{,}000$ studies with $100$ normal tests on one side, $80$ true hypotheses and $20$ effects of three standard errors, for the level $0.05$ and $\lambda = \frac12$. The statistics are independent, or every pair has the correlation $\rho = 0.5$. The table shows the chance $P(V \ge 1)$, the false discovery rate and the mean share of the effects that are found.

| Rule | $V \ge 1$, $\rho = 0$ | rate | found | $V \ge 1$, $\rho = 0.5$ | rate | found |
| --- | --- | --- | --- | --- | --- | --- |
| Bonferroni | 0.041 | 0.005 | 0.387 | 0.023 | 0.002 | 0.386 |
| Hochberg | 0.044 | 0.006 | 0.396 | 0.027 | 0.002 | 0.395 |
| Benjamini-Hochberg | 0.452 | 0.039 | 0.716 | 0.209 | 0.034 | 0.677 |
| Benjamini-Yekutieli | 0.077 | 0.008 | 0.455 | 0.061 | 0.007 | 0.443 |
| Storey | 0.536 | 0.049 | 0.748 | 0.314 | 0.121 | 0.677 |

The standard error is at most $0.0025$ for each rate and at most $0.005$ for each other number. For independent statistics the rate of Benjamini and Hochberg agrees with $\frac{q m_0}{m} = 0.04$, and their rule finds almost twice as many effects as Bonferroni's. For $\rho = 0.5$ the condition of @prop:mltp-gaussian-prds holds, and only Storey's procedure loses its bound (@pit:mltp-storey).

## Before the program runs

- Decide on the family, the rule and the level before you see the p-values. None of the theorems covers a rule that you choose afterward.
- Report $m$ and all p-values, not only the results.
- In a [[permutation-test|permutation test]] permute the groups for all tests together, so that the dependence of the tests is kept.

::: check chk:mltp-computing
1. Compute the adjusted p-values of @alg:mltp-bh for $0.01$, $0.03$, $0.04$.
2. Two hypotheses in the table have the same adjusted value $0.0639$, but different p-values. How does this happen?
3. Why does the simulated chance $P(V \ge 1)$ of Benjamini-Hochberg not contradict @thm:mltp-bh?
:::
