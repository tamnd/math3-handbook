---
title: The probability of no triangle
---

Let $X$ be the number of triangles of $G(n, p)$. Each of the $\binom{n}{3}$ triples spans a triangle with probability $p^3$, so $\mathbb{E} X = \binom{n}{3} p^3$. At $p = c/n$ the count tends to a Poisson law with mean $c^3/6$, and $\mathbb{P}(X = 0) \to e^{-c^3/6}$ (@prop:gnp-cycles-poisson). This chapter asks the same question for all $p$, with bounds that hold for each $n$.

## Events of the form $B_i \subseteq R$

The triangles are an example of a general setting. A random set $R$ takes each point of a finite set independently, and each event asks that a fixed set lies inside $R$.

::: definition def:jsn-setting (Janson's setting)
Let $\Omega$ be a finite set, and let $p_x \in [0, 1]$ for each $x \in \Omega$. Let $R$ be the random subset of $\Omega$ that holds each $x$ with probability $p_x$, independently. Let $B_1, \dots, B_m$ be subsets of $\Omega$, with $m \ge 0$, and let $A_i$ be the event $B_i \subseteq R$. For $i \ne j$ write $i \sim j$ when $B_i \cap B_j \ne \emptyset$. Put
$$ \mu = \sum_{i=1}^{m} \mathbb{P}(A_i) , \qquad \Delta = \sum_{(i, j) : \, i \sim j} \mathbb{P}(A_i \cap A_j) , $$ {#eq:jsn-mu-delta}
where $\Delta$ is a sum over the ordered pairs.
:::

::: lean def:jsn-setting
:::

Here $\mathbb{P}(A_i) = \prod_{x \in B_i} p_x$ and $\mathbb{P}(A_i \cap A_j) = \prod_{x \in B_i \cup B_j} p_x$. The sets $B_i$ need not be distinct, and $B_i = \emptyset$ gives an event of probability $1$. If $i \ne j$ and $i \not\sim j$, then $A_i$ and $A_j$ depend on disjoint sets of points, so they are independent. So the relation $\sim$ is allowed in @def:smm-delta, and $\mu$ and $\Delta$ are the sums of Chapter 3. The number of events that occur, $X = \sum_i \mathbf{1}_{A_i}$, has the mean $\mu$.

Each $A_i$ is an increasing event: if $R$ holds $B_i$, then every larger set holds $B_i$. In the language of Chapter 8, $A_i$ is the up-set of the subsets of $\Omega$ that contain $B_i$ (@def:corr-up-set). The event that no $A_i$ occurs is $\bigcap_i A_i^c$, the event $X = 0$.

::: example ex:jsn-triangles (The triangles of G(n, p))
Let $\Omega$ be the set of the $\binom{n}{2}$ pairs of vertices of $K_n$, with $n \ge 3$, and let each $p_x = p$, so that $R$ is the edge set of $G(n, p)$. For each triple $T$ of vertices, let $B_T$ be the set of its three pairs. Then $A_T$ is the event that $T$ spans a triangle, and $\mu = \binom{n}{3} p^3$. Two triples have $T \sim T'$ when they share a pair, so when $|T \cap T'| = 2$. A triple shares a pair with $3(n - 3)$ other triples, and the union of the two triangles has $5$ edges. So
$$ \Delta = 3 (n - 3) \binom{n}{3} p^5 = 3 (n - 3) p^2 \mu . $$ {#eq:jsn-triangle-delta}
:::

Two triples that share one vertex give independent events, since they share no pair. @fig:jsn-pairs shows the two kinds of pairs. For $n = 6$ there are $20$ triples and $380$ ordered pairs of distinct triples: $180$ pairs share an edge, $180$ share one vertex, and $20$ are disjoint.

::: figure fig:jsn-pairs {fig=d4-jsn-pairs width=1}
Two kinds of pairs of triangles in $K_n$. (a) The triangles $123$ and $234$ share the edge $23$. Both are present with probability $p^5$, and the pair counts in $\Delta$. (b) The triangles $123$ and $345$ share the vertex $3$ but no edge. They are independent, with probability $p^6$ for both, and the pair does not count in $\Delta$.
:::

## A lower bound from Harris's inequality

The events $A_i^c$ are decreasing, so Harris's inequality bounds the probability of their intersection from below by the product (@cor:corr-harris-product). Suppose that $\mathbb{P}(A_i) \le \varepsilon < 1$ for each $i$. For $0 \le x < 1$ we have $\ln(1 - x) \ge -x/(1 - x)$, so $1 - \mathbb{P}(A_i) \ge \exp(-\mathbb{P}(A_i)/(1 - \varepsilon))$. Hence
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \ge \prod_{i=1}^{m} \big( 1 - \mathbb{P}(A_i) \big) \ge e^{-\mu / (1 - \varepsilon)} . $$ {#eq:jsn-harris}
When all $\mathbb{P}(A_i)$ are small, the lower bound is close to $e^{-\mu}$, the value for independent events. For $G(100, 0.03)$ the product is $(1 - 0.03^3)^{161700} = 0.0127$, and it agrees with $e^{-\mu}$ to four digits.

The inequality @eq:jsn-harris needs no condition on the dependencies. The rest of the chapter needs an upper bound. The bound cannot be $e^{-\mu}$ in general: in $G(6, 1/2)$ the product is $(7/8)^{20} \approx 0.0692$, while the exact probability of no triangle is $5789/32768 \approx 0.177$ (@ex:corr-no-triangle). The upper bound must use $\Delta$.

## An estimate by a program

A program can estimate $\mathbb{P}(X = 0)$ by sampling. It draws many graphs $G(n, p)$ with a fixed seed and counts those with no triangle.

::: algorithm alg:jsn-triangle-free (The probability of no triangle by sampling)
1. fix the seed of the random generator, and set the count to $0$
2. repeat $T$ times: draw $G(n, p)$, visiting only the pairs that are edges; the number of pairs from one edge to the next is geometric with the parameter $p$
3. test for a triangle: for each pair $u < v$ that is an edge, compare the rows of bits of the neighbors of $u$ and of $v$. If no edge has a common neighbor, add $1$ to the count
4. return the count divided by $T$
:::

A sample takes about $p n^2 / 2$ steps to draw, and the test visits all $\binom{n}{2}$ pairs. The estimate $q$ has the standard error $\sqrt{q (1 - q)/T}$. With $T = 20000$ this error is at most $0.0036$.

```go file=examples/D4/janson/janson.go region=triangle-free
free := 0
for t := 0; t < trials; t++ {
    if !Random(n, p, rng).HasTriangle() {
        free++
    }
}
return float64(free) / float64(trials), nil
```

@fig:jsn-opening shows the estimates for $n = 100$. For small $pn$ they agree with $e^{-\mu}$. For larger $pn$ they lie above $e^{-\mu}$, by a factor of about $1.5$ at $pn = 3$. There $\mu = 4.37$, and $\Delta = 3 \cdot 97 \cdot 0.03^2 \cdot \mu = 1.14$ is no longer small.

::: check chk:jsn-opening
1. In @ex:jsn-triangles, find $\mu$ and $\Delta$ for $n = 6$ and $p = 1/2$.
2. For which $n$ and $p$ does the family of the triangles have $\Delta \ge \mu$?
3. Let $\Omega = \{1, 2, 3\}$, each $p_x = 1/2$, $B_1 = \{1, 2\}$ and $B_2 = \{2, 3\}$. Find $\mu$, $\Delta$ and $\mathbb{P}(A_1^c \cap A_2^c)$.
:::
