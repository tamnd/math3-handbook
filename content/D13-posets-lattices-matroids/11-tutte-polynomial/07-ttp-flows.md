---
title: Flows
---

A flow puts a value on each edge so that at each vertex the inflow equals the outflow. The values come from a finite abelian group, and the interesting flows have no value $0$. This section counts them by a value of $T$ on the line $x = 0$. For plane graphs they count the colorings of the faces.

## Flows in a group

Let $G$ be a multigraph with an orientation, as in @sec:ttp-values: each edge $e$ goes from its *tail* to its *head*, and a loop has the same vertex as tail and head. Let $\Gamma$ be a finite abelian group, written with $+$, and let $k = \lvert \Gamma \rvert$.

::: definition def:ttp-flow (Flow) {lean="none: Mathlib has no orientations of multigraphs and no flows; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
A *$\Gamma$-flow* on $G$ is a map $\varphi \colon E \to \Gamma$ such that for each vertex $v$
$$ \sum_{\text{head } v} \varphi(e) = \sum_{\text{tail } v} \varphi(e) , $$
where the sums run over the edges with head $v$ and the edges with tail $v$. A loop at $v$ is in both sums. A flow is a **nowhere-zero flow** if $\varphi(e) \neq 0$ for each edge $e$. We write $F(G; \Gamma)$ for the number of nowhere-zero $\Gamma$-flows.
:::

@fig:ttp-flow shows a nowhere-zero $\mathbb{Z}_4$-flow on $K_4$. If we turn an edge $e$ around, the map that changes $\varphi(e)$ to $-\varphi(e)$ and keeps the other values is a bijection between the flows of the two orientations, and it keeps the nowhere-zero flows. So $F(G; \Gamma)$ does not depend on the orientation. A loop can carry each value, since it adds its value to both sums.

::: figure fig:ttp-flow {fig=d13-ttp-flow width=0.85}
Left: a nowhere-zero $\mathbb{Z}_4$-flow on $K_4$. Each edge $ij$ with $i < j$ points from $i$ to $j$, and carries the value next to it. At the vertex $2$ the value $1$ comes in, and $2 + 3 \equiv 1 \pmod 4$ goes out. At the vertex $1$ the values $1 + 1 + 2 \equiv 0$ go out and nothing comes in. Right: a coloring of the four faces with the colors $0, 1, 2, 3$ of $\mathbb{Z}_4$. The value of each edge is the color on its left minus the color on its right, as we walk along its direction.
:::

::: lemma lem:ttp-all-flows (All flows) {lean="none: Mathlib has no orientations of multigraphs and no flows; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
A multigraph $H$ with the edge set $S$ has exactly $k^{\lvert S \rvert - r(S)}$ $\Gamma$-flows, where $r$ is the rank function of $M(H)$.
:::

::: proof
Induction on the number of edges that are not loops. If each edge is a loop, then each map $S \to \Gamma$ is a flow, and $r(S) = 0$. Otherwise let $f$ be an edge from $u$ to $v$ with $u \ne v$. For a map $\varphi$ and a vertex $w$, let $\delta_w(\varphi)$ be the sum over the head side minus the sum over the tail side at $w$. In $H / f$ the merged vertex has $\delta_u + \delta_v$, since $f$ adds $-\varphi(f)$ to $\delta_u$ and $\varphi(f)$ to $\delta_v$. The other vertices keep their $\delta$. Let $\psi$ be a flow on $H / f$. A map $\varphi$ that extends $\psi$ is a flow on $H$ exactly when $\delta_v(\varphi) = 0$, since then $\delta_u(\varphi) = 0$ follows. The value $\varphi(f)$ appears once in $\delta_v(\varphi)$, so exactly one value of $\varphi(f)$ works. So $H$ and $H / f$ have the same number of flows. Now $H / f$ has one edge less, and its rank is $r(S) - 1$ by @eq:mtd-graph-rank, so the exponent stays the same.
:::

::: theorem thm:ttp-flows (Counting flows) {lean="none: Mathlib has no flows and no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
For each multigraph $G$ with the edge set $E$ and each finite abelian group $\Gamma$ of order $k$,
$$ F(G; \Gamma) = (-1)^{\lvert E \rvert - r(E)} \, T(G; 0, 1 - k) . $$
So $F(G; \Gamma)$ depends only on $M(G)$ and $k$.
:::

::: proof
Let $U$ be the set of all flows on $G$, and for $e \in E$ let $U_e$ be the set of the flows with $\varphi(e) = 0$. For $D \subseteq E$, the flows in all $U_e$ with $e \in D$ are the flows of the multigraph $G \setminus D$ with the edge set $A = E \setminus D$, extended by $0$. By @lem:ttp-all-flows there are $k^{\lvert A \rvert - r(A)}$ of them. By @thm:inclusion-exclusion,
$$ F(G; \Gamma) = \sum_{A \subseteq E} (-1)^{\lvert E \setminus A \rvert} \, k^{\lvert A \rvert - r(A)} . $$
In @eq:ttp-tutte at $x = 0$ and $y = 1 - k$, the term of $A$ is $(-1)^{r(E) - r(A)} (-k)^{\lvert A \rvert - r(A)}$. Times $(-1)^{\lvert E \rvert - r(E)}$, the sign is $(-1)^{\lvert E \rvert + \lvert A \rvert - 2 r(A)} = (-1)^{\lvert E \setminus A \rvert}$. So the two sums agree term by term.
:::

So $\mathbb{Z}_4$ and $\mathbb{Z}_2 \times \mathbb{Z}_2$ give the same count, though the flows differ. The **flow polynomial** is $F(G, k) = (-1)^{\lvert E \rvert - r(E)} T(G; 0, 1 - k)$. A bridge is a coloop, so $T(G)$ has the factor $x$ and $F(G, k) = 0$: a graph with a bridge has no nowhere-zero flow. For $K_4$, with $T(K_4; 0, y) = 2y + 3y^2 + y^3$,
$$ F(K_4, k) = -(1 - k)(2 - k)(3 - k) = (k - 1)(k - 2)(k - 3) , $$
which gives $0$, $6$ and $24$ flows for $k = 3, 4, 5$. The program counts the flows of small graphs over each abelian group of order at most $6$ directly, in random orientations, and agrees.

## Plane graphs

For a plane multigraph, a *face coloring* with $k$ colors gives each face a color, so that the two sides of each edge have different colors.

::: corollary cor:ttp-faces (Faces and flows) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Let $G$ be a connected plane multigraph. Then the number of face colorings of $G$ with $k$ colors is $k \, F(G, k)$.
:::

::: proof
The face colorings of $G$ are the colorings of the vertices of the dual $G^{*}$ of @def:kur-dual, built for plane multigraphs as in @sec:mdm-dual, so their number is $P(G^{*}, k)$. As shown there, $G^{*}$ is connected, and by @prop:mdm-plane-dual, $M(G^{*})$ is isomorphic to $M(G)^{*}$, of rank $\lvert E \rvert - r(E)$. By @eq:ttp-chromatic with $c = 1$ and @prop:ttp-duality,
$$ P(G^{*}, k) = (-1)^{\lvert E \rvert - r(E)} \, k \, T(G^{*}; 1 - k, 0) = (-1)^{\lvert E \rvert - r(E)} \, k \, T(G; 0, 1 - k) = k \, F(G, k) . $$
:::

A bridge of $G$ has the same face on both sides. To see this, put two new vertices on each edge, as in @sec:mdm-dual, and use part 1 of @thm:kur-plane-facts. So no face coloring exists, and both sides are $0$. A loop of $G$ has different faces on its two sides, and its dual edge is a bridge of $G^{*}$. So a loop does not prevent a face coloring, and it does not prevent a nowhere-zero flow. If $G$ has no bridge, then $G^{*}$ has no loop, and the four color theorem (@thm:four-color), applied to $G^{*}$ with its parallel edges merged, gives $F(G, 4) > 0$. For graphs that are not plane, Tutte conjectured in 1954 that for each bridgeless graph a group of order $5$ is enough [@tutte1954b]. The survey [@ellismonaghanmerino2011], a preprint of 2008, treats this as unsolved. The Petersen graph shows that order $4$ is not enough [@tutte1954b].

::: theorem thm:ttp-six-flows (Six flows) {lean="none: Mathlib has no orientations of multigraphs and no flows"}
For each bridgeless multigraph $G$ and each abelian group $\Gamma$ of order $6$, $F(G; \Gamma) > 0$.
:::

The survey [@ellismonaghanmerino2011] reports that Seymour proved this in 1981, with the group $\mathbb{Z}_2 \times \mathbb{Z}_3$ [@seymour1981]. Up to isomorphism this is the only abelian group of order $6$. We do not prove the theorem here.

::: check chk:ttp-flows

1. Compute $F(C_n, k)$ from $T(C_n)$, and explain the answer by the flows on a cycle.
2. Check the conservation at the vertices $3$ and $4$ in @fig:ttp-flow.
3. The digon $C_2$ is a plane graph with two faces. Count its face colorings with $k$ colors directly, and by @cor:ttp-faces.
:::
