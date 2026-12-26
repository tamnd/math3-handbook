---
title: "Groups that fix a vertex of each tree"
---

Some infinite groups fix a vertex of each tree, as finite groups do. They cannot split.

::: definition def:bsth-fa (Property FA)
A group $G$ has **property FA** if each action of $G$ without inversions on a tree has a vertex that $G$ fixes.
:::

::: theorem thm:bsth-fa (What property FA means) {lean="none: Mathlib has no actions on trees"}
A countable group $G$ has property FA exactly if the following three conditions hold.

1. $G$ is finitely generated.
2. There is no surjective homomorphism from $G$ to $\mathbb{Z}$.
3. $G$ is not an amalgam $A *_C B$ with $C \neq A$ and $C \neq B$.

If $G$ is not countable, then condition 1 changes: $G$ is not the union of a strictly increasing sequence of subgroups [@serre1980].
:::

::: proof
*Property FA gives the conditions.* A surjective map to $\mathbb{Z}$ lets $G$ act on the line by translations, without a fixed vertex. If $G = A *_C B$ fixes a vertex of its tree, then $G$ is a conjugate of $A$ or of $B$. So $G = A$, for example, and $C = A \cap B = B$.

Suppose that $G$ is not finitely generated. Since $G$ is countable, it is the union of groups $G_0 \subsetneq G_1 \subsetneq G_2 \subsetneq \cdots$. Let the vertices of $T$ be the cosets $gG_n$ for all $n \geq 0$, with an edge from $gG_n$ to $gG_{n+1}$. If $g^{-1}h \in G_k$, then $gG_k = hG_k$, so $T$ is connected. Exactly one edge starts at each vertex. So a closed path of positive length comes to a vertex with the least $n$ and leaves it through the same edge. Its edges are not distinct, and $T$ is a tree. If $G$ fixed the vertex $gG_n$, then $G = G_n$, which is false.

*The conditions give property FA.* Let $G$ act without inversions on $T$. By @thm:bsth-structure, $G$ is the fundamental group of a graph of groups on $Y = G \backslash T$. The vertex groups are the stabilizers of the vertices of a subtree $T_0 \subseteq T$ as in @lem:bsth-lift, whose image is a maximal tree of $Y$. If we map all vertex groups to $1$, then we get the free group on the edges outside this maximal tree. By condition 2 there are no such edges. So the stabilizers of the vertices of $T_0$ generate $G$, and finitely many of them are enough. Let $T_1 \subseteq T_0$ be a finite subtree that contains their vertices. If $g$ fixes a vertex of $T_1$, then $T_1$ and $gT_1$ meet. So the union of all $gT_1$ is a subtree that $G$ keeps, with finitely many orbits of edges.

Among all such subtrees choose $T'$ with the least number of orbits of edges. If there is no edge, then $T'$ is one vertex, and $G$ fixes it. Otherwise choose an edge $e$ of $T'$, and shrink all edges outside the orbit $Ge$. By condition 2 the new quotient graph is not a loop, so $G = A *_C B$, where $A$ and $B$ are the stabilizers of the ends of $e$ in the new tree. By condition 3, $G = B$ or $G = A$. So $G$ keeps one of the components that were shrunk. It is a subtree with fewer orbits of edges, which contradicts the choice of $T'$.
:::

For example, a finitely generated group in which each element has finite order has property FA. For in an amalgam as in condition 3 a product $ab$ with $a \in A \setminus C$ and $b \in B \setminus C$ has infinite order. Chapter 3 has an infinite group of this kind. By @thm:bsth-stallings a countable group with property FA has at most one end.

## One element and several

To prove property FA for a group, we study the fixed vertices of its generators. If a group fixes two vertices, then it fixes the reduced path between them. So the fixed vertices form a subtree if there are any.

::: lemma lem:bsth-axis (The axis) {lean="none: Mathlib has no actions on trees"}
Let $g$ act on a tree $T$ without an inversion and without a fixed vertex. Then there is exactly one line in $T$ that $g$ keeps, the *axis* of $g$, and $g$ moves its points by a translation of length $\ell \geq 1$.
:::

::: proof
Choose a vertex $v$ for which $\ell = d(v, gv)$ is as small as possible. We claim that the paths $[v, gv]$ and $[gv, g^2v]$ form together a reduced path. Let $x$ be the vertex before $gv$ on the first path, and $x'$ the vertex after $v$. The second path begins with the edge from $gv$ to $gx'$. If the path turns back at $gv$, then $gx' = x$. For $\ell = 1$ this means that $g$ inverts an edge. For $\ell \geq 2$ it means $d(x', gx') = d(x', x) = \ell - 2$, which contradicts the choice of $v$. So the paths $g^k[v, gv]$ for $k \in \mathbb{Z}$ form a line without turning back. By @lem:bsth-local it is a line in $T$. For a vertex $p$ with the distance $r$ from this line, the path from $p$ to $gp$ goes to the line, along it and then to $gp$. So $d(p, gp) = 2r + \ell$. On a second line that $g$ keeps, $g$ is also a translation, so $r$ is constant. But the distances of neighbouring vertices from the axis differ if one of them is not on it. So $r = 0$, and the lines are equal.
:::

::: lemma lem:bsth-bridge (Two elements with fixed vertices) {lean="none: Mathlib has no actions on trees"}
Let $a$ and $b$ fix vertices of $T$, but no vertex together. Let $k$ be the distance of the subtrees that they fix. Then $ab$ has an axis, with $\ell = 2k$.
:::

::: proof
Let $[p, q]$ be the shortest path between the two subtrees, the *bridge* in @fig:bsth-fixed, where $a$ fixes $p$ and $b$ fixes $q$. The paths $[q, p]$ and $a[p, q]$ form a path from $q$ to $aq = abq$. It does not turn back at $p$, since $a$ moves the first edge of $[p, q]$. The next piece is $ab[q, p]$. The path does not turn back at $aq$ either, since $b$ moves the first edge of $[q, p]$. So the images of the path from $q$ to $abq$ under the powers of $ab$ form a line, and $ab$ moves it by $2k$.
:::

::: figure fig:bsth-fixed {fig=g17-bsth-fixed width=0.9}
The subtrees that $a$ and $b$ fix (thick), and the bridge $[p, q]$ between them, here with $k = 2$. The dashed line is a part of the axis of $ab$.
:::

::: lemma lem:bsth-helly (Subtrees that meet in pairs) {lean="none: no statement in Mathlib"}
Let $T_1, \dots, T_n$ be subtrees of a tree such that each two have a common vertex. Then all of them have a common vertex.
:::

::: proof
Let $n = 3$, and let $x \in T_1 \cap T_2$, $y \in T_2 \cap T_3$ and $z \in T_1 \cap T_3$. Let $m$ be the last common vertex of the paths $[x, y]$ and $[x, z]$. Then $[y, m]$ and $[m, z]$ form a reduced path, so $m \in [y, z]$. The three paths lie in $T_2$, $T_1$ and $T_3$, so $m$ lies in all three subtrees. For $n > 3$ the subtrees $T_i \cap T_n$ with $i < n$ meet in pairs by the case of three. By induction they have a common vertex.
:::

So let $G$ be generated by $a_1, \dots, a_n$, and let all $a_i$ and all $a_ia_j$ have finite order. By @prop:bsth-finite they fix vertices, by @lem:bsth-bridge each two $a_i$ fix a common vertex, and by @lem:bsth-helly there is a vertex that $G$ fixes. So $G$ has property FA. An example is the group $\langle a, b \mid a^3, b^3, (ab)^3 \rangle$ of rotations and translations of the plane. Its translations form a subgroup $\mathbb{Z}^2$ of finite index, which has not property FA.

## The group SL(3, Z)

For $i \neq j$ let $e_{ij} \in SL(3, \mathbb{Z})$ be the matrix with $1$ on the diagonal and at the place $(i, j)$, and $0$ elsewhere. Row operations with integers bring each matrix of $SL(3, \mathbb{Z})$ to $I$, first in the first column by the Euclidean algorithm, and then in the others. So these six matrices generate the group. We write them on a hexagon in the order $e_{12}$, $e_{13}$, $e_{23}$, $e_{21}$, $e_{31}$, $e_{32}$. Neighbours commute, and each matrix is the commutator of its two neighbours in a suitable order (@fig:bsth-sl3). For example $[e_{12}, e_{23}] = e_{13}$, $[e_{23}, e_{31}] = e_{21}$ and $[e_{31}, e_{12}] = e_{32}$.

::: figure fig:bsth-sl3 {fig=g17-bsth-sl3 width=0.7}
The six elementary matrices. Lines join matrices that commute. The three filled dots generate the group.
:::

::: theorem thm:bsth-sl3 (SL(3, Z) has property FA) {lean="none: Mathlib has no actions on trees"}
$SL(3, \mathbb{Z})$ has property FA.
:::

::: proof
Let $SL(3, \mathbb{Z})$ act without inversions on a tree.

*Each $e_{ij}$ fixes a vertex.* Let $c = [x, y]$ be one of the six matrices, where $x$ and $y$ are its neighbours. Then $c$ commutes with $x$ and $y$. Suppose that $c$ has an axis $L$. Then $xL$ is the axis of $xcx^{-1} = c$, so $xL = L$. If $x$ reversed the direction of $L$, then $xcx^{-1}$ would move $L$ in the direction of $c^{-1}$. So $x$ moves $L$ by a translation, and so does $y$. Translations of a line commute, so $c = [x, y]$ fixes all points of $L$, a contradiction.

*Two of the three.* Let $x, y$ be two of $e_{12}, e_{23}, e_{31}$, and let $c$ be the matrix between them. Let $T_c$ be the subtree that $c$ fixes. Since $x$ commutes with $c$, it keeps $T_c$. It also fixes some vertex $p$ of $T$, so it fixes the vertex of $T_c$ that is nearest to $p$. Let $T_{c,x} \subseteq T_c$ be the subtree of the vertices that $x$ fixes. On $T_c$ the elements $x$ and $y$ commute, since $c$ acts there as $1$. So $y$ keeps $T_{c,x}$, and as before it fixes a vertex of it.

*All three.* By @lem:bsth-helly there is a vertex that $e_{12}$, $e_{23}$ and $e_{31}$ fix. They generate the group, since their commutators are the other three matrices.
:::

So $SL(3, \mathbb{Z})$ does not split over any subgroup, but $SL(2, \mathbb{Z})$ splits over $\{ \pm I \}$.

::: check chk:bsth-fa
1. Which of the three conditions of @thm:bsth-fa fails for $\mathbb{Q}$, for $\mathbb{Z}^2$ and for $SL(2, \mathbb{Z})$?
2. In $D_\infty$ acting on a line, find $a$ and $b$ as in @lem:bsth-bridge. What is $\ell$?
3. Find three connected subgraphs of a circle that meet in pairs and have no common vertex.
:::
