---
title: Subdivisions in dense graphs
---

A [[graph-subdivision|subdivision]] of a graph $F$ replaces each edge of $F$ by a path, and the paths have no inner vertices in common (@def:kur-subdivision). The vertices of $F$ are the branch vertices. When each path has exactly two edges, the result is the [1-subdivision]{.idx} of $F$. It has one new vertex on each edge of $F$, and each new vertex has degree 2.

The 1-subdivision of $F$ is bipartite. One part is $V(F)$, and the other part holds the new vertices, each with 2 neighbors in the first part. So @lem:drch-embedding applies with $r = 2$. For $F = K_k$ the first part has $a = k$ vertices, and the second part has $b = \binom{k}{2}$ vertices. @fig:drch-subdivision shows $K_5$ and its 1-subdivision.

::: figure fig:drch-subdivision {fig=d4-drch-subdivision width=1}
(a) The complete graph $K_5$, with its 5 vertices in the accent color. (b) Its 1-subdivision: each of the 10 edges has a new vertex in the middle, drawn small and gray. The 1-subdivision has 15 vertices and 20 edges.
:::

Bollobás and Thomason, and independently Komlós and Szemerédi, proved that $c p^2 n$ edges force a subdivision of $K_p$ in a graph with $n$ vertices. So a graph with $\varepsilon n^2$ edges has a subdivision of a complete graph of order $\sqrt{n}$, but the paths can be long. Erdős asked whether $\varepsilon n^2$ edges force a 1-subdivision of a complete graph of order $c \sqrt{n}$, with $c$ depending only on $\varepsilon$ [@foxsudakov2011, Section 3.2]. Dependent random choice gives a short proof.

::: theorem thm:drch-subdivision (1-subdivisions of complete graphs) {lean="none: rests on dependent random choice and an embedding; the proof is long"}
Let $G$ be a graph with $n$ vertices and at least $\varepsilon n^2$ edges, where $\varepsilon > 0$. Then $G$ contains the 1-subdivision of $K_k$ for every integer $k$ with $1 \le k \le \varepsilon^{3/2} \sqrt{n}$.
:::

::: proof
The case $k = 1$ holds, since $G$ has a vertex. Let $k \ge 2$. Since $G$ has fewer than $n^2/2$ edges, $\varepsilon < 1/2$. The average degree is $d \ge 2 \varepsilon n$. Let $r = 2$, $a = k$, and let $m = k + \binom{k}{2}$, the number of vertices of the 1-subdivision. Then $m \le k^2 \le \varepsilon^3 n$.

Let $t$ be the least positive integer with $\varepsilon^t \le \sqrt{2/n}$. It exists, since $\varepsilon < 1$. Let $y = \varepsilon^t$, so that $n y^2 \le 2$. The left side of @eq:drch-condition is at least
$$ \frac{(2 \varepsilon n)^t}{n^{t-1}} - \frac{n^2}{2} \left( \frac{\varepsilon^3 n}{n} \right)^t = 2^t n y - \frac{n y}{2} \cdot n y^2 \ge 2^t n y - n y \ge n y . $$
If $t = 1$, then $n y = \varepsilon n \ge \varepsilon^{3/2} \sqrt{n} \ge k$. If $t \ge 2$, then $\varepsilon^{t-1} > \sqrt{2/n}$ by the choice of $t$. So $n y > \varepsilon \sqrt{2n} > \varepsilon^{3/2} \sqrt{n} \ge k$. In both cases the condition @eq:drch-condition holds with $a = k$.

By @thm:drch-lemma, $G$ has a set $U$ of at least $k \ge 2$ vertices in which every 2 vertices have at least $m = k + \binom{k}{2}$ common neighbors. So $\lvert U \rvert \ge \max(k, 2)$, and @lem:drch-embedding gives the 1-subdivision of $K_k$.
:::

The survey of Fox and Sudakov takes $t = \log n / (2 \log (1/\varepsilon))$, which need not be an integer, and the case $t \ge 2$ above handles the rounding.

@fig:drch-subdivision-embed shows the embedding step for $k = 4$. The 1-subdivision of $K_4$ has $4 + 6 = 10$ vertices, so each pair of $U$ needs 10 common neighbors.

::: figure fig:drch-subdivision-embed {fig=d4-drch-subdivision-embed width=1}
A graph with a set $U = \{u_1, \dots, u_4\}$ and 12 more vertices $w_1, \dots, w_{12}$ on the bottom row, from left to right, in which $u_i$ is adjacent to every $w_j$ with $j \ne i$. Each pair of $U$ has 10 common neighbors. The six pairs of $U$, in lexicographic order, take the middle vertices $w_3, w_2, w_5, w_1, w_6, w_7$, and the thick edges form the 1-subdivision of $K_4$.
:::

## How good is the bound?

The theorem gives order $\varepsilon^{3/2} \sqrt{n}$. Alon, Krivelevich and Sudakov [@alonkrivelevichsudakov2003] proved more with a longer form of dependent random choice. A graph with $n$ vertices and $\varepsilon n^2$ edges contains the 1-subdivision of a complete graph of order $\varepsilon \sqrt{n}$, up to a constant factor [@foxsudakov2011, Theorem 8.1]. This answers the question of Erdős.

The power 1 of $\varepsilon$ cannot be lowered [@foxsudakov2011, Section 8]. Suppose that, for a fixed $t \ge 1$, every such graph contains the 1-subdivision of a complete graph of order $\varepsilon^{1 - 1/t} \sqrt{n}$. Take the random graph $G(n, p)$ with $p = n^{-1/2 - 1/(2t)}$. It has about $p n^2 / 2$ edges, so $\varepsilon$ is about $p/2$, and the order $\varepsilon^{1 - 1/t} \sqrt{n}$ grows like $n^{1/(2t^2)}$. But the expected number of 1-subdivisions of $K_{2t+2}$ in $G(n, p)$ tends to 0, so with high probability there is none. @exr:drch-subdivision-random gives the count.

The method also handles other graphs than $K_k$. Let $F$ be a graph with $f \ge 2$ vertices and $q$ edges. Its 1-subdivision is bipartite with $r = 2$, and it has $f + q$ vertices. The proof above finds it in every graph with $n$ vertices and $\varepsilon n^2$ edges when $f + q \le \varepsilon^3 n$ and $f \le \varepsilon \sqrt{n}$ (@exr:drch-subdivision-general).

::: check chk:drch-subdivisions
1. Why is the 1-subdivision of a graph bipartite, and which part has degree 2?
2. In the proof, why is $\varepsilon < 1/2$, and why does this make the least $t$ exist?
3. For $n = 10^6$ and $\varepsilon = 1/4$, which $k$ does @thm:drch-subdivision allow?
:::
