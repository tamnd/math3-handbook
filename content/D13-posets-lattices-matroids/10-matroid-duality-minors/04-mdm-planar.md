---
title: Planar graphs
---

A connected plane graph has a dual graph, and by @prop:mdm-plane-dual the dual of its cycle matroid is again a cycle matroid. This section proves the converse: if $M(G)^{*}$ is the cycle matroid of some graph, then $G$ is planar. So the matroid $M(G)$ determines whether $G$ is planar.

::: definition def:mdm-cographic (Cographic matroid) {lean="none: Mathlib has `Matroid.dual` but no cycle matroids of graphs; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
A matroid $M$ is *graphic* if $M \cong M(H)$ for a graph $H$. It is a **cographic matroid** if $M^{*}$ is graphic.
:::

Each minor of a graphic matroid is graphic by @sec:mdm-minors. By part 1 of @prop:mdm-minors, $(M / C \setminus D)^{*} = M^{*} \setminus C / D$. So each minor of a cographic matroid is cographic too.

::: lemma lem:mdm-connected-graph (One component is enough) {lean="none: Mathlib has no cycle matroids of graphs; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $H$ be a graph with at least one vertex. Then there is a connected graph $H'$ with the same edges, with $M(H') = M(H)$ and with $r(M(H)) + 1$ vertices.
:::

::: proof
Choose one vertex $v_i$ in each component $H_i$ of $H$, and join all the vertices $v_i$ into one vertex $v$. The edges keep their ends, with $v$ in place of each $v_i$. The new graph $H'$ is connected. A cycle of $H$ is still a cycle of $H'$. Conversely, let $C$ be a cycle of $H'$. A path in $H'$ that leaves $v$ into the vertices of $H_i$ stays among them until it comes back to $v$. The cycle $C$ passes through $v$ at most once, so all its edges lie in one $H_i$, and $C$ is a cycle of $H$. So $M(H)$ and $M(H')$ have the same circuits, and $M(H') = M(H)$. Since $H'$ is connected, its number of vertices is $r(M(H')) + 1$ by @eq:mtd-graph-rank.
:::

The plane dual needs a connected graph, and so does the count in the next proof. The lemma lets us assume this.

::: theorem thm:mdm-planar (Planar graphs and duals) {lean="none: needs planarity and graph minors, which Mathlib does not have"}
A graph $G$, with loops and parallel edges allowed, is planar exactly when $M(G)^{*}$ is graphic.
:::

The idea of the proof: if $G$ is not planar, then Wagner's theorem gives a minor $K_5$ or $K_{3,3}$. The dual of its cycle matroid would be graphic. A count of degrees shows that it is not.

::: proof
Suppose first that $G$ is planar. Draw each component $G_i$ of $G$ in the plane, and let $G_i^{*}$ be its dual graph (@def:kur-dual). Let $H$ be the disjoint union of the graphs $G_i^{*}$. A component with no edges gives a dual with one vertex and no edges. The bases of $M(G)$ are the unions $T = \bigcup T_i$ of spanning trees $T_i$ of the graphs $G_i$. The bases of $M(H)$ are the unions of spanning trees of the graphs $G_i^{*}$. By @prop:mdm-plane-dual, the sets $(E_i \setminus T_i)^{*}$ are exactly the spanning trees of $G_i^{*}$, where $E_i$ is the edge set of $G_i$. So the bases of $M(H)$ are the sets $(E \setminus T)^{*}$, and $M(H) \cong M(G)^{*}$ by @thm:mdm-dual.

Now suppose that $M(G)^{*} \cong M(H)$ for a graph $H$, and suppose that $G$ is not planar. Remove all loops of $G$, and all but one edge of each class of parallel edges. The result $G'$ has no loops and no parallel edges, as in D3. It is not planar. Otherwise we take a drawing of $G'$, draw each loop as a small triangle near its vertex, and draw each parallel edge close to its partner. This gives a drawing of $G$. By Wagner's theorem (@thm:kur-wagner), $G'$ has a minor $K$ that is $K_5$ or $K_{3,3}$.

*Step 1: $M(K)$ is a minor of $M(G)$.* Let $V_h$ be the branch sets of @def:kur-minor. Choose a spanning tree $T_h$ of each $G'[V_h]$, and for each edge $hk$ of $K$ choose one edge of $G'$ between $V_h$ and $V_k$. Let $C$ be the union of the trees $T_h$, and let $D$ be the set of all edges of $G$ that we did not choose. Delete $D$ from $G$ and contract $C$. Each $V_h$ becomes one vertex, and the chosen edges join these vertices as the edges of $K$ do. The vertices outside the branch sets stay as isolated vertices, and they do not change the cycle matroid. So $M(K) = M(G) / C \setminus D$ by @sec:mdm-minors.

*Step 2: $M(K)^{*}$ is graphic.* By @prop:mdm-minors, $M(K)^{*} = M(G)^{*} \setminus C / D$, a minor of $M(H)$. So it is graphic, and by @lem:mdm-connected-graph it is $M(H')$ for a connected graph $H'$ with $r(M(K)^{*}) + 1$ vertices. By part 3 of @thm:mdm-dual, the circuits of $M(K)$ are the cocircuits of $M(K)^{*}$. By @prop:mdm-bonds these are exactly the bonds of $H'$.

*Step 3: a vertex of small degree.* Let $v$ be a vertex of $H'$, and let $D_v$ be the set of edges at $v$ that are not loops. Since $H'$ is connected and has more than one vertex, $D_v$ is not empty. Removing $D_v$ cuts $v$ off from the other vertices, so $D_v$ contains a bond. It contains a circuit of $M(K)$, so $\lvert D_v \rvert$ is at least the length of a shortest cycle of $K$. The degree of $v$ is at least $\lvert D_v \rvert$, where a loop counts twice.

*Step 4: the count.* For $K = K_5$, $M(K)$ has rank 4 and 10 elements. So $M(K)^{*}$ has rank 6, and $H'$ has 7 vertices and 10 edges. The degrees add up to $2 \cdot 10 = 20 < 21 = 7 \cdot 3$, so some vertex has degree at most 2. But each cycle of $K_5$ has at least 3 edges, against step 3. For $K = K_{3,3}$, $M(K)$ has rank 5 and 9 elements. So $M(K)^{*}$ has rank 4, and $H'$ has 5 vertices and 9 edges. The degrees add up to $18 < 20 = 5 \cdot 4$, so some vertex has degree at most 3. But $K_{3,3}$ is bipartite, so each of its cycles has at least 4 edges, against step 3. In both cases we have a contradiction, so $G$ is planar. @fig:mdm-k5 shows the shortest cycles and the edges at one vertex.
:::

::: figure fig:mdm-k5 {fig=d13-mdm-k5 width=0.75}
Left: $K_5$ with a shortest cycle (thick) and the four edges at one vertex (dashed). Right: $K_{3,3}$ with a shortest cycle (thick) and the three edges at one vertex (dashed). The shortest cycles have 3 and 4 edges. A graph $H'$ with $M(H') = M(K_5)^{*}$ would have 7 vertices, 10 edges, and at least 3 edges at each vertex. That needs $7 \cdot 3 = 21$ ends of edges, but 10 edges have only 20 ends.
:::

In words of matroids, @thm:mdm-planar says: a graph is planar exactly when its cycle matroid is cographic. Its proof shows that $M(K_5)$ and $M(K_{3,3})$ are graphic but not cographic. So their duals are cographic but not graphic.

Graph minors and matroid minors are related, but they are not the same. Step 1 works for every graph $K$ with no loops and no parallel edges. If $K$ is a minor of $G$ in the sense of D3, then $M(K)$ is a minor of $M(G)$. The converse fails, since the matroid does not determine the graph. A path with three edges and a star with three edges are not isomorphic, but both have the matroid $U_{3,3}$. For graphs with enough connections the matroid does determine the graph, and @exr:mdm-whitney proves this.

::: check chk:mdm-planar

1. The cycle $C_n$ has the matroid $U_{n-1,n}$. Find a graph $H$ with $M(H) = M(C_n)^{*}$.
2. Do the count of step 4 for $K_4$ in place of $K_5$. Why is there no contradiction?
3. Is every minor of $M(K_{3,3})^{*}$ cographic? Is every minor of $M(K_{3,3})^{*}$ graphic?
:::
