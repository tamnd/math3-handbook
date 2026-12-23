---
title: Densities and averages
---

Let $k \ge 2$. A graph is a 2-uniform hypergraph, and nothing in this section uses $k = 2$. So we work with [[uniform-hypergraph|k-uniform hypergraphs]] from here on. We write $\mathcal{G}$ for the host and $\mathcal{H}$ for the forbidden hypergraph, with $v(\mathcal{H})$ vertices and $e(\mathcal{H})$ edges.

A *copy* of $\mathcal{H}$ in $\mathcal{G}$ is a hypergraph that is isomorphic to $\mathcal{H}$, whose vertices are vertices of $\mathcal{G}$ and whose edges are edges of $\mathcal{G}$. The set of its vertices can hold more edges of $\mathcal{G}$, so a copy is not necessarily induced. If $\mathcal{G}$ has a copy of $\mathcal{H}$, we say that $\mathcal{G}$ contains $\mathcal{H}$. Otherwise $\mathcal{G}$ is *$\mathcal{H}$-free*.

::: definition def:esst-hypergraph-density (Turán density of a hypergraph)
Let $k \ge 2$, and let $\mathcal{H}$ be a $k$-uniform hypergraph with at least one edge. The number $\operatorname{ex}(n, \mathcal{H})$ is the largest number of edges of an $\mathcal{H}$-free $k$-uniform hypergraph on $n$ vertices. The **Turán density of a hypergraph** $\mathcal{H}$ is
$$ \pi(\mathcal{H}) = \lim_{n \to \infty} \frac{\operatorname{ex}(n, \mathcal{H})}{\binom{n}{k}} . $$
For a nonempty family $\mathcal{F}$ of $k$-uniform hypergraphs, each with at least one edge, $\operatorname{ex}(n, \mathcal{F})$ and $\pi(\mathcal{F})$ are defined in the same way with hypergraphs that contain no member of $\mathcal{F}$.
:::

The *density* of a $k$-uniform hypergraph on $n \ge k$ vertices is its number of edges divided by $\binom{n}{k}$. For $k = 2$ we get back @def:tur-turan-density. The limit exists for the same reason as there.

::: proposition prop:esst-density-exists (The quotient does not increase)
Let $\mathcal{F}$ be a nonempty family of $k$-uniform hypergraphs, each with at least one edge. For every $n \ge k$,
$$ \frac{\operatorname{ex}(n + 1, \mathcal{F})}{\binom{n+1}{k}} \le \frac{\operatorname{ex}(n, \mathcal{F})}{\binom{n}{k}} . $$
So the limit $\pi(\mathcal{F})$ exists, and $\pi(\mathcal{F}) \le \operatorname{ex}(n, \mathcal{F})/\binom{n}{k}$ for every $n \ge k$.
:::

::: proof
Let $\mathcal{G}$ be an $\mathcal{F}$-free hypergraph on $n + 1$ vertices with $e = \operatorname{ex}(n + 1, \mathcal{F})$ edges. Remove each vertex in turn. This gives $n + 1$ hypergraphs on $n$ vertices. Each is $\mathcal{F}$-free, so it has at most $\operatorname{ex}(n, \mathcal{F})$ edges. An edge of $\mathcal{G}$ survives when the removed vertex is not one of its $k$ vertices, so it survives $n + 1 - k$ times. So
$$ (n + 1 - k) \, e \le (n + 1) \operatorname{ex}(n, \mathcal{F}) . $$ {#eq:esst-average}
Since $(n + 1 - k) \binom{n+1}{k} = (n + 1) \binom{n}{k}$, division gives the inequality. A sequence of numbers in $[0, 1]$ that does not increase has a limit, and the limit is at most each term.
:::

The step from all $n$-sets to the whole is an average: the density of $\mathcal{G}$ is the mean of the densities of its induced subhypergraphs on $n$ vertices. More generally, let $k \le m \le n$, and let $\mathcal{G}[M]$ be the hypergraph of the edges of $\mathcal{G}$ inside a set $M$ of $m$ vertices. Each edge lies in $\binom{n-k}{m-k}$ of the $\binom{n}{m}$ sets, so
$$ \frac{e(\mathcal{G})}{\binom{n}{k}} = \frac{1}{\binom{n}{m}} \sum_{\lvert M \rvert = m} \frac{e(\mathcal{G}[M])}{\binom{m}{k}} . $$ {#eq:esst-mean}

::: example ex:esst-k4 (Bounds for $K_4$ from small cases)
A $K_4$-free graph on 5 vertices has at most $t_3(5) = 8$ edges, and on 8 vertices at most $t_3(8) = 21$. So
$$ \pi(K_4) \le \frac{8}{10} = \frac{4}{5} \qquad \text{and} \qquad \pi(K_4) \le \frac{21}{28} = \frac{3}{4} . $$
The true value is $\frac{2}{3}$. The bounds need no knowledge of large graphs: a finite check on 8 vertices gives a statement for all $n \ge 8$.
:::

@fig:esst-average shows how the quotient falls for three graphs. For $K_3$ and $K_4$ it falls to a positive limit. For the star $K_{1,3}$ an extremal graph has all degrees 2, so $\operatorname{ex}(n, K_{1,3}) = n$ for $n \ge 3$, and the quotient $2/(n-1)$ falls to 0.

::: figure fig:esst-average {fig=d7-esst-average width=1}
The quotient $\operatorname{ex}(n, H)/\binom{n}{2}$ for $4 \le n \le 30$ and $H = K_4$, $K_3$ and the star $K_{1,3}$. The values are $t_3(n)$, $\lfloor n^2/4 \rfloor$ and $n$, divided by $\binom{n}{2}$. The dashed lines are the limits $2/3$ and $1/2$. The limit for the star is $0$, the axis.
:::

::: pitfall pit:esst-below-limit (The density of an extremal graph is above the limit)
The quotient falls to $\pi(\mathcal{H})$ from above. So $\operatorname{ex}(n, \mathcal{H}) \ge \pi(\mathcal{H}) \binom{n}{k}$ for every $n \ge k$, and never less. For example $\operatorname{ex}(8, K_4) = 21 > \frac{2}{3} \cdot 28 \approx 18.7$. A hypergraph with density a little above $\pi(\mathcal{H})$ need not contain $\mathcal{H}$ when $n$ is small.
:::

## Supersaturation

By the definition, a hypergraph with density $\pi(\mathcal{H}) + \varepsilon$ and $n$ large has one copy of $\mathcal{H}$. In fact it has a positive part of all possible copies. This effect is called **supersaturation**. The proof has one idea: many $m$-sets are too dense, for a fixed $m$, and each of them gives a copy.

::: theorem thm:esst-supersaturation (Supersaturation)
Let $k \ge 2$, let $\mathcal{H}$ be a $k$-uniform hypergraph with $v$ vertices and at least one edge, and let $\varepsilon > 0$. There are $\delta > 0$ and $n_0$, which depend on $\mathcal{H}$ and $\varepsilon$, such that each $k$-uniform hypergraph $\mathcal{G}$ on $n \ge n_0$ vertices with at least $(\pi(\mathcal{H}) + \varepsilon) \binom{n}{k}$ edges has at least $\delta n^v$ copies of $\mathcal{H}$.
:::

::: proof
Write $\pi = \pi(\mathcal{H})$. By the definition of the limit there is an $m \ge v$ with $\operatorname{ex}(m, \mathcal{H}) \le (\pi + \frac{\varepsilon}{2}) \binom{m}{k}$. Fix the least such $m$, so $m$ depends only on $\mathcal{H}$ and $\varepsilon$. Let $n \ge n_0 = m$.

*Many dense sets.* Call a set $M$ of $m$ vertices *rich* if $\mathcal{G}[M]$ has density more than $\pi + \frac{\varepsilon}{2}$, and let $\alpha$ be the part of the $m$-sets that are rich. A rich set has density at most 1, and any other set at most $\pi + \frac{\varepsilon}{2}$. By @eq:esst-mean,
$$ \pi + \varepsilon \le \alpha \cdot 1 + (1 - \alpha) \left( \pi + \frac{\varepsilon}{2} \right) \le \alpha + \pi + \frac{\varepsilon}{2} . $$
So $\alpha \ge \frac{\varepsilon}{2}$.

*Many copies.* A rich set $M$ has more than $\operatorname{ex}(m, \mathcal{H})$ edges inside, so $\mathcal{G}[M]$ contains a copy of $\mathcal{H}$. A copy has $v$ vertices, so it lies inside exactly $\binom{n-v}{m-v}$ sets of size $m$. The number of copies is at least
$$ \frac{\varepsilon}{2} \cdot \frac{\binom{n}{m}}{\binom{n-v}{m-v}} = \frac{\varepsilon}{2} \cdot \frac{\binom{n}{v}}{\binom{m}{v}} \ge \frac{\varepsilon}{2 \, v^v \binom{m}{v}} \, n^v , $$
since $\binom{n}{m} \binom{m}{v} = \binom{n}{v} \binom{n-v}{m-v}$ and $\binom{n}{v} \ge (n/v)^v$ for $n \ge v$. Take $\delta = \varepsilon / (2 \, v^v \binom{m}{v})$.
:::

::: example ex:esst-rich (Rich sets in a graph with 8 vertices)
The graph of @fig:esst-supersaturation has 8 vertices and 19 edges, so its density is $19/28 \approx 0.679$. Let $\mathcal{H} = K_3$ and $m = 4$, with $\operatorname{ex}(4, K_3) = 4$. A set of 4 vertices with 5 or 6 edges contains a triangle. By @eq:esst-mean the mean number of edges in a 4-set is $6 \cdot 19/28 \approx 4.07$, so some 4-sets have at least 5 edges. The figure counts them.
:::

::: figure fig:esst-supersaturation {fig=d7-esst-supersaturation width=1}
Rich sets of 4 vertices. (a) A graph with 8 vertices and 19 edges: $K_{4,4}$ with the parts $\{1, 2, 3, 4\}$ and $\{5, 6, 7, 8\}$, and the edges $12$, $23$ and $56$. (b) One dot for each of the 70 sets of 4 vertices, in the column of its number of edges. The mean is $57/14 \approx 4.07$. The 20 sets with 5 or 6 edges are marked, and each of them contains a triangle.
:::

The number $\delta$ of the proof is small. For the triangle, @prop:tur-triangle-count is much better, and @exr:esst-delta-triangle compares the two. What we need later is only that $\delta$ is positive.

::: check chk:esst-density
1. Let $\operatorname{ex}(7, \mathcal{H}) = 20$ for a 3-uniform hypergraph $\mathcal{H}$. Which bounds do you get for $\operatorname{ex}(8, \mathcal{H})$ and for $\pi(\mathcal{H})$?
2. Why does the proof of @thm:esst-supersaturation need $m \ge v$?
3. A graph with $n$ vertices has density $\pi(H) + \varepsilon$. Why does it have at most $c \, n^{v(H)}$ copies of $H$, for a constant $c$ that depends only on $H$?
:::
