---
title: Sparse random graphs
---

Now let $p = c/n$ with a constant $c > 0$. The degree of a vertex is binomial with mean about $c$, and tends to the Poisson law with mean $c$ by @thm:poisson-limit. The shape of the components depends on whether $c < 1$ or $c > 1$. This section treats $c < 1$ and the short cycles for all $c$.

## Small components and few cycles

The count of trees in the proof of @thm:gnp-connectivity also works at $p = c/n$. A set $S$ of $k$ vertices is a tree component when the graph on $S$ is a tree and no other pair that meets $S$ is an edge. There are $k^{k - 2}$ trees on $S$, and the pairs that meet $S$ but are not edges of the tree number $k(n - k) + \binom{k}{2} - (k - 1)$. So for fixed $k$ the mean number of tree components with $k$ vertices is
$$ \binom{n}{k} k^{k - 2} p^{k - 1} (1 - p)^{k(n - k) + \binom{k}{2} - k + 1} \sim n \, \frac{k^{k - 2} c^{k - 1} e^{-ck}}{k!} , $$ {#eq:gnp-tree-components}
since $\binom{n}{k} \sim n^k / k!$ and the last factor tends to $e^{-ck}$. Multiply by $k/n$ to get the dots of @fig:gnp-sparse.

::: figure fig:gnp-sparse {fig=d4-gnp-sparse width=1}
One sample of $G(1000, 0.5/1000)$ with the seed 2026, with 249 edges. (a) The eight largest components, with 11, 7, 6, 5, 5, 5, 5 and 5 vertices. All components of this sample are trees. (b) The fraction of the vertices in components with $k$ vertices, as bars, against the limit $k^{k - 1} c^{k - 1} e^{-ck} / k!$, as dots.
:::

::: theorem thm:gnp-subcritical (The subcritical phase)
Let $0 < c < 1$, let $p = c/n$, and let $\alpha = c - 1 - \ln c$. Then $\alpha > 0$, and for every constant $K > 1/\alpha$, whp

1. every component of $G(n, p)$ has at most one cycle, and
2. every component of $G(n, p)$ has at most $K \ln n$ vertices.
:::

The proof first rules out components with two cycles, and then shows that no component with at most one cycle is large. The count of @thm:gnp-connectivity by itself does not suffice for $c$ near 1, because it ignores the pairs inside the set. The second step asks these pairs to be absent, and the first step makes this possible.

A graph that is connected and has more edges than vertices contains one of three small shapes. A theta graph is made of two vertices joined by three paths with no common inner vertex. A figure eight is two cycles with exactly one common vertex. A dumbbell is two disjoint cycles and a path that joins them and meets them only at its ends.

::: lemma lem:gnp-two-cycles (Two cycles in one component)
Let $F$ be a connected graph with $e_F \ge v_F + 1$. Then $F$ contains a theta graph, a figure eight or a dumbbell. Each of these with $k$ vertices has $k + 1$ edges, and its vertices can be listed as $v_1, \dots, v_k$ so that $v_1 v_2, \dots, v_{k - 1} v_k$ are edges and the two other edges are $v_1 v_a$ and $v_k v_b$ for some $a, b$.
:::

::: proof
Let $T$ be a spanning tree of $F$. It has $v_F - 1$ edges, so $F$ has two edges $f_1, f_2$ outside $T$. Let $C_i$ be the cycle of $T + f_i$. Then $f_2$ lies on $C_2$ but not on $C_1$. If $C_1$ and $C_2$ have no common vertex, a shortest path from $C_1$ to $C_2$ in $F$ gives a dumbbell. If they have exactly one common vertex, they form a figure eight. If they have two or more common vertices, follow $C_2$ from $f_2$ in both directions until it first meets $C_1$. This gives a path that leaves $C_1$ at one vertex and returns at another, with no inner vertex on $C_1$. With $C_1$ it forms a theta graph.

A figure eight of two cycles of lengths $a$ and $b$ has $a + b - 1$ vertices and $a + b$ edges. A dumbbell adds a path with $l$ edges and $l - 1$ new vertices, and a theta graph is a cycle plus a path with $l$ edges and $l - 1$ inner vertices. So each shape with $k$ vertices has $k + 1$ edges. For the list, take a figure eight with the common vertex $x$. Start at a neighbor $v_1$ of $x$ on the first cycle, go around that cycle to $x$, then around the second cycle to the last vertex before $x$. The two edges left are $v_1 x$ and $v_k x$. For a dumbbell, start next to the end $x$ of the joining path on the first cycle, go around to $x$, along the path to its other end $y$, and around the second cycle. Take a theta graph with ends $x, y$ and paths $P_1, P_2, P_3$, where $P_3$ may be a single edge and $P_1, P_2$ have inner vertices. Go along the inside of $P_3$ from $y$ to $x$, then $x$, the inside of $P_1$, $y$, and the inside of $P_2$ back toward $x$. The two edges left join $v_1$ to $y$ and $v_k$ to $x$.
:::

::: proof
Proof of @thm:gnp-subcritical. The function $g(c) = c - 1 - \ln c$ has $g(1) = 0$ and $g'(c) = 1 - 1/c < 0$ for $c < 1$, so $\alpha = g(c) > 0$.

Step 1. A component with two cycles has more edges than vertices. So by @lem:gnp-two-cycles the graph contains a shape $F$ with $k$ vertices and $k + 1$ edges, described by a list of $k$ distinct vertices and two indices $a, b$ in $[k]$. There are at most $n^k k^2$ such descriptions, and each shape is present with probability $p^{k + 1}$. So the probability of a component with two cycles is at most
$$ \sum_{k \ge 3} n^k k^2 \Big( \frac{c}{n} \Big)^{k + 1} = \frac{c}{n} \sum_{k \ge 3} k^2 c^k = O\Big( \frac{1}{n} \Big) , $$
since $c < 1$. This proves part 1.

Step 2. Let $E_k$ be the mean number of components with $k$ vertices that are trees or have exactly one cycle. A connected graph on $k$ vertices with one cycle is a spanning tree plus one edge, so there are at most $k^{k - 2} \binom{k}{2} \le k^k / 2$ of them. A component with $k$ vertices and $j$ edges also needs the other $k(n - k) + \binom{k}{2} - j$ pairs that meet $S$ to be absent, and $j \le k$. Hence
$$ E_k \le \binom{n}{k} \Big( k^{k - 2} p^{k - 1} + \frac{k^k p^k}{2} \Big) (1 - p)^{kn - k^2/2 - 3k/2} . $$
Now $\binom{n}{k} \le n^{\underline{k}} / k! \le n^k e^{-k(k - 1)/(2n)} (e/k)^k$, since $n^{\underline{k}} = n^k \prod_{i < k} (1 - i/n)$ and $k! \ge (k/e)^k$. The last factor is at most $e^{-ck} e^{c k^2 / (2n) + 3ck/(2n)}$. The terms with $k^2/(2n)$ in the exponents add up to $-(1 - c) k^2/(2n) \le 0$, and the other terms add up to at most $(1 + 3c)k/(2n) \le 2$. For the middle factor, $k^{k - 2} p^{k - 1} \le k^k c^k n^{-k} \cdot n/c$ and $k^k p^k / 2 \le k^k c^k n^{-k} \cdot n$. Together,
$$ E_k \le e^2 \Big( \frac{1}{c} + 1 \Big) n \, \big( c e^{1 - c} \big)^k = A \, n \, e^{-\alpha k} , \qquad A = e^2 \Big( \frac{1}{c} + 1 \Big) , $$
since $c e^{1 - c} = e^{\ln c + 1 - c} = e^{-\alpha}$. Sum over $k \ge K \ln n$:
$$ \sum_{k \ge K \ln n} E_k \le \frac{A \, n \, e^{-\alpha K \ln n}}{1 - e^{-\alpha}} = \frac{A}{1 - e^{-\alpha}} \, n^{1 - \alpha K} \to 0 , $$
since $\alpha K > 1$. Outside an event of probability $o(1)$, every component is a tree or has one cycle by step 1, and then none has more than $K \ln n$ vertices.
:::

The value $1/\alpha$ is the right constant: Erdős and Rényi showed that the largest component has $(1 + o(1)) \ln n / \alpha$ vertices whp [@erdosrenyi1960]. For $c = 0.5$ and $n = 1000$, $\ln n / \alpha = 35.8$, but the largest component in @fig:gnp-sparse has 11 vertices, since a correction of order $\ln \ln n / \alpha$ is large for small $n$. As $c \to 1$, $\alpha \to 0$ and the bound grows.

::: pitfall pit:gnp-not-forest (Small components are not all trees)
@thm:gnp-subcritical does not say that $G(n, c/n)$ is a forest. The mean number of cycles tends to $\sum_{k \ge 3} c^k/(2k) > 0$, and the graph is a forest with a probability that tends to a limit strictly between 0 and 1.
:::

## Short cycles

::: proposition prop:gnp-cycles-poisson (Short cycles are Poisson)
Let $c > 0$, $p = c/n$, and let $Y_k$ be the number of cycles of length $k$ in $G(n, p)$, for a fixed $k \ge 3$. Then $Y_k$ tends in law to the Poisson law with mean $\lambda_k = c^k / (2k)$. In particular $\mathbb{P}(G(n, c/n) \text{ has no triangle}) \to e^{-c^3/6}$.
:::

::: proof
By @prop:altr-short-cycles, $\mathbb{E} Y_k = n^{\underline{k}} p^k / (2k) \to c^k / (2k)$. Fix $r \ge 1$. The variable $Y_k^{\underline{r}}$ counts the ordered $r$-tuples $(A_1, \dots, A_r)$ of distinct $k$-cycles of $K_n$ that are all present. Let $F$ be the union of the $r$ cycles, so the tuple is present with probability $p^{e_F}$.

Tuples of pairwise vertex-disjoint cycles have $e_F = kr$. There are at most $(n^{\underline{k}}/(2k))^r$ and at least $n^{\underline{kr}}/(2k)^r$ of them, so they contribute a mean that tends to $(c^k / (2k))^r = \lambda_k^r$.

In any other tuple two of the cycles share a vertex. The component of $F$ that contains them holds two distinct cycles, so by the count of a spanning tree it has at least one more edge than vertices. Every other component of $F$ has at least as many edges as vertices, since it contains a cycle. So $e_F \ge v_F + 1$. For each $v \le kr$ the vertices of a union $F$ with $v_F = v$ are among $n^v$ ordered choices. The number of ways to write such a union as $r$ cycles on given $v$ vertices is a constant $D_v$ that depends on $k$ and $r$ only. These tuples contribute at most
$$ \sum_{v \le kr} D_v \, n^v \Big( \frac{c}{n} \Big)^{v + 1} = O\Big( \frac{1}{n} \Big) . $$
So $\mathbb{E}[Y_k^{\underline{r}}] \to \lambda_k^r$ for each $r$, and @prop:gnp-factorial-moments gives the Poisson limit. For $k = 3$, $\mathbb{P}(Y_3 = 0) \to e^{-c^3/6}$.
:::

So the property "contains a triangle" has a coarse threshold $1/n$ in the sense of @def:gnp-sharp-threshold: at $p = c/n$ its probability tends to $1 - e^{-c^3/6}$. The same proof shows that $Y_3, \dots, Y_L$ tend jointly to independent Poisson variables. With it, $\mathbb{P}(G(n, c/n) \text{ is a forest})$ tends to $\sqrt{1 - c}\, e^{c/2 + c^2/4}$ for $c < 1$ [@erdosrenyi1960], since $\sum_{k \ge 3} c^k/(2k) = -\tfrac12 \ln(1 - c) - c/2 - c^2/4$ and long cycles are rare by @prop:altr-short-cycles.

::: check chk:gnp-sparse
1. Compute $\alpha = c - 1 - \ln c$ for $c = 1/2$ and $c = 0.9$. How large may the components of $G(10^6, c/10^6)$ be by @thm:gnp-subcritical?
2. Find the limit mean number of tree components with 2 vertices in $G(n, c/n)$ from @eq:gnp-tree-components, and check it against the mean number of isolated edges, $\binom{n}{2} p (1 - p)^{2n - 4}$.
3. What is the limit probability that $G(n, 2/n)$ has no cycle of length 4?
:::
