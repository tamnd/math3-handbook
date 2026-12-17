---
title: Uniform integrability
---

The last section measured the mass above a level $K$. For one integrable variable this mass tends to $0$ as $K$ grows. For a family we ask that it tends to $0$ at one rate for all members. A simulation computes the tail means and shows the three possible outcomes.

::: example ex:pexp-ui-three-families (Tail means of three families)
Take three families indexed by $n \ge 1$: the spikes $n \, \mathbf{1}\{U < 1/n\}$, the smaller spikes $\sqrt{n} \, \mathbf{1}\{U < 1/n\}$, and the Pareto variables with $\mathbb{P}(X_n > x) = x^{-a}$ for $x \ge 1$, where $a = 1 + 1/n$. For $n = 1, 2, 4, \ldots, 1024$ the program draws $200\,000$ values of $X_n$ with the seeds $10$, $11$ and $12$, and it takes the largest tail mean $\mathbb{E}[|X_n| \mathbf{1}\{|X_n| > K\}]$ over $n$. The exact values are in brackets.

| $K$ | spikes | smaller spikes | Pareto |
| --- | --- | --- | --- |
| $1$ | $1.019$ ($1$) | $0.706$ ($0.707$) | $16.210$ ($1025.0$) |
| $4$ | $1.019$ ($1$) | $0.176$ ($0.177$) | $14.819$ ($1023.6$) |
| $16$ | $1.019$ ($1$) | $0.045$ ($0.044$) | $13.443$ ($1022.2$) |
| $64$ | $1.019$ ($1$) | $0.000$ ($0$) | $12.072$ ($1020.8$) |

For the spikes the tail mean of $X_n$ is $1$ as soon as $n > K$, so the largest one stays at $1$. For the smaller spikes it is $1/\sqrt{n}$ as soon as $\sqrt{n} > K$, and the largest one falls like $1/K$. The Pareto variable has the mean $a/(a - 1) = n + 1$, and its tail mean at $K \ge 1$ is $(n + 1) K^{-1/n}$, which is near $1025$ for $n = 1024$. The simulation sees only a small part of it, as @pit:pexp-ui-simulation explains.
:::

## The definition and a test

A family $(X_i)_{i \in I}$ of random variables is uniformly integrable when
$$ \lim_{K \to \infty} \, \sup_{i \in I} \, \mathbb{E}\big[|X_i| \mathbf{1}\{|X_i| > K\}\big] = 0 . $$ {#eq:pexp-ui}
This is the definition of N6 (@def:mct-uniformly-integrable) on a probability space. The first family of @ex:pexp-ui-three-families is not uniformly integrable, the second one is, and the third one is not. @fig:pexp-ui draws the largest tail mean against $K$.

::: figure fig:pexp-ui {fig=p3-pexp-ui width=0.8}
The largest tail mean $\sup_n \mathbb{E}[|X_n| \mathbf{1}\{|X_n| > K\}]$ against the level $K$. For the spikes $n \, \mathbf{1}\{U < 1/n\}$ it stays at $1$. For the smaller spikes $\sqrt{n} \, \mathbf{1}\{U < 1/n\}$ it falls like $1/K$. For one exponential variable it is $(K + 1) e^{-K}$. The dots are the simulated values of @ex:pexp-ui-three-families.
:::

::: algorithm alg:pexp-ui-tail (The empirical tail mean)
Input: a sample $x_1, \ldots, x_m$ of a random variable $X$ and a level $K \ge 0$.

1. Put $s = 0$.
2. For each $j$ from $1$ to $m$: if $|x_j| > K$, add $|x_j|$ to $s$.
3. Return $s / m$, the estimate of $\mathbb{E}[|X| \mathbf{1}\{|X| > K\}]$.

To test a family, run it for each member and each level, and take the largest value over the members.
:::

```go file=examples/P3/integrability/integrability.go region=uitail
s := 0.0
for _, x := range xs {
    if a := math.Abs(x); a > k {
        s += a
    }
}
return s / float64(len(xs))
```

The package computes all the levels in one pass over the sorted absolute values, with the sums of the largest values. This gives the same numbers as the algorithm.

::: pitfall pit:pexp-ui-simulation (A simulation cannot see a heavy tail)
The Pareto variable with $n = 1024$ has the mean $1025$, but half of this mean comes from the values above $2^{1024}$, about $10^{308}$, which have the probability $2^{-1025}$. No sample of a practical size contains such a value, so the sample mean is far too small. The empirical tail mean is a good test for a family that the theory has already made plausible, and it is no proof. A result of uniform integrability comes from a bound, as in the propositions below.
:::

## Two equivalent forms

The definition @eq:pexp-ui uses the large values of each $X_i$. An equivalent form uses small events instead, and it is often easier to check.

::: proposition prop:pexp-ui-forms (Two forms of uniform integrability)
A family $(X_i)_{i \in I}$ is uniformly integrable if and only if both of these hold:

1. it is bounded in $L^1$: $\sup_i \mathbb{E}|X_i| < \infty$;
2. it is uniformly absolutely continuous: for each $\varepsilon > 0$ there is $\delta > 0$ such that $\mathbb{P}(A) < \delta$ implies $\mathbb{E}\big[|X_i| \mathbf{1}_A\big] < \varepsilon$ for each $i$.
:::

::: proof
Suppose that the family is uniformly integrable. For each event $A$, each $i$ and each $K$,
$$ \mathbb{E}\big[|X_i| \mathbf{1}_A\big] \le K \, \mathbb{P}(A) + \mathbb{E}\big[|X_i| \mathbf{1}\{|X_i| > K\}\big] . $$
With $A = \Omega$ and a $K$ where the supremum of the tail means is at most $1$, this gives part 1. For part 2, choose $K$ with all tail means below $\varepsilon / 2$, and put $\delta = \varepsilon / (2K)$.

Conversely, suppose 1 and 2, and let $C = \sup_i \mathbb{E}|X_i|$. Fix $\varepsilon > 0$ and take $\delta$ from part 2. By Markov's inequality, $\mathbb{P}(|X_i| > K) \le C / K < \delta$ for each $i$ when $K > C / \delta$. Part 2 with $A = \{|X_i| > K\}$ then gives a tail mean below $\varepsilon$ for each $i$.
:::

Part 1 is not enough without part 2: the spikes have $\mathbb{E}|X_n| = 1$ for each $n$. Part 2 fails for them, since $A = \{U < 1/n\}$ has the probability $1/n$ and $\mathbb{E}[X_n \mathbf{1}_A] = 1$.

## Sufficient conditions

Three simple conditions give uniform integrability. The first two explain why the smaller spikes passed the test and the spikes failed.

::: proposition prop:pexp-bounded-lp-ui (Sufficient conditions for uniform integrability)
1. A finite family of integrable random variables is uniformly integrable.
2. If $|X_i| \le Y$ for each $i$ and $\mathbb{E}[Y] < \infty$, then $(X_i)$ is uniformly integrable.
3. If $\sup_i \mathbb{E}|X_i|^p < \infty$ for some $p > 1$, then $(X_i)$ is uniformly integrable.
:::

::: proof
For one integrable $Y$, $Y \mathbf{1}\{Y > K\} \to 0$ almost surely as $K \to \infty$ and it is dominated by $Y$, so $\mathbb{E}[Y \mathbf{1}\{Y > K\}] \to 0$ by dominated convergence. This gives part 1, by a maximum over the finite family. For part 2, $|X_i| \mathbf{1}\{|X_i| > K\} \le Y \mathbf{1}\{Y > K\}$, so each tail mean is at most the tail mean of $Y$. For part 3, on the event $\{|X_i| > K\}$ we have $|X_i| \le |X_i|^p / K^{p - 1}$, so
$$ \mathbb{E}\big[|X_i| \mathbf{1}\{|X_i| > K\}\big] \le \frac{\sup_j \mathbb{E}|X_j|^p}{K^{p - 1}} \to 0 . $$
:::

The smaller spikes have $\mathbb{E}[X_n^2] = n \cdot \frac1n = 1$, so part 3 applies with $p = 2$, and the bound is $1/K$, the rate in @fig:pexp-ui. The spikes are bounded in $L^1$ only, and $p = 1$ is not enough.

## The criterion of de la Vallée-Poussin

Part 3 replaces $|x|^p$ with a function that grows faster than $|x|$. Each such function works, and some such function always exists for a uniformly integrable family. This is the **de la Vallée-Poussin criterion**.

::: theorem thm:pexp-vallee-poussin (The de la Vallée-Poussin criterion)
A family $(X_i)_{i \in I}$ is uniformly integrable if and only if there is a function $G : [0, \infty) \to [0, \infty)$ with $G(x)/x \to \infty$ as $x \to \infty$ and
$$ \sup_{i \in I} \mathbb{E}\big[G(|X_i|)\big] < \infty . $$
The function $G$ can be chosen convex and nondecreasing.
:::

::: proof
We prove the "if" part. The "only if" part, with a convex $G$, is @exr:pexp-vallee-poussin-converse. Let $C = \sup_i \mathbb{E}[G(|X_i|)]$ and fix $M > 0$. Choose $K$ with $G(x) \ge M x$ for each $x > K$. On the event $\{|X_i| > K\}$, $|X_i| \le G(|X_i|)/M$, so
$$ \mathbb{E}\big[|X_i| \mathbf{1}\{|X_i| > K\}\big] \le \frac{\mathbb{E}[G(|X_i|)]}{M} \le \frac{C}{M} $$
for each $i$. As $M$ is arbitrary, the tail means tend to $0$ uniformly.
:::

@fig:pexp-vallee-poussin shows the test for the two families of spikes. For $G(x) = x \log(1 + x)$ the spikes $n \, \mathbf{1}\{U < 1/n\}$ give $\mathbb{E}[G(X_n)] = \log(1 + n)$, which is not bounded. The criterion says more: no function $G$ with $G(x)/x \to \infty$ has bounded means on this family. The smaller spikes pass with $G(x) = x^2$.

::: figure fig:pexp-vallee-poussin {fig=p3-pexp-vallee-poussin width=1.0 panels=2}
The criterion of de la Vallée-Poussin. (a) Two test functions $G(x) = x \log(1 + x)$ and $G(x) = x^2$ above the line $y = x$, with $G(x)/x \to \infty$. (b) The means $\mathbb{E}[G(X_n)]$ against $n$: $\log(1 + n)$ for the spikes $n \, \mathbf{1}\{U < 1/n\}$ with $G(x) = x \log(1 + x)$, which grows, and $1$ for the smaller spikes $\sqrt{n} \, \mathbf{1}\{U < 1/n\}$ with $G(x) = x^2$.
:::

The criterion shows that uniform integrability is a little more than a bound on the mean, and a little less than a bound on a higher moment. A family with $\sup_n \mathbb{E}[|X_n| \log(1 + |X_n|)] < \infty$ is uniformly integrable, and it can still have $\sup_n \mathbb{E}|X_n|^p = \infty$ for each $p > 1$.

::: check chk:pexp-ui
1. Is the family $X_n = \log(n) \, \mathbf{1}\{U < 1/n\}$, $n \ge 2$, uniformly integrable? Which proposition do you use?
2. Let $X_n$ be normal with mean $0$ and variance $\sigma_n^2 \le 4$. Show that $(X_n)$ is uniformly integrable.
3. Find $\delta$ in part 2 of @prop:pexp-ui-forms for one variable $X$ with $|X| \le 3$.
:::
