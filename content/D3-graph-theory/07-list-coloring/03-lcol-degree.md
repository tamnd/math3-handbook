---
title: Lists as long as the degrees
---

Greedy coloring needs a list of size $d(v) + 1$ at each vertex $v$. When is a list of size $d(v)$ enough? Brooks's theorem answers the question for equal lists. In this section the answer for lists is the same, and the proof is shorter than the proof of Brooks's theorem in Chapter 5, which it uses.

## One vertex with room to spare

A graph $G$ is [degree-choosable]{.idx} if $G$ is $L$-colorable for every list assignment $L$ with $|L(v)| \ge d(v)$ for all $v$. The first result says that one vertex with a longer list is enough.

::: lemma lem:lcol-slack (One long list is enough) {lean="none: Mathlib has no list coloring; the induction is long"}
Let $G$ be a connected graph, and let $L$ be a list assignment with $|L(v)| \ge d(v)$ for all $v$ and $|L(r)| > d(r)$ for some vertex $r$. Then $G$ is $L$-colorable.
:::

::: proof
Order the vertices by decreasing distance from $r$, so that $r$ comes last, and color them greedily in this order. Let $v \ne r$. A shortest path from $v$ to $r$ starts with a neighbour of $v$ that is closer to $r$, and this neighbour comes after $v$. So at most $d(v) - 1$ neighbours of $v$ have a color when $v$ is colored, and the list of $v$ has a free color. The vertex $r$ has $d(r)$ colored neighbours and more than $d(r)$ colors in its list.
:::

This is the proof of @prop:col-brooks-nonregular in D1, with lists in place of the colors. The hard case of Brooks's theorem is a regular graph, where no vertex has room to spare.

## Degree-choosable graphs

Two kinds of graphs are not degree-choosable. In the complete graph $K_n$ the lists $\{1, \dots, n - 1\}$ have size $d(v) = n - 1$, and $K_n$ has no coloring with $n - 1$ colors. In an odd cycle the lists $\{1, 2\}$ have size $d(v) = 2$, and an odd cycle is not 2-colorable. Recall from Chapter 5 that a Gallai tree is a connected graph in which every block is complete or an odd cycle.

::: theorem thm:lcol-degree-choosable (Degree-choosable graphs) {lean="none: needs Gallai trees and list coloring; the proof is long"}
A connected graph is degree-choosable if and only if it is not a Gallai tree. In particular, a 2-connected graph that is neither complete nor an odd cycle is degree-choosable.
:::

Erdős, Rubin and Taylor proved this [@erdos1979], and O. V. Borodin found it independently. We prove the second sentence, for 2-connected graphs. The general case glues the blocks with a careful choice of colors at the cut vertices, and the bad lists on a Gallai tree glue the bad lists of its blocks.

::: proof
Let $G$ be 2-connected, neither complete nor an odd cycle, and let $|L(v)| \ge d(v)$ for all $v$. We may shorten the lists, so let $|L(v)| = d(v)$ for all $v$.

Suppose first that some edge $uv$ has $L(u) \ne L(v)$. Then one of the two lists has a color that the other one lacks. Name the ends so that $\alpha \in L(u) \setminus L(v)$. Give $u$ the color $\alpha$, and remove $\alpha$ from the lists of the neighbours of $u$. In $G - u$ each neighbour $w$ of $u$ has lost at most one color and exactly one edge, so $|L(w) \setminus \{\alpha\}| \ge d_{G-u}(w)$. Other vertices keep their lists and their degrees. The vertex $v$ loses no color, since $\alpha \notin L(v)$, but it loses the edge $uv$. So $v$ has a list longer than its degree in $G - u$. The graph $G - u$ is connected, because $G$ is 2-connected. By @lem:lcol-slack with $r = v$, the graph $G - u$ has a coloring from the new lists, and with $c(u) = \alpha$ this is an $L$-coloring of $G$.

Suppose next that $L(u) = L(v)$ for every edge $uv$. Since $G$ is connected, all lists are one set $S$. Then $d(v) = |S|$ for all $v$, so $G$ is $k$-regular with $k = |S|$, and an $L$-coloring is a proper coloring with the $k$ colors of $S$. By Brooks's theorem (@thm:vcol-brooks) such a coloring exists, because $G$ is connected, not complete and not an odd cycle.
:::

The proof splits along the lists. Lists that differ along some edge give a vertex with room to spare. Lists that agree everywhere are a single palette, and Brooks's theorem takes over. The list form of Brooks's theorem follows from the theorem.

::: corollary cor:lcol-list-brooks (Brooks's theorem for lists) {lean="none: rests on thm:lcol-degree-choosable"}
Let $G$ be a connected graph that is neither complete nor an odd cycle. Then $\operatorname{ch}(G) \le \Delta(G)$.
:::

::: proof
Let all lists have size $\Delta = \Delta(G) \ge d(v)$. If some vertex has $d(v) < \Delta$, then @lem:lcol-slack gives a coloring. So let $G$ be $\Delta$-regular. By @thm:lcol-degree-choosable it is enough to show that $G$ is not a Gallai tree. Suppose that it is one, with at least two blocks. A leaf block $B$ contains one cut vertex $z$. The other vertices of $B$ have all their neighbours in $B$, and $z$ has neighbours outside $B$ too. If $B$ is a complete graph $K_t$, the vertices of $B$ other than $z$ have degree $t - 1$ and $z$ has a larger degree. If $B$ is an odd cycle, the same holds with the degree 2. Both cases contradict regularity. So a regular Gallai tree has one block, and it is complete or an odd cycle. The graph $G$ is neither.
:::

The proof of the corollary uses the full theorem, which we stated without proof for graphs with cut vertices. For 2-connected graphs it is complete as it stands.

::: check chk:lcol-degree
1. Give lists with $|L(v)| = d(v)$ on the path $P_3$ that admit no coloring. Why does this agree with @thm:lcol-degree-choosable?
2. Which of $K_4$, $K_4 - e$, $C_5$ and the Petersen graph are degree-choosable?
3. In the first case of the proof of @thm:lcol-degree-choosable, why is $G - u$ connected, and why does it matter?
:::
