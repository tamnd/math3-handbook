---
title: Why it works
---

In the last example the algorithm stopped with a matching of cost 17 and a dual solution of value 17. Now we prove that this always happens when a perfect matching exists. There are three questions. Can the algorithm run forever? Is the last matching tight, also inside the blossoms? What does it mean when nothing limits $\varepsilon$?

The first question needs care. The costs are real numbers, and $\varepsilon$ can be 0 or tiny. So we cannot say that the dual value grows by a fixed amount in each round. We need something else that never goes back.

## Inside a blossom

Remember the blossom $\{a, b, c\}$ in the example. When $e$ was matched with $b$, the rest $a, c$ was matched inside. If the outside edge had come in at $a$, we could have matched $b, c$. This holds for blossoms inside blossoms too.

::: lemma lem:wmat-open (Opening a blossom) {lean="none: blossoms with nodes are not in Mathlib"}
Let $B$ be a blossom and $v \in V(B)$. Then the vertices of $V(B)$ without $v$ have a perfect matching $N$ that uses only edges on the cycles of $B$ and of the blossoms inside $B$. For a blossom $B'$ inside $B$, or $B' = B$, the set $N \cap \delta(V(B'))$ has no edge if $v \in V(B')$, and exactly one edge if $v \notin V(B')$.
:::

::: proof
We use induction on the number of blossoms inside $B$. Let $B_1, \dots, B_k$ be the nodes on the cycle, in this order, with $v$ in $B_1$. Take the cycle edges between $B_2$ and $B_3$, between $B_4$ and $B_5$, and so on, up to $B_{k-1}$ and $B_k$. This is possible because $k$ is odd. Now each node $B_i$ with $i \ge 2$ has exactly one of these edges, with an end $v_i \in V(B_i)$. If $B_i$ is a blossom, apply the claim to $B_i$ and $v_i$, and to $B_1$ and $v$. The union of all these edges is $N$.

An edge of $N$ leaves $V(B')$ in the following cases only. If $B'$ is a node $B_i$ with $i \ge 2$, then it is the one chosen edge at $v_i$. For $B' = B_1$ and for $B' = B$ there is none. If $B'$ is inside $B_i$ and contains $v_i$, then no edge inside $V(B_i)$ leaves it, but the chosen edge at $v_i$ does. If $B'$ does not contain $v_i$, then exactly one edge inside $V(B_i)$ leaves it. For $B_1$ the vertex $v$ has no edge. In each case the number is as claimed.
:::

## The theorem

::: theorem thm:wmat-edmonds-weighted (Edmonds' theorem on cheapest perfect matchings) {lean="none: the statement is about an algorithm; Mathlib has no matchings with costs"}
Let $G$ be a graph with $n$ vertices, $m$ edges, no loops and real costs $c$. @alg:wmat-weighted-blossom stops after at most $n/2 + 1$ phases, and each phase has at most $3n/2$ rounds. It returns one of two answers.

1. A perfect matching $M$ and a dual solution $y$ (@def:wmat-dual) with
$$ c(M) = \sum_{v \in V} y_v + \sum_{S \in \mathcal{O}} y_S . $$ {#eq:wmat-equal}
So $M$ is a cheapest perfect matching and $y$ is an optimal dual solution. Of any two sets with $y_S > 0$, one contains the other or they have no common vertex. There are fewer than $n/2$ such sets, if $n > 0$.
2. A set $A$ of vertices such that $G - A$ has more than $\lvert A \rvert$ components with an odd number of vertices. Then $G$ has no perfect matching, and the dual values are unbounded.

The algorithm makes $O(n^2)$ changes of the dual solution and takes $O(n^2 (n + m))$ steps. This is $O(n^2 m)$ if no vertex is isolated. A step is an addition or a comparison of two numbers or an access to a table.
:::

::: proof
Let $n > 0$.

*The invariants.* The change of $y$ keeps (I1), (I2) and (I3), as Section 5.5 shows. The event *grow* changes only labels. For *shrink* let the ways toward the root meet at the node $X$. Both ways lead from outer nodes to the outer node $X$, so both have an even number of edges. With the new edge the cycle has an odd number of edges, and all of them are tight. The edges of $M$ on the cycle are now inside. If $X$ has an edge of $M$ to its parent, this edge is now the edge of $M$ at the new blossom, and no other node of the cycle has an edge of $M$ to a node outside. So $M$ is still a matching. For *augment* the new edges of $M$ are edges of the trees and the edge between them, and all are tight. For *expand* we remove a set with $y_B = 0$, so $y$ stays a dual solution. The new edges of $M$ and of the tree are on the cycle of $B$ and so tight.

*The number of blossoms.* Each blossom puts at least three nodes together to one. So it makes the number of outermost nodes smaller by at least 2. This number is $n$ without blossoms, and it is at least 1. So there are at most $(n-1)/2$ blossoms at each time.

*The rounds of a phase.* Call a vertex outer if its outermost node is outer. During a phase an outer vertex stays outer: only inner nodes are expanded, and a shrink makes all vertices on the cycle outer. We count the events.

- Each *grow* makes at least one more vertex outer.
- Each *shrink* does too. The cycle is closed by an edge between two outer nodes, and all its other edges join an outer node and an inner node. So there is an inner node on it.
- Each *expand* opens a blossom that existed when the phase started. For a blossom that arises in the phase is outer, and its vertices stay outer. So there are at most $(n-1)/2$ of these events.

At least one vertex is outer at the start of a phase. So there are at most $n - 1$ events of the first two kinds. With the last round this gives at most $(n - 1) + (n-1)/2 + 1 \le 3n/2$ rounds.

*The phases.* An event *augment* makes the number of free outermost nodes smaller by 2, and no other event changes it. So at most $n/2$ phases end in this way, and at most one phase ends without a limit.

*The first answer.* Let the algorithm stop because no outermost node is free. The edges of $M$ join the outermost nodes in pairs, so each outermost blossom $B$ has exactly one edge of $M$, with an end $v \in V(B)$. By @lem:wmat-open we can complete $M$ inside of each blossom. This gives a perfect matching of $G$. Step 9 finds it. All its edges are tight, by (I2) and (I3). It has exactly one edge in $\delta(V(B'))$ for each blossom $B'$. If $B'$ contains the end $v$ of the outside edge, it is this edge, and otherwise it is the one in the lemma. By (I1) each set with $y_S > 0$ is such a $V(B')$. Now @prop:wmat-weak-duality gives @eq:wmat-equal and the optimality. Two blossoms are inside each other or have no common vertex, and there are at most $(n-1)/2$ of them.

*The second answer.* Let nothing limit $\varepsilon$. Limit 3 is absent, so each inner node is a single vertex. These vertices form $A$. Let $X$ be an outer node. An edge that leaves $X$ does not end in an away node, because limit 1 is absent, and not in another outer node, because limit 2 is absent. So it ends in $A$. The vertices of $X$ are connected by the cycles inside. So they form a component of $G - A$, and their number is odd. Each inner node has exactly one child, and each outer node is a root or the child of an inner node. So the number of outer nodes is $\lvert A \rvert$ plus the number of trees. This is more than $\lvert A \rvert$. In a perfect matching each odd component would need its own partner in $A$. So there is none. This is the easy half of @thm:tutte.

The change of $y$ is allowed for each $\varepsilon > 0$ here. The value changes by $\varepsilon$ for each outer node and by $-\varepsilon$ for each inner node. So it grows by $\varepsilon$ times the number of trees, and it is unbounded.

*The time.* The program has a table with the outermost node of each vertex and a table with the slack of each edge. One round looks once at each edge to find $\varepsilon$, once more to change the slacks, and once at each node. An event changes labels and the table of the outermost nodes, which is $O(n)$. So a round takes $O(n + m)$ steps, and there are $O(n^2)$ rounds. Without isolated vertices we have $n \le 2m$.
:::

The theorem has several known results inside it. If all costs are 0, the first answer is a perfect matching and the second one is a set $A$ as in Tutte's theorem. So the proof shows Tutte's theorem once more. If the graph is bipartite, there are no blossoms, since an edge between two outer nodes of one tree would close an odd cycle. Then the theorem is @thm:wmat-egervary, but the Hungarian method grows one tree at a time.

The theorem also says that the matching program @eq:wmat-primal has an optimal solution with entries 0 and 1, for each cost vector $c$ for which a perfect matching exists. Chapter 6 uses this to describe all perfect matchings by linear inequalities.

## Halves

In the example with the two valleys all radii were $1/2$. In the run by hand all numbers were multiples of $1/2$. This is no accident.

::: proposition prop:wmat-half-integral (Half-integral dual solutions) {lean="none: the proof follows the steps of the algorithm"}
Let all costs be integers. Then all variables $y_v$ and $y_S$ are multiples of $\frac12$ at each step of @alg:wmat-weighted-blossom. So if $G$ has a perfect matching, there is an optimal dual solution in which each $y_v$ and each $y_S$ is a multiple of $\frac12$.
:::

::: proof
For a vertex $v$ let $p(v)$ be the sum of $y_v$ and of all $y_S$ with $v \in S$. This is the distance from $v$ to the outer border of the last moat around it. If $u$ and $v$ are in different outermost nodes, then the constraint of an edge $uv$ says $p(u) + p(v) \le c_{uv}$.

Each free outermost node contains a vertex that was in a free node at all times up to now. For a single vertex this is clear, and a shrink that makes a new free blossom puts the old root into it. We call such a vertex *always free*. It is outer in each round of each phase, so its number $p(v)$ grows by $\varepsilon$ each time. At the start all $y_v$ are equal, and they are multiples of $\frac12$. So all vertices that are always free have the same number $q$.

Suppose that all variables are multiples of $\frac12$ before a round. Let $uv$ be a tight edge. Its constraint is an equation $p(u) + p(v) - 2 \sum y_S = c_{uv}$ with the sum over all $S$ that contain both ends. So $p(u) + p(v)$ is an integer, and then $p(u) - p(v)$ is an integer too, since $2 p(v)$ is one. Each vertex in a tree is joined to an always free vertex in the root by a path of tight edges, through the trees and the cycles. So each number $p(v)$ of a vertex in a tree differs from $q$ by an integer.

Now look at the limits. The slack of an edge is an integer minus a sum of multiples of $\frac12$, so it is a multiple of $\frac12$. For an edge $uv$ between two outer nodes the numbers $p(u)$ and $p(v)$ both differ from $q$ by integers. So $p(u) + p(v)$ differs from the integer $2q$ by an integer. The slack $c_{uv} - p(u) - p(v)$ is an integer, and half of it is a multiple of $\frac12$. The width $y_B$ of an inner blossom is a multiple of $\frac12$. So $\varepsilon$ is one, and after the round all variables are multiples of $\frac12$ again.
:::

This has a practical use. A program doubles all costs and then calculates only with integers. There are no rounding errors.

::: example ex:wmat-half (Integers are not enough)
In the graph with two triangles the costs are integers, and the best cost is 12. Is there an optimal dual solution with integers? Each edge between the triangles is in a perfect matching of cost 12, together with one edge of each triangle. So each of the 15 edges is in some cheapest perfect matching, and by @prop:wmat-weak-duality it is tight. Let $a$, $b$, $c$ be one triangle. A set $S$ with $y_S > 0$ is crossed exactly once by *each* cheapest matching. If $S$ has three vertices and is not one of the triangles, it splits both triangles, and some cheapest matching crosses it three times. A set with five vertices has the same cut as the vertex $v$ that it misses. So we add its variable to $y_v$ and get a number $z_v$. Moats around the triangles do not touch the edge $ab$. So $z_a + z_b = z_b + z_c = z_a + z_c = 1$, and $z_a = 1/2$. This is no integer, so not all variables are integers.
:::

::: check chk:wmat-correct
1. Why can the proof not say that the value of the dual solution grows in each round?
2. A graph has 9 vertices. Which answer does the algorithm give, and what can $A$ be if the graph is complete?
3. Where does the proof use that new blossoms are outer?
4. A blossom contains 7 vertices. How many blossoms can be inside it at most, not counted itself?
:::
