---
title: Counting and typical structure
---

## The number of H-free graphs

We can now answer the question of @sec:hcon-opening, and not only for triangles. A graph $H$ without edges is not interesting: for $n \ge v(H)$ each graph on $[n]$ contains it.

::: theorem thm:hcon-count (The number of $H$-free graphs)
Let $H$ be a graph with at least one edge, and let $F_n(H)$ be the number of $H$-free graphs on $[n]$. Then
$$ F_n(H) = 2^{\operatorname{ex}(n, H) + o(n^2)} \qquad (n \to \infty) . $$
:::

::: proof
*From below.* Take an $H$-free graph on $[n]$ with $\operatorname{ex}(n, H)$ edges. All its $2^{\operatorname{ex}(n, H)}$ subgraphs on $[n]$ are $H$-free. So $F_n(H) \ge 2^{\operatorname{ex}(n, H)}$ for all $n$.

*From above, if $H$ has a vertex of degree at least 2.* Let $\varepsilon > 0$. We use @cor:hcon-few-edges. Each $H$-free graph on $[n]$ is a subgraph of a container $f(S)$ with at most $(\pi(H) + \varepsilon) \binom n2$ edges, and $S$ has at most $C n^{2 - 1/m}$ edges with $m = m_2(H)$. As in the proof of @cor:hcon-number, there are at most $n^{2C n^{2-1/m}}$ containers. By @prop:esst-density-exists we have $\pi(H) \binom n2 \le \operatorname{ex}(n, H)$. So for all large $n$
$$ \log_2 F_n(H) \le 2 C n^{2 - 1/m} \log_2 n + \operatorname{ex}(n, H) + \varepsilon \binom n2 \le \operatorname{ex}(n, H) + \varepsilon n^2 . $$
Here $\varepsilon$ is any positive number, and this proves the claim.

*From above, if the largest degree of $H$ is 1.* Then $H$ consists of $s \ge 1$ separate edges and perhaps of isolated vertices. Let $n \ge v(H)$ and let $G$ be an $H$-free graph on $[n]$. Then $G$ does not have $s$ separate edges. Take a largest set of separate edges in $G$. It has at most $s - 1$ members, and each edge of $G$ meets one of them. So there is a set $Q$ of at most $2s - 2$ vertices that meets all edges of $G$. There are at most $n^j$ sets with $j$ vertices, so there are at most $(2s-1)\, n^{2s-2}$ choices of $Q$. For a given $Q$ there are at most $(2s-2) n$ pairs that meet $Q$. Hence
$$ F_n(H) \le (2s-1)\, n^{2s - 2}\, 2^{(2s-2) n} = 2^{o(n^2)} . $$
The number $\operatorname{ex}(n, H)$ is not negative, so the upper bound follows.
:::

For the triangle we have $\operatorname{ex}(n, K_3) = \lfloor n^2/4 \rfloor$. So both sequences in @fig:hcon-counts tend to $\frac12$. P. Erdős, P. Frankl and V. Rödl proved @thm:hcon-count in 1986 with the regularity lemma [@erdosfranklrodl1986].

::: remark rem:hcon-bipartite
Let $H$ be bipartite. Then $\operatorname{ex}(n, H) = o(n^2)$, and the theorem says only that $F_n(H) = 2^{o(n^2)}$. The error term can be much larger than $\operatorname{ex}(n, H)$. For $H = C_4$ the bound $2^{C n^{3/2}}$ in @thm:hcon-c4-free is far better. To get such a bound from containers, one needs a bound for the number of copies that depends on the number of edges of the container [@morrissaxton2016].
:::

## A typical triangle-free graph

How does a typical triangle-free graph look? For $n = 7$ about 77 percent of these graphs are bipartite. For large $n$ we show a weaker property for nearly all of them. A graph is *$t$-near to bipartite* if we can delete at most $t$ edges from it such that a bipartite graph remains. Each subgraph of a graph with this property has it too.

::: theorem thm:hcon-typical (Almost all triangle-free graphs are nearly bipartite)
Let $\varepsilon > 0$. The part of the triangle-free graphs on $[n]$ that are $\varepsilon n^2$-near to bipartite tends to 1 as $n \to \infty$.
:::

::: proof
Let $\eta = \frac{\varepsilon}{2}$ and $\varepsilon' = \frac{\varepsilon}{12}$. We may suppose that $\eta < \frac14$. We use @thm:hcon-containers for $H = K_3$ with $\varepsilon'$ in place of $\varepsilon$. Here $m_2(K_3) = 2$. So each triangle-free graph on $[n]$ lies in one of at most $n^{C' n^{3/2}}$ containers, and each container has fewer than $\varepsilon' n^3$ triangles.

Let $W$ be a container with $m$ edges, and let $D$ be the smallest number of edges whose deletion makes it bipartite. By @lem:tstb-far the graph $W$ has at least $\frac n6 \big( m + D - \frac{n^2}{4} \big)$ triangles. So
$$ D < \frac{n^2}{4} - m + 6 \varepsilon' n^2 . $$ {#eq:hcon-near}

*Containers with many edges.* If $m \ge \big( \frac14 - \eta \big) n^2$, then $D < (\eta + 6 \varepsilon') n^2 = \varepsilon n^2$. So $W$ is $\varepsilon n^2$-near to bipartite, and so are all its subgraphs.

*Containers with few edges.* All containers with $m < \big( \frac14 - \eta \big) n^2$ together contain at most
$$ n^{C' n^{3/2}} \cdot 2^{(1/4 - \eta) n^2} = 2^{(1/4 - \eta) n^2 + o(n^2)} $$
graphs. There are at least $2^{\lfloor n^2/4 \rfloor}$ triangle-free graphs on $[n]$. So the part of them that lies in containers with few edges is at most $2^{-\eta n^2 + o(n^2)}$, and this tends to 0. All others are $\varepsilon n^2$-near to bipartite.
:::

The proof used that the containers have few triangles, and not only few edges. A container need not be triangle-free, so the stability theorem for triangle-free graphs would not be enough. @lem:tstb-far allows a few triangles. Its proof counts, so the numbers in @eq:hcon-near are explicit.

More is true: almost all triangle-free graphs are bipartite. P. Erdős, D. Kleitman and B. Rothschild proved this in 1976 (see [@baloghmorris2018]). In the table of @sec:hcon-opening the part of the bipartite graphs falls from 1 to 0.77. By their theorem it tends to 1 in the end. So small cases can mislead.

::: check chk:hcon-counting
1. Let $H = K_4$. What does @thm:hcon-count say about $\log_2 F_n(K_4) / n^2$ for $n \to \infty$?
2. A container has $m = 0.24\, n^2$ edges and at most $0.001\, n^3$ triangles. How near to bipartite is it by @eq:hcon-near?
3. Why do the containers with few edges not matter in the proof of @thm:hcon-typical?
:::
