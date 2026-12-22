---
title: Sparse random graphs
---

Now let $p = c/n$ with a constant $c > 0$, so a degree tends to the Poisson law with mean $c$ by @thm:poisson-limit. This section treats $c < 1$, and the short cycles for all $c$.

## Small components and few cycles

A set $S$ of $k$ vertices is a tree component when it carries one of the $k^{k - 2}$ trees and no other pair that meets $S$ is an edge. So for fixed $k$ the mean number of tree components with $k$ vertices is
$$ \binom{n}{k} k^{k - 2} p^{k - 1} (1 - p)^{k(n - k) + \binom{k}{2} - k + 1} \sim n \, \frac{k^{k - 2} c^{k - 1} e^{-ck}}{k!} , $$ {#eq:gnp-tree-components}
and $k/n$ times it gives the dots of @fig:gnp-sparse.

::: figure fig:gnp-sparse {fig=d4-gnp-sparse width=1}
One sample of $G(1000, 0.5/1000)$ (seed 2026). (a) The eight largest components, all trees. (b) The fraction of the vertices in components with $k$ vertices (bars) against the limit $k^{k - 1} c^{k - 1} e^{-ck} / k!$ (dots).
:::

::: theorem thm:gnp-subcritical (The subcritical phase) {lean="none: exploration of components and branching estimates; the proof is long"}
Let $0 < c < 1$, let $p = c/n$, and let $\alpha = c - 1 - \ln c$. Then $\alpha > 0$, and for every constant $K > 1/\alpha$, whp

1. every component of $G(n, p)$ has at most one cycle, and
2. every component of $G(n, p)$ has at most $K \ln n$ vertices.
:::

The proof first rules out components with two cycles, and then shows that no component with at most one cycle is large. For $c$ near 1 the second step needs the pairs inside the set to be absent, and the first step makes this possible.

A theta graph is two vertices joined by three internally disjoint paths. A figure eight is two cycles with one common vertex. A dumbbell is two disjoint cycles and a path that joins them.

::: lemma lem:gnp-two-cycles (Two cycles in one component) {lean="none: a structural lemma on connected graphs with long case analysis"}
Let $F$ be a connected graph with $e_F \ge v_F + 1$. Then $F$ contains a theta graph, a figure eight or a dumbbell. Each of these with $k$ vertices has $k + 1$ edges, and its vertices can be listed as $v_1, \dots, v_k$ so that $v_1 v_2, \dots, v_{k - 1} v_k$ are edges and the two other edges are $v_1 v_a$ and $v_k v_b$ for some $a, b$.
:::

::: proof
A spanning tree $T$ of $F$ misses two edges $f_1, f_2$ of $F$. Let $C_i$ be the cycle of $T + f_i$; $f_2$ lies on $C_2$ but not on $C_1$. If $C_1$ and $C_2$ are disjoint, a shortest path between them gives a dumbbell. With one common vertex they form a figure eight. Otherwise, follow $C_2$ from $f_2$ both ways until it meets $C_1$; this path and $C_1$ form a theta graph.

A figure eight of cycles of lengths $a$ and $b$ has $a + b - 1$ vertices and $a + b$ edges. A dumbbell or a theta graph adds a path with $l$ edges and $l - 1$ new vertices to two cycles or to one cycle. So each shape has one more edge than vertex. For the list in a figure eight with common vertex $x$, start next to $x$ on the first cycle, go around it to $x$, then around the second cycle. The edges left are $v_1 x$ and $v_k x$. For a dumbbell, start next to the end $x$ of the path on the first cycle, go around to $x$, along the path, and around the second cycle. Let a theta graph have ends $x, y$ and paths $P_1, P_2, P_3$, where only $P_3$ may be a single edge. List the inside of $P_3$ from $y$, then $x$, the inside of $P_1$, $y$ and the inside of $P_2$. The edges left are $v_1 y$ and $v_k x$.
:::

::: proof
Proof of @thm:gnp-subcritical. $g(c) = c - 1 - \ln c$ has $g(1) = 0$ and $g' < 0$ on $(0, 1)$, so $\alpha > 0$.

Step 1. By @lem:gnp-two-cycles a component with two cycles contains a shape with $k$ vertices and $k + 1$ edges, given by a list of $k$ vertices and $a, b \in [k]$. So the probability is at most
$$ \sum_{k \ge 3} n^k k^2 \Big( \frac{c}{n} \Big)^{k + 1} = \frac{c}{n} \sum_{k \ge 3} k^2 c^k = O\Big( \frac{1}{n} \Big) , $$
since $c < 1$.

Step 2. Let $E_k$ be the mean number of components with $k$ vertices and at most one cycle. There are at most $k^{k - 2} \binom{k}{2} \le k^k / 2$ connected graphs on $k$ vertices with one cycle, and a component with $j \le k$ edges needs the other pairs that meet it to be absent. Hence
$$ E_k \le \binom{n}{k} \Big( k^{k - 2} p^{k - 1} + \frac{k^k p^k}{2} \Big) (1 - p)^{kn - k^2/2 - 3k/2} . $$
Now $\binom{n}{k} \le n^k e^{-k(k - 1)/(2n)} (e/k)^k$, and the last factor is at most $e^{-ck} e^{c k^2 / (2n) + 3ck/(2n)}$. The terms in $k^2/(2n)$ add up to $-(1 - c) k^2/(2n) \le 0$, and the others to at most 2. The middle factor is at most $k^k c^k n^{-k} (n/c + n)$. Together,
$$ E_k \le e^2 \Big( \frac{1}{c} + 1 \Big) n \, \big( c e^{1 - c} \big)^k = A \, n \, e^{-\alpha k} , \qquad A = e^2 \Big( \frac{1}{c} + 1 \Big) , $$
since $c e^{1 - c} = e^{\ln c + 1 - c} = e^{-\alpha}$. Sum over $k \ge K \ln n$:
$$ \sum_{k \ge K \ln n} E_k \le \frac{A \, n \, e^{-\alpha K \ln n}}{1 - e^{-\alpha}} = \frac{A}{1 - e^{-\alpha}} \, n^{1 - \alpha K} \to 0 , $$
since $\alpha K > 1$. With step 1 this proves part 2.
:::

The constant $1/\alpha$ is right: the largest component has $(1 + o(1)) \ln n / \alpha$ vertices whp [@erdosrenyi1960]. For $n = 1000$ a correction of order $\ln \ln n / \alpha$ is still large, so the largest component in @fig:gnp-sparse has 11 vertices and not $\ln n / \alpha = 35.8$.

::: pitfall pit:gnp-not-forest (Small components are not all trees)
@thm:gnp-subcritical does not say that $G(n, c/n)$ is a forest. The mean number of cycles tends to $\sum_{k \ge 3} c^k/(2k) > 0$, and the probability of a forest tends to a limit below 1.
:::

## Short cycles

::: proposition prop:gnp-cycles-poisson (Short cycles are Poisson) {lean="none: rests on the method of moments"}
Let $c > 0$, $p = c/n$, and let $Y_k$ be the number of cycles of length $k$ in $G(n, p)$, for a fixed $k \ge 3$. Then $Y_k$ tends in law to the Poisson law with mean $\lambda_k = c^k / (2k)$. In particular $\mathbb{P}(G(n, c/n) \text{ has no triangle}) \to e^{-c^3/6}$.
:::

::: proof
Fix $r \ge 1$. $Y_k^{\underline{r}}$ counts the ordered $r$-tuples of distinct present $k$-cycles. A tuple with union $F$ is present with probability $p^{e_F}$.

Tuples of disjoint cycles have $e_F = kr$, and there are between $n^{\underline{kr}}/(2k)^r$ and $(n^{\underline{k}}/(2k))^r$ of them, so they contribute $\lambda_k^r + o(1)$, as in @prop:altr-short-cycles.

In any other tuple two cycles share a vertex, and their component of $F$ has more edges than vertices, while every other component has at least as many. So $e_F \ge v_F + 1$. With $n^v$ choices of the vertices and a constant number $D_v$ of tuples on them, these contribute at most
$$ \sum_{v \le kr} D_v \, n^v \Big( \frac{c}{n} \Big)^{v + 1} = O\Big( \frac{1}{n} \Big) . $$
So @prop:gnp-factorial-moments applies.
:::

So "contains a triangle" has a coarse threshold $1/n$. The same proof shows that $Y_3, \dots, Y_L$ tend jointly to independent Poisson variables, and for $c < 1$ the probability of a forest tends to $\sqrt{1 - c}\, e^{c/2 + c^2/4}$ [@erdosrenyi1960].

::: check chk:gnp-sparse
1. Compute $\alpha = c - 1 - \ln c$ for $c = 1/2$ and $c = 0.9$. How large may the components of $G(10^6, c/10^6)$ be by @thm:gnp-subcritical?
2. Find the limit mean number of tree components with 2 vertices in $G(n, c/n)$ from @eq:gnp-tree-components, and check it against the mean number of isolated edges, $\binom{n}{2} p (1 - p)^{2n - 4}$.
3. What is the limit probability that $G(n, 2/n)$ has no cycle of length 4?
:::
