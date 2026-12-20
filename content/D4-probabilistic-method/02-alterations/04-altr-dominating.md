---
title: Dominating sets
---

A company wants to place servers at some nodes of a network, so that each node holds a server or is linked to a node that holds one. How few servers are enough?

::: definition def:altr-dominating-set (Dominating set)
A set $D$ of vertices of a graph $G$ is a **dominating set** if each vertex of $G$ is in $D$ or has a neighbor in $D$. The [domination number]{.idx} $\gamma(G)$ is the least size of a dominating set of $G$.
:::

The set of all vertices dominates, so $\gamma(G) \le n$. Let $\Delta$ be the maximum degree. Each vertex dominates at most $\Delta + 1$ vertices, so $\gamma(G) \ge n / (\Delta + 1)$. A random set dominates most vertices when its vertices have many neighbors, and a repair step adds the vertices that it misses.

::: theorem thm:altr-dominating (Dominating sets by a random set)
Let $G$ be a graph with $n$ vertices and minimum degree $\delta$. Then
$$ \gamma(G) \le \frac{n \bigl( 1 + \ln(\delta + 1) \bigr)}{\delta + 1} . $$ {#eq:altr-dominating}
:::

::: proof
Let $0 \le p \le 1$, and put each vertex into a set $X$ with probability $p$, independently of the other vertices. Let $Y$ be the set of the vertices that are not in $X$ and have no neighbor in $X$. Then $X \cup Y$ dominates $G$: a vertex outside $X \cup Y$ is not in $Y$, so it has a neighbor in $X$.

The mean of $\lvert X \rvert$ is $np$. A vertex $v$ is in $Y$ when $v$ and its $\deg(v)$ neighbors are all outside $X$. These are $\deg(v) + 1 \ge \delta + 1$ distinct vertices, so with $1 - p \le e^{-p}$,
$$ \mathbb{P}(v \in Y) = (1 - p)^{\deg(v) + 1} \le (1 - p)^{\delta + 1} \le e^{-p (\delta + 1)} . $$
By linearity of expectation,
$$ \mathbb{E} \lvert X \cup Y \rvert \le \mathbb{E} \lvert X \rvert + \mathbb{E} \lvert Y \rvert \le np + n e^{-p (\delta + 1)} . $$
Take $p = \ln(\delta + 1) / (\delta + 1)$, which lies in $[0, 1]$ because $\ln x \le x$. Then $e^{-p(\delta + 1)} = 1/(\delta + 1)$, and the right side is the bound @eq:altr-dominating. Some outcome has $\lvert X \cup Y \rvert$ at most the mean, and this is a dominating set of at most that size.
:::

The value of $p$ comes from the derivative of $np + n e^{-p (\delta + 1)}$, which is zero at this $p$. Here the alteration adds vertices and does not remove them. @fig:altr-dominating shows the two steps.

::: figure fig:altr-dominating {fig=d4-altr-dominating width=1}
The random method on the $7 \times 7$ grid, where $\delta = 2$ and $p = \ln 3 / 3 \approx 0.37$. (a) The random set $X$, in the accent color, and the vertices that it misses, hollow. (b) The repair step adds the missed vertices, and $X \cup Y$ dominates the grid.
:::

::: example ex:altr-cube (The cube graph)
The cube graph $Q_7$ has the $n = 128$ words of $\{0, 1\}^7$ as vertices, two words adjacent when they differ in one place. It is 7-regular, so @thm:altr-dominating gives
$$ \gamma(Q_7) \le \frac{128 (1 + \ln 8)}{8} \approx 49.3 , $$
and $\gamma(Q_7) \le 49$. The lower bound is $n / (\Delta + 1) = 16$, and 16 is the truth. The Hamming code of length 7 has 16 words, and each word of $\{0, 1\}^7$ is at Hamming distance at most 1 from exactly one of them. So the random method loses a factor of about 3 on this graph, which has much more structure than a general graph.
:::

The random method is also an algorithm. It has the steps of the proof.

::: algorithm alg:altr-dominating (Random dominating set)
1. put each vertex into $X$ with probability $p = \ln(\delta + 1)/(\delta + 1)$, independently
2. let $Y$ be the set of the vertices outside $X$ with no neighbor in $X$
3. return $X \cup Y$
:::

```go file=examples/D4/deletion/deletion.go region=dominating
in := make([]bool, g.N)
for v := 0; v < g.N; v++ {
    if rng.Float64() < p {
        in[v] = true
        x = append(x, v)
    }
}
for v := 0; v < g.N; v++ {
    if in[v] {
        continue
    }
    covered := false
    for _, w := range g.Neighbors(v) {
        if in[w] {
            covered = true
            break
        }
    }
    if !covered {
        y = append(y, v)
    }
}
return x, y
```

The mean size of the output is at most the bound, and a run that gives a larger set can be repeated.

## The greedy method

The greedy method needs no random choice. It adds, at each step, a vertex that dominates the most vertices that are not dominated yet.

::: algorithm alg:altr-greedy-dominating (Greedy dominating set)
1. let $D$ be empty, and call all vertices undominated
2. while some vertex is undominated: choose a vertex $v$ such that $v$ and its neighbors include the most undominated vertices, add $v$ to $D$, and call $v$ and its neighbors dominated
3. return $D$
:::

```go file=examples/D4/deletion/deletion.go region=greedy-dominating
dominated := make([]bool, g.N)
left := g.N
var d []int
for left > 0 {
    best, gain := -1, -1
    for v := 0; v < g.N; v++ {
        c := 0
        if !dominated[v] {
            c++
        }
        for _, w := range g.Neighbors(v) {
            if !dominated[w] {
                c++
            }
        }
        if c > gain {
            best, gain = v, c
        }
    }
    d = append(d, best)
    for _, w := range append([]int{best}, g.Neighbors(best)...) {
        if !dominated[w] {
            dominated[w] = true
            left--
        }
    }
}
return d
```

::: proposition prop:altr-greedy-dominating (The greedy bound)
Let $G$ have $n$ vertices and minimum degree $\delta$. @alg:altr-greedy-dominating returns a dominating set with fewer than
$$ 1 + \frac{n \bigl( 1 + \ln(\delta + 1) \bigr)}{\delta + 1} $$
vertices.
:::

::: proof
Let $u_i$ be the number of undominated vertices after $i$ steps, so $u_0 = n$. For a vertex $v$, let $c(v)$ be the number of undominated vertices among $v$ and its neighbors. An undominated vertex $w$ is counted in $c(v)$ for $v = w$ and for each neighbor $v$ of $w$, so at least $\delta + 1$ times. So the sum of $c(v)$ over all $n$ vertices is at least $u_i (\delta + 1)$, and the greedy choice has $c(v) \ge u_i (\delta + 1)/n$. Hence
$$ u_{i + 1} \le u_i \left( 1 - \frac{\delta + 1}{n} \right) , \qquad u_i \le n \left( 1 - \frac{\delta + 1}{n} \right)^i \le n e^{-i (\delta + 1)/n} . $$
After step $i$, each later step dominates at least one new vertex, so the method stops after at most $i + u_i$ steps. Take $i = \lceil n \ln(\delta + 1)/(\delta + 1) \rceil$. Then $u_i \le n/(\delta + 1)$, and the size of $D$ is at most $i + u_i < 1 + n \ln(\delta + 1)/(\delta + 1) + n/(\delta + 1)$.
:::

So the greedy method meets the bound of @thm:altr-dominating up to one vertex, and the proof is close to the random one. In both proofs the term $n \ln(\delta + 1)/(\delta + 1)$ pays for a set that dominates all but $n/(\delta + 1)$ vertices, and the term $n/(\delta + 1)$ pays for the rest. @fig:altr-dominating-greedy compares the two methods on random graphs. In practice the greedy sets are smaller.

::: figure fig:altr-dominating-greedy {fig=d4-altr-dominating-greedy width=1}
Dominating sets of graphs $G(400, q)$, as a part of $n$, against the minimum degree $\delta$. The curve is the bound of @thm:altr-dominating. The hollow dots give the mean size of the random method over 20 runs, and the filled dots the size of the greedy method. The seeds are fixed in the program of the figure.
:::

## The bound is sharp

For a fixed $\delta$, the bound of @thm:altr-dominating is close to the truth for some graphs. N. Alon proved this with a random construction [@alon1990].

::: proposition prop:altr-dominating-sharp (Alon)
For each $\delta \ge 1$ there are graphs $G$ with minimum degree $\delta$, and with as many vertices $n$ as we like, such that
$$ \gamma(G) \ge (1 + o(1)) \frac{n \ln(\delta + 1)}{\delta + 1} , $$
where $o(1)$ tends to 0 as $\delta \to \infty$.
:::

We do not prove it. So the factor $\ln(\delta + 1)$ is needed, and the random method and the greedy method are both best possible up to a factor $1 + o(1)$.

::: check chk:altr-dominating
1. Compute the bound of @thm:altr-dominating for the cycle $C_{30}$, and compare it with $\gamma(C_{30}) = 10$.
2. Why does the proof add the set $Y$, and not remove vertices as in @sec:altr-independent?
3. In the proof of @prop:altr-greedy-dominating, why does each later step dominate at least one new vertex?
:::
