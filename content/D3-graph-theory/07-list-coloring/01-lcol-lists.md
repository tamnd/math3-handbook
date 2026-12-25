---
title: Lists and choosability
---

A coloring of D1 gives each vertex one of $k$ colors, and all vertices use the same $k$ colors. In a list coloring each vertex has its own set of allowed colors. Lists come from problems of timetables and of frequencies: a class can meet only at some hours, and a radio station can use only some channels. In this chapter the colors are positive integers, and graphs are simple.

## List colorings

::: definition def:lcol-list-assignment (List assignment and list coloring)
Let $G$ be a graph. A **list assignment** $L$ of $G$ gives each vertex $v$ a finite set $L(v)$ of colors, the list of $v$. A **list coloring** from $L$, or $L$-coloring, is a proper coloring $c$ of $G$ with $c(v) \in L(v)$ for every vertex $v$. The graph $G$ is [$L$-colorable]{.idx} if it has an $L$-coloring.
:::

::: lean def:lcol-list-assignment
:::

If all lists are $\{1, \dots, k\}$, an $L$-coloring is a proper coloring with $k$ colors. If the lists differ, a coloring from them can be harder to find, because two neighbours may have to share their few colors. We ask which list sizes are always enough, whatever the lists are.

::: definition def:lcol-choosable (Choosable graph)
Let $k \ge 1$. A graph $G$ is **k-choosable** if $G$ is $L$-colorable for every list assignment $L$ with $|L(v)| \ge k$ for all vertices $v$.
:::

::: lean def:lcol-choosable
:::

It is enough to test lists of size exactly $k$. A longer list contains a list of size $k$, and a coloring from the shorter lists is a coloring from the longer ones. A $k$-choosable graph is also $(k+1)$-choosable, for the same reason.

::: definition def:lcol-choice-number (Choice number)
The **choice number** $\operatorname{ch}(G)$ of a graph $G$ is the least $k$ for which $G$ is $k$-choosable.
:::

::: lean def:lcol-choice-number
:::

Some books call $\operatorname{ch}(G)$ the list chromatic number and write $\chi_\ell(G)$. The choice number exists, by the upper bound of the next result. Recall from Chapter 5 that the coloring number $\operatorname{col}(G)$ is the least $k$ for which the vertices have an order in which each vertex has fewer than $k$ neighbours before it.

::: proposition prop:lcol-choice-bounds (Bounds for the choice number) {lean="none: this library has only the lower bound by the chromatic number, not the two upper bounds"}
Every graph $G$ satisfies
$$ \chi(G) \le \operatorname{ch}(G) \le \operatorname{col}(G) \le \Delta(G) + 1 . $$
:::

::: proof
Let $k = \operatorname{ch}(G)$. The lists $L(v) = \{1, \dots, k\}$ have size $k$, so $G$ has an $L$-coloring. This is a proper coloring with $k$ colors, and $\chi(G) \le k$.

Let $k = \operatorname{col}(G)$, and take an order of the vertices in which each vertex has fewer than $k$ neighbours before it. Let $L$ be lists of size $k$. Color the vertices in this order, and give each vertex a color of its list that no earlier neighbour has. The earlier neighbours use at most $k - 1$ colors, so such a color exists. The result is an $L$-coloring. Last, $\operatorname{col}(G) \le \Delta(G) + 1$ holds for every order.
:::

The upper bound is greedy coloring, as in @thm:greedy-bound, with lists in place of the colors $1, \dots, k$. Greedy does not care which colors the lists contain. So every tree is 2-choosable, since its coloring number is 2, and every planar graph is 6-choosable, since every subgraph of a planar graph has a vertex of degree at most 5.

For a complete graph both bounds are equal: $\chi(K_n) = n = \operatorname{col}(K_n)$, so $\operatorname{ch}(K_n) = n$. For an odd cycle, $\chi = 3 = \operatorname{col}$. For bipartite graphs the two bounds are far apart, and the choice number lies between them.

## Lists that defeat a bipartite graph

@fig:lcol-opening gave lists of size 2 on $K_{3,3}$. Each side has the three lists $\{1, 2\}$, $\{1, 3\}$ and $\{2, 3\}$, the three 2-element subsets of $\{1, 2, 3\}$.

::: example ex:lcol-k33 ($K_{3,3}$ is not 2-choosable)
Suppose that $c$ is an $L$-coloring for these lists. Let $A$ be the set of colors that $c$ uses on the top side. If $A$ has only one color, say $1$, then the vertex with the list $\{2, 3\}$ has no color in $A$, which is impossible. So $|A| \ge 2$, and $A$ contains one of the three lists. The vertex of the bottom side with this list is adjacent to all of the top side, so both of its colors are used by neighbours. This is a contradiction. @fig:lcol-k33 shows two of the eight cases.
:::

::: figure fig:lcol-k33 {fig=d3-lcol-k33 width=0.8}
Two attempts to color $K_{3,3}$ from the lists of @fig:lcol-opening. A bold number in a list is the chosen color. In each attempt the top side uses two colors, and the bottom vertex whose list is these two colors is left without a color.
:::

So $\operatorname{ch}(K_{3,3}) \ge 3$, although $\chi(K_{3,3}) = 2$. In fact $\operatorname{ch}(K_{3,3}) = 3$ (@exr:lcol-k33). The same idea works with larger lists.

::: theorem thm:lcol-bipartite-not-choosable (Bipartite graphs with large choice number)
Let $k \ge 2$ and $m = \binom{2k-1}{k}$. Then the complete bipartite graph $K_{m,m}$ is not $k$-choosable.
:::

::: proof
Let $S = \{1, \dots, 2k - 1\}$. The set $S$ has exactly $m$ subsets of size $k$. Give these $m$ subsets as lists to the $m$ vertices of the side $X$, one subset to each vertex, and do the same on the side $Y$. Suppose that $c$ is an $L$-coloring. Let $A$ be the set of the colors that $c$ uses on $X$, and $B$ the set of those on $Y$.

Suppose that $|A| \le k - 1$. Then $S \setminus A$ has at least $k$ elements, so it contains a subset of size $k$. This subset is the list of some vertex $x \in X$, and then $c(x) \notin A$, which is impossible. So $|A| \ge k$, and in the same way $|B| \ge k$. Each vertex of $X$ is adjacent to each vertex of $Y$, so $A$ and $B$ are disjoint subsets of $S$. Then $|S| \ge |A| + |B| \ge 2k$, which contradicts $|S| = 2k - 1$.
:::

::: lean thm:lcol-bipartite-not-choosable
:::

For $k = 2$ the theorem gives $m = 3$, and the lists are those of @fig:lcol-opening. The graphs $K_{m,m}$ all have chromatic number 2. So the difference $\operatorname{ch}(G) - \chi(G)$ can be as large as we like, even for bipartite graphs.

The size $m$ grows fast with $k$. D4 Probabilistic Method shows with random colorings that $\operatorname{ch}(K_{n,n})$ grows like $\log_2 n$, so lists of size about $\log_2 n$ are always enough for $K_{n,n}$ [@erdos1979]. This growth is slow, but it has no bound.

## Search for bad lists

For a small graph a program can test $k$-choosability. It is enough to test lists of size $k$ from the colors $1, \dots, kn$, since $n$ lists of size $k$ contain at most $kn$ colors in total, and the colors can be renamed. For each choice of lists the program searches for an $L$-coloring by backtracking. In `examples/D3/listcolor` the function `BadLists` returns lists that admit no coloring, or `nil`, and `ListColor` does the search. For larger graphs the program uses a palette of $p < kn$ colors. Such a test can find bad lists, but it cannot prove that none exist.

::: pitfall pit:lcol-same-lists (Lists that are all equal)
To show that a graph is not $k$-choosable, the lists must differ. With equal lists of size $k$, an $L$-coloring is a $k$-coloring. For a bipartite graph two equal colors always work, and the lists of @fig:lcol-opening work only because they differ.
:::

::: check chk:lcol-lists
1. Show that $\operatorname{ch}(K_n) = n$ and $\operatorname{ch}(C_{2m+1}) = 3$.
2. Show that a graph is 1-choosable if and only if it has no edges.
3. A graph $G$ has a vertex $v$ of degree less than $k$. Show that $G$ is $k$-choosable if and only if $G - v$ is.
:::
