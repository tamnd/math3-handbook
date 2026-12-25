---
title: Brooks's theorem
---

The complete graphs and the odd cycles reach the greedy bound $\chi(G) \le \Delta(G) + 1$. R. L. Brooks proved in 1941 that no other connected graph does [@brooks1941]. We state his theorem and prove an important special case.

## The statement

::: theorem thm:brooks (Brooks's theorem) {lean="none: Brooks's theorem is not in Mathlib; the regular case is a long proof"}
Let $G$ be a connected graph. If $G$ is neither a complete graph nor a cycle of odd length, then
$$ \chi(G) \le \Delta(G) . $$ {#eq:col-brooks}
:::

## A special case

When some vertex has degree less than $\Delta(G)$, a good order for greedy is easy to find: color that vertex last, and color every other vertex while one of its neighbours is still uncolored.

::: proposition prop:col-brooks-nonregular (Brooks for graphs that are not regular) {lean="none: needs greedy coloring in the order of decreasing distance to r; the proof is long"}
Let $G$ be a connected graph with a vertex $r$ of degree less than $\Delta(G)$. Then $\chi(G) \le \Delta(G)$.
:::

::: proof
Let $\Delta = \Delta(G)$, and let $d(v)$ be the distance from $v$ to $r$, which is finite because $G$ is connected. Order the vertices by decreasing distance, so that a vertex farther from $r$ comes earlier, and put $r$ last. Run greedy in this order.

Take a vertex $v \ne r$. A shortest path from $v$ to $r$ starts with an edge to a neighbour $u$ with $d(u) = d(v) - 1$. This $u$ comes after $v$ in the order, so it is not yet colored when $v$ is colored. So at most $\deg(v) - 1 \le \Delta - 1$ neighbours of $v$ are colored before $v$, and greedy gives $v$ a color at most $\Delta$. The vertex $r$ comes last, and it has $\deg(r) \le \Delta - 1$ neighbours, so it too gets a color at most $\Delta$.
:::

The same idea starts the proof of the full theorem, due to L. Lovász, which you can read in [@west2001, Section 5.1] or [@diestel2017, Section 5.2].

::: example ex:col-brooks-examples (Brooks's theorem at work)
1. The Petersen graph is connected, 3-regular, not complete and not a cycle. So $\chi \le 3$ by @thm:brooks, and it has a 5-cycle, so $\chi = 3$.
2. The wheel $W_5$ is connected with $\Delta = 5$, and its rim vertices have degree $3 < 5$. @prop:col-brooks-nonregular gives $\chi(W_5) \le 5$. The true value is 4, so the bound need not be sharp.
3. The cube graph $Q_3$ is 3-regular with $\chi = 2$, far below $\Delta = 3$.
:::

::: pitfall pit:col-brooks-connected (Read the hypotheses of Brooks's theorem)
The theorem is about connected graphs. A graph with two components, a triangle and a long path, has $\Delta = 2$ and needs 3 colors. No contradiction: the triangle is a complete component. Also, the exception is an odd cycle, not a graph that contains one: the wheel $W_5$ contains a 5-cycle, yet the theorem applies to it.
:::

::: check chk:col-brooks
1. What does @thm:brooks say about a connected 4-regular graph that is not $K_5$?
2. Why does @prop:col-brooks-nonregular not apply to the cycle $C_5$?
3. Give a connected graph with $\Delta = 3$ and $\chi = 4$.
:::
