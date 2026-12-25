---
title: How many graphs have no triangle?
---

## The first numbers

Let $n \ge 1$. There are $2^{\binom n2}$ graphs on the vertex set $[n]$. For $n \le 7$ a program can look at all of them (@sec:hcon-computing). It finds these numbers.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| all graphs | 1 | 2 | 8 | 64 | 1024 | $32\,768$ | $2\,097\,152$ |
| without a triangle | 1 | 2 | 7 | 41 | 388 | 5789 | $133\,501$ |
| bipartite | 1 | 2 | 7 | 41 | 376 | 5177 | $103\,237$ |

A bipartite graph has no triangle, so the last row is at most the row above it. For $n = 5$ the difference is 12. These are the 12 cycles of length 5 on $[5]$. For $n = 7$ about 77 percent of the graphs without a triangle are bipartite.

How do the numbers grow? Each subgraph of the Turán graph $T_2(n)$ is bipartite. This graph has $\lfloor n^2/4 \rfloor$ edges, so there are at least
$$ 2^{\lfloor n^2/4 \rfloor} $$ {#eq:hcon-lower}
graphs on $[n]$ without a triangle. By Mantel's theorem (@thm:tur-mantel) no graph without a triangle has more than $\lfloor n^2/4 \rfloor$ edges. But this gives only a weak upper bound for their number. A set of $\binom n2$ pairs has far more than $2^{n^2/4}$ subsets with $\lfloor n^2/4 \rfloor$ members, in fact $2^{\binom n2}$ up to a factor that is a power of $n$.

@fig:hcon-counts shows the binary logarithms of the counts, divided by $\binom n2$. The bound @eq:hcon-lower says that no value is below $\frac12$. Do the values tend to $\frac12$?

::: figure fig:hcon-counts {fig=d7-hcon-counts width=0.8}
For $n = 2, \dots, 7$ the values $\log_2 F / \binom n2$, where $F$ is the number of graphs on $[n]$ without a triangle (filled points) or the number of bipartite graphs on $[n]$ (hollow points). The two values are equal for $n \le 4$. The dashed line has the height $\frac12$, the limit of both sequences for $n \to \infty$ (@thm:hcon-count).
:::

## A short list

Suppose that we had a list of $M$ graphs on $[n]$ such that each graph without a triangle is a subgraph of a graph on the list. Suppose also that each graph on the list has at most $\big( \frac14 + \varepsilon \big) n^2$ edges. A graph with $m$ edges has $2^m$ subgraphs with the same vertices. So the number of graphs without a triangle is at most
$$ M \cdot 2^{(1/4 + \varepsilon) n^2} . $$ {#eq:hcon-short-list}
If $M = 2^{o(n^2)}$, this is close to the lower bound @eq:hcon-lower. So we look for a short list.

::: example ex:hcon-five (Five vertices)
A graph without a triangle is *maximal* if each new edge makes a triangle. Each graph without a triangle lies in a maximal one, so the maximal ones are a list. On five vertices there are three of them up to isomorphism: the star $K_{1,4}$, the graph $K_{2,3}$ and the cycle $C_5$. With names on the vertices there are 5 stars, 10 graphs $K_{2,3}$ and 12 cycles. So 27 graphs contain all 388.
:::

The maximal graphs are the shortest list if all graphs on the list must be without a triangle, since each maximal graph must be on it. But this list is too long.

::: proposition prop:hcon-many-maximal (Many maximal graphs)
Let $n$ be a multiple of 4. Then each list of triangle-free graphs on $[n]$ that together contain all triangle-free graphs on $[n]$ has at least $2^{n^2/8}$ members.
:::

::: proof
Split $[n]$ into $n/4$ pairs $\{x_i, x_i'\}$ and $n/2$ vertices $y_j$. Join $x_i$ to $x_i'$ for each $i$. For each $i$ and each $j$ join $y_j$ to exactly one of $x_i$ and $x_i'$. There are $\frac n4 \cdot \frac n2$ such choices, so we get $2^{n^2/8}$ graphs. None has a triangle: a triangle has at most one of the vertices $y_j$, because they are not joined to each other. So it contains two joined vertices among the others, and these are $x_i$ and $x_i'$ for some $i$. But no $y_j$ is joined to both.

Let $G_1 \ne G_2$ be two of these graphs. For some $i$ and $j$ the vertex $y_j$ is joined to $x_i$ in one of them and to $x_i'$ in the other. A graph that contains both $G_1$ and $G_2$ contains the triangle $x_i x_i' y_j$. So each member of the list contains at most one of the $2^{n^2/8}$ graphs.
:::

So the graphs on a short list must have triangles. They may have a few. By @lem:tstb-far with $D = 0$ a graph with more than $\big( \frac14 + \varepsilon \big) n^2$ edges has at least $\frac{\varepsilon}{6} n^3$ triangles. So a graph with fewer than $\frac{\varepsilon}{6} n^3$ triangles has at most $\big( \frac14 + \varepsilon \big) n^2$ edges, and @eq:hcon-short-list works for it.

We can now say what we want. For each $\varepsilon > 0$ we look for a list of $2^{o(n^2)}$ graphs on $[n]$, each with fewer than $\varepsilon n^3$ triangles. Together they must contain all triangle-free graphs on $[n]$. @cor:hcon-number gives it with at most $n^{C n^{3/2}}$ graphs, where $C$ depends only on $\varepsilon$.

## The idea

How can so few graphs be enough? A graph $I$ on $[n]$ without a triangle is a set of pairs. We ask questions of the form "is the pair $xy$ an edge of $I$?" We choose each question after the answers to the earlier ones, and we prefer pairs that lie in many triangles.

Each answer "yes" is useful. If $xy$ and $xz$ are edges, then $yz$ is not. So after some answers "yes" many other pairs are excluded, and we need not ask about them. Each answer "no" is useful in another way: it removes a pair that lies in many triangles. A small number of answers "yes" is enough to exclude a fixed part of all pairs. We write down only these edges. They are a small set $S \subseteq I$, the *fingerprint*. The pairs that are not excluded are the *container*.

The point is that $S$ decides everything. If we know $S$, we can repeat all questions, since the answer is "yes" exactly for the members of $S$. So there are at most as many containers as there are small sets $S$. This is the whole reason why the list is short.

The method needs no geometry of triangles. It needs a set of points, here the pairs, and a system of forbidden subsets, here the triangles. @sec:hcon-graphs treats forbidden subsets with two points, which are the edges of a graph. @sec:hcon-lemma and @sec:hcon-proof treat the general case. @sec:hcon-main proves the milestone, and @sec:hcon-counting to @sec:hcon-applications have its uses.

::: check chk:hcon-opening
1. There are 41 graphs on $[4]$ without a triangle. How many maximal ones are there on $[4]$, and which are they?
2. Why is a list of graphs with at most $\big( \frac14 + \varepsilon \big) n^2$ edges not useful if it has $2^{n^2/4}$ members?
3. In the proof of @prop:hcon-many-maximal, is each of the $2^{n^2/8}$ graphs maximal?
:::
