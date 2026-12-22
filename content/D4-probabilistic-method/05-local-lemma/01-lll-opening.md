---
title: Dependency graphs of events
---

We want to avoid bad events $A_1, \dots, A_n$ of a probability space. Two extreme cases are easy. If $\sum_i \mathbb{P}(A_i) < 1$, the union bound (@thm:union-bound) gives $\mathbb{P}(A_1 \cup \dots \cup A_n) < 1$. If the events are mutually independent and each has probability less than 1, then by @prop:cp-independent-complements
$$ \mathbb{P}\Big( \bigcap_{i=1}^{n} A_i^c \Big) = \prod_{i=1}^{n} \big( 1 - \mathbb{P}(A_i) \big) > 0 , $$
for any number of events. The local lemma lies between the two cases: each event may depend on a few others. A graph records which ones.

## Dependency graphs

An event $A$ is *mutually independent* of a family $(B_j)_{j \in J}$ of events when $A$ is independent of every event $\bigcap_{j \in K} C_j$, where $K \subseteq J$ is finite and each $C_j$ is $B_j$ or $B_j^c$. For $K = \emptyset$ the intersection is the whole space.

::: definition def:lll-dependency-graph (Dependency graph of events)
Let $A_1, \dots, A_n$ be events of a probability space. A graph $D$ on the vertex set $[n]$ is a **dependency graph of events** for $A_1, \dots, A_n$ when each $A_i$ is mutually independent of the family $(A_j)_{j \in J_i}$. Here $J_i$ is the set of the $j \ne i$ that are not adjacent to $i$ in $D$. We write $\Gamma(i)$ for the set of the neighbors of $i$ in $D$.
:::

::: lean def:lll-dependency-graph
:::

The complete graph on $[n]$ is a dependency graph of events for any events, since then each $J_i$ is empty. Adding edges to a dependency graph gives another one. The graph with no edges is one exactly when the events are mutually independent (@chk:lll-opening). The lemma needs a dependency graph with small degrees.

In the uses of this chapter each event depends on some of a family of independent variables, and the graph joins two events that share a variable.

::: lemma lem:lll-variables (Events of disjoint sets of variables) {lean="none: independence of events from disjoint sets of variables; the proof is long with the API of Mathlib"}
Let $X_1, \dots, X_m$ be [[independent-random-variables|independent random variables]], each with finitely many values. For each $i \in [n]$ let $S_i \subseteq [m]$, and let $A_i$ be an event determined by the variables $X_v$ with $v \in S_i$. Then the graph on $[n]$ that joins $i \ne j$ when $S_i \cap S_j \ne \emptyset$ is a dependency graph of events for $A_1, \dots, A_n$.
:::

::: proof
Fix $i$, let $J_i$ be the set of the $j \ne i$ with $S_j \cap S_i = \emptyset$, and let $T$ be the union of the $S_j$ with $j \in J_i$. Then $T \cap S_i = \emptyset$. Let $C = \bigcap_{j \in K} C_j$ with $K \subseteq J_i$ and each $C_j$ equal to $A_j$ or $A_j^c$. The event $C$ is determined by the vector $Y = (X_v)_{v \in T}$, and $A_i$ by the vector $Z = (X_v)_{v \in S_i}$. So $A_i$ is the union of the events $\{Z = a\}$ over a set $P$ of values $a$, and $C$ is the union of the events $\{Y = b\}$ over a set $Q$ of values $b$. The variables are independent and $T$ and $S_i$ are disjoint, so $\mathbb{P}(Z = a, Y = b) = \mathbb{P}(Z = a) \, \mathbb{P}(Y = b)$. Summing over $a \in P$ and $b \in Q$ gives $\mathbb{P}(A_i \cap C) = \mathbb{P}(A_i) \, \mathbb{P}(C)$.
:::

::: example ex:lll-grid (A grid of nine points)
Color the 9 points of a 3 by 3 grid in two colors, each point independently and uniformly. Take the 6 edges of @fig:lll-dependency: the top row $E_1$, the bottom row $E_2$, the left column $E_3$, the right column $E_4$, the diagonal $E_5$ and the middle row $E_6$. Let $A_i$ be the event that $E_i$ is monochromatic, so $\mathbb{P}(A_i) = 2 \cdot 2^{-3} = 1/4$. By @lem:lll-variables the events are joined when their edges share a point. Each row meets each column and the diagonal, and the diagonal meets both columns. So the degrees are 3, 3, 4, 4, 5 and 3, and $A_5$ has the largest degree $d = 5$.
:::

::: figure fig:lll-dependency {fig=d4-lll-dependency width=1}
(a) The 9 points of a 3 by 3 grid with the 6 edges $E_1, \dots, E_6$: the top row, the bottom row, the two columns at the sides, the diagonal and the middle row. (b) The dependency graph of the events "$E_i$ is monochromatic" given by @lem:lll-variables. It joins each row to the two columns and to the diagonal, and the diagonal to the two columns. The event $A_5$ of the diagonal (accent color) has the largest degree, 5.
:::

The graph of @lem:lll-variables may have more edges than needed. The edges $E_1$ and $E_3$ share one point, and $\mathbb{P}(A_1 \cap A_3) = 2 \cdot 2^{-5} = 1/16 = \mathbb{P}(A_1) \, \mathbb{P}(A_3)$. So $A_1$ and $A_3$ are independent, but the lemma joins them. The local lemma accepts any dependency graph, and the one from the variables is the easiest to check.

## The ring of blocks

::: example ex:lll-ring (Eight blocks on a circle)
In the hypergraph of @fig:lll-opening let $A_i$ be the event that $E_i$ is monochromatic in a uniform random 2-coloring. Then $\mathbb{P}(A_i) = 1/8$. The edge $E_i$ shares a vertex with $E_{i-1}$ and $E_{i+1}$ only, with the indices modulo 8. So by @lem:lll-variables the 8-cycle $A_1 A_2 \cdots A_8$ is a dependency graph of events, and each event has 2 neighbors. The union bound needs $\sum_i \mathbb{P}(A_i) < 1$, and here the sum is exactly 1.
:::

A good coloring of the ring is easy to find by hand. The point is that the union bound cannot see it, since it ignores which events overlap. The next section proves a lemma that uses the dependency graph. It shows that $\mathbb{P}(A_1^c \cap \dots \cap A_8^c) \ge (2/3)^8 \approx 0.039$ (@ex:lll-ring-weights).

::: check chk:lll-opening
1. Show that the graph on $[n]$ with no edges is a dependency graph of events for $A_1, \dots, A_n$ exactly when the events are mutually independent.
2. In @ex:lll-grid, which events are independent of $A_1$ by @lem:lll-variables?
3. The edges $E_1, E_4, E_2, E_3$ of @ex:lll-grid form a cycle around the grid. Compute $\mathbb{P}(A_1 \cap A_2 \cap A_3 \cap A_4)$ and compare it with $\mathbb{P}(A_1) \, \mathbb{P}(A_2) \, \mathbb{P}(A_3) \, \mathbb{P}(A_4)$.
:::
