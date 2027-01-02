---
title: The Lemke-Howson algorithm
---

The pair $(0, 0)$ is completely labeled, and @lem:lmkh-simple says how to move along an edge of $P$ or $Q$. The algorithm of Lemke and Howson [@lemke1964] joins the two facts. It gives up one label, and then it moves from vertex to vertex and keeps all other labels, until the missing label comes back. In this section the game $(A, B)$ is nondegenerate, $A > 0$ and $B > 0$, and $[m + n] = \{ 1, \dots, m + n \}$.

::: algorithm alg:lmkh-lemke-howson (Lemke-Howson algorithm) {lean="none: the algorithm is not formalized"}
Input: a nondegenerate $m \times n$ game $(A, B)$ with $A, B > 0$, and a label $k \in [m + n]$.
1. set $(u, v) = (0, 0)$ and $\ell = k$; let $R$ be $P$ if $k \le m$ and $Q$ if not
2. repeat:
3. | in $R$, drop the label $\ell$: move $u$ (if $R = P$) or $v$ (if $R = Q$) along the edge of @lem:lmkh-simple, part 3, to the next vertex
4. | let $\ell$ be the new label of that vertex, and let $R$ be the other polytope
5. until $\ell = k$
6. return $\bar x = u / \mathbf 1^{\mathsf T} u$ and $\bar y = v / \mathbf 1^{\mathsf T} v$
:::

The label $\ell$ of step 4 is a duplicate. Before the move, every label other than $k$ was a label of $u$ or of $v$. The new label is not a label of the vertex that moved, since it is new there, so if $\ell \ne k$ it is a label of the other vertex. Step 3 of the next round drops it there. We call this method the **Lemke-Howson algorithm**. To prove that it stops at an equilibrium, we look at all the pairs that it could visit.

::: theorem thm:lmkh-lemke-howson (Lemke and Howson) {lean="none: the theorem is not formalized"}
Let $(A, B)$ be nondegenerate with $A, B > 0$, and let $k \in [m + n]$. Let $G_k$ be the graph whose nodes are the pairs $(u, v)$ of vertices of $P$ and $Q$ with
$$ L(u) \cup L(v) \supseteq [m + n] \setminus \{ k \} . $$
Join $(u, v)$ to $(u', v)$ if $u'$ is the other end of the edge of $P$ that drops a label $h$ at $u$ and $(L(u) \setminus \{ h \}) \cup L(v) \supseteq [m + n] \setminus \{ k \}$. Join $(u, v)$ to $(u, v')$ in the same way in $Q$. Then $(0, 0)$ and the completely labeled pairs have degree $1$ in $G_k$, and all other nodes have degree $2$. So the nodes of degree $1$ are the ends of paths, and @alg:lmkh-lemke-howson follows the path from $(0, 0)$. It stops after finitely many steps at a completely labeled pair $(u, v) \ne (0, 0)$, and $(\bar x, \bar y)$ is a Nash equilibrium.
:::

::: proof
First, the joins are symmetric. Let the edge that drops $h$ at $u$ end at $u'$, where the new label is $h'$. The points of the edge are the points of $P$ with the labels $L(u) \setminus \{ h \} = L(u') \setminus \{ h' \}$. So it is also the edge that drops $h'$ at $u'$, and the condition for the join is the same at both ends. By @lem:lmkh-simple, part 3, at a vertex $u$ each label $h \in L(u)$ gives exactly one edge, and different labels give different edges, since the edges carry different sets of labels.

Let $(u, v)$ be a node. By @lem:lmkh-simple, part 2, $u$ has exactly $m$ labels and $v$ has exactly $n$. A join at $(u, v)$ drops one label $h$ of $u$ or of $v$, and it is allowed exactly when $h = k$ or $h$ is a label of both $u$ and $v$. Otherwise $h$ is a label other than $k$ that the new pair lacks.

Let $(u, v)$ be completely labeled. Then $m + n$ labels with multiplicity give all $m + n$ labels, so each label belongs to exactly one of $L(u)$ and $L(v)$. No label is shared, so the only allowed join drops $k$, in $P$ if $k \in L(u)$ and in $Q$ if $k \in L(v)$. The degree is $1$. This covers $(0, 0)$.

Let $(u, v)$ be a node that is not completely labeled. Then $L(u) \cup L(v) = [m + n] \setminus \{ k \}$, and $m + n$ labels with multiplicity give $m + n - 1$ labels. So exactly one label $h$ is shared, and $h \ne k$. The allowed joins drop $h$ in $P$ and drop $h$ in $Q$. These are two different neighbors, so the degree is $2$.

The graph is finite, since $P$ and $Q$ have finitely many vertices. Walk from $(0, 0)$ along $G_k$ and never turn back. The walk never returns to a node it has seen: the first node seen again would have three edges in the walk, or would be $(0, 0)$, which has degree $1$. So the walk stops, and it stops at a node of degree $1$ other than $(0, 0)$, a completely labeled pair. By @prop:lmkh-labels, $(\bar x, \bar y)$ is an equilibrium. At each step the walk drops the shared label, as @alg:lmkh-lemke-howson does in its step 3, so the algorithm follows this walk.
:::

The theorem gives a proof that a nondegenerate game has an equilibrium that uses no fixed point theorem. It gives one more fact, which the earlier chapters could not see.

::: proposition prop:lmkh-odd (An odd number of equilibria) {lean="none: no Lean tie is planned"}
A nondegenerate bimatrix game has an odd number of Nash equilibria.
:::

::: proof
Add a constant to the payoffs so that $A, B > 0$; this changes neither the equilibria nor nondegeneracy. Take $k = 1$ in @thm:lmkh-lemke-howson. The sum of the degrees of the nodes of $G_1$ is twice the number of joins, so it is even, and so the number of nodes of odd degree is even. These nodes are $(0, 0)$ and the completely labeled pairs other than $(0, 0)$. Each completely labeled pair is a node. By @lem:lmkh-simple, part 1, its points have at most $m$ and $n$ labels, so exactly $m$ and $n$, and by part 2 they are vertices. By @prop:lmkh-labels the latter are in one-to-one correspondence with the equilibria. So the number of equilibria plus one is even.
:::

The game @eq:lmkh-opening-game has three equilibria, and the game @eq:lmkh-example has three too. @prop:sgam-two-by-two-odd proved the same fact for $2 \times 2$ games by cases.

## Pivots in two tableaux

A program does not move along edges by geometry. It uses the systems of @sec:lmkh-polytopes,
$$ B^{\mathsf T} x + r = \mathbf 1 , \qquad A y + s = \mathbf 1 , $$
with $x, r, y, s \ge 0$. The variables $x_i$ and $s_i$ carry the label $i$, and $r_j$ and $y_j$ carry the label $m + j$. A vertex of $P$ is a basis of the first system, and its labels are its nonbasic variables. At $(0, 0)$ the slack variables $r$ and $s$ are basic. To drop a label in $P$, the variable with this label enters the basis of the first system. The ratio test of @prop:lpsx-ratio-test, without the cost row, picks the variable that leaves, and the pivot of @prop:lpsx-pivot gives the tableau of the next vertex. The label of the leaving variable is the new label. Then the variable with that label enters in the other system, and so on. The algorithm keeps $x_i s_i = 0$ and $r_j y_j = 0$ for all but one label, and it is called complementary pivoting.

In a nondegenerate game the minimum of the ratio test is attained only once, since a tie would give a vertex with $m + 1$ labels. The program also breaks ties by the lexicographic ratio test, which simulates a small perturbation of the right side $\mathbf 1$. Lemke and Howson suggested it, and with it the method works for degenerate games too [@vonstengel2002, Section 2.6]. The program uses exact rational arithmetic, and this is its main loop.

```go file=examples/C21/lemke/lemke.go region=lh
steps := 0
inP := k <= m // the polytope where the next label is dropped
drop := k
for {
    var left int
    if inP {
        e := varP(drop)
        r := P.leaving(e)
        left = labelP(P.basis[r])
        P.pivot(r, e)
    } else {
        e := varQ(drop)
        r := Q.leaving(e)
        left = labelQ(Q.basis[r])
        Q.pivot(r, e)
    }
    steps++
    if left == k { // the missing label is picked up
        break
    }
    drop, inP = left, !inP // the duplicate label is dropped in the other polytope
}
```

## The example

For the game @eq:lmkh-example, @fig:lmkh-path shows the path for $k = 2$. We write a pair as $[u \mid v]$. At $[0 \mid 0]$ drop the label $2$ in $P$: $u$ moves along the $x_2$ axis to $(0, \frac15, 0)$, with the labels $1, 3, 5$. The new label $5$ is also a label of $v = 0$, so drop $5$ in $Q$: $v$ moves to $(0, \frac13)$, with the labels $3, 4$. The label $3$ is shared, so drop it in $P$: $u$ moves to $(0, \frac2{11}, \frac1{11})$, with the labels $1, 4, 5$. The label $4$ is shared, so drop it in $Q$: $v$ moves to $(\frac1{10}, \frac3{10})$, with the labels $2, 3$. The label $2$ is back, and the pair is $E_3$. The table gives the paths for all five labels.

| $k$ | Steps | End | Vertices of $P$ and $Q$ on the way |
| --- | --- | --- | --- |
| $1$ | $2$ | $E_1$ | $u = (\frac15, 0, 0)$, then $v = (\frac16, 0)$ |
| $2$ | $4$ | $E_3$ | as in the text |
| $3$ | $3$ | $E_1$ | $u = (0, 0, \frac13)$, $v = (\frac16, 0)$, $u = (\frac15, 0, 0)$ |
| $4$ | $2$ | $E_1$ | $v = (\frac16, 0)$, then $u = (\frac15, 0, 0)$ |
| $5$ | $4$ | $E_3$ | $v = (0, \frac13)$, $u = (0, 0, \frac13)$, $v = (\frac1{10}, \frac3{10})$, $u = (0, \frac2{11}, \frac1{11})$ |

::: figure fig:lmkh-path {fig=c21-lmkh-path width=0.9}
The Lemke-Howson path for the game @eq:lmkh-example with the dropped label $k = 2$. The steps alternate between $P$ (left) and $Q$ (right) and are numbered $1$ to $4$. The mark $t : -a, +b$ of step $t$ says that the step drops the label $a$ and picks up the label $b$. The path ends at the equilibrium $E_3$.
:::

No path from $(0, 0)$ ends at $E_2$. The theorem explains where $E_2$ is. In $G_1$ the node $E_2 = [(\frac19, \frac19, 0) \mid (\frac18, \frac14)]$ has degree $1$, so it is the end of a path. The label $1$ belongs to $v$, so drop it in $Q$: $v$ moves to $(\frac1{10}, \frac3{10})$ and picks up $3$. Drop $3$ in $P$: $u$ moves to $(0, \frac2{11}, \frac1{11})$ and picks up $1$. This is $E_3$. So in $G_1$ the path from $(0, 0)$ joins $(0, 0)$ to $E_1$, and a second path joins $E_2$ to $E_3$. The game @eq:lmkh-opening-game is the same: the six paths from $(0, 0)$ end at the pure equilibrium or at the equilibrium with the supports $\{ 1, 3 \}$ and $\{ 1, 2 \}$, and never at the equilibrium with full supports. In general the paths of all labels $k$ together need not reach every equilibrium from $(0, 0)$. Von Stengel reports this, with an example of R. Wilson that Shapley gives [@vonstengel2002, Section 2.3].

::: check chk:lmkh-algorithm
1. In the game @eq:lmkh-example, run @alg:lmkh-lemke-howson with $k = 4$. Which label does the first step pick up, and in which polytope?
2. Why can the walk in the proof of @thm:lmkh-lemke-howson not come back to $(0, 0)$?
3. A nondegenerate game has a pure equilibrium and a mixed equilibrium that you know. What can you say about the number of its other equilibria?
:::
