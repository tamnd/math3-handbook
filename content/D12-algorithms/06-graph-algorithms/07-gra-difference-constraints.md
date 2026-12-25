---
title: Difference constraints
---

A plan of tasks fixes rules such as "task 2 starts at most 3 hours after task 1" and "task 4 starts at least 3 hours before task 2". With $x_i$ the start of task $i$, these rules read $x_2 - x_1 \le 3$ and $x_4 - x_2 \le -3$. A **system of difference constraints** is a finite set of inequalities $x_j - x_i \le b$ in unknowns $x_1, \dots, x_n$, with real numbers $b$. If $x$ is a solution, so is $x + c$ for every constant $c$, since the differences do not change.

The constraint graph has a vertex $v_i$ for each unknown, an arc $(v_i, v_j)$ of weight $b$ for each constraint $x_j - x_i \le b$, and an extra vertex $v_0$ with an arc $(v_0, v_i)$ of weight 0 to each $v_i$. The inequality $x_j \le x_i + b$ has the form of the triangle inequality $\delta(v_0, v_j) \le \delta(v_0, v_i) + w(v_i, v_j)$, and this is the whole idea.

::: proposition prop:gra-difference-constraints (Difference constraints and negative cycles) {lean="none: this library has only one direction, that a solution rules out a negative cycle, not the converse"}
A system of difference constraints has a solution exactly when its constraint graph has no negative cycle. Then $x_i = \delta(v_0, v_i)$ is a solution, and the Bellman-Ford algorithm from $v_0$ finds it, or reports that there is none, in $O(n(n + m))$ steps for $m$ constraints.
:::

::: proof
Let there be no negative cycle. The vertex $v_0$ reaches every vertex, so each $\delta(v_0, v_i)$ is finite. For each constraint $x_j - x_i \le b$, a shortest path to $v_i$ followed by the arc $(v_i, v_j)$ is a walk to $v_j$, so $\delta(v_0, v_j) \le \delta(v_0, v_i) + b$. So $x_i = \delta(v_0, v_i)$ satisfies every constraint.

Let $C = (v_{i_0}, v_{i_1}, \dots, v_{i_k} = v_{i_0})$ be a negative cycle. It does not pass through $v_0$, since no arc enters $v_0$. Each of its arcs is a constraint $x_{i_t} - x_{i_{t-1}} \le b_t$. Add these $k$ inequalities for any $x$. The left sides add up to 0, and the right sides to $w(C) < 0$. So no $x$ satisfies them all. The constraint graph has $n + 1$ vertices and $m + n$ arcs, so @thm:gra-bellman-ford gives the bound.
:::

@fig:gra-difference-constraints shows five constraints in four unknowns. The Bellman-Ford algorithm gives $x = (-3, 0, -2, -3)$, and each constraint holds, four of them with equality. If the last bound $-3$ is lowered to $-4$, the cycle $v_1, v_2, v_4, v_1$ gets the weight $3 - 4 + 0 = -1$. Indeed the sum of $x_2 - x_1 \le 3$, $x_4 - x_2 \le -4$ and $x_1 - x_4 \le 0$ gives $0 \le -1$, so that system has no solution. The function `SolveDifference` of the Go package builds the graph and runs `BellmanFord`. Its test checks every constraint of the solution and compares the verdict with Floyd-Warshall on random systems.

::: figure fig:gra-difference-constraints {fig=d12-gra-difference-constraints width=0.9}
Left: the constraints $x_2 - x_1 \le 3$, $x_3 - x_2 \le -2$, $x_4 - x_3 \le 1$, $x_1 - x_4 \le 0$ and $x_4 - x_2 \le -3$. Right: the constraint graph with the extra vertex $v_0$ and its arcs of weight 0, dashed. Each vertex $v_i$ carries $\delta(v_0, v_i)$, the solution $x = (-3, 0, -2, -3)$.
:::

Constraints of the form $x_i \le b$ or $x_i \ge b$ fit too: they are $x_i - x_0 \le b$ and $x_0 - x_i \le -b$ with one more unknown $x_0$, and a solution is shifted so that $x_0 = 0$. A linear program allows general linear inequalities. Systems of differences are the special case that shortest paths solve, and C7 treats the general case.

::: check chk:gra-difference-constraints
1. Write the constraint graph of $x_2 - x_1 \le 1$, $x_3 - x_2 \le 1$, $x_1 - x_3 \le -3$. Has the system a solution?
2. Which solution of @fig:gra-difference-constraints has $x_2 = 10$?
:::
