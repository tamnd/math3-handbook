---
title: How far can a triangle-free graph be from bipartite?
---

The bound $\frac{n^2}{4} - m$ of @thm:tstb-furedi is good for graphs with many edges. For a graph with $m = \frac{n^2}{8}$ edges it only says that we can delete all edges. In this section we look for a bound that is good for each $m$. For which $m$ is it largest, and which triangle-free graphs are the farthest from bipartite? The second question is open.

## Two ways to delete edges

The first way works for all graphs. By @prop:large-cut every graph with $m$ edges has a cut with at least $\frac{m}{2}$ edges. The other edges are at most $\frac{m}{2}$ in number, and without them the graph is bipartite.

The second way uses that there is no triangle. For a vertex $v$ the neighborhood $N(v)$ is an independent set. We delete all edges inside the complement $V \setminus N(v)$. A bipartite graph with the sides $N(v)$ and $V \setminus N(v)$ is left. If the degrees of the neighbors of $v$ are large, then few edges are deleted. Erdős, Faudree, Pach and Spencer took the mean over all $v$ [@erdosfaudree1988].

::: theorem thm:tstb-efps (Erdős, Faudree, Pach and Spencer)
Let $G$ be a graph with $n \ge 1$ vertices, $m$ edges and no triangle. Then $G$ becomes bipartite after the deletion of at most
$$ \min \left( \frac{m}{2},\; m - \frac{4m^2}{n^2} \right) $$ {#eq:tstb-efps}
edges. In particular at most $\frac{n^2}{16}$ deletions are always enough.
:::

::: proof
Plan: the first bound is the large cut. For the second one we compute the mean number of edges inside the complement of $N(v)$, and we take a vertex $v$ that is not worse than the mean.

The bound $\frac{m}{2}$ is @prop:large-cut. For the second bound let $R_v = V \setminus N(v)$. As $N(v)$ is independent, no edge has both ends in $N(v)$, so exactly $\sum_{u \in N(v)} d(u)$ edges have an end in $N(v)$. Therefore
$$ e(R_v) = m - \sum_{u \in N(v)} d(u) . $$
In the sum over all $v$ the term $d(u)$ occurs $d(u)$ times. With the inequality of Cauchy and Schwarz and @thm:handshake
$$ \frac{1}{n} \sum_v e(R_v) = m - \frac{1}{n} \sum_u d(u)^2 \le m - \frac{1}{n} \cdot \frac{(2m)^2}{n} = m - \frac{4m^2}{n^2} . $$
Some vertex $v$ has a value $e(R_v)$ that is at most the mean. We delete the edges inside $R_v$ for this $v$.

For the last statement let $c = m/n^2$. If $c \le \frac{1}{8}$, then $\frac{m}{2} \le \frac{n^2}{16}$. The function $c - 4c^2$ has the derivative $1 - 8c$, so it does not increase for $c \ge \frac{1}{8}$, and there it is at most $\frac{1}{8} - \frac{4}{64} = \frac{1}{16}$.
:::

@fig:tstb-efps shows the two bounds. They meet at $m = \frac{n^2}{8}$, where both are $\frac{n^2}{16}$.

::: figure fig:tstb-efps {fig=d7-tstb-efps width=0.85}
The two bounds of @thm:tstb-efps divided by $n^2$, as functions of $c = m/n^2$ for $0 \le c \le \frac{1}{4}$: the line $\frac{c}{2}$ and the curve $c - 4c^2$. They cross at $c = \frac{1}{8}$ with the value $\frac{1}{16}$. The smaller bound is drawn thick. The dotted line has the height $\frac{1}{25}$ of the conjecture, and the dot at $c = \frac{1}{5}$ is the blow-up of the pentagon.
:::

::: example ex:tstb-efps-pentagon (The blow-up of the pentagon)
Let $n = 10$ and $m = 20$. The two bounds are $\frac{20}{2} = 10$ and $20 - \frac{4 \cdot 400}{100} = 4$. By @ex:tstb-pentagon the graph needs exactly 4 deletions, so the second bound is reached. The same holds for each blow-up with parts of size $a$: here $m = 5a^2$ and $n = 5a$, and $5a^2 - \frac{4 \cdot 25a^4}{25a^2} = a^2$.
:::

## The conjecture of Erdős

Every known example needs at most $\frac{n^2}{25}$ deletions. Erdős conjectured that this is a theorem.

::: remark rem:tstb-conjecture (Conjecture of Erdős)
Every triangle-free graph with $n$ vertices becomes bipartite after the deletion of at most $\frac{n^2}{25}$ edges. This is open. If it is true, then it is best for each $n$ that is divisible by 5, because of the blow-up of the pentagon.
:::

The conjecture is true for graphs with many edges. For $m \ge \frac{n^2}{5}$ it follows from @thm:tstb-efps, by @exr:tstb-dense-conjecture. For small $m$ it is also true: if $m \le \frac{2n^2}{25}$, then $\frac{m}{2} \le \frac{n^2}{25}$. Between these two ranges the bound of the theorem is larger than $\frac{n^2}{25}$, as @fig:tstb-efps shows.

Balogh, Clemen and Lidický proved two results in this direction [@balogh2021]. We state them without a proof. Every triangle-free graph with $n$ vertices becomes bipartite after at most $\frac{n^2}{23.5}$ deletions. The conjecture holds if the number of edges is at most $0.2486 \binom{n}{2}$ or at least $0.3197 \binom{n}{2}$, for large $n$. In terms of $c = m/n^2$ these ranges are about $c \le 0.124$ and $c \ge 0.160$. Their proof uses flag algebras, the method of Chapter 10.

::: pitfall pit:tstb-two-questions (Two different questions)
The number of deletions is not largest near the maximal number of edges. The graph $K_{n/2, n/2}$ is bipartite and needs none. The graphs that are farthest from bipartite, as far as we know, have only $\frac{n^2}{5}$ edges. A statement "few edges below the maximum" is about the right end of @fig:tstb-efps, and the conjecture is about the highest point.
:::

::: check chk:tstb-bipartite-distance
1. A triangle-free graph has 20 vertices and 60 edges. What does @thm:tstb-efps give? What does the conjecture say?
2. Compute $e(R_v)$ for each vertex of the pentagon with one more vertex that is joined to one vertex of the pentagon.
3. Show that $m - \frac{4m^2}{n^2}$ is never larger than $\frac{n^2}{4} - m$. For which $m$ are the two numbers equal?
:::
