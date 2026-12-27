---
title: The primal-dual method
---

The rounding in Section 10.2 needs an optimal solution of a linear program. For a graph with a million edges this is a lot of work. In this section we get the same ratio with one look at each edge.

## Edges that pay

Four towns a, b, c, d lie on a ring road, with the roads ab, bc, cd and ad. A guard costs 3 in a, 4 in b, 2 in c and 5 in d. Each road needs a guard at one of its ends. The roads shall pay for the guards themselves. The rule is fair: the roads at a town may not pay more than the guard there costs. This is the dual program of @eq:lpro-cover-program,
$$ \max \sum_{e \in E} y_e \quad \text{subject to} \quad \sum_{e \in \delta(v)} y_e \le w_v \ \text{ for each vertex } v, \qquad y \ge 0 , $$ {#eq:lpro-cover-dual}
where $\delta(v)$ is the set of the edges at $v$.

We go through the roads once. The road ab pays as much as it can. The town a can take 3 and b can take 4, so ab pays 3. Now a is paid, and we send a guard there. In b there is 1 open. The road bc can pay $\min\{1, 2\} = 1$, and b is paid too. The road cd pays $\min\{1, 5\} = 1$, and c is paid. The road ad has a guard in a already, so it pays nothing. We have the guards a, b, c for $3 + 4 + 2 = 9$, and the roads pay $3 + 1 + 1 + 0 = 5$. @fig:lpro-price shows the account of each town.

::: figure fig:lpro-price {fig=c7-lpro-price width=0.95}
The run on the ring with the weights 3, 4, 2, 5. On the left, each road has the amount that it pays. On the right, each column is as high as the weight of the town, and the filled parts are the payments of its roads. The columns of a, b and c are full, and these towns get a guard. The column of d is not full.
:::

Why is this a good plan? Each guard is paid completely by the roads at the town. And each road pays at most twice, once at each end. So the cost is at most $2 \cdot 5 = 10$. On the other side, no plan is cheaper than 5, because the payments are a feasible solution of @eq:lpro-cover-dual. Here is the main part of the program.

```go file=examples/C7/approx/cover.go region=price
open := append([]int(nil), w...) // what is still to be paid for each vertex
for i, e := range g.Edges {
    if in[e.U] || in[e.V] {
        continue
    }
    y[i] = min(open[e.U], open[e.V])
    for _, v := range []int{e.U, e.V} {
        open[v] -= y[i]
        if open[v] == 0 {
            in[v] = true
            cover = append(cover, v)
        }
    }
}
```

::: theorem thm:lpro-vertex-cover (Vertex cover with weights) {lean="none: the statement is about an algorithm; the exercise exr:lpro-lean-cover proves the ratio in Lean"}
Let $G$ be a graph without loops, with $n$ vertices, $m$ edges and weights $w_v \ge 0$. The method above returns a vertex cover $C$ and a feasible solution $y$ of @eq:lpro-cover-dual with
$$ w(C) \le 2 \sum_{e \in E} y_e \le 2L . $$
Here $L$ is the value of @eq:lpro-cover-program. The method needs $O(n + m)$ additions, subtractions and comparisons of numbers, and it has the ratio 2.
:::

::: proof
In the listing the number `open[v]` is always $w_v - \sum_{e \in \delta(v)} y_e$. No step makes it negative, so $y$ is feasible. After the step for an edge $uv$, one of the two ends is in $C$: either it was there before, or the smaller one of the two numbers became 0. Vertices never leave $C$, so $C$ is a cover. A vertex $v$ goes into $C$ when its number is 0, and it stays 0 afterwards. So $w_v = \sum_{e \in \delta(v)} y_e$ for $v \in C$, and
$$ w(C) = \sum_{v \in C} \ \sum_{e \in \delta(v)} y_e = \sum_{e \in E} \lvert e \cap C \rvert \, y_e \le 2 \sum_{e \in E} y_e , $$
where $\lvert e \cap C \rvert$ is the number of ends of $e$ in $C$. The rest is weak duality (@prop:pldy-duality) and $L \le \operatorname{opt}$. Each vertex and each edge costs a constant number of operations.
:::

If all weights are 1, the edges with $y_e = 1$ form a matching to which no edge can be added, and we have the method of Section 1.6 again. A town with the weight 0 is paid from the start. It gets its guard when we look at its first road without a guard.

The numbers are integers if the weights are integers. So this method also finds a dual solution with integers and proves its result with them.

## What is not needed goes out

In the example we have the guards a, b, c. Is b needed? The roads ab and bc have guards in a and c, so b can go. Then the cost is 5, and this is the value of the dual solution. So $\{a, c\}$ is a cheapest cover, with a proof. For a last step, go through the chosen vertices in the opposite order and remove each one that is not needed. This never hurts, and you study it in @exr:lpro-minimal-cover. For vertex covers it does not improve the ratio in the worst case. For networks it does, as we shall see below.

The pattern of this section works for many problems. It is the **primal-dual method**:

1. Start with $y = 0$ and with the empty set $F$, which is not feasible.
2. As long as $F$ is not feasible, choose one or more violated conditions of the primal program. Raise their dual variables at the same speed until some dual inequality becomes an equation. Put the element of this inequality into $F$.
3. Go through $F$ and remove what is not needed.

How does this fit with complementary slackness (@prop:pldy-slackness)? Two solutions are optimal if two groups of conditions hold. The first group says: what we buy is paid completely. The method keeps this group exactly. The second group says: if a condition has a positive dual variable, then it holds with equality, so it is satisfied only once. The method gives this up. But if each condition with a positive dual variable is satisfied at most $\rho$ times, then the cost is at most $\rho \sum y$, by the calculation in the proof above. So the whole work of a proof is one count: *how often do we satisfy the conditions that pay?*

## Dijkstra's algorithm grows one moat

For one classical problem the count is 1, and the method finds an optimal solution. We look for a cheapest path between two different vertices $s$ and $t$ in an undirected graph with costs $c_e \ge 0$. For $U \subseteq V$ let $\delta(U)$ be the set of the edges with exactly one end in $U$. Each path from $s$ to $t$ has an edge in $\delta(U)$, if $s \in U$ and $t \notin U$. This gives the program
$$ \min \sum_e c_e x_e \quad \text{subject to} \quad x(\delta(U)) \ge 1 \ \text{ for all } U \text{ with } s \in U, \ t \notin U, \qquad x \ge 0 . $$ {#eq:lpro-path-program}
The dual program has a number $y_U \ge 0$ for each such set, and for each edge $e$ the sum of the $y_U$ with $e \in \delta(U)$ is at most $c_e$. Think of $y_U$ as the width of a moat around $U$. A path from $s$ to $t$ must cross all moats, so it is at least as long as the sum of the widths. Section 3.3 has this picture for digraphs (@thm:spst-cut-packing).

Run the method. The violated condition that we choose belongs to the component $U$ of $s$ in $(V, F)$. We raise $y_U$ until an edge of $\delta(U)$ is paid, and we put this edge into $F$. We stop when $t$ is in the component. In the last step we keep only the path $P$ in $F$ from $s$ to $t$.

::: proposition prop:lpro-dijkstra (Shortest paths by one moat) {lean="none: the statement is about an algorithm; checked by the Go tests"}
Let $t$ be reachable from $s$, and let $c \ge 0$. The path $P$ has the cost $c(P) = \sum_U y_U$. So $P$ is a cheapest path from $s$ to $t$, and $y$ is an optimal solution of the dual program. Each vertex $v$ that joins the component does so at the time $d(s, v)$, and the vertices join in an order in which Dijkstra's algorithm can visit them.
:::

::: proof
Each new edge leaves the component of $s$. So $F$ is always a tree on $U$, and $P$ exists and is unique. All edges of $F$ are paid, hence
$$ c(P) = \sum_{e \in P} \ \sum_{U \, : \, e \in \delta(U)} y_U = \sum_U \lvert P \cap \delta(U) \rvert \, y_U . $$
Let $y_U > 0$. Then $U$ was the component at some time, and the edges of $F$ inside $U$ form a tree on $U$. If $P$ had two or more edges in $\delta(U)$, it would leave $U$ and come back. This part of $P$ and the tree on $U$ would give a cycle in $F$. So $\lvert P \cap \delta(U) \rvert = 1$, and $c(P) = \sum_U y_U$. By weak duality $P$ and $y$ are both optimal.

Up to the moment in which $v$ joins, the run would be the same with $v$ in the place of $t$. So the sum of all $y_U$ at this moment, which is the time, is $d(s, v)$. An edge $uv$ with $u$ inside and $v$ outside gets money since the time $d(s, u)$, so it is paid at the time $d(s, u) + c_{uv}$. The method takes an edge with the smallest such number. This is the rule of @alg:dijkstra.
:::

On our map, let the moat grow around A until it reaches G. The edges are paid in this order: AB and AH at the time 5, AC at 6, BE at 9, CD and CF at 11, and DG at 15. These are seven roads, and most of them lead nowhere. The last step keeps AC, CD and DG with the cost 15, and the moats have the sum 15. Without the last step there is no ratio at all. Imagine many short dead ends at $s$: we would buy all of them.

If $t$ is not reachable, then at some time $\delta(U)$ is empty. The dual variable can grow without end, and the primal program has no solution.

::: check chk:lpro-primal-dual
1. Run the method on the ring with the order cd, ad, ab, bc. What do you get before and after the last step?
2. A star has a center of weight 5 and leaves of the weights 1, 1, 2. Run the method. Compare with the ratio 2.
3. All weights are multiplied by 10. What changes in the run?
4. Let two edges be paid at the same time in the run for a shortest path. What happens if both edges lead to the same new vertex?
:::
