---
title: Independent sets
---

A graph with few edges has a large [[independent-set|independent set]]. A random set of vertices is a good start: if it is small enough, it holds few edges. We then remove one end of each edge inside the set, and what remains is independent.

::: theorem thm:altr-independent (Independent sets by deletion)
Let $G$ be a graph with $n$ vertices and average degree $d \ge 1$. Then
$$ \alpha(G) \ge \frac{n}{2d} . $$
:::

::: proof
The graph has $m = nd/2$ edges. Let $0 < p \le 1$, and put each vertex into a set $S$ with probability $p$, independently of the other vertices. Let $X = \lvert S \rvert$, and let $Y$ be the number of edges with both ends in $S$. Each vertex is in $S$ with probability $p$, and each edge has both ends in $S$ with probability $p^2$. By linearity of expectation,
$$ \mathbb{E}[X - Y] = np - m p^2 = np - \frac{nd}{2} p^2 . $$
Take $p = 1/d$, which is at most 1. Then $\mathbb{E}[X - Y] = n/d - n/(2d) = n/(2d)$. So for some outcome, $X - Y \ge n/(2d)$. Fix such an $S$, and remove one end of each edge inside $S$. At most $Y$ vertices go. The set that remains has at least $X - Y \ge n/(2d)$ vertices, and no edge has both ends in it.
:::

The choice $p = 1/d$ is the best for this proof. The function $np - ndp^2/2$ of $p$ has its maximum where its derivative $n - ndp$ is zero, at $p = 1/d$. @fig:altr-independent shows the two steps on a small graph.

::: figure fig:altr-independent {fig=d4-altr-independent width=1}
A graph with 16 vertices and 24 edges, so $d = 3$. (a) A random set $S$ with $p = 1/3$, in the accent color, and the three edges inside $S$, drawn thick. (b) One end of each thick edge is removed (hollow). The four vertices that remain form an independent set.
:::

D3 proved a better bound. By the theorem of Caro and Wei (@thm:tur-caro-wei),
$$ \alpha(G) \ge \sum_{v} \frac{1}{\deg(v) + 1} \ge \frac{n}{d + 1} , $$
and the second step is @cor:tur-independence. For large $d$ this is about twice the bound of @thm:altr-independent. The union of $n/(d + 1)$ disjoint copies of $K_{d + 1}$ shows that $n/(d + 1)$ is best possible. Turán's theorem (@thm:tur-turan) is the same fact for the complement: a graph with no $K_{r + 1}$ has at most as many edges as the Turán graph, and the complement of the Turán graph is a union of cliques.

So why the weaker proof? It needs only the mean of two counts, and it works where no ordering argument is known. @exr:altr-hypergraph-independent gives the version for sets of three vertices, and the girth proof of @sec:altr-girth removes cycles in the same way.

::: example ex:altr-independent-small (Two small graphs)
The Petersen graph has $n = 10$ and $d = 3$. @thm:altr-independent gives $\alpha \ge 10/6$, so $\alpha \ge 2$, and the bound of Caro and Wei gives $\alpha \ge 10/4$, so $\alpha \ge 3$. The truth is $\alpha = 4$. The cycle $C_{12}$ has $d = 2$. The two bounds give 3 and 4, and the truth is 6. The bounds are weak for these graphs because they hold for all graphs, and the union of copies of $K_{d+1}$ is the worst case.
:::

An independent set of $G$ is a [[clique|clique]] of the complement $\overline{G}$, since two vertices are adjacent in $\overline{G}$ exactly when they are not adjacent in $G$. So @thm:altr-independent also gives a clique of $\overline{G}$ with at least $n/(2d)$ vertices. @exr:altr-lean-complement states this fact in Lean.

::: check chk:altr-independent
1. Where does the proof use $d \ge 1$?
2. A graph has 1000 vertices and 3000 edges. What do @thm:altr-independent and the bound of Caro and Wei give for $\alpha(G)$?
3. In the proof, why may two edges inside $S$ that share a vertex cost only one removal?
:::
