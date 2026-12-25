---
title: The friendship theorem
---

We now return to the party of the introduction. A graph with at least two vertices in which every two distinct vertices have exactly one common neighbour is a **friendship graph**.

::: definition def:srg-windmill (Windmill graph)
For $m \ge 1$, the **windmill graph** with $m$ blades consists of $m$ triangles with one common vertex, its centre, and no other common vertices. It has $2m + 1$ vertices.
:::

::: lean def:srg-windmill
:::

Every windmill is a friendship graph (@fig:srg-windmill). Two vertices of one blade have the third vertex of the blade as their common neighbour. Two vertices of different blades have the centre. The centre and another vertex $x$ have the other vertex of the blade of $x$.

::: figure fig:srg-windmill {fig=d3-srg-windmill width=0.8}
(a) The windmill graph with 4 blades. The vertices $x$ and $y$ of different blades have the centre $w$ as their only common neighbour. (b) The same graph with $w$ deleted: the other 8 vertices form a perfect matching.
:::

::: theorem thm:srg-friendship (The friendship theorem) {lean="none: proved only in the Archive of Mathlib as `Theorems100.friendship_theorem`, which math3-lean does not import; a copy is long"}
Every finite friendship graph is a windmill graph.
:::

The proof has two steps. The first step is a counting argument, and the second uses the eigenvalues.

::: proposition prop:srg-friendship-regular (Friendship graphs without a centre) {lean="none: proved only in the Archive of Mathlib, which math3-lean does not import; a copy is long"}
Let $G$ be a finite friendship graph. Then:

1. $G$ has no 4-cycle;
2. two nonadjacent vertices have the same degree;
3. if no vertex is adjacent to all the others, then $G$ is regular.
:::

::: proof
1. Two opposite vertices of a 4-cycle would have two common neighbours.
2. Let $u$ and $v$ be nonadjacent. For $x \in N(u)$, $x \ne v$, so $x$ and $v$ have exactly one common neighbour $\phi(x)$, and $\phi(x) \in N(v)$ (@fig:srg-friendship-proof). Then $\phi(x) \ne u$, since $u \notin N(v)$. If $\phi(x) = \phi(x') = y$ for $x \ne x'$, then $u$ and $y$ have the two common neighbours $x$ and $x'$, which is false. So $\phi$ maps $N(u)$ into $N(v)$ one to one, and $\deg u \le \deg v$. By symmetry the degrees are equal.
3. By 2, the degree is constant along each edge of the complement $\bar G$. Suppose $\bar G$ is disconnected, with a component $X$ and the rest $Y$. In $G$ every vertex of $X$ is adjacent to every vertex of $Y$. If both sides had two vertices, $G$ would contain a 4-cycle. So one side is a single vertex, and it is adjacent to all the others. Thus, if no such vertex exists, $\bar G$ is connected and $G$ is regular.
:::

::: figure fig:srg-friendship-proof {fig=d3-srg-friendship-proof width=0.6}
The map $\phi$ in the proof of @prop:srg-friendship-regular. The vertices $u$ and $v$ are not adjacent. Each neighbour $x$ of $u$ goes to the common neighbour $\phi(x)$ of $x$ and $v$, drawn below it. Two neighbours of $u$ with the same image would form a 4-cycle with $u$.
:::

::: proof (Proof of @thm:srg-friendship)
Suppose first that a vertex $w$ is adjacent to all the others. Let $x \ne w$. The vertices $x$ and $w$ have exactly one common neighbour, and every vertex other than $w$ is a neighbour of $w$. So $x$ has exactly one neighbour other than $w$. Thus the graph $G - w$ is a perfect matching, and $G$ is a windmill with $w$ as its centre.

Suppose now that no vertex is adjacent to all the others. By @prop:srg-friendship-regular, $G$ is $k$-regular for some $k$. $G$ is not complete, since $K_n$ with $n \ge 3$ has a vertex adjacent to all others and $K_2$ is not a friendship graph. Every two vertices have one common neighbour, so $G$ is strongly regular with the parameters $(n, k, 1, 1)$ and is connected. @eq:srg-relation gives $k(k - 2) = n - k - 1$, so $n = k^2 - k + 1$. For $k \le 2$ this gives $n \le 3$. The only friendship graph with at most 3 vertices is $K_3$, which has a vertex adjacent to all others. So $k \ge 3$.

Here $a - c = 0$ and $\Delta = 4(k - 1)$. The parameters are not those of a conference graph, which have $a = c - 1$. So by @thm:srg-integrality, $m = \sqrt{k - 1}$ is an integer, and $r = m$, $s = -m$. By @eq:srg-multiplicities, $g - f = 2k/(2m) = (m^2 + 1)/m$. This is an integer, so $m$ divides $m^2 + 1$ and hence divides 1. Thus $m = 1$ and $k = 2$, against $k \ge 3$. So this case does not occur.
:::

The function `Friendship` in `examples/D3/srg` tests the friendship property. The tests run it on all labelled graphs with at most 7 vertices, and 122 of them pass. One is the single vertex, which passes because it has no pairs. The others are the $1 + 15 + 105$ labelled windmills. A windmill with 5 vertices has 15 labellings: 5 choices of the centre and 3 matchings of the other four vertices. In the same way, one with 7 vertices has $7 \cdot 15 = 105$.

The theorem needs the graph to be finite. An infinite friendship graph exists that is not a windmill (@exr:srg-infinite-friendship). The second step of the proof counts eigenvalues with their multiplicities, and this needs a finite graph.

::: check chk:srg-friendship
1. Check that the windmill graph with 2 blades has exactly one common neighbour for each of its 10 pairs of vertices.
2. A friendship graph has 9 vertices. How many edges does it have?
3. Which step of the proof fails for the graph $C_4$, and why is $C_4$ not a friendship graph?
:::
