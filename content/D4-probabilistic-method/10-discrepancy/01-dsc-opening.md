---
title: Balancing sets
---

A set system on a finite set $X$ is a list $\mathcal{S} = (S_1, \dots, S_m)$ of subsets of $X$. It is a [[hypergraph|hypergraph]] (@def:fmm-hypergraph) whose edges may repeat or be empty. We call the elements of $X$ points. Mostly $X = [n] = \{1, \dots, n\}$, and then the system is an $m \times n$ matrix of zeros and ones, as in @fig:dsc-opening.

::: definition def:dsc-discrepancy (Discrepancy)
Let $\mathcal{S} = (S_1, \dots, S_m)$ be a set system on a finite nonempty set $X$, with $m \ge 1$. A coloring is a map $\chi \colon X \to \{-1, 1\}$. For a set $S \subseteq X$ let
$$ \chi(S) = \sum_{j \in S} \chi(j) , $$ {#eq:dsc-set-sum}
with $\chi(\emptyset) = 0$. The **discrepancy** of $\chi$ on $\mathcal{S}$ is $\operatorname{disc}(\mathcal{S}, \chi) = \max_i \lvert \chi(S_i) \rvert$, and the discrepancy of $\mathcal{S}$ is
$$ \operatorname{disc}(\mathcal{S}) = \min_{\chi} \operatorname{disc}(\mathcal{S}, \chi) , $$
the minimum over all $2^{\lvert X \rvert}$ colorings.
:::

::: lean def:dsc-discrepancy
:::

The sum $\chi(S)$ is the number of points of $S$ with color $+1$ less the number with color $-1$. So $\chi(S) \equiv \lvert S \rvert \pmod 2$, and a set of odd size has $\lvert \chi(S) \rvert \ge 1$ for every coloring. In D1 the symbol $\chi(G)$ is the chromatic number of a graph. In this chapter $\chi$ is always a coloring by signs, and $\chi(S)$ is the sum @eq:dsc-set-sum.

::: example ex:dsc-intervals (Intervals)
Let $n \ge 1$, and let $\mathcal{S}$ be the system of all intervals $\{a, a + 1, \dots, b\}$ with $1 \le a \le b \le n$. The alternating coloring $\chi(j) = (-1)^{j+1}$ gives each interval the sum 0 or $\pm 1$, since the signs cancel in pairs. Each one-point interval has a sum $\pm 1$. So $\operatorname{disc}(\mathcal{S}) = 1$, although the system has $n(n + 1)/2$ sets.
:::

A set $S$ with all its points of one color has $\lvert \chi(S) \rvert = \lvert S \rvert$. This links discrepancy with the [[property-b|property B]] of Chapter 1 (@def:fmm-property-b).

::: remark rem:dsc-property-b (Small discrepancy gives property B)
If $\operatorname{disc}(\mathcal{S}) < \lvert S_i \rvert$ for each $i$, then a best coloring leaves no set of one color, so the hypergraph has property B. Property B asks much less. For $S_1 = [n]$ and $S_2 = \{1, 2\}$ with $n \ge 2$, the coloring with $\chi(1) = 1$ and $\chi(j) = -1$ for $j \ge 2$ leaves no set of one color, but $\chi(S_1) = 2 - n$.
:::

## A random coloring

Choose each $\chi(j)$ to be $+1$ or $-1$ with probability $1/2$, independently. For a set $S$ the sum $\chi(S)$ has mean 0 and variance $\lvert S \rvert$. Hoeffding's inequality bounds the chance of a large sum, and the union bound handles all the sets at once.

::: theorem thm:dsc-random (A random coloring) {lean="none: Chernoff bounds for `±1` sums in counting form are not in Mathlib"}
Let $\mathcal{S} = (S_1, \dots, S_m)$ be a set system on $[n]$, with $n, m \ge 1$, and let
$$ t = \sqrt{2 n \ln(2m)} . $$ {#eq:dsc-random-bound}
A uniform random coloring $\chi$ has $\lvert \chi(S_i) \rvert \le t$ for every $i$ with positive probability. So $\operatorname{disc}(\mathcal{S}) \le \sqrt{2 n \ln(2m)}$. In particular, $n$ sets on $n$ points have discrepancy at most $\sqrt{2 n \ln(2n)}$.
:::

::: proof
Fix a set $S = S_i$. If $S = \emptyset$, then $\chi(S) = 0$. Otherwise $\chi(S)$ is a sum of $\lvert S \rvert$ independent terms with values in $[-1, 1]$ and mean 0. Let $s > 0$. Hoeffding's inequality (@thm:hoeffding) with $b_j - a_j = 2$ gives
$$ \mathbb{P}(\chi(S) \ge s) \le \exp \left( - \frac{2 s^2}{4 \lvert S \rvert} \right) \le \exp \left( - \frac{s^2}{2n} \right) , $$
and the same bound for $\mathbb{P}(\chi(S) \le -s)$. The sum $\chi(S)$ is an integer. So $\chi(S) > t$ means $\chi(S) \ge s$ with $s = \lfloor t \rfloor + 1 > t$. Here $t > 0$, since $2m \ge 2$. Thus
$$ \mathbb{P} \bigl( \lvert \chi(S) \rvert > t \bigr) \le 2 \exp \left( - \frac{s^2}{2n} \right) < 2 \exp \left( - \frac{t^2}{2n} \right) = 2 e^{-\ln(2m)} = \frac{1}{m} . $$
By the union bound (@thm:union-bound), the probability that some set has $\lvert \chi(S_i) \rvert > t$ is less than $m \cdot (1/m) = 1$. So with positive probability no set does. For $m = n$ the bound is $\sqrt{2 n \ln(2n)}$.
:::

::: pitfall pit:dsc-strict (The union bound needs a strict inequality)
Without the integer step, the proof gives $\mathbb{P}(\lvert \chi(S) \rvert > t) \le 1/m$, and the union bound gives only that the probability of a bad set is at most 1. That proves nothing. The step $s = \lfloor t \rfloor + 1$ makes the inequality strict.
:::

@fig:dsc-random compares the bound with random colorings of random systems. The bound is about twice the mean. A random set of a random system has about $n/2$ points, so its sum has standard deviation about $\sqrt{n/2}$, and the proof uses $\sqrt{n}$.

::: figure fig:dsc-random {fig=d4-dsc-random width=1}
Random systems of $n$ sets on $n$ points for $n = 10, 20, \dots, 200$, with each pair of a set and a point an incidence with probability $1/2$ (seed 1). Each system gets 20 uniform random colorings. The dots show the mean and the least of the 20 values of $\operatorname{disc}(\mathcal{S}, \chi)$, and the curve is the bound $\sqrt{2 n \ln(2n)}$ of @thm:dsc-random. At $n = 200$ the mean is $24.85$, the least value is 17, and the bound is $48.95$. All 400 values lie below the curve.
:::

## The random coloring as a program

The proof gives an algorithm: draw colorings until one meets the bound.

::: algorithm alg:dsc-random (Random coloring)
1. let $t = \sqrt{2 n \ln(2m)}$
2. draw a uniform random coloring $\chi$, and compute $\chi(S_i)$ for each $i$
3. if $\lvert \chi(S_i) \rvert \le t$ for every $i$, return $\chi$; otherwise go to step 2
:::

The loop ends with probability 1. With $\sqrt{2 n \ln(4m)}$ in place of $t$, each draw fails with probability less than $1/2$, so the mean number of draws is less than 2. The function `ColorRandom` in `examples/D4/discrepancy` stops after a given number of draws.

```go file=examples/D4/discrepancy/discrepancy.go region=random
for k := 0; k < tries; k++ {
    x = RandomColoring(s.N, rng)
    if float64(s.Disc(x)) <= bound {
        return x, true
    }
}
```

The test checks that `ColorRandom` meets the bound $32.55$ within 100 draws on 20 random systems of 100 sets on 100 points.

::: check chk:dsc-opening
1. Let $n = 5$ and $S_1 = \{1, 2, 3\}$, $S_2 = \{3, 4, 5\}$, $S_3 = \{1, 5\}$. Find $\operatorname{disc}(\mathcal{S})$.
2. For $n = m = 100$, compute the bound of @thm:dsc-random. Compare it with $n$, the largest possible sum.
3. Why does the proof of @thm:dsc-random use $\lvert S \rvert \le n$, and where would a better bound on $\lvert S \rvert$ help?
:::
