---
title: Tests, intervals and many tests
---

The sleep data gave the 95 percent $t$ interval $[0.70, 2.46]$ in Chapter 5 and the p-value 0.0028 for $\mu = 0$ in @sec:hyt-t-tests. The two results agree: 0 is outside the interval, and the test rejects 0 at the level 0.05. This is no accident. A confidence set is the set of parameter values that a family of tests does not reject.

## Duality

::: theorem thm:hyt-duality (Tests and confidence sets)
1. For each $\theta_0 \in \Theta$, let $A(\theta_0)$ be the acceptance region of a test of the level $\alpha$ of $H_0 : \theta = \theta_0$. Then
$$ C(x) = \{\theta_0 \in \Theta : x \in A(\theta_0)\} $$
is a confidence set with the level $1 - \alpha$.
2. Let $C(X)$ be a confidence set with the level $1 - \alpha$. For each $\theta_0$, the test that rejects $H_0 : \theta = \theta_0$ when $\theta_0 \notin C(X)$ has the level $\alpha$.
:::

::: proof
For part 1, $\theta \in C(x)$ holds exactly when $x \in A(\theta)$. So for every $\theta$,
$$ P_\theta\bigl(\theta \in C(X)\bigr) = P_\theta\bigl(X \in A(\theta)\bigr) \ge 1 - \alpha , $$
since the test of $\theta$ rejects a true $\theta$ with probability at most $\alpha$. This is @def:cint-confidence-set. For part 2, the test rejects a true $\theta_0$ with the probability $P_{\theta_0}(\theta_0 \notin C(X)) \le \alpha$.
:::

::: lean thm:hyt-duality
:::

The proof is two lines, but the theorem links every test of this chapter to an interval and back. @fig:hyt-duality shows it for the variance of a normal sample. In the plane of $(\sigma^2, s^2)$, the test of $\sigma^2 = \sigma_0^2$ with 9 degrees of freedom accepts when
$$ 0.300\, \sigma_0^2 \le s^2 \le 2.114\, \sigma_0^2 , $$
since $\frac{9 s^2}{\sigma_0^2}$ has the law $\chi^2(9)$ under $H_0$, with $\chi^2_{9, 0.975} = 2.700$ and $\chi^2_{9, 0.025} = 19.023$. These regions form a belt. A vertical cut through the belt at $\sigma_0^2$ is the acceptance region of one test. A horizontal cut at the observed $s^2$ is the confidence set. For the sleep differences, $s^2 = 1.513$, and the cut is $[0.716, 5.042]$, the interval of @prop:cint-variance-interval.

::: figure fig:hyt-duality {fig=p2-hyt-duality width=1}
The acceptance belt of the tests of $\sigma^2 = \sigma_0^2$ at the level 0.05 with 9 degrees of freedom, between the lines $s^2 = 0.300\,\sigma_0^2$ and $s^2 = 2.114\,\sigma_0^2$. The vertical segment at $\sigma_0^2 = 2$ is the acceptance region $[0.600, 4.227]$ of one test. The horizontal segment at $s^2 = 1.513$ is the 95 percent confidence interval $[0.716, 5.042]$.
:::

The intervals of Chapter 5 come from tests in this way. The $t$ interval is the set of $\mu_0$ that the two-sided t test accepts. The likelihood interval is the set of $\theta_0$ that the likelihood ratio test of @sec:hyt-likelihood-ratio accepts. The Wilson interval inverts the score test. An interval reports more than a test: it shows every value that the data do not reject, not only one.

## Many tests

A study that tests $m$ hypotheses, each at the level $\alpha$, has a larger chance of some false rejection. With 20 independent tests of true nulls at the level 0.05, the chance of at least one rejection is $1 - 0.95^{20} = 0.64$.

::: definition def:hyt-fwer (Family-wise error rate)
For tests of $m$ null hypotheses $H_1, \ldots, H_m$, the **family-wise error rate** is the chance that at least one true null is rejected. A procedure controls it at the level $\alpha$ when this chance is at most $\alpha$, whatever the set of true nulls.
:::

::: lean def:hyt-fwer
:::

S22 met the Bonferroni correction: test each hypothesis at the level $\frac{\alpha}{m}$. By the union bound (@thm:union-bound), the family-wise error rate is at most $m_0 \cdot \frac\alpha m \le \alpha$, where $m_0$ is the number of true nulls. This is the test form of @prop:cint-bonferroni, and Carlo Emilio Bonferroni proved the inequalities behind it in 1936 [@bonferroni1936]. The correction makes each test much stricter. Sture Holm found in 1979 a procedure with the same guarantee that rejects more [@holm1979].

::: algorithm alg:hyt-holm (Holm's procedure)
Input: p-values $p_1, \ldots, p_m$ and a level $\alpha$. Output: the set of rejected hypotheses.

1. Sort the p-values: $p_{(1)} \le p_{(2)} \le \cdots \le p_{(m)}$, with the hypotheses $H_{(1)}, \ldots, H_{(m)}$.
2. For $j = 1, 2, \ldots, m$: if $p_{(j)} \le \frac{\alpha}{m - j + 1}$, reject $H_{(j)}$; otherwise stop.
3. Return the rejected hypotheses.
:::

The first threshold is the Bonferroni threshold $\frac\alpha m$. Each rejection removes one hypothesis from the count, and the next threshold divides $\alpha$ by the number left. The Go function `Holm` of `examples/P2/hypothesis` carries out the steps.

```go file=examples/P2/hypothesis/hypothesis.go region=holm
m := len(p)
idx := make([]int, m)
for i := range idx {
    idx[i] = i
}
sort.Slice(idx, func(a, b int) bool { return p[idx[a]] < p[idx[b]] })
rej := make([]bool, m)
for k, i := range idx {
    if p[i] > alpha/float64(m-k) {
        break // the first acceptance stops the procedure
    }
    rej[i] = true
}
```

::: proposition prop:hyt-holm (Holm's procedure controls the family-wise error)
Let each $p_i$ satisfy $P(p_i \le u) \le u$ for all $u \in [0, 1]$ when $H_i$ is true. Then Holm's procedure controls the family-wise error rate at the level $\alpha$, for any dependence between the p-values. It rejects every hypothesis that the Bonferroni correction rejects.
:::

::: proof
Let $I_0$ be the set of true nulls, with $m_0 \ge 1$ elements; if $m_0 = 0$ there is no false rejection. Let $E$ be the event that $p_i > \frac{\alpha}{m_0}$ for all $i \in I_0$. By the union bound and the assumption,
$$ P(E^c) \le \sum_{i \in I_0} P\Bigl(p_i \le \frac{\alpha}{m_0}\Bigr) \le m_0 \cdot \frac{\alpha}{m_0} = \alpha . $$
We show that on $E$ the procedure rejects no true null. Let $j$ be the place in the sorted list of the smallest p-value of a true null. The $j - 1$ hypotheses before it are false nulls, so $j - 1 \le m - m_0$, and $\frac{\alpha}{m - j + 1} \le \frac{\alpha}{m_0}$. On $E$, $p_{(j)} > \frac{\alpha}{m_0} \ge \frac{\alpha}{m - j + 1}$, so the procedure stops at step $j$ or before, and no true null is rejected. So the chance of a false rejection is at most $P(E^c) \le \alpha$.

For the second claim, the Bonferroni correction rejects the hypotheses with $p_i \le \frac\alpha m$, which come first in the sorted list. Each threshold $\frac{\alpha}{m - j + 1}$ is at least $\frac{\alpha}{m}$, so Holm's procedure does not stop before it has rejected all of them.
:::

::: lean prop:hyt-holm
:::

The assumption on the $p_i$ holds by @thm:hyt-p-uniform. This is the **Holm procedure**. The proof uses no independence: the union bound holds for any events. A Go test checks the second claim on 2000 sets of random p-values with a fixed seed.

::: example ex:hyt-ten-p-values (Ten p-values)
A study compares ten measures between two groups and finds the sorted p-values
$$ 0.001, \; 0.004, \; 0.006, \; 0.009, \; 0.020, \; 0.041, \; 0.12, \; 0.27, \; 0.48, \; 0.81 . $$
At the level 0.05, six of them are below 0.05. The Bonferroni threshold is 0.005, and it rejects two. Holm's thresholds are $\frac{0.05}{10} = 0.005$, $\frac{0.05}{9} = 0.00556$, $\frac{0.05}{8} = 0.00625$ and $\frac{0.05}{7} = 0.00714$. The first three p-values pass, and 0.009 fails, so Holm rejects three (@fig:hyt-multiple).
:::

::: figure fig:hyt-multiple {fig=p2-hyt-multiple width=1}
The ten sorted p-values of @ex:hyt-ten-p-values on a logarithmic scale, with the Bonferroni threshold 0.005 (dashed) and Holm's rising thresholds $\frac{0.05}{10 - j + 1}$ (staircase). Bonferroni rejects the first two, Holm the first three; the fourth p-value, 0.009, lies above the staircase and stops the procedure.
:::

::: pitfall pit:hyt-significant-not-important (Significant is not important)
With $n = 10{,}000$ values and $\sigma = 1$, a mean of 0.03 gives $z = \sqrt{10000} \cdot 0.03 = 3$ and the p-value 0.0027. The effect is real but may be too small to matter. S22, Chapter 11, warned against reading "significant" as "large". Report the estimate and its confidence interval, here $0.03 \pm 0.0196$, and let the reader judge the size.
:::

::: check chk:hyt-duality
1. A 95 percent confidence interval for a mean is $[2.1, 3.4]$. Which values of $\mu_0$ does the matching two-sided test reject at the level 0.05?
2. Apply Holm's procedure at the level 0.05 to the p-values 0.010, 0.013, 0.020 and 0.400.
3. Why does the proof of @prop:hyt-holm not need the p-values to be independent?
:::
