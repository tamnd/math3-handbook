---
title: "Nested cuts"
---

Two narrow cuts can cross each other, as two lines through a sheet of paper do. We want a family of cuts that do not cross, so that they stand one behind the other as the edges of a tree.

::: definition def:gend-nested (Nested cuts)
Let $A$ and $B$ be cuts. The four sets $A \cap B$, $A \cap B^*$, $A^* \cap B$ and $A^* \cap B^*$ are the *corners* of $A$ and $B$. The corners $A \cap B$ and $A^* \cap B^*$ are *opposite*, and so are the other two. $A$ and $B$ are **nested cuts** if at least one corner is empty. Otherwise they *cross*.
:::

So $A$ and $B$ are nested exactly if one of $A \subseteq B$, $A \subseteq B^*$, $A^* \subseteq B$ and $A^* \subseteq B^*$ holds. It is not enough that a corner is finite. If we replace a cut by its complement, the four corners remain the same.

::: figure fig:gend-corners {fig=g17-gend-corners width=0.95}
Left: two cuts $A$ and $B$ and the edges between their four corners. The edges $1$ to $4$ join neighbouring corners and count once on each side of @eq:gend-corners. The edge $5$ between the corners $A \cap B$ and $A^* \cap B^*$ counts twice on each side. The edge $6$ between the other two corners counts only on the right. Right: the two opposite corners $A \cap B$ and $A^* \cap B^*$ do not cross.
:::

::: lemma lem:gend-corners (Corners)
1. If $A$ and $B$ are sets of vertices with finite boundaries, then
$$ |\partial(A \cap B)| + |\partial(A \cup B)| \leq |\partial A| + |\partial B| , $$ {#eq:gend-corners}
and the difference is twice the number of the edges between $A \cap B^*$ and $A^* \cap B$.
2. If $A$ and $B$ are narrow cuts, then there is a pair of opposite corners that are both infinite. The two corners of each such pair are narrow cuts.
:::

::: proof
*Part 1.* The set $A \cup B$ is the complement of $A^* \cap B^*$. So the left side counts the edges that leave the corner $A \cap B$ and the edges that leave $A^* \cap B^*$. An edge inside one corner counts on neither side. An edge between two neighbouring corners, for example $A \cap B$ and $A \cap B^*$, lies in exactly one of $\partial A$ and $\partial B$, and it leaves exactly one of $A \cap B$ and $A^* \cap B^*$. So it counts once on both sides. An edge between $A \cap B$ and $A^* \cap B^*$ counts twice on the left and twice on the right. An edge between $A \cap B^*$ and $A^* \cap B$ does not count on the left and counts twice on the right.

*Part 2.* If all four corners are infinite, then there are two such pairs. Suppose that one corner is finite. We may replace $A$ or $B$ by its complement, so let $A \cap B$ be finite. Then $A \cap B^*$ is infinite, since $A$ is, and $A^* \cap B$ is infinite, since $B$ is. These two are opposite.

Now let $C$ and $D$ be two opposite corners that are infinite. After replacing $B$ by $B^*$, if necessary, $C = A \cap B$ and $D = A^* \cap B^*$. The complement of $C$ contains $D$, so $C$ is a cut, and in the same way $D$ is a cut. So $|\partial C| \geq k$ and $|\partial D| \geq k$. By part 1 we have $|\partial C| + |\partial D| \leq 2k$. So both are equal to $k$.
:::

::: lean lem:gend-corners
:::

If two narrow cuts cross, then we can replace them by two opposite corners. These do not cross each other, since they are disjoint. To see that this makes progress we count crossings. For a narrow cut $A$ let $m(A)$ be the number of narrow cuts that cross $A$.

::: theorem thm:gend-nested (Narrow cuts with the least number of crossings)
Let $X$ be a locally finite graph with at least two ends.

1. The number $m(A)$ is finite for each narrow cut $A$.
2. Let $\mathcal{M}$ be the set of the narrow cuts $A$ for which $m(A)$ is as small as possible. Any two cuts in $\mathcal{M}$ are nested.
3. If $A \in \mathcal{M}$, then $A^* \in \mathcal{M}$, and $gA \in \mathcal{M}$ for each automorphism $g$ of $X$.
:::

::: proof
*Part 1.* Choose a finite set $K$ of vertices that is connected and contains the end points of all edges of $\partial A$. Let $B$ be a narrow cut that crosses $A$. We claim that $\partial B$ contains an edge between two vertices of $K$. If not, then $K$ lies in $B$ or in $B^*$, since $K$ is connected. Let $K \subseteq B$. The other case is the same with $B$ and $B^*$ exchanged. By @prop:gend-connected-sides the set $B^*$ is connected, and it contains no end point of an edge of $\partial A$. So $B^*$ lies in $A$ or in $A^*$. Then a corner is empty, and $A$ and $B$ do not cross. This proves the claim. There are only finitely many edges between vertices of $K$, and by @lem:gend-finitely-many each of them lies in $\partial B$ for only finitely many narrow cuts $B$.

*Part 2.* Suppose that $A, B \in \mathcal{M}$ cross. By @lem:gend-corners there are two opposite corners that are narrow cuts. After replacing $B$ by $B^*$, if necessary, these are $C = A \cap B$ and $D = A^* \cap B^*$. We compare the crossings for each narrow cut $E$.

- *If $E$ crosses $C$ or $D$, then it crosses $A$ or $B$.* Let $E$ be nested with $A$ and with $B$. If $E$ or $E^*$ lies in $A^*$ or in $B^*$, then it is disjoint from $C$, and $E$ and $C$ are nested. Otherwise one of $E, E^*$ lies in $A$, and one of them lies in $B$. If it is the same one, then it lies in $C$. If they are different, say $E \subseteq A$ and $E^* \subseteq B$, then $A^* \subseteq E^* \subseteq B$. Then $D = \emptyset$, which is false. So $E$ and $C$ are nested. The same argument with $A^*, B^*$ in place of $A, B$ shows that $E$ and $D$ are nested.
- *If $E$ crosses $C$ and $D$, then it crosses $A$ and $B$.* Let $E$ be nested with $A$. If $E$ or $E^*$ lies in $A$, then it is disjoint from $D$. If $E$ or $E^*$ lies in $A^*$, then it is disjoint from $C$. So $E$ does not cross both. The same holds for $B$.

So each $E$ crosses at most as many of the two cuts $C, D$ as of the two cuts $A, B$. The cut $E = A$ crosses $B$, and it is nested with $C \subseteq A$ and with $D \subseteq A^*$. So for $E = A$ the number is strictly smaller. All these numbers are finite by part 1, and so
$$ m(C) + m(D) < m(A) + m(B) . $$ {#eq:gend-crossings}
One of $m(C), m(D)$ is smaller than the least value $m(A) = m(B)$, a contradiction.

*Part 3.* The cuts $A$ and $A^*$ have the same corners with each $B$, so $m(A^*) = m(A)$. An automorphism maps narrow cuts to narrow cuts and crossings to crossings.
:::

In the four graphs of @ex:gend-narrow no two narrow cuts cross, so $\mathcal{M}$ consists of all narrow cuts. The next example has crossings.

::: example ex:gend-crossing (Crossing narrow cuts)
Replace each edge of the line $\mathbb{Z}$ by a square: the vertices are $v_n$, $a_n$ and $b_n$ for $n \in \mathbb{Z}$, and $v_n$ and $v_{n+1}$ are joined by the two paths over $a_n$ and over $b_n$. A cut has to interrupt both paths of some square, so $k = 2$. In each square there are four ways to choose one edge from each path. So the graph has four pairs $A, A^*$ of narrow cuts for each square. Name such a cut by the place of its two edges, for example $(1, 2)$ for the first edge on the path over $a_n$ and the second on the path over $b_n$. Then $(1, 2)$ and $(2, 1)$ cross. Their corners give $(1, 1)$ and $(2, 2)$, which are nested with all others. So $m = 2$ for $(1, 2)$ and $(2, 1)$, since the cut and its complement both count, and $m = 0$ for $(1, 1)$ and $(2, 2)$. The set $\mathcal{M}$ consists of the cuts around the vertices $v_n$.
:::

::: check chk:gend-nested
1. Show that $\{ x \geq 0 \} \cup \{ -3 \}$ and $\{ x \geq -1 \}$ are cuts of $\mathbb{Z}$ that cross. Which corners are finite?
2. Let $A \subseteq B$ be cuts. Which corner is empty? Is @eq:gend-corners an equality?
3. Where does the proof of part 1 use that $B$ is narrow, and not only a cut?
:::
