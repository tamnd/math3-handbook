---
title: Circles and moats
---

Six villages lie in two valleys, three in each. Within a valley two villages are 1 km apart, and the way from one valley to the other has 10 km. How much must three pairs drive? One valley has an odd number of villages, so some pair must cross. The best pairing has one pair across and one pair in each valley. It costs $10 + 1 + 1 = 12$.

Now try to prove this with circles. In a valley with the villages $a, b, c$ we need
$$ y_a + y_b \le 1, \qquad y_b + y_c \le 1, \qquad y_a + y_c \le 1 . $$
Add the three rules: the sum of the three radii is at most $3/2$. So all six circles have a sum of at most 3. Circles can prove only that three pairs drive at least 3 km. This is far away from 12.

## Where the gap comes from

The linear program sees the same gap. Give each edge inside a valley the value $1/2$ and each edge across the value 0, as in the left part of @fig:wmat-triangles. At each village the values have the sum 1. So this $x$ satisfies all equations of a perfect matching, and it costs $6 \cdot \frac12 = 3$.

::: figure fig:wmat-triangles {fig=c7-wmat-triangles width=0.95}
Left: each solid edge has the value 1/2, and the cost is 3. The dotted edges between the triangles cost 10 each. Right: each village has a circle with the radius 1/2, and a moat with the width 9 surrounds one triangle. The thick edges are a matching with the cost 12. The figure is not to scale.
:::

What does the solution with the halves do wrong? No pair leaves the valley $S = \{a, b, c\}$. A perfect matching cannot do this. It covers the three villages of $S$, and each pair inside $S$ covers two of them. So the number of its edges between $S$ and the rest is odd, and thus it is at least 1. In general, for a set $S$ of vertices we write $\delta(S)$ for the set of the edges with exactly one end in $S$. This set is the *cut* of $S$. If $\lvert S \rvert$ is odd, then $\delta(S)$ is an **odd cut**. Each perfect matching $M$ satisfies
$$ \lvert M \cap \delta(S) \rvert \ge 1 \qquad \text{for each set } S \text{ with an odd number of vertices} . $$ {#eq:wmat-odd-cut}

A new constraint of the primal program is a new unknown of the dual program. The unknown for the set $S$ is a number $y_S \ge 0$. You can see it as the width of a *moat*: a ring of water around all villages of $S$ and their circles. A road inside $S$ does not cross the moat. A road that leaves $S$ must cross it, so it is longer by $y_S$ than the two radii.

In the example take $y_v = 1/2$ for each village and a moat of width 9 around $S$. A road in a valley has $\frac12 + \frac12 = 1$ km. A road across has $\frac12 + 9 + \frac12 = 10$ km. Each pairing leaves all six circles and crosses the moat at least once. So it has at least $6 \cdot \frac12 + 9 = 12$ km. This proves that 12 is the best value.

## The dual program

::: definition def:wmat-dual (Dual with odd sets) {lean="none: Mathlib has no linear program for matchings"}
Let $G = (V, E)$ be a graph with costs $c \in \mathbb{R}^E$. Let $\mathcal{O}$ be the family of all sets $S \subseteq V$ with $\lvert S \rvert$ odd and $\lvert S \rvert \ge 3$. The *matching program* has an unknown $x_e$ for each edge and is
$$ \min \sum_{e \in E} c_e x_e \quad \text{subject to} \quad x(\delta(v)) = 1 \ (v \in V), \quad x(\delta(S)) \ge 1 \ (S \in \mathcal{O}), \quad x \ge 0 . $$ {#eq:wmat-primal}
Its dual has a free unknown $y_v$ for each vertex and an unknown $y_S \ge 0$ for each $S \in \mathcal{O}$:
$$ \max \sum_{v \in V} y_v + \sum_{S \in \mathcal{O}} y_S \quad \text{subject to} \quad \sum_{v \in e} y_v + \sum_{S \in \mathcal{O} : e \in \delta(S)} y_S \le c_e \quad (e \in E) . $$ {#eq:wmat-dual}
:::

Here $x(\delta(v))$ is the sum of $x_e$ over the edges at $v$, and $v \in e$ means that $v$ is an end of $e$. This dual follows from @prop:pldy-duality. As before, an edge is *tight* if its constraint in @eq:wmat-dual is an equality. The difference of the two sides is its *slack*.

Four remarks on special cases:

- Parallel edges each have their own unknown and their own constraint. Only the cheapest one of them matters for the dual.
- If $n$ is even, then $S$ and $V \setminus S$ have the same cut. So the dual can have two variables for one cut, and a moat around one valley is also a moat around the other one.
- If $n$ is odd, then $V$ itself is in $\mathcal{O}$ when $n \ge 3$. Its cut is empty, and the constraint $0 \ge 1$ is false. This is right, since the graph has no perfect matching. In the dual no edge limits $y_V$, so the values have no upper bound.
- The dual always has a solution: take $y_S = 0$ and the same small number for all $y_v$.

There are many odd sets. For the eight towns $\mathcal{O}$ has $2^7 - 8 = 120$ sets. But most variables can be 0, and a proof has to name only the others. In Section 5.6 we see that fewer than $n/2$ moats are enough.

::: proposition prop:wmat-weak-duality (Weak duality for matchings) {lean="none: a version for simple graphs is an exercise of this chapter"}
Let $x$ satisfy the constraints of @eq:wmat-primal, and let $y$ satisfy those of @eq:wmat-dual. Then
$$ \sum_{e \in E} c_e x_e \ge \sum_{v \in V} y_v + \sum_{S \in \mathcal{O}} y_S . $$ {#eq:wmat-weak}
In particular, the cost of each perfect matching $M$ is at least the value of each dual solution. The two are equal if and only if each edge of $M$ is tight and $M$ has exactly one edge in $\delta(S)$ for each $S$ with $y_S > 0$. In this case $M$ is a cheapest perfect matching and $y$ is an optimal dual solution.
:::

::: proof
Multiply the constraint of the edge $e$ by $x_e \ge 0$ and add over all edges. Then change the order of the sums:
$$ \sum_e c_e x_e \ge \sum_e x_e \Bigl( \sum_{v \in e} y_v + \sum_{S : e \in \delta(S)} y_S \Bigr) = \sum_v y_v\, x(\delta(v)) + \sum_S y_S\, x(\delta(S)) . $$
Here $x(\delta(v)) = 1$. Also $x(\delta(S)) \ge 1$ and $y_S \ge 0$. So the right side is at least $\sum_v y_v + \sum_S y_S$.

Let $M$ be a perfect matching. Its incidence vector (@def:pldy-incidence-vector) satisfies $x(\delta(v)) = 1$, and by @eq:wmat-odd-cut it satisfies the constraints of the odd cuts. So the inequality holds for $M$. The first step is an equality if and only if each edge with $x_e = 1$ is tight. The last step is an equality if and only if $x(\delta(S)) = 1$ for each $S$ with $y_S > 0$. If the two values are equal, then no perfect matching costs less than $M$, and no dual solution has a larger value than $y$.
:::

So a perfect matching with a dual solution of the same value is a complete proof, and it is easy to check. This is all that Section 5.9 needs for its checker. The proposition does not say that such a pair always exists. That is the theorem of Edmonds, and the algorithm of the next section is its proof.

## In the plane

Let the vertices be points in the plane, and let the cost of a pair be its distance along a straight line. Suppose that no $y_v$ is negative, and that of any two sets with moats one contains the other or they have no common point. Then the dual solution is a real picture. The circles do not overlap, and a moat goes around the circles of the points in $S$ at a constant width. If one moat lies inside another one, the outer one goes around the inner one.

::: figure fig:wmat-moats {fig=c7-wmat-moats width=0.9}
Eight points in the plane, with a disk around each point and one moat, the light region with the dashed border, around three of the disks. The thick lines are the cheapest matching. Each thick line runs only through disks and through the moat, and the moat is crossed once.
:::

In @fig:wmat-moats no two regions overlap. So each line between two points must be at least as long as the parts that it cuts out of the regions around its ends. The lines of the matching have no free part between the regions, since they are tight. So you can see with your eyes that this matching is the best one.

::: example ex:wmat-unbounded (No perfect matching)
Let a vertex $z$ have three neighbors $a, b, c$, and let there be no other edges. All costs are 1. Only one of the three neighbors can be the partner of $z$. In the dual put $y_z = 1 - t$ and $y_a = y_b = y_c = t$ with a number $t \ge 0$. Each edge is tight for each $t$. The value is $1 - t + 3t = 1 + 2t$, and this has no upper bound. A dual program with this property says that the primal program has no solution.
:::

::: pitfall pit:wmat-inside (Which edges pay for a moat)
An edge with both ends in $S$ does not pay for $y_S$, and an edge with no end in $S$ does not pay either. Only edges in the cut $\delta(S)$ do. In Section 5.7 we look for a largest weight. There the sets have the opposite role: a set counts for the edges *inside* it.
:::

::: check chk:wmat-dual
1. Both triangles get a moat, with the widths $s$ and $t$, and all radii are $1/2$. For which $s$ and $t$ is this an optimal dual solution?
2. Put $x_e = 1/2$ on the edges of both triangles. Which odd cuts does this $x$ violate?
3. Let $n = 4$. Why are the sets with three vertices of no use in the dual?
4. In a bipartite graph the method of Section 5.2 finds an optimal dual solution. Which sets $S$ have $y_S > 0$ in it?
:::
