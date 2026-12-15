---
title: Exercises
---

::: exercise exr:kcon-small-values {level=1 compute=true}
Find $\kappa$, $\kappa'$ and $\delta$ of each graph, and check your answers with `Kappa` and `EdgeKappa` of `examples/D3/flow`.

1. $K_{2,4}$.
2. The cube $Q_3$.
3. The wheel $W_5$.
4. The network of @fig:kcon-opening.
5. The graph of @fig:kcon-fan.
:::

::: exercise exr:kcon-blocks-example {level=1}
The graph $G$ has the vertices $1, \dots, 10$ and the edges $12$, $13$, $23$, $34$, $45$, $46$, $56$, $67$, $78$, $79$, $89$ and $5\,10$. Find its cut vertices, its bridges and its blocks, and draw its block-cutvertex tree. Which blocks are leaf blocks?
:::

::: exercise exr:kcon-cube-ears {level=1}
Write down an ear decomposition of the cube $Q_3$. How many paths does it have? Can you choose one in which every ear after $P_0$ has length 1 or 3?
:::

::: exercise exr:kcon-cube {level=2}
Prove that $\kappa(Q_d) = d$ for all $d \ge 1$. Use that $Q_d$ is two copies of $Q_{d-1}$ joined by a perfect matching.
:::

::: exercise exr:kcon-leaf-block {level=2}
Let $G$ be connected with $\delta(G) \ge 2$, and suppose $G$ has a cut vertex. Prove that every leaf block of $G$ is 2-connected, so that $G$ has at least two 2-connected blocks. Give an example in which some other block is a bridge.
:::

::: exercise exr:kcon-line-graph {level=2}
The [line graph]{.idx} $L(H)$ of a graph $H$ has the edges of $H$ as its vertices, two of them adjacent when they share an end. Derive @thm:kcon-menger-edge from the second part of @thm:kcon-menger. Add to $G$ a new vertex $x'$ adjacent to $x$ and a new vertex $y'$ adjacent to $y$, and apply Menger's theorem in $L(G')$ to the vertices $x'x$ and $yy'$.
:::

::: exercise exr:kcon-diameter-two {level=2}
Prove that a graph $G$ in which every two vertices are at distance at most 2 has $\kappa'(G) = \delta(G)$. Take a smallest edge cut $[X, \overline{X}]$ with fewer than $\delta(G)$ edges, show that $\lvert X \rvert > \delta(G)$, and find two vertices at distance at least 3.
:::

::: exercise exr:kcon-dirac-sharp {level=2}
Let $k \ge 2$. Show that $K_{k, k+1}$ is $k$-connected, but no cycle passes through all $k + 1$ vertices of its larger side. So $k$ cannot be replaced by $k + 1$ in @prop:kcon-dirac-cycle.
:::

::: exercise exr:kcon-block-tree {level=3}
Complete the proof of @thm:kcon-block-tree: show that the block-cutvertex graph has no cycle. Suppose it has the cycle $B_1\,c_1\,B_2\,c_2 \dots B_r\,c_r\,B_1$, and show that $B_1 \cup \dots \cup B_r$ is connected and has no cut vertex.
:::

::: exercise exr:kcon-closed-ears {level=3}
Prove @thm:kcon-closed-ears. For one direction, show that adding an ear or a closed ear to a graph without bridges gives a graph without bridges. For the other, follow the proof that (1) implies (3) in @thm:kcon-whitney-two-connected.
:::

::: exercise exr:kcon-robbins {level=3}
An [orientation]{.idx} of a graph $G$ gives each edge $uv$ one of the directions $uv$ and $vu$. It is [strong]{.idx} when the resulting directed graph has a directed path from each vertex to each other vertex. Prove Robbins's theorem [@robbins1939]: a connected graph has a strong orientation if and only if it has no bridge. Use @thm:kcon-closed-ears.
:::

::: exercise exr:kcon-halin-two {level=3}
A 2-connected graph $G$ is [minimally 2-connected]{.idx} when $G - e$ is not 2-connected for each edge $e$. Prove that a minimally 2-connected graph has a vertex of degree 2. Look at the last ear of an ear decomposition.
:::

::: exercise exr:kcon-edge-mader {level=3}
Let $k \ge 1$. Prove that every graph with $n \ge 2$ vertices and more than $(k - 1)(n - 1)$ edges has a $k$-edge-connected subgraph. Take a subgraph $H$ with $m_H > (k - 1)(n_H - 1)$ and as few vertices as possible. Deduce that average degree at least $2k - 2$ forces a $k$-edge-connected subgraph when $k \ge 2$, and compare with @thm:kcon-mader.
:::

::: exercise exr:kcon-whitney-sharp {level=3}
Show that @thm:kcon-whitney-inequality is best possible: for all integers $1 \le a \le b \le c$ there is a graph with $\kappa = a$, $\kappa' = b$ and $\delta = c$. Start from two disjoint copies of $K_{c+1}$ and add $b$ edges between them.
:::

::: exercise exr:kcon-fewer-pairs {level=3}
Let $v_1, \dots, v_n$ be the vertices of a graph $G$ that is not complete, with $\kappa(G) = k$. Prove that $\kappa(G)$ is the least local number $\kappa(v_i, v_j)$ over the pairs with $i \le k + 1$, $j > i$ and $v_iv_j$ not an edge. Turn this into a change of `Kappa` that does not know $k$ in advance and runs `Local` fewer times.
:::

::: exercise exr:kcon-konig-menger {level=3}
Derive Kőnig's theorem (@thm:konig) from the first part of @thm:kcon-menger, and Hall's theorem (@thm:hall) from Kőnig's theorem.
:::

::: exercise exr:kcon-goring-directed {level=4}
Göring's proof [@goring2000] works for undirected graphs. Explain which step fails when $G$ is a directed graph, $e$ is an arc and $A$-$B$ paths are directed. Then prove the directed form of the first part of @thm:kcon-menger from @thm:kcon-menger-directed, by splitting each vertex into an arc.
:::
