---
title: Monotone properties and thresholds
---

Most properties of interest do not care about the names of the vertices, and they survive when you add edges. A graph that contains a triangle still contains it after you add an edge, and a connected graph stays connected. This section shows that for such properties $\mathbb{P}_p(Q)$ grows with $p$, and that it always goes from near 0 to near 1 around one value of $p$.

::: definition def:gnp-monotone (Monotone graph property)
Let $Q$ be a property of graphs on $[n]$ that is closed under isomorphism: if $G \in Q$ and $G'$ is $G$ with its vertices renamed, then $G' \in Q$.

1. $Q$ is *increasing* if $G \in Q$ and $G \subseteq G'$ give $G' \in Q$, for all graphs $G, G'$ on $[n]$.
2. $Q$ is *decreasing* if $G \in Q$ and $G' \subseteq G$ give $G' \in Q$.
3. $Q$ is a **monotone graph property** if it is increasing or decreasing.
4. $Q$ is *nontrivial* if it contains some graph on $[n]$ but not all of them.

A sequence $Q = (Q_n)$ is increasing, decreasing or nontrivial when $Q_n$ is, for all large $n$.
:::

An increasing property is also called an [increasing graph property]{.idx}. Containing a triangle and being connected are increasing, and being triangle-free is decreasing. A property is decreasing exactly when its complement is increasing. A nontrivial increasing property does not contain the empty graph $\overline{K_n}$, and it contains $K_n$.

## The coupling of all G(n, p) at once

For the binomial model, one sample of uniform numbers nests the graphs for all values of $p$ at once, as @fig:gnp-coupling shows for six vertices.

::: figure fig:gnp-coupling {fig=d4-gnp-coupling width=1}
The coupling of $G(n, p)$ and $G(n, p')$ for $n = 6$, $p = 0.3$ and $p' = 0.6$. (a) One uniform number $U_e$ for each of the 15 pairs. (b) The four pairs with $U_e \le p$ are the edges of $G_p$, solid. With the four dashed pairs with $p < U_e \le p'$ they form $G_{p'}$.
:::

::: proposition prop:gnp-monotone-coupling (The probability of an increasing property grows with p)
Let $(U_e)$ be independent uniform random variables on $[0, 1]$, one for each pair $e$ of $[n]$, and for $0 \le p \le 1$ let $G_p$ be the graph with the edges $\{e : U_e \le p\}$.

1. Each $G_p$ has the law of $G(n, p)$, and $G_p \subseteq G_q$ for $p \le q$.
2. If $Q$ is increasing and $0 \le p \le q \le 1$, then $\mathbb{P}_p(Q) \le \mathbb{P}_q(Q)$.
3. If $Q$ is increasing and nontrivial and $0 \le p < q \le 1$, then $\mathbb{P}_p(Q) < \mathbb{P}_q(Q)$.
:::

::: proof
Part 1. The events $\{U_e \le p\}$ are independent and each has probability $p$, so $G_p$ has the law of $G(n, p)$. If $U_e \le p$ and $p \le q$, then $U_e \le q$, so $G_p \subseteq G_q$.

Part 2. Since $Q$ is increasing and $G_p \subseteq G_q$, the event $\{G_p \in Q\}$ lies in the event $\{G_q \in Q\}$. So
$$ \mathbb{P}_q(Q) - \mathbb{P}_p(Q) = \mathbb{P}(G_q \in Q) - \mathbb{P}(G_p \in Q) = \mathbb{P}(G_p \notin Q, \ G_q \in Q) \ge 0 . $$ {#eq:gnp-coupling-gap}

Part 3. If every $U_e$ lies in $(p, q]$, then $G_p$ is empty and $G_q$ is complete. Since $Q$ is nontrivial and increasing, then $G_p \notin Q$ and $G_q \in Q$. So the right side of @eq:gnp-coupling-gap is at least $\mathbb{P}(U_e \in (p, q] \text{ for all } e) = (q - p)^N > 0$.
:::

This is a [[coupling|coupling]] (@def:coupling) of all the $G(n, p)$, nested in $p$. As $p$ grows from 0 to 1, each pair becomes an edge at the time $U_e$, in a uniform random order, and the graph after $m$ arrivals is $G(n, m)$. This is the random graph process of Erdős and Rényi.

The function $p \mapsto \mathbb{P}_p(Q)$ is a polynomial:
$$ \mathbb{P}_p(Q) = \sum_{G \in Q} p^{e(G)} (1 - p)^{N - e(G)} . $$ {#eq:gnp-polynomial}
For a nontrivial increasing $Q$ it is continuous, $0$ at $p = 0$, $1$ at $p = 1$, and strictly increasing by @prop:gnp-monotone-coupling. So exactly one $p^*$ in $(0, 1)$ has $\mathbb{P}_{p^*}(Q) = 1/2$.

## Threshold functions

::: definition def:gnp-threshold (Threshold function)
Let $Q = (Q_n)$ be a nontrivial increasing property. A function $p^* = p^*(n)$ with values in $(0, 1)$ is a **threshold function** for $Q$ if for every sequence $p = p(n)$ in $[0, 1]$:

1. if $p / p^* \to 0$, then $\mathbb{P}_p(Q_n) \to 0$;
2. if $p / p^* \to \infty$, then $\mathbb{P}_p(Q_n) \to 1$.
:::

A threshold is an order of size: if $p^*$ is a threshold, then so is $a p^*$ for each constant $a > 0$. When $p^*$ does not tend to 0, no sequence in $[0, 1]$ has $p / p^* \to \infty$, and condition 2 says nothing. This happens for "the graph is complete", with $\mathbb{P}_p = p^N$. All thresholds in this chapter tend to 0.

::: example ex:gnp-has-edge (The property of having an edge)
Let $Q$ be the property "the graph has at least one edge". Then $\mathbb{P}_p(Q) = 1 - (1 - p)^N$. Since $(1 - p)^N \le e^{-pN}$ and $(1 - p)^N \ge 1 - pN$, you get
$$ 1 - e^{-pN} \le \mathbb{P}_p(Q) \le pN . $$
If $p n^2 \to 0$, then $pN \le p n^2 / 2 \to 0$ and $\mathbb{P}_p(Q) \to 0$. If $p n^2 \to \infty$, then $pN \to \infty$ and $\mathbb{P}_p(Q) \to 1$. So $1/n^2$ is a threshold. At $p = a / n^2$ with a constant $a > 0$, the number of edges has mean $pN \to a/2$, and by @thm:poisson-limit it tends to the Poisson law with this mean. So
$$ \mathbb{P}_{a / n^2}(Q) \to 1 - e^{-a/2} , $$
which lies strictly between 0 and 1. The probability changes over the whole range where $p n^2$ is of constant size.
:::

Every nontrivial increasing property has a threshold.

::: theorem thm:gnp-bollobas-thomason (Bollobás and Thomason)
Let $Q$ be a nontrivial increasing property of graphs on $[n]$, and let $p^*$ be the value with $\mathbb{P}_{p^*}(Q) = 1/2$. Let $\omega \ge 1$ be real and $k = \lfloor \omega \rfloor$.

1. If $p \le p^* / \omega$, then $\mathbb{P}_p(Q) \le (\ln 2) / k$.
2. If $\omega p^* \le p \le 1$, then $\mathbb{P}_p(Q) \ge 1 - 2^{-k}$.

So for a nontrivial increasing sequence $Q = (Q_n)$, the function $p^*(n)$ is a threshold function.
:::

The proof rests on one inequality: $k$ independent copies of $G(n, p)$ together are a graph of the same model with a larger $p$.

::: lemma lem:gnp-union (The union of independent copies)
Let $Q$ be increasing, let $k \ge 1$ be an integer, and let $0 \le p \le 1/k$. Then
$$ 1 - \mathbb{P}_{kp}(Q) \le \big( 1 - \mathbb{P}_p(Q) \big)^k . $$ {#eq:gnp-union}
:::

::: proof
Let $G_1, \dots, G_k$ be independent copies of $G(n, p)$, and let $G$ be their union: a pair is an edge of $G$ when it is an edge of at least one $G_i$. The pairs are independent in $G$, and a pair is not an edge of $G$ with probability $(1 - p)^k$. So $G$ has the law of $G(n, p')$ with $p' = 1 - (1 - p)^k$. By Bernoulli's inequality $(1 - p)^k \ge 1 - kp$, so $p' \le kp$.

If $G \notin Q$, then no $G_i$ is in $Q$, because $G_i \subseteq G$ and $Q$ is increasing. By independence,
$$ 1 - \mathbb{P}_{p'}(Q) = \mathbb{P}(G \notin Q) \le \prod_{i = 1}^{k} \mathbb{P}(G_i \notin Q) = \big( 1 - \mathbb{P}_p(Q) \big)^k . $$
Since $p' \le kp$, @prop:gnp-monotone-coupling gives $\mathbb{P}_{kp}(Q) \ge \mathbb{P}_{p'}(Q)$, and @eq:gnp-union follows.
:::

::: proof
Proof of @thm:gnp-bollobas-thomason. By @eq:gnp-polynomial and @prop:gnp-monotone-coupling, $p^*$ exists and lies in $(0, 1)$.

Part 1. Apply @lem:gnp-union to $p^* / k$ in place of $p$. With $\varepsilon = \mathbb{P}_{p^*/k}(Q)$ it gives $1/2 \le (1 - \varepsilon)^k$, so
$$ \varepsilon \le 1 - 2^{-1/k} = 1 - e^{-(\ln 2)/k} \le \frac{\ln 2}{k} , $$
by $1 - e^{-x} \le x$. If $p \le p^* / \omega$, then $p \le p^* / k$, and $\mathbb{P}_p(Q) \le \varepsilon$ by @prop:gnp-monotone-coupling.

Part 2. Since $k p^* \le \omega p^* \le 1$, @lem:gnp-union applies to $p^*$ and gives $1 - \mathbb{P}_{kp^*}(Q) \le 2^{-k}$. If $p \ge \omega p^*$, then $p \ge k p^*$ and $\mathbb{P}_p(Q) \ge \mathbb{P}_{kp^*}(Q) \ge 1 - 2^{-k}$.

For the last claim, let $p / p^* \to 0$. When $p = 0$, $\mathbb{P}_p(Q_n) = 0$ since the empty graph is not in $Q_n$. When $p > 0$, part 1 with $\omega = p^* / p$ gives $\mathbb{P}_p(Q_n) \le (\ln 2)/\lfloor \omega \rfloor$, and $\omega \to \infty$. So $\mathbb{P}_p(Q_n) \to 0$. If $p / p^* \to \infty$, then part 2 with $\omega = p / p^*$ gives $\mathbb{P}_p(Q_n) \ge 1 - 2^{-\lfloor \omega \rfloor} \to 1$.
:::

The theorem does not say how fast $\mathbb{P}_p(Q)$ changes near $p^*$. For "has an edge" the change takes the whole range $p = \Theta(p^*)$, and for connectivity a range of width $o(p^*)$, as @sec:gnp-connectivity proves. The proof uses no graph structure, and it works for any increasing family of subsets of a finite set.

## Thresholds seen in a simulation

The coupling gives a cheap way to see thresholds. Draw the numbers $U_e$ once, and for each property record the least $p$ at which $G_p$ has it, its hitting time. @fig:gnp-thresholds shows the fractions of 200 trials with a hitting time at most $p$, for three properties of $G(200, p)$.

::: figure fig:gnp-thresholds {fig=d4-gnp-thresholds width=1}
The probability that $G(200, p)$ contains a triangle, contains a $K_4$, or is connected, against $p$ on a logarithmic axis, from 200 trials with the seed 2026. The curves pass $1/2$ near $p = 0.009$, $0.048$ and $0.03$. The curve for connectivity is the steepest. Marks show $1/n$ and $\ln n / n$.
:::

A simpler method samples new graphs at each value of $p$ on a grid, for any property that a program can test.

::: algorithm alg:gnp-threshold-scan (Estimating the probability of a property)
1. take a list of values $p_1, \dots, p_r$, a number $T$ of trials and a test for the property $Q$
2. for each $i$, draw $T$ independent graphs of $G(n, p_i)$ with @alg:gnp-sample and count the graphs that pass the test
3. return the fractions of the counts, as estimates of $\mathbb{P}_{p_i}(Q)$
:::

The program `Scan` takes the test as a function of the number of vertices and the list of edges.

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

Each estimate is a binomial count divided by $T$, so its standard deviation is at most $1/(2\sqrt{T})$. With $T = 1000$ trials this is about $0.016$. The test for connectivity uses the program of @alg:gnp-components in @sec:gnp-connectivity.

::: check chk:gnp-monotone
1. Is the property "the graph has a vertex of degree 0" increasing, decreasing or neither? And "the graph has a vertex of degree exactly 1"?
2. In the coupling of @prop:gnp-monotone-coupling with $n = 3$, find the probability that $G_{1/2}$ is empty and $G_{3/4}$ is a triangle.
3. A nontrivial increasing $Q$ has $\mathbb{P}_{p^*}(Q) = 1/2$ at $p^* = 0.01$. What lower bound does @thm:gnp-bollobas-thomason give for $\mathbb{P}_{0.05}(Q)$?
:::
