---
title: Cuts
---

A cut splits the vertices into a side that contains the source and a side that contains the sink. All goods that reach $t$ cross from the first side to the second, so the arcs that cross bound the flow.

::: definition def:flw-cut (Cut and its capacity)
An **s-t cut** of $N$ is a partition $(S, T)$ of $V$ with $s \in S$ and $t \in T$. Its capacity is
$$c(S, T) = \sum_{u \in S} \sum_{v \in T} c(u, v),$$
the sum of the capacities of the arcs from $S$ to $T$. These arcs are the forward arcs of the cut, and the arcs from $T$ to $S$ are its backward arcs. A minimum cut is a cut of least capacity.
:::

::: lean def:flw-cut
:::

We often say "cut" for an $s$-$t$ cut. The side $S$ determines the cut, since $T = V \setminus S$. There are $2^{n-2}$ cuts, one for each subset of $V \setminus \{s, t\}$, so a minimum cut exists. The backward arcs carry flow back towards $s$, and the next lemma subtracts it.

::: lemma lem:flw-cut-flow (The net flow across a cut)
For each flow $f$ and each cut $(S, T)$,
$$|f| = f(S, T) - f(T, S).$$
:::

::: proof
For a vertex $u$, the difference $f(u, V) - f(V, u)$ is $|f|$ when $u = s$ and 0 when $u \in S \setminus \{s\}$, by conservation, since $t \notin S$. Sum over $u \in S$:
$$|f| = \sum_{u \in S} \sum_{v \in V} \bigl( f(u, v) - f(v, u) \bigr).$$
Split the inner sum into $v \in S$ and $v \in T$. The part with $v \in S$ is $f(S, S) - f(S, S) = 0$, since each pair of $S$ appears once with each sign. The part with $v \in T$ is $f(S, T) - f(T, S)$.
:::

::: lean lem:flw-cut-flow
:::

@fig:flw-cut shows the flow of @fig:flw-opening and the cut with $S = \{s, a, c\}$. Three forward arcs carry $7 + 3 + 7 = 17$ units out of $S$, and two backward arcs bring $1 + 3 = 4$ units back. The net flow is $17 - 4 = 13$, the value of the flow, as the lemma says. The capacity of this cut is $8 + 6 + 9 = 23$, far above 13.

::: figure fig:flw-cut {fig=d12-flw-cut width=0.95}
The cut with $S = \{s, a, c\}$, shaded, for the flow of @fig:flw-opening. The forward arcs $sb$, $ad$ and $ce$, in the first colour, carry 17 units from $S$ to $T$. The backward arcs $ba$ and $dc$, in the second colour, carry 4 units back. The net flow $17 - 4$ is the value 13, and the capacity of the cut is 23.
:::

The lemma for the cut with $S = \{s\}$ is the definition of $|f|$. For the cut with $T = \{t\}$ it says that $|f| = f(V, t) - f(t, V)$, the fact of @sec:flw-networks. Between these two cuts, each cut sees the same net flow.

::: proposition prop:flw-weak-duality (Each flow is at most each cut)
For each flow $f$ and each cut $(S, T)$, $|f| \le c(S, T)$. If $|f| = c(S, T)$, then $f$ is a maximum flow and $(S, T)$ is a minimum cut. In this case each forward arc of the cut is full, with $f(u, v) = c(u, v)$, and each backward arc is empty, with $f(v, u) = 0$.
:::

::: proof
By @lem:flw-cut-flow and the capacity condition,
$$|f| = f(S, T) - f(T, S) \le f(S, T) \le c(S, T).$$
If $|f| = c(S, T)$, then each flow $f'$ has $|f'| \le c(S, T) = |f|$, and each cut $(S', T')$ has $c(S', T') \ge |f| = c(S, T)$. Equality also holds in both steps of the chain. The second step is a sum of the terms $c(u, v) - f(u, v) \ge 0$ over the forward arcs, so each term is 0. The first step is the sum $f(T, S) \ge 0$ of the flows on the backward arcs, so each of these flows is 0.
:::

::: lean prop:flw-weak-duality
:::

The proposition is a form of duality. Each flow gives a lower bound on the maximum value, and each cut gives an upper bound. In @fig:flw-opening the two bounds meet at 13, so the shaded cut proves that the flow is a maximum flow, and the flow proves that the cut is a minimum cut. The arcs $ac$, $dc$ and $df$ are full, and no arc enters the shaded side.

Do a flow and a cut always meet, and how do we find them? The next two sections answer both questions. The tests of the Go package search all $2^{n-2}$ cuts of networks with at most 10 vertices.

::: check chk:flw-cuts
1. In @fig:flw-opening, compute the capacity of the cuts with $S = \{s\}$, $S = \{s, a, b\}$ and $S = V \setminus \{t\}$.
2. For the cut with $S = \{s, b, d\}$ in @fig:flw-opening, list the forward and the backward arcs, and check @lem:flw-cut-flow.
3. Can a backward arc of a minimum cut carry flow in a maximum flow?
:::
