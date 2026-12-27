---
title: The algorithm of Edmonds with costs
---

The Hungarian method keeps prices, looks only at tight pairs, and changes the prices when it is stuck. The blossom algorithm looks for augmenting paths in any graph and shrinks odd cycles. Edmonds put the two together [@edmonds1965a]. We look for a perfect matching of tight edges, and for circles and moats at the same time.

## What the algorithm knows

A *node* is a vertex or a blossom. A *blossom* $B$ is an odd cycle of at least three nodes that have no common vertex, with a tight edge of $G$ between each two neighbors on the cycle. The nodes on the cycle can be blossoms themselves. We write $V(B)$ for the set of all vertices in $B$. This is an odd number of odd numbers of vertices, so $\lvert V(B) \rvert$ is odd. The blossom has the dual variable $y_B = y_{V(B)}$, the width of its moat.

At each time every vertex is in exactly one *outermost* node, which is not part of a larger blossom. The algorithm works with the small graph whose vertices are the outermost nodes. It keeps a matching $M$ in this small graph. Three invariants hold at each time:

- (I1) $y$ satisfies the constraints of @eq:wmat-dual, and $y_S > 0$ only for the sets $S = V(B)$ of the present blossoms;
- (I2) the edges on the cycle of each blossom are tight;
- (I3) the edges of $M$ are tight.

For the edges inside a blossom we do not decide yet which ones are in the matching. This decision comes when the blossom is opened. Suppose that the edge of the matching at $B$ ends in the node $B_1$ on the cycle. The other nodes on the cycle are an even number, and they stand in a row. So we match the second with the third, the fourth with the fifth, and so on, with edges of the cycle. Then we do the same inside each blossom that is opened next. An outside edge can end at any vertex of $B$, and there is always a way to match the rest.

At the start there are no blossoms, $M$ is empty, and all $y_v$ are equal to half of the smallest cost. So (I1) holds, and at least one edge is tight.

## The change of the dual solution

A phase grows trees from all free outermost nodes. All edges of the trees are tight. As in Section 5.3 the nodes of the trees are outer or inner, the roots are outer, and each inner node has exactly one child, its partner. We call a node *away* if it is in no tree.

When no tight edge helps, we take a number $\varepsilon \ge 0$ and change the variables of the outermost nodes: $+\varepsilon$ for each outer node, and $-\varepsilon$ for each inner node. For a single vertex $v$ this is the variable $y_v$, and for a blossom $B$ it is $y_B$. All variables inside of blossoms stay as they are.

::: figure fig:wmat-dual-change {fig=c7-wmat-dual-change width=0.95}
Two trees with the signs of the change. Outer nodes are filled, inner nodes are white, thick edges are in the matching, and the large node is an inner blossom. The dashed edges can limit $\varepsilon$: the edge 1 to a node outside the trees, the edge 2 between two outer nodes. The third limit is the width of the moat of the inner blossom.
:::

What happens to the slack of an edge? If its ends are in the same outermost node, nothing changes. Otherwise it pays for the variables of both outermost nodes. This table has the change of the slack.

| ends of the edge | outer | inner | away |
| --- | --- | --- | --- |
| outer | $-2\varepsilon$ | 0 | $-\varepsilon$ |
| inner | 0 | $+2\varepsilon$ | $+\varepsilon$ |
| away | $-\varepsilon$ | $+\varepsilon$ | 0 |

The edges of the trees join outer and inner nodes, so they stay tight. The edges of $M$ outside the trees do not change. So (I2) and (I3) survive. For (I1) we need three limits:

1. $\varepsilon \le$ slack of each edge between an outer node and an away node;
2. $\varepsilon \le$ half of the slack of each edge between two different outer nodes;
3. $\varepsilon \le y_B$ for each inner blossom $B$, since the width of a moat is not negative.

Single vertices give no limit, because $y_v$ is free. We take the largest $\varepsilon$ that is allowed. It can be 0. Then one of the limits is reached, and something new is possible. This is marked with the edge numbers 1 and 2 in @fig:wmat-dual-change.

## The four events

*Grow.* An edge between an outer node and an away node $X$ is tight. Then $X$ becomes inner, and its partner becomes outer. The partner exists, since free nodes are roots.

*Shrink.* An edge between two outer nodes of the same tree is tight. With the two ways toward the root it closes an odd cycle. This cycle becomes a new outermost node, a blossom with $y_B = 0$. It is outer, and it takes the place of the node where the two ways meet.

*Augment.* An edge between outer nodes of two trees is tight. Then the two paths to the roots and this edge form an augmenting path in the small graph. We exchange the edges along it, and the phase ends. The blossoms stay, with their moats, and all labels are removed.

*Expand.* An inner blossom $B$ has $y_B = 0$. Its moat has no water left, and we open it. @fig:wmat-expand shows how. The edge to the parent ends in a node $p$ on the cycle, and the edge of the matching ends in a node $q$. The other nodes on the cycle are matched as described above. One of the two ways from $p$ to $q$ along the cycle has an even number of edges. This way stays in the tree, and its nodes are inner, outer, inner, and so on until $q$, which is inner. The nodes on the other way leave the tree. They are away, and they are matched in pairs.

::: figure fig:wmat-expand {fig=c7-wmat-expand width=0.95}
An inner blossom with five nodes before and after it is expanded. The parent edge comes in at $p$, and the edge of the matching goes out at $q$. Outer nodes are filled, inner nodes are white, and the two gray nodes with the dashed border leave the tree as a matched pair.
:::

Why do we need this event? The outer blossoms keep their moats or get more water. But an inner blossom must give water back, and when it has none left, it is in the way as one node. The Hungarian method has no blossoms, so it has no such event.

::: algorithm alg:wmat-weighted-blossom (Cheapest perfect matching) {lean="none: checked by the Go tests"}
1. put $y_v = \frac12 \min_e c_e$ for each vertex, or 0 if there is no edge; start without blossoms and with $M = \emptyset$
2. while an outermost node is free: start a phase; each free outermost node is the root of a tree and is outer, and all other nodes are away
3. $\quad$ find the largest $\varepsilon$ with the three limits; if there is no limit, return the set $A$ of all inner nodes: there is no perfect matching
4. $\quad$ add $\varepsilon$ at each outer node, and subtract $\varepsilon$ at each inner node
5. $\quad$ if limit 1 is reached by an edge: grow, and go to step 3
6. $\quad$ if limit 2 is reached by an edge inside one tree: shrink, and go to step 3
7. $\quad$ if limit 3 is reached by an inner blossom: expand it, and go to step 3
8. $\quad$ otherwise limit 2 is reached by an edge between two trees: augment, and go to step 2
9. open all blossoms, the outer ones first, and match the nodes on each cycle; return the matching and $y$
:::

This is the **weighted blossom algorithm**. If two limits are reached at the same time, take any of them. The other one comes in the next round with $\varepsilon = 0$. A tight edge between an outer and an inner node is never needed.

## A run by hand

::: example ex:wmat-net (A blossom that comes and goes)
Take a triangle $a, b, c$ and one more edge from each corner: $ad$, $be$, $cf$. The costs are
$$ c_{ab} = 3, \quad c_{ac} = 2, \quad c_{bc} = 1, \quad c_{ad} = 7, \quad c_{be} = 4, \quad c_{cf} = 6 . $$
Draw the graph, and follow the table with a pencil. At the start each $y_v$ is $1/2$. Each row shows the variables after the change.

| phase | $\varepsilon$ | event | $y_a$ | $y_b$ | $y_c$ | $y_B$ | $y_d$ | $y_e$ | $y_f$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | augment with $bc$ | 1/2 | 1/2 | 1/2 | | 1/2 | 1/2 | 1/2 |
| 2 | 1 | grow over $ac$ | 3/2 | 1/2 | 1/2 | | 3/2 | 3/2 | 3/2 |
| 2 | 1/2 | shrink with $ab$ | 2 | 1 | 0 | 0 | 2 | 2 | 2 |
| 2 | 1/2 | augment with $be$ | 2 | 1 | 0 | 1/2 | 5/2 | 5/2 | 5/2 |
| 3 | 2 | grow over $ad$ | 2 | 1 | 0 | 1/2 | 9/2 | 5/2 | 9/2 |
| 3 | 1/2 | expand $B$ | 2 | 1 | 0 | 0 | 5 | 3 | 5 |
| 3 | 1/2 | augment with $cf$ | 3/2 | 1/2 | 1/2 | | 11/2 | 7/2 | 11/2 |

In phase 2 the vertices $a, d, e, f$ are free. After the first round $c$ is inner and $b$ is outer. The edge $ab$ closes the triangle, and $B = \{a, b, c\}$ is an outer node. Then $be$ becomes tight between $B$ and the root $e$. Now $B$ is matched by $be$, and so $a$ and $c$ are partners inside.

In phase 3 only $d$ and $f$ are free. The edge $ad$ makes $B$ inner and $e$ outer. The moat of $B$ has the width $1/2$, and the next change uses it up. The parent edge ends in $p = a$, and the edge of the matching in $q = b$. The way with an even number of edges is $a, c, b$. So $a$ is inner, $c$ is outer, and $b$ is inner. Now $c$ is outer, and $cf$ can become tight. The path $f, c, a, d$ gives the matching $ad$, $be$, $cf$ with the cost 17. The sum of the variables in the last row is also 17.
:::

This graph has only one perfect matching, since $d$, $e$ and $f$ have one neighbor each. The algorithm does not know this. It shrinks the triangle because $ab$ becomes tight first. Later it has to open the blossom, since the inner node $B$ hides the outer vertex $c$ that it needs for $cf$.

::: pitfall pit:wmat-inner-vertices (Which variables change)
Let $B$ be an inner blossom. Then $y_B$ falls by $\varepsilon$, and the variables $y_v$ of the vertices in $B$ do *not* change. If you change them too, the edges on the cycle of $B$ are no longer tight, and you cannot open $B$ later.
:::

::: check chk:wmat-blossom
1. Which edges of the example are tight at the end? Is the dual solution the only optimal one?
2. Why does limit 2 have the factor one half, and limit 1 does not?
3. A blossom of five nodes is expanded, and $p = q$. Which nodes stay in the tree?
4. Can an outer blossom with $y_B = 0$ be opened at once? What would go wrong in the example?
:::
