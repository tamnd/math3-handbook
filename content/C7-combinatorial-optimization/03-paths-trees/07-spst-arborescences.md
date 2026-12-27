---
title: Trees with a direction
---

A source $r$ sends a message to all other vertices of a digraph. Each vertex must receive it once, over one arc, and passes it on. Which arcs have the smallest total cost? Kruskal's algorithm does not help, since the direction matters. Let us try the digraph on the left of @fig:spst-contraction. It has the root $r$, the vertices 1, 2, 3, 4 and these arcs.

| arc | $r \to 1$ | $r \to 2$ | $r \to 4$ | $1 \to 2$ | $2 \to 3$ | $3 \to 1$ | $3 \to 4$ | $4 \to 2$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cost | 8 | 6 | 6 | 2 | 1 | 3 | 4 | 8 |

Each of the vertices 1 to 4 needs one entering arc. The cheapest ones are $3 \to 1$, $1 \to 2$, $2 \to 3$ and $3 \to 4$, with the costs 3, 2, 1 and 4. So each solution costs at least 10. But the arcs $1 \to 2$, $2 \to 3$, $3 \to 1$ form a cycle, and the message never enters it.

Now some arc must enter the group $\{1, 2, 3\}$ from outside. If it enters at 1, the arc $3 \to 1$ is not needed, so the extra cost is $8 - 3 = 5$ for $r \to 1$. For $r \to 2$ it is $6 - 2 = 4$, and for $4 \to 2$ it is $8 - 2 = 6$. The best entry costs 4 more. We get the arcs $r \to 2$, $2 \to 3$, $3 \to 1$, $3 \to 4$ with the cost $6 + 1 + 3 + 4 = 14$.

::: figure fig:spst-contraction {fig=c7-spst-contraction width=0.95}
One contraction. Left: the cheapest arc into each vertex is thick, and three of these arcs form a cycle. Middle: the cycle is contracted to the vertex $w$, and each arc has its cost minus the cost of the cheapest arc into its head. Right: the best arc into $w$ enters the cycle at 2, so the arc from 1 to 2 is dropped. The thick arcs cost 14.
:::

## Contraction

Let $r$ be a vertex of a digraph $D$. In this chapter an *arborescence* with the root $r$ is a set $F$ of arcs with three properties. No arc of $F$ enters $r$, exactly one arc of $F$ enters each other vertex, and each vertex is reachable from $r$ with arcs of $F$. So the arcs lead away from $r$. In @def:gmx-arborescence they lead to the root. Reversing all arcs exchanges the two notions. A **minimum-cost arborescence** is one with the smallest total cost.

The third condition can be replaced. Let $F$ be a set with exactly one arc into each vertex $v \ne r$ and no arc into $r$. *Then $F$ is an arborescence if and only if $F$ contains no cycle.* For go back from $v$ along the arcs of $F$. If there is no cycle, no vertex appears twice, so the walk ends, and it can end only in $r$. If there is a cycle, then going back from a vertex on it never leaves it, and $r$ is not on it.

::: algorithm alg:spst-edmonds-arborescence (Cheapest arborescence by contraction) {lean="none: checked by the Go tests"}
Input: a digraph $D$ with real costs $c$ and a root $r$ from which each vertex is reachable.
1. Delete all loops and all arcs into $r$. For each vertex $v \ne r$ choose a cheapest arc $a_v$ that enters $v$, and let $m(v)$ be its cost.
2. If the chosen arcs contain no cycle, return them.
3. Otherwise let $W$ be the set of the vertices on a cycle of chosen arcs. Give each arc $a = (u, v)$ the cost $c'(a) = c(a) - m(v)$. Delete the arcs with both ends in $W$, and contract $W$ to one vertex $w$.
4. Find a cheapest arborescence $F'$ of the smaller digraph with this algorithm.
5. Exactly one arc of $F'$ enters $w$. In $D$ it enters a vertex $v \in W$. Return the arcs of $F'$ and the arcs $a_u$ for $u \in W \setminus \{v\}$.
:::

Step 5 is this part of the program. The list `pos` leads from the arcs of the smaller digraph back to those of the larger one.

```go file=examples/C7/paths/arborescence.go region=expand
var out []int
entry := -1 // the vertex of the cycle that the arborescence of the contracted digraph enters
for _, j := range sub {
    out = append(out, pos[j])
    if v := arcs[pos[j]].To; cycle[v] {
        entry = v
    }
}
for v := range n {
    if cycle[v] && v != entry {
        out = append(out, in[v])
    }
}
```

::: theorem thm:spst-arborescence (Cheapest arborescences) {lean="none: Mathlib has no weighted arborescences; checked by the Go tests"}
Let $D$ be a digraph with $n$ vertices, $m$ arcs and real costs $c$, and let each vertex be reachable from $r$.

1. @alg:spst-edmonds-arborescence returns a cheapest arborescence with the root $r$, in $O(nm)$ steps.
2. If the costs are nonnegative integers, then the smallest cost of an arborescence is the largest number of nonempty sets $U \subseteq V \setminus \{r\}$, with repetitions allowed, such that each arc $a$ enters at most $c(a)$ of them.
:::

::: proof
Let $F$ be the returned set. We show by induction on $n$ that $F$ is an arborescence, and that there are numbers $y_U$ for the nonempty sets $U \subseteq V \setminus \{r\}$ with these properties.

- (a) $y_U \ge 0$ if $\lvert U \rvert \ge 2$. If $c \ge 0$, then all $y_U \ge 0$. If the costs are integers, so are the $y_U$.
- (b) For each arc $a$ that is no loop and does not enter $r$, the numbers $y_U$ of the sets that $a$ enters have a sum of at most $c(a)$. For $a \in F$ the sum is equal to $c(a)$.
- (c) If $y_U \ne 0$, then exactly one arc of $F$ enters $U$.

*Why this is enough.* Let $F''$ be any arborescence. At least one of its arcs enters $U$, since $U$ is reachable from $r$, and exactly one if $U$ has one vertex. By (b) and (a),
$$ c(F'') \ge \sum_{a \in F''} \ \sum_{U : \, a \in \delta^-(U)} y_U = \sum_U y_U \lvert F'' \cap \delta^-(U) \rvert \ge \sum_U y_U . $$ {#eq:spst-arborescence-bound}
For $F$ both inequalities are equalities by (b) and (c). So $F$ is a cheapest arborescence.

*No cycle.* If the chosen arcs contain no cycle, then $F$ is an arborescence, as we saw. Put $y_{\{v\}} = m(v)$ and $y_U = 0$ for the larger sets. An arc into $v$ enters only $\{v\}$ among the single vertices, and it costs at least $m(v)$. So (a), (b) and (c) hold.

*A cycle.* Each vertex of the smaller digraph $D'$ is reachable from $r$. By induction, $F'$ is an arborescence of $D'$, with numbers $y'$ for the costs $c' \ge 0$. By (a) all $y'$ are nonnegative. Each vertex $u \in W$ has exactly one entering arc in $F$: at $v$ it is the arc from $F'$, and at the others it is $a_u$. Follow a path of $F'$ from $r$. When it enters $w$, the same arc enters $W$ at $v$ in $D$, and from $v$ the chosen arcs lead around the cycle to the rest of $W$. So each vertex is reachable with arcs of $F$, and $F$ is an arborescence. A set $U'$ of vertices of $D'$ stands for a set $U$ of vertices of $D$, where $w$ is replaced by $W$. Put $y_U = y'_{U'}$ for these sets and 0 for the others. Then add $m(v)$ to $y_{\{v\}}$ for each $v \ne r$.

Only numbers of single vertices can become negative, and only if some $m(v) < 0$. So (a) holds. For (b) let $a = (u, v)$. If both ends are in $W$, then $a$ enters $\{v\}$ and no other set with a number, and the sum is $m(v) \le c(a)$. It is equal to $c(a)$ if $a$ is chosen. If not both ends are in $W$, then $a$ is an arc of $D'$, and its sum there is at most $c'(a)$. In $D$ we add $m(v)$, so the sum is at most $c'(a) + m(v) = c(a)$, with equality for $a \in F'$. For (c), single vertices are clear. The arcs of $F$ that are not in $F'$ have both ends in $W$, so they enter no set $U$ that stands for some $U'$. So the arcs of $F$ into $U$ are those of $F'$ into $U'$, and there is exactly one if $y'_{U'} \ne 0$.

*The time.* Each round without the recursive call takes $O(m)$ steps, since $n - 1 \le m$. Each contraction removes at least one vertex, so there are at most $n$ rounds.

*Part 2.* We count as in the proof of @thm:spst-cut-packing. If $k$ sets are given and each arc enters at most $c(a)$ of them, then each arborescence has an arc into each set, and counting gives a cost of at least $k$. Conversely, take $y_U$ copies of each set $U$. By (b) each arc enters at most $c(a)$ of them. A loop and an arc into $r$ enter none. Their number is $\sum_U y_U = c(F)$.
:::

In the example the numbers are $y_{\{1\}} = 3$, $y_{\{2\}} = 2$, $y_{\{3\}} = 1$, $y_{\{4\}} = 4$ and $y_{\{1, 2, 3\}} = 4$. The arc $r \to 2$ enters $\{2\}$ and $\{1, 2, 3\}$, and $2 + 4 = 6$ is its cost. The arc $r \to 1$ has the sum $3 + 4 = 7 < 8$. The arc $4 \to 2$ has the sum $2 + 4 = 6 < 8$, and $r \to 4$ has the sum $4 < 6$. The total is 14.

Part 2 is a theorem of Fulkerson [@fulkerson1974]. It says that for $c \ge 0$ the program
$$ \min cx \quad \text{subject to} \quad x \ge 0, \quad x(\delta^-(U)) \ge 1 \ \ (\emptyset \ne U \subseteq V \setminus \{r\}) $$ {#eq:spst-directed-cuts}
has an arborescence as an optimal solution, and that the numbers $y_U$ are a dual solution (@prop:pldy-duality). Compare it with @sec:spst-cut-relaxation, where a cut needs one unit from an edge and the value can be only slightly more than half of the truth. Replace each edge of a graph by two arcs with its cost, and choose any root $r$. Then the cheapest arborescence costs as much as the cheapest spanning tree, and the relaxation @eq:spst-directed-cuts is exact. *The direction of the arcs closes the gap.*

::: pitfall pit:spst-prim (The cheapest next arc is wrong)
For graphs one can start at $r$ and always add the cheapest edge that leaves the present tree. For digraphs this fails. Take the arcs $r \to a$ of cost 2, $r \to b$ of cost 3 and $b \to a$ of cost 0. The rule takes $r \to a$ first and pays 5. The arcs $r \to b$ and $b \to a$ cost 3.
:::

An arborescence of shortest paths from $r$ is another thing again. It makes each single path short, and a cheapest arborescence makes the sum of its arcs small. In the example the path from $r$ to 4 costs $6 + 1 + 4 = 11$ in the cheapest arborescence, and the arc $r \to 4$ costs 6.

::: check chk:spst-arborescences
1. The arc $4 \to 2$ of the example costs 5 instead of 8. Find a cheapest arborescence and the numbers $y_U$.
2. All arcs that enter one vertex $v \ne r$ become more expensive by 1. How does the smallest cost change? Do the cheapest arborescences change?
3. Where does the proof use that the numbers of the sets with two or more vertices are not negative?
:::
