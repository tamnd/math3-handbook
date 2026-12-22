---
title: Kuratowski's theorem
---

We now prove the theorem that D1 stated as @thm:col-kuratowski. The proof is due to C. Thomassen [@thomassen1981]. It reduces the theorem to 3-connected graphs, contracts an edge with Thomassen's lemma (@thm:kcon-contractible-edge), draws the smaller graph by induction, and then pulls the edge apart again.

::: theorem thm:kur-kuratowski (Kuratowski's theorem) {lean="none: Kuratowski's theorem is not in Mathlib, and it needs plane drawings"}
A graph is planar if and only if it has no Kuratowski subgraph.
:::

A planar graph has no Kuratowski subgraph, by @cor:col-k5-k33 and the remark after @def:kur-subdivision. The rest of the section proves the converse. Suppose that it fails, and let $G$ be a graph that is not planar and has no Kuratowski subgraph, with as few edges as possible. We derive a contradiction in two steps.

## The reduction to 3-connected graphs

::: lemma lem:kur-three-connected-reduction (The smallest counterexample is 3-connected) {lean="none: a step in the proof of Kuratowski's theorem, which needs plane drawings"}
The graph $G$ is 3-connected.
:::

::: proof
We may delete isolated vertices from $G$. Graphs with at most four vertices are planar, so $G$ has at least five vertices. Subgraphs of $G$ have no Kuratowski subgraph, so every subgraph of $G$ with fewer edges is planar.

Suppose first that $G$ is not 2-connected. Then $G = G_1 \cup G_2$, where $G_1$ and $G_2$ have edges, and they share at most one vertex $x$. Each $G_i$ has fewer edges than $G$, so it is planar. By fact 3 of @thm:kur-plane-facts we draw $G_2$ with $x$ on its outer face. Shrink this drawing and put it inside a face of $G_1$ at $x$, with the two copies of $x$ at the same point. If there is no common vertex, any face of $G_1$ will do. This is a drawing of $G$, a contradiction.

Suppose next that $G$ is 2-connected and has a separating set $\{x, y\}$. Then $G = G_1 \cup G_2$, where $G_1$ and $G_2$ share only $x$ and $y$, and each has a vertex outside $\{x, y\}$. Let $H_i = G_i + xy$, with the edge $xy$ added if it is not there. A vertex of $G_2$ outside $\{x, y\}$ has degree at least 2, so $G_2$ has at least two edges, and $H_1$ has fewer edges than $G$. The same holds for $H_2$.

If $H_1$ had a Kuratowski subgraph $K$, then $K$ uses the edge $xy$, since $G_1$ has none. The graph $G_2$ has a path from $x$ to $y$ through a vertex outside $\{x, y\}$, by 2-connectivity. Replace $xy$ by this path, and we get a Kuratowski subgraph of $G$. So $H_1$, and in the same way $H_2$, has no Kuratowski subgraph, and both are planar by the choice of $G$. Draw $H_2$ with $xy$ on the outer face, and put this drawing into a face of $H_1$ at the edge $xy$, so that the two copies of $xy$ agree. Then delete $xy$ if $G$ does not contain it. This is a drawing of $G$, a contradiction.
:::

## The induction step

By @lem:kur-three-connected-reduction, $G$ is 3-connected, and $G \ne K_4$ since $K_4$ is planar. By @thm:kcon-contractible-edge, $G$ has an edge $e = xy$ such that $G/e$ is 3-connected. The graph $G/e$ has fewer edges than $G$, and it has no Kuratowski subgraph by @lem:kur-contraction. So $G/e$ is planar. The next lemma then shows that $G$ is planar, the contradiction that proves @thm:kur-kuratowski.

::: lemma lem:kur-extend-embedding (Pulling an edge apart) {lean="none: needs plane drawings and their faces"}
Let $G$ be a 3-connected graph without a Kuratowski subgraph, and let $e = xy$ be an edge such that $G/e$ is 3-connected and planar. Then $G$ is planar.
:::

::: proof
Draw $G/e$, and let $z$ be the vertex that $e$ became. The graph $G/e - z$ is 2-connected, so the face of $G/e - z$ that contains the point $z$ is bounded by a cycle $C$, by @prop:kur-face-cycles. All neighbours of $z$ lie on $C$, since the arcs from $z$ to them run inside that face. Let $X$ be the set of neighbours of $x$ in $G$ other than $y$, and $Y$ the set of those of $y$ other than $x$. Both lie on $C$, and $|X|, |Y| \ge 2$, since $G$ has least degree at least 3.

Let $x_1, \dots, x_k$ be the vertices of $X$ in their order on $C$. For each $i$ let $P_i$ be the path of $C$ from $x_i$ to $x_{i+1}$ that contains no other vertex of $X$, with $x_{k+1} = x_1$. Three cases arise.

**Case 1: $Y$ lies on one path $P_i$.** Delete the arcs from $z$ to the vertices of $Y \setminus X$, and call $z$ now $x$. In the drawing that is left, the arcs from $x$ to $x_i$ and to $x_{i+1}$ and the path $P_i$ bound a face $F$. Put $y$ in $F$ close to $x$, and join it to $x$ by a short segment. For each $u \in Y$ draw the edge $yu$ along the old arc from $z$ to $u$, close to it and inside $F$. @fig:kur-thomassen shows this. We get a drawing of $G$.

**Case 2: $X$ and $Y$ have three common vertices $u_1, u_2, u_3$.** The cycle $C$ is the union of three paths between them. These paths, with the edges from $x$ and from $y$ to $u_1, u_2, u_3$ and the edge $xy$, form a subdivision of $K_5$ with the branch vertices $x, y, u_1, u_2, u_3$.

**Case 3: there are $y_1, y_2 \in Y$ and $x_i, x_j \in X$, four different vertices, in the order $y_1, x_i, y_2, x_j$ around $C$.** Take the four paths of $C$ between them and the edges $x x_i$, $x x_j$, $y y_1$, $y y_2$ and $xy$. They form a subdivision of $K_{3,3}$ with the parts $\{x, y_1, y_2\}$ and $\{y, x_i, x_j\}$.

Cases 2 and 3 cannot occur, since $G$ has no Kuratowski subgraph. @fig:kur-thomassen-cases shows the two subgraphs. It remains to show that one of the three cases always holds. Suppose that case 1 fails. If $Y$ has a vertex $y_1 \notin X$, it lies inside one path $P_i$, other than its ends. Since case 1 fails, some $y_2 \in Y$ is not on $P_i$, and $y_1, x_{i+1}, y_2, x_i$ is case 3. If $Y \subseteq X$ and $|Y| \ge 3$, we have case 2. If $Y = \{x_a, x_b\} \subseteq X$, these two are not consecutive in $X$, as case 1 fails. So each of the two paths of $C$ between them contains a vertex of $X$, and with these two vertices we have case 3.
:::

::: figure fig:kur-thomassen {fig=d3-kur-thomassen width=1.0}
Case 1 of @lem:kur-extend-embedding. (a) The drawing of $G/e$: the vertex $z$ inside the cycle $C$, with the neighbours $x_1, \dots, x_4$ of $x$ (dots) and the neighbours of $y$ (squares), all on the path $P_1$ from $x_1$ to $x_2$. (b) The drawing of $G$: $x$ takes the place of $z$, and $y$ sits between the arcs to $x_1$ and $x_2$ and keeps its arcs to $P_1$.
:::

::: figure fig:kur-thomassen-cases {fig=d3-kur-thomassen-cases width=1.0}
The two other cases of @lem:kur-extend-embedding, in bold. (a) Three common neighbours $u_1, u_2, u_3$ of $x$ and $y$ on $C$ give a subdivision of $K_5$. (b) Neighbours $y_1, x_i, y_2, x_j$ in alternating order around $C$ give a subdivision of $K_{3,3}$.
:::

This completes the proof of @thm:kur-kuratowski. The proof is an algorithm in disguise: it contracts edges down to $K_4$, and on the way back it either extends the drawing or finds a Kuratowski subgraph.

## Wagner's theorem

K. Wagner stated the theorem with minors in 1937 [@wagner1937].

::: theorem thm:kur-wagner (Wagner's theorem) {lean="none: rests on Kuratowski's theorem and graph minors"}
A graph is planar if and only if it has neither $K_5$ nor $K_{3,3}$ as a minor.
:::

::: proof
By @thm:kur-k5-k33-minor, $G$ has a $K_5$ or $K_{3,3}$ minor exactly when it has a Kuratowski subgraph. By @thm:kur-kuratowski this happens exactly when $G$ is not planar.
:::

Wagner's form fits the minor-closed family of planar graphs (@thm:kur-minor-closed): the family is described by two graphs that are not in it, and it contains every graph that has neither of them as a minor. The notes tell how far this idea goes.

The Petersen graph is not planar: it has the $K_5$ minor of @fig:kur-minor and the $K_{3,3}$ subdivision of @fig:kur-subdivision.

::: check chk:kur-kuratowski
1. Which step of the proof of @lem:kur-three-connected-reduction needs the edge $xy$ on the outer face of the drawing of $H_2$?
2. Which case of @lem:kur-extend-embedding holds when $Y = \{x_i, x_{i+1}\}$ for consecutive vertices of $X$?
3. Where does the proof of @lem:kur-extend-embedding use that $G/e$ is 3-connected, and not only planar?
:::
