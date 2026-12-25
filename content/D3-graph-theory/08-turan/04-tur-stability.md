---
title: Stability
---

Mantel's theorem says that a graph with no triangle has at most $n^2/4$ edges, and that only one graph reaches the bound. Is a graph with no triangle and almost $n^2/4$ edges close to $K_{n/2, n/2}$? Chapter 5 built graphs with no triangle and a large chromatic number (@cor:vcol-triangle-free), so such graphs can be far from bipartite. This section shows that a large minimum degree rules them out.

## A degree condition

::: theorem thm:tur-andrasfai (Andrásfai, Erdős and Sós for triangles)
Let $G$ be a graph on $n$ vertices with no triangle and with minimum degree $\delta(G) > 2n/5$. Then $G$ is bipartite.
:::

::: proof
Suppose that $G$ is not bipartite. By @thm:bipartite-odd-cycle it has an odd cycle. Let $C$ be a shortest odd cycle, of length $\ell = 2k + 1$. Since $G$ has no triangle, $\ell \ge 5$.

First, $C$ has no chord. A chord would split $C$ into two shorter cycles, and since their lengths add up to $\ell + 2$, one of them is odd. So each vertex of $C$ has exactly two neighbours on $C$.

Second, each vertex $w$ outside $C$ has at most two neighbours on $C$. Let $a$ and $b$ be two neighbours of $w$ on $C$. They split $C$ into two paths of lengths $p$ and $q$ with $p + q = \ell$, so one of $p$ and $q$ is odd and the other even. The odd path and the path $a w b$ form an odd cycle, two edges longer than the odd path. This cycle is not shorter than $C$, so the odd path has length at least $\ell - 2$, and the even one has length at most 2. It is not 0, so it is 2: any two neighbours of $w$ on $C$ are at distance 2 along $C$. Three vertices of $C$ at pairwise distance 2 along $C$ would need $\ell = 6$, which is even. So $w$ has at most two neighbours on $C$.

Now count the edges at the vertices of $C$:
$$ \sum_{v \in C} \deg v \le 2\ell + 2(n - \ell) = 2n . $$
But each degree is more than $2n/5$, so the sum is more than $\ell \cdot 2n/5 \ge 2n$. This contradiction proves the theorem.
:::

::: lean thm:tur-andrasfai
:::

## The bound is sharp

::: proposition prop:tur-blowup (The blow-up of $C_5$)
Let $t \ge 1$. Replace each vertex of the 5-cycle by an independent set of $t$ vertices, and join every vertex of one set to every vertex of the next set around the cycle. The graph has $n = 5t$ vertices, no triangle, and every degree is $2t = 2n/5$. It is not bipartite.
:::

::: proof
Two vertices are adjacent only if their sets come from adjacent vertices of $C_5$. A triangle would come from three pairwise adjacent vertices of $C_5$, and $C_5$ has none. Each vertex has $t$ neighbours in each of the two neighbouring sets. One vertex from each set gives a 5-cycle, so the graph is not bipartite.
:::

::: lean prop:tur-blowup
:::

The graph is the [blow-up]{.idx} of $C_5$, drawn in @fig:tur-blowup. So the constant $2/5$ in @thm:tur-andrasfai cannot be lowered. Note what the theorem says in terms of edges. A graph with $\delta > 2n/5$ has more than $n^2/5$ edges, far below the $n^2/4$ of Mantel. A condition on the minimum degree is stronger than a condition on the edge count, and it gives the exact structure.

::: figure fig:tur-blowup {fig=d3-tur-blowup width=0.4}
The blow-up of $C_5$ with parts of size 2. Each vertex is adjacent to the four vertices of the two neighbouring parts, so $\delta = 4 = 2n/5$. The graph has no triangle, and the thick 5-cycle shows that it is not bipartite.
:::

## The general statement

The same paper treats $K_{r+1}$ for all $r$ [@andrasfai1974].

::: remark rem:tur-andrasfai-general (Andrásfai, Erdős and Sós)
Let $r \ge 2$. A graph on $n$ vertices with no $K_{r+1}$ and with
$$ \delta(G) > \frac{3r - 4}{3r - 1}\, n $$
is $r$-colorable. For $r = 2$ the constant is $2/5$. Take the blow-up of $C_5$ with parts of size $a$ and the graph $T_{r-2}(3a(r-2))$, and join every vertex of one to every vertex of the other. This graph is regular of degree $(3r-4)a$ on $(3r-1)a$ vertices, has no $K_{r+1}$, and needs $r + 1$ colors. So the constant is sharp.
:::

A second kind of stability counts edges, not degrees. Erdős and Simonovits proved that a graph with no $K_{r+1}$ and $t_r(n) - o(n^2)$ edges can be changed into $T_r(n)$ by adding and removing $o(n^2)$ edges. So the graphs close to extremal are close to the extremal graph. D7 Extremal Combinatorics, Chapter 1 proves this with an explicit bound for the number of changes.

::: check chk:tur-stability
1. Why does the proof of @thm:tur-andrasfai need a shortest odd cycle, not any odd cycle?
2. Show that the Petersen graph has no triangle and is not bipartite. Why does this not contradict @thm:tur-andrasfai?
3. Find a graph on 6 vertices with no triangle, $\delta = 2$, and not bipartite.
:::
