---
title: The threshold of K_4
---

We now answer the question of the opening. Let $X$ be the number of copies of $K_4$ in $G(n, p)$, that is, the number of 4-sets of vertices that span all six edges. For a 4-set $S$, let $A_S$ be the event that $S$ spans a $K_4$. Then $\mathbb{P}(A_S) = p^6$ and
$$ \mu = \mathbb{E} X = \binom{n}{4} p^6 . $$ {#eq:smm-k4-mean}
The mean is of the order $n^4 p^6 = (p \, n^{2/3})^6$. So it tends to 0 when $p \ll n^{-2/3}$ and to infinity when $p \gg n^{-2/3}$. Here $p \ll q$ means $p/q \to 0$, and $p \gg q$ means $p/q \to \infty$. The first moment decides the first case, and the second moment decides the second.

## The theorem

::: theorem thm:smm-k4-threshold (The threshold of $K_4$)
Let $X$ be the number of copies of $K_4$ in $G(n, p)$, with $p = p(n)$.

1. If $p \, n^{2/3} \to 0$, then $X = 0$ whp.
2. If $p \, n^{2/3} \to \infty$, then $X > 0$ whp, and $X / \mathbb{E} X \to 1$ in probability.
:::

::: proof
1. By @eq:fmm-first-moment and @eq:smm-k4-mean, $\mathbb{P}(X > 0) \le \mu \le n^4 p^6 / 24 = (p \, n^{2/3})^6 / 24 \to 0$.

2. We may take $p \le 1$ and $n \ge 8$. We use @prop:smm-variance-indicators with the relation $S \sim T$ when $S \ne T$ and $\lvert S \cap T \rvert \ge 2$. If $\lvert S \cap T \rvert \le 1$, then $A_S$ and $A_T$ depend on disjoint sets of edges, so they are independent (@fig:smm-delta).

If $\lvert S \cap T \rvert = 2$, the union spans $6 + 6 - 1 = 11$ edges. To choose such an ordered pair, choose $S$, then the two common vertices in $\binom{4}{2} = 6$ ways, then two vertices of $T$ outside $S$ in $\binom{n - 4}{2}$ ways. If $\lvert S \cap T \rvert = 3$, the union spans $6 + 6 - 3 = 9$ edges, and there are $\binom{n}{4} \cdot 4 \cdot (n - 4)$ such pairs. So
$$ \Delta = \binom{n}{4} \Bigl( 6 \binom{n - 4}{2} p^{11} + 4 (n - 4) \, p^9 \Bigr) . $$
We divide by $\mu^2 = \binom{n}{4}^2 p^{12}$, and use $\binom{n}{4} = n(n - 1)(n - 2)(n - 3)/24$:
$$ \frac{\Delta}{\mu^2} = \frac{72 (n - 4)(n - 5)}{n (n - 1)(n - 2)(n - 3) \, p} + \frac{96 (n - 4)}{n (n - 1)(n - 2)(n - 3) \, p^3} \le \frac{72}{n^2 p} + \frac{96}{(n - 3)^3 p^3} . $$ {#eq:smm-k4-ratio}
For the first term, $n (n - 4)(n - 5) \le (n - 1)(n - 2)(n - 3)$, since the difference is $3n^2 - 9n - 6 \ge 0$. For the second term, $n - 4 \le n$.

Now let $c = p \, n^{2/3} \to \infty$. Then $n^2 p = c \, n^{4/3} \to \infty$ and $(n - 3)^3 p^3 \ge (np/2)^3 = c^3 n / 8 \to \infty$. Also $\mu \ge (n - 3)^4 p^6 / 24 \ge c^6 / 384 \to \infty$. By @prop:smm-variance-indicators, $\mathbb{P}(X = 0) \le 1/\mu + \Delta/\mu^2 \to 0$. The same bound on $\operatorname{Var} X / \mu^2$ and @eq:smm-concentration give $X / \mu \to 1$ in probability.
:::

So $n^{-2/3}$ is a threshold for the property "contains a $K_4$". Above it, almost every graph has about $\binom{n}{4} p^6$ copies. At $p = c \, n^{-2/3}$ both terms of @eq:smm-k4-ratio tend to 0, so $\Delta = o(\mu^2)$ holds even at the threshold. There the bound fails only because $\mu$ stays bounded.

@fig:smm-k4 shows $\mathbb{P}(X > 0)$ near the threshold for three values of $n$. The three curves are close, so the probability depends mainly on $c = p \, n^{2/3}$.

::: figure fig:smm-k4 {fig=d4-smm-k4 width=1}
The fraction of 200 sampled graphs $G(n, p)$ with $p = c \, n^{-2/3}$ that contain a $K_4$, for $n = 50$, 100 and 200, and $c = 0.5, 0.75, \dots, 3$. The fractions rise from 0 near $c = 1$ to 1 near $c = 2.5$. The dashed curve is $1 - \exp(-c^6/24)$.
:::

At $p = c \, n^{-2/3}$ with $c$ fixed, the count tends to a Poisson law with mean $c^6/24$, so the probability of a $K_4$ tends to $1 - e^{-c^6/24}$, the dashed curve. Chapter 4 states this limit, and Chapter 9 proves it.

## Other small graphs

The same argument works for any fixed graph $H$ with $v$ vertices and $e \ge 1$ edges. A copy of $H$ in $K_n$ is a subgraph isomorphic to $H$. There are $n (n - 1) \cdots (n - v + 1) / a_H$ copies, where $a_H$ is the number of automorphisms of $H$. So the number $X_H$ of copies of $H$ in $G(n, p)$ has the mean
$$ \mathbb{E} X_H = \frac{n (n - 1) \cdots (n - v + 1)}{a_H} \, p^e , $$ {#eq:smm-xh-mean}
which is of the order $n^v p^e$. It tends to 0 when $p \ll n^{-v/e}$, so then $X_H = 0$ whp. For $K_4$, $v/e = 4/6 = 2/3$. For a triangle, $v/e = 1$, and @exr:smm-triangle-threshold proves that $n^{-1}$ is the threshold. When a part of $H$ is denser than $H$ itself, the threshold is larger than $n^{-v/e}$, and @sec:smm-limits gives an example. Chapter 4 finds the threshold of every fixed graph.

P. Erdős and A. Rényi found these thresholds in 1960 [@erdosrenyi1960] for the graphs in which no part is denser than the whole graph.

## Counting the copies

A count over all 4-sets takes $\binom{n}{4}$ steps, and a faster count follows the neighbors.

::: algorithm alg:smm-count-k4 (Count the copies of $K_4$)
1. for each vertex $u$, and each neighbor $v > u$ of $u$: let $C$ be the set of the common neighbors $w > v$ of $u$ and $v$
2. for each $w \in C$: add to the total the number of vertices $x > w$ in $C$ that are adjacent to $w$
3. return the total
:::

Each copy $\{u, v, w, x\}$ with $u < v < w < x$ is counted once, at its least vertex $u$, then $v$, then $w$. The program `CountK4` keeps the neighbors of each vertex as a set of bits, so the common neighbors of two vertices are one bitwise AND.

```go file=examples/D4/secondmoment/secondmoment.go region=count-k4
total := 0
for u := 0; u < g.N; u++ {
    for _, v := range members(above(g.adj[u], u)) {
        c := above(and(g.adj[u], g.adj[v]), v)
        for _, w := range members(c) {
            total += count(above(and(c, g.adj[w]), w))
        }
    }
}
return total
```

The test checks that $K_9$ has $\binom{9}{4} = 126$ copies, and that the count agrees with the count over all 4-sets on 20 random graphs.

::: check chk:smm-k4
1. For $n = 1000$, at which $p$ is $\mathbb{E} X = 1$? Give $p$ as a multiple of $n^{-2/3}$.
2. In the proof of @thm:smm-k4-threshold, why are the pairs with $\lvert S \cap T \rvert = 1$ left out of $\Delta$?
3. Which term of @eq:smm-k4-ratio is larger when $p = n^{-1/2}$?
:::
