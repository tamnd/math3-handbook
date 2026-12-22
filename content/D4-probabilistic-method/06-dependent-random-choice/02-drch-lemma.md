---
title: The lemma
---

The common neighborhood $A$ of a few random vertices may still contain some sets of $r$ vertices with few common neighbors. We count them, and we remove one vertex from each. The lemma below holds for every graph, bipartite or not. It is the basic form of the method, as in the survey of Fox and Sudakov [@foxsudakov2011, Lemma 2.1].

::: theorem thm:drch-lemma (Dependent random choice)
Let $a, m, n, r, t$ be positive integers, and let $G$ be a graph with $n$ vertices and average degree $d$. Suppose that
$$ \frac{d^t}{n^{t-1}} - \binom{n}{r} \left( \frac{m}{n} \right)^t \ge a . $$ {#eq:drch-condition}
Then $G$ has a set $U$ of at least $a$ vertices such that every $r$ vertices of $U$ have at least $m$ common neighbors.
:::

::: proof
Choose $t$ vertices $v_1, \dots, v_t$ of $G$, each uniformly at random, independently and with repetition. Let $T = (v_1, \dots, v_t)$ and $A = N(T)$. As in @eq:drch-mean-a, a vertex $v$ lies in $A$ with probability $(d(v)/n)^t$. The function $\varphi(z) = \max(z, 0)^t$ is convex on $\mathbb{R}$. Let $W$ be a uniform random vertex, so that $\mathbb{E}[d(W)] = d$. By linearity of expectation and Jensen's inequality (@thm:jensen),
$$ \mathbb{E} \lvert A \rvert = \sum_{v} \left( \frac{d(v)}{n} \right)^t = n \, \mathbb{E} \left[ \varphi \left( \frac{d(W)}{n} \right) \right] \ge n \left( \frac{d}{n} \right)^t = \frac{d^t}{n^{t-1}} . $$
Call a set $S$ of $r$ vertices *bad* if $\lvert N(S) \rvert < m$, and let $Z$ be the number of bad sets $S \subseteq A$. By @eq:drch-subset, a bad set lies in $A$ with probability $(\lvert N(S) \rvert / n)^t \le (m/n)^t$. There are at most $\binom{n}{r}$ bad sets, so $\mathbb{E}[Z] \le \binom{n}{r} (m/n)^t$. With @eq:drch-condition,
$$ \mathbb{E} \bigl[ \lvert A \rvert - Z \bigr] \ge \frac{d^t}{n^{t-1}} - \binom{n}{r} \left( \frac{m}{n} \right)^t \ge a . $$
A random variable takes a value at least its mean with positive probability. So we can fix a choice of $T$ with $\lvert A \rvert - Z \ge a$.

Remove one vertex from each bad set inside $A$, and let $U$ be the set that remains. At most $Z$ vertices go, so $\lvert U \rvert \ge \lvert A \rvert - Z \ge a$. Each bad set inside $A$ has lost a vertex, so no $r$ vertices of $U$ form a bad set. So every $r$ vertices of $U$ have at least $m$ common neighbors.
:::

::: lean thm:drch-lemma
:::

The number $\lvert A \rvert - Z$ is an integer. So the proof gives a set $U$ whose size is at least the left side of @eq:drch-condition rounded up, and this can be $a + 1$.

::: pitfall pit:drch-small-u (A set with fewer than $r$ vertices)
If $\lvert U \rvert < r$, then $U$ has no set of $r$ vertices, and the conclusion of @thm:drch-lemma holds for no reason. The embedding of @sec:drch-embedding needs $\lvert U \rvert \ge r$. So every application below takes $a \ge r$.
:::

@fig:drch-bad-sets shows the step of the proof that uses @eq:drch-subset: a pair with few common neighbors almost never lies in $A$.

::: figure fig:drch-bad-sets {fig=d4-drch-bad-sets width=1}
Two pairs $S = \{u, v\}$ above a set of 12 vertices, with the common neighbors in the accent color. For $t = 2$ random vertices of the row, $S$ lies in their common neighborhood with probability $(\lvert N(S) \rvert / 12)^2$. (a) $\lvert N(S) \rvert = 6$, so the probability is $1/4$. (b) $\lvert N(S) \rvert = 2$, so the probability is $1/36$.
:::

## The choice of $t$

The first term of @eq:drch-condition is $n (d/n)^t$, and it falls slowly with $t$ when $d$ is a fixed part of $n$. The second term falls like $(m/n)^t$, which is much faster when $m$ is small. So a small $t$ leaves too many bad sets, and a large $t$ leaves too few vertices. @fig:drch-lemma shows the two terms for one graph.

::: figure fig:drch-lemma {fig=d4-drch-lemma width=1}
The two terms of @eq:drch-condition for $n = 1000$, $d = 300$, $r = 2$ and $m = 20$, against $t$, on a logarithmic scale. The difference is negative for $t = 1$ and $t = 2$. It is largest at $t = 3$, where it is $27 - 3.996 = 23.004$.
:::

::: example ex:drch-million (A graph with a million vertices)
Let $n = 10^6$, $d = 10^5$, $r = 3$ and $m = 100$. For $t = 3$ the first term is $1000$, and the second term is $\binom{10^6}{3} 10^{-12} \approx 166\,666$. For $t = 4$ the terms are
$$ \frac{10^{20}}{10^{18}} = 100 \qquad \text{and} \qquad \binom{10^6}{3} 10^{-16} \approx 16.67 , $$
and the difference is $83.33$. For $t = 5$ the difference is $10 - 0.0017 = 9.998$. So $t = 4$ is best, and @thm:drch-lemma with $a = 83$ gives a set of at least 83 vertices in which every 3 vertices have at least 100 common neighbors. The proof gives 84.
:::

For a bipartite graph we can do better than the lemma as stated. Let $G$ have parts $X$ and $Y$ of $n$ vertices each, and $e$ edges. Choose $T$ in $Y$, and count only the bad $r$-sets in $X$. The proof is the same, with @eq:drch-mean-bound in place of the Jensen step, and it needs only
$$ n \left( \frac{e}{n^2} \right)^t - \binom{n}{r} \left( \frac{m}{n} \right)^t \ge a . $$ {#eq:drch-bipartite}
Then $X$ holds a set $U$ of at least $a$ vertices in which every $r$ vertices have at least $m$ common neighbors in $Y$.

## The method as a program

The proof is an algorithm with two random steps and one repair step.

::: algorithm alg:drch-choose (Dependent random choice)
1. choose $t$ vertices of the pool uniformly at random, with repetition, and let $A$ be their common neighborhood
2. for each $r$-subset $S$ of $A$ in lexicographic order: if no vertex of $S$ is removed and $\lvert N(S) \rvert < m$, remove the largest vertex of $S$
3. return $T$, $A$ and the set $U$ of the vertices of $A$ that are not removed
:::

The pool is the set from which $T$ is drawn: all vertices for @thm:drch-lemma, and the part $Y$ for @eq:drch-bipartite. The function `Choose` in `examples/D4/dependent` follows the steps. It tests each $r$-subset of $A$, so it suits small $r$ and sets $A$ of a few hundred vertices.

```go file=examples/D4/dependent/dependent.go region=choose
tset = make([]int, t)
for i := range tset {
    tset[i] = pool[rng.IntN(len(pool))]
}
a = g.CommonNeighbors(tset)
gone := make([]bool, len(a))
s := make([]int, r)
Subsets(len(a), r, func(pos []int) bool {
    for i, p := range pos {
        if gone[p] {
            return true
        }
        s[i] = a[p]
    }
    if len(g.CommonNeighbors(s)) < m {
        gone[pos[r-1]] = true
    }
    return true
})
for i, v := range a {
    if !gone[i] {
        u = append(u, v)
    }
}
```

The tests use random bipartite graphs with 100 vertices in each part and ten seeds. They check that $A = N(T)$, that $U \subseteq A$, and that every pair of $U$ has at least $m$ common neighbors. A second test checks that the mean of $\lvert U \rvert$ over 40 seeds is at least @eq:drch-bipartite.

@fig:drch-sizes compares a Python version of `Choose` with @eq:drch-bipartite over a range of densities. The mean of $\lvert U \rvert$ stays above the bound. The bound subtracts $\binom{n}{2} (m/n)^t$, as if every pair were bad. In these graphs few pairs are bad, so the deletion step removes almost nothing.

::: figure fig:drch-sizes {fig=d4-drch-sizes width=1}
Random bipartite graphs with $n = 200$ vertices in each part and edge probability $p$, with $r = 2$, $m = 10$ and $t = 3$, the best $t$ for every $p$ here. The curve is the bound @eq:drch-bipartite with $e = p n^2$. The dots are the mean of $\lvert U \rvert$ over 20 runs (seeds 1 to 20), from $6.85$ at $p = 0.3$ to $104$ at $p = 0.8$.
:::

::: check chk:drch-lemma
1. In the proof, why does no set of $r$ vertices of $U$ have fewer than $m$ common neighbors?
2. For $n = 1000$, $d = 300$, $r = 2$ and $m = 20$, what do @thm:drch-lemma and its proof give at $t = 3$?
3. Why does a larger $t$ not always give a larger set?
:::
