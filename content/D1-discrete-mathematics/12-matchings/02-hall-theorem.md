---
title: Hall's theorem
---

## The condition

Let $G$ be a bipartite graph with the sides $X$ and $Y$. For a set $S \subseteq X$, let $N(S)$ be the set of vertices adjacent to at least one vertex of $S$. If a matching covers $X$, it gives each vertex of $S$ its own partner in $N(S)$, so
$$ \lvert N(S) \rvert \ge \lvert S \rvert \quad \text{for every } S \subseteq X . $$ {#eq:match-hall-condition}
This is [Hall's condition]{.idx}. In @fig:hall-violator it fails: three vertices of $X$ have only two neighbours together.

::: figure fig:hall-violator {fig=d1-hall-violator width=0.45}
The graph of @fig:matching. The set $S = \{x_2, x_4, x_5\}$ has the neighbourhood $N(S) = \{y_1, y_3\}$, with only two elements. Any matching leaves one vertex of $S$ free.
:::

Hall proved in 1935 that the condition is also sufficient [@hall1935]. The proof below, by induction, is the one that Halmos and Vaughan published in 1950 [@halmos1950].

::: theorem thm:hall (Hall's theorem)
A bipartite graph with the sides $X$ and $Y$ has a matching that covers $X$ if and only if $\lvert N(S) \rvert \ge \lvert S \rvert$ for every $S \subseteq X$.
:::

::: proof
We showed above that the condition is necessary. For the converse we use strong induction on $\lvert X \rvert$. If $\lvert X \rvert = 1$, the vertex of $X$ has a neighbour, and this edge is the matching. Let $\lvert X \rvert \ge 2$, and suppose that @eq:match-hall-condition holds. There are two cases.

Case 1: $\lvert N(S) \rvert \ge \lvert S \rvert + 1$ for every set $S$ with $\emptyset \ne S \subsetneq X$. Choose $x \in X$ and a neighbour $y$ of $x$, and delete both from $G$. In the smaller graph a nonempty set $S \subseteq X \setminus \{x\}$ has lost at most the neighbour $y$, so it keeps at least $\lvert S \rvert + 1 - 1 = \lvert S \rvert$ neighbours. By induction the smaller graph has a matching that covers $X \setminus \{x\}$. With the edge $xy$ it covers $X$.

Case 2: some set $S_0$ with $\emptyset \ne S_0 \subsetneq X$ has $\lvert N(S_0) \rvert = \lvert S_0 \rvert$. Let $G_1$ be the graph on $S_0 \cup N(S_0)$ with the edges of $G$ between these sets. The neighbours of a set $S \subseteq S_0$ all lie in $N(S_0)$, so $G_1$ satisfies Hall's condition, and by induction it has a matching $M_1$ that covers $S_0$. Let $G_2$ be the graph on $(X \setminus S_0) \cup (Y \setminus N(S_0))$ with the edges of $G$ between these sets. For $T \subseteq X \setminus S_0$, the neighbourhood of $T$ in $G_2$ is $N(T) \setminus N(S_0)$, and
$$ \lvert N(T) \setminus N(S_0) \rvert = \lvert N(T \cup S_0) \rvert - \lvert N(S_0) \rvert \ge \lvert T \rvert + \lvert S_0 \rvert - \lvert S_0 \rvert = \lvert T \rvert . $$
So $G_2$ satisfies Hall's condition, and by induction it has a matching $M_2$ that covers $X \setminus S_0$. The graphs $G_1$ and $G_2$ have no common vertex, so $M_1 \cup M_2$ is a matching. It covers $X$.
:::

::: lean thm:hall
:::

The theorem is often told as a story of marriages. Each of a group of women knows some men, and all women can marry men they know exactly when each $k$ of the women know together at least $k$ men. Hall stated it for families of sets. Sets $A_1, \dots, A_n$ have [distinct representatives]{.idx} when there are elements $a_i \in A_i$ with $a_i \ne a_j$ for $i \ne j$. This happens if and only if each $k$ of the sets have at least $k$ elements in their union. This is @thm:hall for the graph that joins $i$ to the elements of $A_i$.

::: pitfall pit:match-hall-all-sets (All sets must be checked)
Hall's condition is about all $2^{\lvert X \rvert}$ subsets of $X$, not only single vertices and not only $X$ itself. In @fig:hall-violator each vertex of $X$ has a neighbour, and $\lvert N(X) \rvert = 5 = \lvert X \rvert$, but the set $S$ in the middle fails. A check of all subsets takes too long for a large graph; @sec:augmenting-paths finds either a matching that covers $X$ or a set that fails the condition, in polynomial time.
:::

## Regular graphs

::: corollary cor:match-regular (Regular bipartite graphs)
Let $k \ge 1$. Every $k$-regular bipartite graph has a perfect matching.
:::

::: proof
Let the sides be $X$ and $Y$. Each edge has one end in $X$, so the graph has $k \lvert X \rvert$ edges, and in the same way $k \lvert Y \rvert$ edges. So $\lvert X \rvert = \lvert Y \rvert$. Let $S \subseteq X$. The $k \lvert S \rvert$ edges at the vertices of $S$ all end in $N(S)$, and the vertices of $N(S)$ have only $k \lvert N(S) \rvert$ edges together. So $k \lvert S \rvert \le k \lvert N(S) \rvert$, and Hall's condition holds. The matching that covers $X$ covers $Y$ too, since $\lvert X \rvert = \lvert Y \rvert$.
:::

::: lean cor:match-regular
:::

When a perfect matching is removed, a $(k-1)$-regular bipartite graph remains. So the edges of a $k$-regular bipartite graph split into $k$ perfect matchings. This was proved by Kőnig in 1916.

## Latin rectangles

A [Latin square]{.idx} of order $n$ is an $n \times n$ table of the symbols $1, \dots, n$ in which each symbol occurs once in each row and once in each column. A [Latin rectangle]{.idx} is a table of $r \le n$ such rows in which no symbol occurs twice in a column. Can a Latin rectangle always grow to a Latin square?

Join each column $j$ to the symbols that do not yet occur in column $j$, as in @fig:latin-rectangle. A column holds $r$ symbols, so it misses $n - r$. A symbol occurs once in each row, so it lies in $r$ columns and is missing from $n - r$ columns. So the graph is $(n - r)$-regular and bipartite. For $r < n$, @cor:match-regular gives a perfect matching, and the partner of column $j$ can stand in column $j$ of a new row. The new row uses each symbol once and repeats no symbol in a column. Step by step the rectangle becomes a square (@exr:match-latin-square).

::: figure fig:latin-rectangle {fig=d1-latin-rectangle width=0.8}
Left: a Latin rectangle with the rows $1\,2\,3\,4\,5$ and $3\,1\,4\,5\,2$, and a new third row $2\,3\,5\,1\,4$. Right: the column $c_j$ is joined to the three symbols that column $j$ misses. The graph is 3-regular, and the coloured perfect matching gives the new row.
:::

::: check chk:match-hall
1. Find a set $S \subseteq X$ with $\lvert N(S) \rvert < \lvert S \rvert$ in @fig:hall-violator that has four elements.
2. Let $X = \{a, b, c\}$ and $Y = \{1, 2, 3\}$, with $N(a) = \{1, 2\}$, $N(b) = \{2, 3\}$ and $N(c) = \{1, 3\}$. Show by @cor:match-regular that the graph has a perfect matching, and find two.
3. Give a bipartite graph with $\lvert X \rvert = \lvert Y \rvert = 3$ in which each vertex has degree at least 1, but which has no perfect matching.
:::
