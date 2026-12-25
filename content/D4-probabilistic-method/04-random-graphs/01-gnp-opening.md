---
title: Two models of a random graph
---

D3, Chapter 5 built a random graph from one coin for each of the $N = \binom{n}{2}$ pairs of $[n] = \{1, \dots, n\}$. By @lem:vcol-random-pairs a fixed set of $f$ pairs are all edges with probability $p^f$. Here this space is the main object, with a second model that fixes the number of edges.

::: definition def:gnp-model (Binomial and uniform random graphs)
Let $n \ge 1$ and $N = \binom{n}{2}$.

1. Let $0 \le p \le 1$. The **binomial random graph** $G(n, p)$ is the random graph on $[n]$ in which each of the $N$ pairs is an edge with probability $p$, independently of the other pairs.
2. Let $m$ be an integer with $0 \le m \le N$. The **uniform random graph** $G(n, m)$ is a graph chosen uniformly from the $\binom{N}{m}$ graphs on $[n]$ with $m$ edges.

A property of graphs on $[n]$ is a set $Q$ of graphs with the vertex set $[n]$. We write $\mathbb{P}_p(Q) = \mathbb{P}(G(n, p) \in Q)$.
:::

::: lean def:gnp-model
:::

The binomial model is due to E. N. Gilbert and the uniform model to P. Erdős and A. Rényi. The name [Erdős-Rényi random graph]{.idx} often means the first one, where the pairs are independent.

## The number of edges

The number $e(G(n, p))$ of edges is a sum of $N$ independent indicators with mean $p$, so
$$ \mathbb{E}\, e(G(n, p)) = pN , \qquad \operatorname{Var} e(G(n, p)) = N p (1 - p) . $$ {#eq:gnp-edges}
When $pN$ is large, the standard deviation is small next to the mean, and $G(n, p)$ looks like $G(n, m)$ with $m$ near $pN$.

::: lemma lem:gnp-conditional (The binomial model given its number of edges) {lean="none: conditional laws of `G(n, p)`; Mathlib has no API for them"}
For $0 < p < 1$ and $0 \le m \le N$, the law of $G(n, p)$ given $e(G(n, p)) = m$ is the law of $G(n, m)$.
:::

::: proof
Each graph with $m$ edges has the probability $p^m (1 - p)^{N - m}$ in $G(n, p)$, the same for all of them.
:::

::: example ex:gnp-edge-count (The edges of G(100, 0.05))
Let $n = 100$ and $p = 0.05$. Then $N = 4950$, the mean number of edges is $247.5$, and the variance is $4950 \cdot 0.05 \cdot 0.95 = 235.125$, so the standard deviation is about $15.3$. By Chebyshev's inequality (@thm:chebyshev-inequality),
$$ \mathbb{P}\big( \lvert e(G(100, 0.05)) - 247.5 \rvert \ge 50 \big) \le \frac{235.125}{50^2} < 0.095 . $$
So more than 90 percent of the samples have between 198 and 297 edges. The normal approximation gives about 95 percent between 218 and 277.
:::

## Asymptotic statements

The theorems are about $n \to \infty$, with $p = p(n)$ and $m = m(n)$. An event holds with high probability, or whp, when its probability tends to 1. A property $Q$ is then a sequence of properties $Q_n$.

The models can disagree: "exactly $m$ edges" holds in $G(n, m)$ with probability 1, and in $G(n, p)$ with $pN = m$ with probability about $1 / \sqrt{2 \pi m (1 - p)}$. They agree for properties $Q$ that are increasing: adding edges to a graph in $Q$ gives a graph in $Q$.

::: lemma lem:gnp-process (Adding one edge) {lean="none: the random graph process is not modeled"}
Let $0 \le m < N$, and let $G'$ be $G(n, m)$ with one more edge, chosen uniformly from the $N - m$ pairs that are not edges. Then $G'$ has the law of $G(n, m + 1)$. So $\mathbb{P}(G(n, m) \in Q) \le \mathbb{P}(G(n, m + 1) \in Q)$ for an increasing property $Q$.
:::

::: proof
A graph $F$ with $m + 1$ edges arises from $m + 1$ graphs with $m$ edges. Each is $G(n, m)$ with probability $1 / \binom{N}{m}$, and then the missing edge is chosen with probability $1/(N - m)$. So
$$ \mathbb{P}(G' = F) = \frac{m + 1}{\binom{N}{m} (N - m)} = \frac{1}{\binom{N}{m + 1}} , $$
the same for all $F$. Since $G'$ contains $G(n, m)$, $G(n, m) \in Q$ gives $G' \in Q$ for increasing $Q$.
:::

The proof puts $G(n, m)$ inside $G(n, m + 1)$ on one probability space, a [[coupling|coupling]] (@def:coupling).

::: proposition prop:gnp-models (From one model to the other) {lean="none: asymptotic comparison of the two models; the proof is long"}
Let $\omega = \omega(n) \to \infty$, and let $Q = (Q_n)$ be a sequence of properties.

1. Let $0 < p < 1$ depend on $n$. If $\mathbb{P}(G(n, k) \in Q_n) \to 1$ uniformly for the integers $k$ with $\lvert k - pN \rvert \le \omega \sqrt{pN}$, then $\mathbb{P}_p(Q_n) \to 1$.
2. Let $Q$ be increasing, and let $m = m(n)$ satisfy $\omega \le \sqrt{m}$ and $m < N$. Put $p = (m - \omega \sqrt{m})/N$. If $\mathbb{P}_p(Q_n) \to 1$, then $\mathbb{P}(G(n, m) \in Q_n) \to 1$.
:::

::: proof
Let $X = e(G(n, p))$. By @lem:gnp-conditional and the law of total probability,
$$ \mathbb{P}_p(Q_n) = \sum_{k = 0}^{N} \mathbb{P}(X = k) \, \mathbb{P}(G(n, k) \in Q_n) . $$ {#eq:gnp-total}

Part 1. Let $W$ be the set of $k$ with $\lvert k - pN \rvert \le \omega \sqrt{pN}$, and let $\mu$ be the least of $\mathbb{P}(G(n, k) \in Q_n)$ over $k \in W$. By assumption $\mu \to 1$. By @eq:gnp-total and Chebyshev's inequality,
$$ \mathbb{P}_p(Q_n) \ge \mu \, \mathbb{P}(X \in W) \ge \mu \Big( 1 - \frac{N p (1 - p)}{\omega^2 p N} \Big) \ge \mu \Big( 1 - \frac{1}{\omega^2} \Big) \to 1 . $$

Part 2. By @lem:gnp-process, $\mathbb{P}(G(n, k) \in Q_n) \le \mathbb{P}(G(n, m) \in Q_n)$ for $k \le m$. Split @eq:gnp-total at $k = m$:
$$ \mathbb{P}_p(Q_n) \le \mathbb{P}(G(n, m) \in Q_n) + \mathbb{P}(X > m) . $$
$X$ has mean $m - \omega \sqrt{m}$ and variance at most $m$, so $\mathbb{P}(X > m) \le 1/\omega^2$ by Chebyshev's inequality. So $\mathbb{P}(G(n, m) \in Q_n) \ge \mathbb{P}_p(Q_n) - 1/\omega^2 \to 1$.
:::

From now on we work in $G(n, p)$, and part 2 carries results to $G(n, m)$.

## Sampling G(n, p)

One coin for each pair costs time $N$. When $p = c/n$ there are only about $cn/2$ edges, so we jump over the non-edges. In a fixed order of the pairs, the number $J$ of non-edges before the next edge has the law $\mathbb{P}(J = j) = (1 - p)^j p$, independently after each edge. If $U$ is uniform on $(0, 1]$, then $\lfloor \ln U / \ln(1 - p) \rfloor$ has this law, since
$$ \mathbb{P}\Big( \Big\lfloor \frac{\ln U}{\ln (1 - p)} \Big\rfloor \ge j \Big) = \mathbb{P}\big( U \le (1 - p)^j \big) = (1 - p)^j . $$

::: algorithm alg:gnp-sample (Sampling G(n, p) by geometric skips)
1. list the pairs as $\{w, v\}$ with $0 \le w < v < n$, in the order of $v$ and then of $w$, and start before the first pair
2. repeat: draw $U$ uniform on $(0, 1]$ and skip $\lfloor \ln U / \ln (1 - p) \rfloor$ pairs; if a pair is left, take the next pair as an edge, else stop
3. return the edges
:::

The program `Sample` keeps the position as the pair $\{w, v\}$; when $w$ passes $v - 1$, it moves to the next $v$. It uses `Log1p`, so that a tiny $p$ does not give $\ln(1 - p) = 0$, and it stops when a skip passes all the pairs.

```go file=examples/D4/gnp/gnp.go region=sample
lq := math.Log1p(-p)
pairs := float64(n) * float64(n-1) / 2
v, w := 1, -1
for v < n {
    r := 1 - rng.Float64() // r lies in (0, 1]
    s := math.Floor(math.Log(r) / lq)
    if s >= pairs { // the skip passes the last pair
        break
    }
    w += 1 + int(s)
    for w >= v && v < n {
        w -= v
        v++
    }
    if v < n {
        edges = append(edges, Edge{w, v})
    }
}
```

Each inner pass increases $v$ and each other outer pass gives an edge, so the time is about $n + pN$: for $n = 10^6$ and $p = 2/n$, about $2 \cdot 10^6$ steps instead of $5 \cdot 10^{11}$.

::: check chk:gnp-opening
1. What is the probability that $G(4, 1/2)$ has no edge? What is the probability that $G(4, 3)$ is a triangle?
2. Is the property "the graph has at most 10 edges" increasing? Which part of @prop:gnp-models applies to it?
3. In @alg:gnp-sample with $p = 1/2$, what is the probability that the first two pairs are skipped and the third is an edge?
:::
