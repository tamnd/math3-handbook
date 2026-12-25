---
title: Monotone properties and thresholds
---

A graph that contains a triangle still contains it after you add an edge, and a connected graph stays connected. For such properties $\mathbb{P}_p(Q)$ grows with $p$, and it goes from near 0 to near 1 around one value of $p$.

::: definition def:gnp-monotone (Monotone graph property)
Let $Q$ be a property of graphs on $[n]$ that is closed under isomorphism: if $G \in Q$ and $G'$ is $G$ with its vertices renamed, then $G' \in Q$.

1. $Q$ is *increasing* if $G \in Q$ and $G \subseteq G'$ give $G' \in Q$, for all graphs $G, G'$ on $[n]$.
2. $Q$ is *decreasing* if $G \in Q$ and $G' \subseteq G$ give $G' \in Q$.
3. $Q$ is a **monotone graph property** if it is increasing or decreasing.
4. $Q$ is *nontrivial* if it contains some graph on $[n]$ but not all of them.

A sequence $Q = (Q_n)$ is increasing, decreasing or nontrivial when $Q_n$ is, for all large $n$.
:::

::: lean def:gnp-monotone
:::

Containing a triangle and being connected are increasing, or an [increasing graph property]{.idx}, and being triangle-free is decreasing. A nontrivial increasing property contains $K_n$ but not the empty graph.

## The coupling of all G(n, p) at once

One sample of uniform numbers nests the graphs for all $p$ at once, as in @fig:gnp-coupling.

::: figure fig:gnp-coupling {fig=d4-gnp-coupling width=1}
The coupling for $n = 6$, $p = 0.3$ and $p' = 0.6$ (seed 17). (a) A uniform $U_e$ on each pair. (b) $G_p$ (solid) has the pairs with $U_e \le p$, and $G_{p'}$ adds the dashed pairs with $p < U_e \le p'$.
:::

::: proposition prop:gnp-monotone-coupling (The probability of an increasing property grows with p) {lean="none: a coupling with uniform variables, not in Mathlib's `binomialRandom` API"}
Let $(U_e)$ be independent uniform random variables on $[0, 1]$, one for each pair $e$ of $[n]$, and for $0 \le p \le 1$ let $G_p$ be the graph with the edges $\{e : U_e \le p\}$.

1. Each $G_p$ has the law of $G(n, p)$, and $G_p \subseteq G_q$ for $p \le q$.
2. If $Q$ is increasing and $0 \le p \le q \le 1$, then $\mathbb{P}_p(Q) \le \mathbb{P}_q(Q)$.
3. If $Q$ is increasing and nontrivial and $0 \le p < q \le 1$, then $\mathbb{P}_p(Q) < \mathbb{P}_q(Q)$.
:::

::: proof
Part 1. The events $\{U_e \le p\}$ are independent with probability $p$, and $U_e \le p \le q$ gives $U_e \le q$.

Part 2. Since $Q$ is increasing and $G_p \subseteq G_q$, $\{G_p \in Q\} \subseteq \{G_q \in Q\}$. So
$$ \mathbb{P}_q(Q) - \mathbb{P}_p(Q) = \mathbb{P}(G_q \in Q) - \mathbb{P}(G_p \in Q) = \mathbb{P}(G_p \notin Q, \ G_q \in Q) \ge 0 . $$ {#eq:gnp-coupling-gap}

Part 3. If every $U_e$ lies in $(p, q]$, then $G_p$ is empty and $G_q$ is complete, so $G_p \notin Q$ and $G_q \in Q$. So the right side of @eq:gnp-coupling-gap is at least $\mathbb{P}(U_e \in (p, q] \text{ for all } e) = (q - p)^N > 0$.
:::

This is a [[coupling|coupling]] (@def:coupling) of all the $G(n, p)$. As $p$ grows, the pairs arrive in a uniform random order, and the graph after $m$ arrivals is $G(n, m)$: the random graph process.

The function $p \mapsto \mathbb{P}_p(Q)$ is a polynomial:
$$ \mathbb{P}_p(Q) = \sum_{G \in Q} p^{e(G)} (1 - p)^{N - e(G)} . $$ {#eq:gnp-polynomial}
For a nontrivial increasing $Q$ it goes from 0 to 1 and is strictly increasing, so exactly one $p^*$ in $(0, 1)$ has $\mathbb{P}_{p^*}(Q) = 1/2$.

## Threshold functions

::: definition def:gnp-threshold (Threshold function)
Let $Q = (Q_n)$ be a nontrivial increasing property. A function $p^* = p^*(n)$ with values in $(0, 1)$ is a **threshold function** for $Q$ if for every sequence $p = p(n)$ in $[0, 1]$:

1. if $p / p^* \to 0$, then $\mathbb{P}_p(Q_n) \to 0$;
2. if $p / p^* \to \infty$, then $\mathbb{P}_p(Q_n) \to 1$.
:::

::: lean def:gnp-threshold
:::

A threshold is an order of size: with $p^*$, each $a p^*$ for a constant $a > 0$ is a threshold too.

::: example ex:gnp-has-edge (The property of having an edge)
Let $Q$ be the property "the graph has at least one edge". Then $\mathbb{P}_p(Q) = 1 - (1 - p)^N$, and
$$ 1 - e^{-pN} \le \mathbb{P}_p(Q) \le pN . $$
So $1/n^2$ is a threshold, since $pN \sim pn^2/2$. At $p = a / n^2$, the number of edges tends to the Poisson law with mean $a/2$ by @thm:poisson-limit, so $\mathbb{P}_{a / n^2}(Q) \to 1 - e^{-a/2}$. The probability changes over the whole range $p = \Theta(1/n^2)$.
:::

::: theorem thm:gnp-bollobas-thomason (Bollobás and Thomason) {lean="none: rests on the coupling of prop:gnp-monotone-coupling"}
Let $Q$ be a nontrivial increasing property of graphs on $[n]$, and let $p^*$ be the value with $\mathbb{P}_{p^*}(Q) = 1/2$. Let $\omega \ge 1$ be real and $k = \lfloor \omega \rfloor$.

1. If $p \le p^* / \omega$, then $\mathbb{P}_p(Q) \le (\ln 2) / k$.
2. If $\omega p^* \le p \le 1$, then $\mathbb{P}_p(Q) \ge 1 - 2^{-k}$.

So for a nontrivial increasing sequence $Q = (Q_n)$, the function $p^*(n)$ is a threshold function.
:::

The proof uses the union of $k$ independent copies of $G(n, p)$.

::: lemma lem:gnp-union (The union of independent copies) {lean="none: rests on the coupling of prop:gnp-monotone-coupling"}
Let $Q$ be increasing, let $k \ge 1$ be an integer, and let $0 \le p \le 1/k$. Then
$$ 1 - \mathbb{P}_{kp}(Q) \le \big( 1 - \mathbb{P}_p(Q) \big)^k . $$ {#eq:gnp-union}
:::

::: proof
Let $G$ be the union of independent copies $G_1, \dots, G_k$ of $G(n, p)$. A pair is not an edge of $G$ with probability $(1 - p)^k$, independently, so $G$ is $G(n, p')$ with $p' = 1 - (1 - p)^k \le kp$.

If $G \notin Q$, then no $G_i \subseteq G$ is in $Q$. By independence,
$$ 1 - \mathbb{P}_{p'}(Q) = \mathbb{P}(G \notin Q) \le \prod_{i = 1}^{k} \mathbb{P}(G_i \notin Q) = \big( 1 - \mathbb{P}_p(Q) \big)^k . $$
Then $\mathbb{P}_{kp}(Q) \ge \mathbb{P}_{p'}(Q)$ by @prop:gnp-monotone-coupling.
:::

::: proof
Proof of @thm:gnp-bollobas-thomason. Part 1. Apply @lem:gnp-union to $p^* / k$ in place of $p$. With $\varepsilon = \mathbb{P}_{p^*/k}(Q)$ it gives $1/2 \le (1 - \varepsilon)^k$, so
$$ \varepsilon \le 1 - 2^{-1/k} = 1 - e^{-(\ln 2)/k} \le \frac{\ln 2}{k} , $$
by $1 - e^{-x} \le x$, and $p \le p^* / \omega \le p^* / k$ gives $\mathbb{P}_p(Q) \le \varepsilon$.

Part 2. Since $k p^* \le 1$, @lem:gnp-union at $p^*$ gives $1 - \mathbb{P}_{kp^*}(Q) \le 2^{-k}$, and $p \ge k p^*$ gives the claim.

For the last claim, take $\omega = p^* / p$ in part 1 and $\omega = p / p^*$ in part 2; $\mathbb{P}_0(Q_n) = 0$ covers $p = 0$.
:::

The theorem does not say how fast $\mathbb{P}_p(Q)$ changes near $p^*$: for "has an edge" over $p = \Theta(p^*)$, for connectivity over $o(p^*)$ (@sec:gnp-connectivity). The proof works for any increasing family of subsets of a finite set.

## Thresholds seen in a simulation

With the coupling, draw the $U_e$ once and record the least $p$ at which $G_p$ has the property, its hitting time. @fig:gnp-thresholds shows the fractions of 200 trials with hitting time at most $p$.

::: figure fig:gnp-thresholds {fig=d4-gnp-thresholds width=1}
The probability that $G(200, p)$ contains a triangle, a $K_4$, or is connected, on a logarithmic axis (200 trials, seed 2026). Connectivity is the steepest. Marks show $1/n$ and $\ln n / n$.
:::

A simpler method samples new graphs on a grid of values of $p$.

::: algorithm alg:gnp-threshold-scan (Estimating the probability of a property)
1. take a list of values $p_1, \dots, p_r$, a number $T$ of trials and a test for the property $Q$
2. for each $i$, draw $T$ independent graphs of $G(n, p_i)$ with @alg:gnp-sample and count the graphs that pass the test
3. return the fractions of the counts, as estimates of $\mathbb{P}_{p_i}(Q)$
:::

```go file=examples/D4/gnp/gnp.go region=scan
out := make([]float64, len(ps))
for i, p := range ps {
    hits := 0
    for t := 0; t < trials; t++ {
        if has(n, Sample(n, p, rng)) {
            hits++
        }
    }
    out[i] = float64(hits) / float64(trials)
}
```

Each estimate has standard deviation at most $1/(2\sqrt{T})$, about $0.016$ for $T = 1000$.

::: check chk:gnp-monotone
1. Is the property "the graph has a vertex of degree 0" increasing, decreasing or neither? And "the graph has a vertex of degree exactly 1"?
2. In the coupling of @prop:gnp-monotone-coupling with $n = 3$, find the probability that $G_{1/2}$ is empty and $G_{3/4}$ is a triangle.
3. A nontrivial increasing $Q$ has $\mathbb{P}_{p^*}(Q) = 1/2$ at $p^* = 0.01$. What lower bound does @thm:gnp-bollobas-thomason give for $\mathbb{P}_{0.05}(Q)$?
:::
