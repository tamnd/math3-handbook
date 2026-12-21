---
title: Two models of a random graph
---

D3, Chapter 5 built a random graph from coins. On the vertex set $[n] = \{1, \dots, n\}$ there are $N = \binom{n}{2}$ pairs, and a coin decides for each pair whether it is an edge. A graph with $m$ edges gets the probability $p^m (1 - p)^{N - m}$, and by @lem:vcol-random-pairs a fixed set of $f$ pairs are all edges with probability $p^f$. Here this space becomes the main object, with a second model that fixes the number of edges.

::: definition def:gnp-model (Binomial and uniform random graphs)
Let $n \ge 1$ and $N = \binom{n}{2}$.

1. Let $0 \le p \le 1$. The **binomial random graph** $G(n, p)$ is the random graph on $[n]$ in which each of the $N$ pairs is an edge with probability $p$, independently of the other pairs.
2. Let $m$ be an integer with $0 \le m \le N$. The **uniform random graph** $G(n, m)$ is a graph chosen uniformly from the $\binom{N}{m}$ graphs on $[n]$ with $m$ edges.

A property of graphs on $[n]$ is a set $Q$ of graphs with the vertex set $[n]$. We write $\mathbb{P}_p(Q) = \mathbb{P}(G(n, p) \in Q)$.
:::

The binomial model is due to E. N. Gilbert and the uniform model to P. Erdős and A. Rényi, and the name [Erdős-Rényi random graph]{.idx} often means the first one. In $G(n, p)$ the pairs are independent, which makes computations easy. In $G(n, m)$ the number of edges is fixed.

## The number of edges

The number $e(G(n, p))$ of edges is a sum of $N$ independent indicators with mean $p$, so it has the binomial law with $N$ trials:
$$ \mathbb{E}\, e(G(n, p)) = pN , \qquad \operatorname{Var} e(G(n, p)) = N p (1 - p) . $$ {#eq:gnp-edges}
When $pN$ is large, the standard deviation is small next to the mean, and $G(n, p)$ looks like $G(n, m)$ with $m$ near $pN$. The next lemma makes this exact.

::: lemma lem:gnp-conditional (The binomial model given its number of edges)
For $0 < p < 1$ and $0 \le m \le N$, the law of $G(n, p)$ given $e(G(n, p)) = m$ is the law of $G(n, m)$.
:::

::: proof
Each graph with $m$ edges has the probability $p^m (1 - p)^{N - m}$ in $G(n, p)$. These numbers do not depend on the graph, so given the event $e(G(n, p)) = m$, the $\binom{N}{m}$ graphs with $m$ edges are equally likely.
:::

::: example ex:gnp-edge-count (The edges of G(100, 0.05))
Let $n = 100$ and $p = 0.05$. Then $N = 4950$, the mean number of edges is $247.5$, and the variance is $4950 \cdot 0.05 \cdot 0.95 = 235.125$, so the standard deviation is about $15.3$. By Chebyshev's inequality (@thm:chebyshev-inequality),
$$ \mathbb{P}\big( \lvert e(G(100, 0.05)) - 247.5 \rvert \ge 50 \big) \le \frac{235.125}{50^2} < 0.095 . $$
So more than 90 percent of the graphs of $G(100, 0.05)$ have between 198 and 297 edges. The normal approximation of the binomial law says more: about 95 percent have between 218 and 277 edges.
:::

## Asymptotic statements

The theorems of this chapter are about $n \to \infty$, with $p = p(n)$ and $m = m(n)$ allowed to depend on $n$. As in Chapter 3, an event holds with high probability, or whp, when its probability tends to 1 as $n \to \infty$. A property $Q$ is then a sequence of properties $Q_n$ of graphs on $[n]$.

The models can disagree. The property "the graph has exactly $m$ edges" holds in $G(n, m)$ with probability 1, and in $G(n, p)$ with $pN = m$ with probability about $1 / \sqrt{2 \pi m}$. They agree for properties that do not care about a few edges more or less. A property $Q$ is increasing when adding edges to a graph in $Q$ gives a graph in $Q$; @sec:gnp-monotone studies these properties.

::: lemma lem:gnp-process (Adding one edge)
Let $0 \le m < N$, and let $G'$ be $G(n, m)$ with one more edge, chosen uniformly from the $N - m$ pairs that are not edges. Then $G'$ has the law of $G(n, m + 1)$. So for an increasing property $Q$,
$$ \mathbb{P}(G(n, m) \in Q) \le \mathbb{P}(G(n, m + 1) \in Q) . $$
:::

::: proof
A graph $F$ with $m + 1$ edges arises from $m + 1$ graphs with $m$ edges, one for each edge of $F$ that is removed. Each of them is $G(n, m)$ with probability $1 / \binom{N}{m}$, and then the missing edge is chosen with probability $1/(N - m)$. So
$$ \mathbb{P}(G' = F) = \frac{m + 1}{\binom{N}{m} (N - m)} = \frac{1}{\binom{N}{m + 1}} , $$
the same for all $F$. If $G(n, m) \in Q$ and $Q$ is increasing, then $G' \in Q$, since $G'$ contains $G(n, m)$. So $\mathbb{P}(G(n, m) \in Q) \le \mathbb{P}(G' \in Q) = \mathbb{P}(G(n, m + 1) \in Q)$.
:::

The proof puts $G(n, m)$ and $G(n, m + 1)$ on one probability space, with one graph inside the other. Such a joint construction is a [[coupling|coupling]] (@def:coupling), and the next section uses one for $G(n, p)$.

::: proposition prop:gnp-models (From one model to the other)
Let $\omega = \omega(n) \to \infty$, and let $Q = (Q_n)$ be a sequence of properties.

1. Let $0 < p < 1$ depend on $n$. If $\mathbb{P}(G(n, k) \in Q_n) \to 1$ uniformly for the integers $k$ with $\lvert k - pN \rvert \le \omega \sqrt{pN}$, then $\mathbb{P}_p(Q_n) \to 1$.
2. Let $Q$ be increasing, and let $m = m(n)$ satisfy $\omega \le \sqrt{m}$ and $m < N$. Put $p = (m - \omega \sqrt{m})/N$. If $\mathbb{P}_p(Q_n) \to 1$, then $\mathbb{P}(G(n, m) \in Q_n) \to 1$.
:::

::: proof
Let $X = e(G(n, p))$. By @lem:gnp-conditional and the law of total probability,
$$ \mathbb{P}_p(Q_n) = \sum_{k = 0}^{N} \mathbb{P}(X = k) \, \mathbb{P}(G(n, k) \in Q_n) . $$ {#eq:gnp-total}

Part 1. Let $W$ be the set of $k$ with $\lvert k - pN \rvert \le \omega \sqrt{pN}$, and let $\mu$ be the least of $\mathbb{P}(G(n, k) \in Q_n)$ over $k \in W$. By assumption $\mu \to 1$. By @eq:gnp-total and Chebyshev's inequality,
$$ \mathbb{P}_p(Q_n) \ge \mu \, \mathbb{P}(X \in W) \ge \mu \Big( 1 - \frac{N p (1 - p)}{\omega^2 p N} \Big) \ge \mu \Big( 1 - \frac{1}{\omega^2} \Big) \to 1 . $$

Part 2. By @lem:gnp-process, $\mathbb{P}(G(n, k) \in Q_n) \le \mathbb{P}(G(n, m) \in Q_n)$ for $k \le m$. Split @eq:gnp-total at $k = m$ and bound the terms with $k > m$ by $\mathbb{P}(X = k)$:
$$ \mathbb{P}_p(Q_n) \le \mathbb{P}(G(n, m) \in Q_n) + \mathbb{P}(X > m) . $$
The mean of $X$ is $m - \omega \sqrt{m}$ and its variance is at most $pN \le m$. By Chebyshev's inequality $\mathbb{P}(X > m) \le m / (\omega^2 m) = 1/\omega^2$. So $\mathbb{P}(G(n, m) \in Q_n) \ge \mathbb{P}_p(Q_n) - 1/\omega^2 \to 1$.
:::

In the rest of the chapter we work in $G(n, p)$, and part 2 carries the results on increasing properties to $G(n, m)$ with $m$ about $pN$.

## Sampling G(n, p)

One coin for each pair costs time $N$, about $n^2 / 2$. When $p = c/n$ the graph has only about $cn/2$ edges, so a faster method jumps over the non-edges. In a fixed order of the pairs, the number $J$ of non-edges before the first edge has the geometric law $\mathbb{P}(J = j) = (1 - p)^j p$, and after each edge the count starts again, independently. If $U$ is uniform on $(0, 1]$, then $\lfloor \ln U / \ln(1 - p) \rfloor$ has this law, since for each $j \ge 0$
$$ \mathbb{P}\Big( \Big\lfloor \frac{\ln U}{\ln (1 - p)} \Big\rfloor \ge j \Big) = \mathbb{P}\big( U \le (1 - p)^j \big) = (1 - p)^j . $$

::: algorithm alg:gnp-sample (Sampling G(n, p) by geometric skips)
1. list the pairs as $\{w, v\}$ with $0 \le w < v < n$, in the order of $v$ and then of $w$, and start before the first pair
2. repeat: draw $U$ uniform on $(0, 1]$ and skip $\lfloor \ln U / \ln (1 - p) \rfloor$ pairs; if a pair is left, take the next pair as an edge, else stop
3. return the edges
:::

The program `Sample` in `examples/D4/gnp` keeps the position as the pair $\{w, v\}$. A skip adds to $w$, and when $w$ passes $v - 1$ the position moves to the next value of $v$.

```go file=examples/D4/gnp/gnp.go region=sample
lq := math.Log(1 - p)
v, w := 1, -1
for v < n {
    r := 1 - rng.Float64() // r lies in (0, 1]
    w += 1 + int(math.Floor(math.Log(r)/lq))
    for w >= v && v < n {
        w -= v
        v++
    }
    if v < n {
        edges = append(edges, Edge{w, v})
    }
}
```

Each pass of the inner loop increases $v$, and each other pass of the outer loop gives an edge. So the time is about $n + pN$. For $n = 10^6$ and $p = 2/n$ this is about $2 \cdot 10^6$ steps instead of $5 \cdot 10^{11}$.

::: check chk:gnp-opening
1. What is the probability that $G(4, 1/2)$ has no edge? What is the probability that $G(4, 3)$ is a triangle?
2. Is the property "the graph has at most 10 edges" increasing? Which part of @prop:gnp-models applies to it?
3. In @alg:gnp-sample with $p = 1/2$, what is the probability that the first two pairs are skipped and the third is an edge?
:::
