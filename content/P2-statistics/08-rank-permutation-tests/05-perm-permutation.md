---
title: Permutation tests
---

Ranks give tests whose null laws can be tabled once for all data. A permutation test keeps the values themselves and computes the null law from the data at hand. Any statistic can be used, and the level is still exact. This section proves this and then shows that a random sample of the permutations keeps the level exact too.

## The exact test

Let $Z = (Z_1, \dots, Z_N)$ be the data and $T$ a statistic whose large values speak against $H_0$. In the two-sample problem, $Z$ lists the $m$ values of the first group and then the $n$ values of the second, and $T(Z)$ might be $|\bar X - \bar Y|$.

::: definition def:perm-permutation-test (Permutation test)
The permutation [[p-value]] of the data $z$ is the share of the permutations that give $T$ a value at least the observed one:
$$ p(z) = \frac{1}{N!} \, \#\{\pi : T(z \circ \pi) \ge T(z)\} . $$
The **permutation test** at the level $\alpha$ rejects $H_0$ when $p(z) \le \alpha$.
:::

::: lean def:perm-permutation-test
:::

When $T$ depends only on which values fall in each group, each of the $\binom{N}{m}$ splits arises from $m! \, n!$ permutations, and $p(z)$ is a share of the splits. The p-value is the upper tail of the permutation distribution of $T$ (@def:perm-permutation-distribution) at its observed value. The level rests on a counting fact.

::: lemma lem:perm-count (Few values sit in a thin upper tail)
Let $t_1, \dots, t_M$ be real numbers, $q_k = \frac1M \#\{j : t_j \ge t_k\}$, and $\alpha \in (0, 1)$. Then $\#\{k : q_k \le \alpha\} \le \alpha M$.
:::

::: proof
If no $q_k$ is at most $\alpha$, there is nothing to prove. Otherwise, among the $k$ with $q_k \le \alpha$, pick $k^*$ with the smallest $t_k$. Every such $k$ has $t_k \ge t_{k^*}$, so it lies in the set $\{j : t_j \ge t_{k^*}\}$, which has $M q_{k^*} \le \alpha M$ elements.
:::

::: lean lem:perm-count
:::

::: theorem thm:perm-exact-level (Permutation tests have their level)
If $Z$ is exchangeable under $H_0$, then $P_{H_0}(p(Z) \le \alpha) \le \alpha$ for every $\alpha \in (0, 1)$ and every statistic $T$.
:::

::: proof
Let $\Sigma$ be a uniform random permutation, independent of $Z$. For any event $A$, exchangeability gives $P(Z \circ \Sigma \in A) = \frac{1}{N!} \sum_\sigma P(Z \circ \sigma \in A) = P(Z \in A)$, so $Z \circ \Sigma$ has the law of $Z$. Hence
$$ P(p(Z) \le \alpha) = P(p(Z \circ \Sigma) \le \alpha) . $$
Fix a value $z$ of $Z$ and write $t_\sigma = T(z \circ \sigma)$. As $\pi$ runs over all permutations, so does $\sigma \circ \pi$, so $p(z \circ \sigma) = \frac{1}{N!} \#\{\pi : t_\pi \ge t_\sigma\}$. By @lem:perm-count with $M = N!$, at most $\alpha N!$ permutations $\sigma$ have $p(z \circ \sigma) \le \alpha$, and $\Sigma$ hits one of them with probability at most $\alpha$. Averaging over the law of $Z$ gives the claim.
:::

::: lean thm:perm-exact-level
:::

Ties among the $T$ values are allowed, and no model of the data enters the proof. The price is the hypothesis: exchangeability of all $N$ values under $H_0$.

::: example ex:perm-beans (Sara's beans)
Sara grows 8 bean plants and picks 4 at random to get a fertilizer. After three weeks the heights in centimetres are 31, 32, 30, 28 for the treated plants and 24, 22, 25, 29 for the others (the heights are simulated, with seed 7). The difference of the means is $30.25 - 25 = 5.25$. @fig:perm-opening lists all 70 splits of the 8 heights into two groups of 4. Two of them give a difference of 5.25 or more: the observed split, and the split that swaps 28 and 29, which gives 5.75. The one-sided p-value is $\frac{2}{70} = 0.029$, and the two-sided one, with $|\bar x - \bar y|$, is $\frac{4}{70} = 0.057$.
:::

For the bus waits of @ex:perm-bus-rank-sum, $T = |\bar X - \bar Y| = 0.949$. There are $\binom{27}{12} = 17\,383\,860$ splits. A program that counts the splits by the sum of the first group, with a table indexed by the sum in hundredths, finds 1 295 982 splits with $T \ge 0.949$. The exact p-value is 0.075, larger than the 0.041 of the rank-sum test. The difference of means gives weight to the few long waits, and their place in the groups is a matter of chance. Chapter 9 permuted the studentized difference of @ex:boot-two-sample instead and found 0.050, so the choice of the statistic matters, and it must be made before the data are seen.

## The Monte Carlo test

For most data $N!$ is too large to list. Draw $B$ random permutations instead.

::: algorithm alg:perm-monte-carlo (A Monte Carlo permutation test)
1. Compute $t = T(z)$.
2. For $b = 1, \dots, B$, draw a uniform random permutation $\Pi_b$ with a seeded [[pseudorandom-generator|generator]], and compute $T_b = T(z \circ \Pi_b)$.
3. Return $\hat p = \frac{1 + \#\{b : T_b \ge t\}}{1 + B}$.
:::

```go file=examples/P2/rank/perm.go region=monte-carlo
t := stat(x, y)
z := slices.Concat(x, y)
m := len(x)
count := 0
for range B {
    rng.Shuffle(len(z), func(i, j int) { z[i], z[j] = z[j], z[i] })
    if stat(z[:m], z[m:]) >= t {
        count++
    }
}
return float64(1+count) / float64(1+B)
```

The p-value $\hat p$ is a [[monte-carlo-estimator|Monte Carlo estimate]] of $p(z)$, with the standard deviation $\sqrt{p(1-p)/B}$ near $p$ (@thm:monte-carlo-error). The 1 in the numerator and the denominator does more than avoid $\hat p = 0$: it keeps the level exact.

::: proposition prop:perm-monte-carlo-valid (The Monte Carlo p-value is valid)
If $Z$ is exchangeable under $H_0$ and $\Pi_1, \dots, \Pi_B$ are independent uniform permutations, independent of $Z$, then $P_{H_0}(\hat p \le \alpha) \le \alpha$ for every $\alpha \in (0, 1)$ and every $B$.
:::

::: proof
Let $\Sigma$ be another uniform permutation, independent of the rest. The map $(\sigma, \pi_1, \dots, \pi_B) \mapsto (\sigma, \sigma \circ \pi_1, \dots, \sigma \circ \pi_B)$ is a bijection of the $(B+1)$-tuples of permutations. So $\Sigma, \Sigma \circ \Pi_1, \dots, \Sigma \circ \Pi_B$ are independent and uniform. Given $Z$, the values $T(Z \circ \Sigma), T(Z \circ \Sigma \circ \Pi_1), \dots, T(Z \circ \Sigma \circ \Pi_B)$ are then i.i.d., hence exchangeable. As in the proof of @thm:perm-exact-level, $(Z \circ \Sigma, \Pi_1, \dots, \Pi_B)$ has the joint law of $(Z, \Pi_1, \dots, \Pi_B)$. So $T_0 = T(Z), T_1, \dots, T_B$ are exchangeable.

Now $\hat p = \frac{1}{B+1} \#\{k : T_k \ge T_0\}$, with $k$ from 0 to $B$. Write $q_k$ for the same share with $T_k$ in place of $T_0$. By exchangeability $P(q_0 \le \alpha) = P(q_k \le \alpha)$ for each $k$, so
$$ P(\hat p \le \alpha) = \frac{1}{B+1} E \, \#\{k : q_k \le \alpha\} \le \alpha $$
by @lem:perm-count with $M = B + 1$.
:::

::: lean prop:perm-monte-carlo-valid
:::

Chapter 9 proved the same bound for exchangeable replicates with no ties (@prop:boot-test-level). Here ties are allowed, and the replicates come from permutations of the data. For the bus waits, $B = 999$ random splits (numpy generator, seed 80) gave 67 values with $T_b \ge 0.949$ and $\hat p = \frac{68}{1000} = 0.068$. @fig:perm-mc-pvalue shows how $\hat p$ settles near the exact 0.075 as $B$ grows.

::: figure fig:perm-mc-pvalue {fig=p2-perm-mc-pvalue width=0.68}
The Monte Carlo p-value of the bus data against the number $B$ of random splits, on a log scale, from one run of 20 000 splits (seed 80). The band is the exact p-value 0.0746 plus and minus two standard deviations $\sqrt{p(1-p)/B}$.
:::

::: pitfall pit:perm-unequal-spread (Equal means are not exchangeability)
The permutation test of $|\bar X - \bar Y|$ is exact when the two laws are equal under $H_0$. If the question is whether the means are equal and the spreads may differ, the values are not exchangeable under $H_0$. Then the level can be far from $\alpha$, above it when the smaller group has the larger spread. For that question use a test built for unequal spreads. The [[welch-test|Welch test]] of Chapter 6 is one, and the bootstrap test of Chapter 9 is another.
:::

::: check chk:perm-permutation
1. Samples $x = (5, 7)$ and $y = (1, 2)$. List the 6 splits and find the one-sided permutation p-value of $\bar x - \bar y$.
2. With $B = 19$, what is the smallest possible $\hat p$?
3. A Monte Carlo test with $B = 999$ gives $\hat p = 0.04$. Find the standard deviation of $\hat p$ as an estimate of $p(z)$.
:::
