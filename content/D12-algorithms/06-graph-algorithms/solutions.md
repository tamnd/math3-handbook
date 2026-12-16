---
title: Solutions
---

## Check yourself

::: answer chk:gra-digraphs
1. The in-degrees are 1 for each vertex. The out-degrees are 1, 1, 2, 0 for $1, 2, 3, 4$. No arc leaves 4, so 4 reaches only itself.
2. The lists of $G^R$ are $1: 3$, $2: 1$, $3: 2$ and $4: 3$.
3. One search of $G^R$ from 4 finds $4, 3, 2, 1$. So all four vertices reach 4.
:::

::: answer chk:gra-dfs
1. The intervals are $1: [1, 8]$, $2: [2, 5]$, $4: [3, 4]$ and $3: [6, 7]$.
2. The arcs $12$, $24$ and $13$ are tree arcs, $41$ is a back arc and $34$ is a cross arc.
3. No. When $\mathrm{visit}(u)$ reads the arc, $v$ is not white, since otherwise the arc is a tree arc. If $d(u) < d(v)$, then $v$ was discovered inside the interval of $u$, so $v$ is a descendant of $u$ by @lem:gra-parenthesis. A cross arc always has $d(v) < d(u)$.
:::

::: answer chk:gra-topological
1. $a, b, c, d$ and $a, c, b, d$. These are the only two, since $a$ comes first, $d$ comes last, and $b$ and $c$ may change places.
2. No vertex has in-degree 0, so the queue starts empty and nothing is output. The algorithm reports a cycle, here $a, b, c, a$.
3. Three: $a, b, c, f$ and $a, d, c, f$ and $a, d, e, f$.
:::

::: answer chk:gra-strong
1. The components are $\{1, 2, 3\}$ and $\{4, 5\}$. The component graph has one arc, from $\{1, 2, 3\}$ to $\{4, 5\}$.
2. One. Now 5 reaches 1, and 1 reaches 5, so all five vertices reach each other.
3. The arcs are $(\lnot x_1, x_2)$, $(\lnot x_2, x_1)$, $(x_1, x_2)$ and $(\lnot x_2, \lnot x_1)$. The path $\lnot x_2, x_1, x_2$ shows that $x_2$ false forces $x_2$ true. So $x_2$ must be true, and both values of $x_1$ then work.
:::

::: answer chk:gra-bellman-ford
1. Pass 1 sets $D(a) = 2$ and $D(b) = 3$, and then lowers $D(a)$ to $1$ through $b$. Pass 2 changes nothing, so the algorithm returns in pass 2 with $D(a) = 1$, $D(b) = 3$.
2. Here $n = 2$. Pass 1 gives $D(b) = 1$ and $D(a) = -1$, and pass 2 gives $D(b) = 0$ and $D(a) = -2$. Pass $n = 2$ changed an estimate, so the algorithm reports a negative cycle after pass 2.
3. By @prop:gra-relaxation a finite $D(v)$ is the weight of a walk from $s$ to $v$. So the estimate of a vertex that $s$ does not reach stays $\infty$, and line 3 never relaxes its arcs.
:::

::: answer chk:gra-all-pairs
1. The path $2, 4, 1$ with the weight $2 + 0 = 2$.
2. $h(a) = 0$, $h(b) = -1$ and $h(c) = \min(0, -3, 4) = -3$. Then $w_h(a, b) = -1 + 0 + 1 = 0$, $w_h(b, c) = -2 - 1 + 3 = 0$ and $w_h(a, c) = 4 + 0 + 3 = 7$.
3. With a binary heap the $n$ runs take $O(n m \log n)$ steps. This is less than $n^3$ when $m$ is much less than $n^2 / \log n$. With a Fibonacci heap the bound $O(nm + n^2 \log n)$ is less whenever $m$ is much less than $n^2$.
:::

::: answer chk:gra-difference-constraints
1. The graph has the arcs $(v_1, v_2)$ of weight 1, $(v_2, v_3)$ of weight 1, $(v_3, v_1)$ of weight $-3$, and the three arcs from $v_0$. The cycle $v_1, v_2, v_3, v_1$ has the weight $-1$, so the system has no solution.
2. Add 10 to each unknown: $x = (7, 10, 8, 7)$.
:::

## Exercises

::: solution exr:gra-classify-hand
The intervals are $1: [1, 12]$, $3: [2, 9]$, $2: [3, 8]$, $6: [4, 7]$, $5: [5, 6]$ and $4: [10, 11]$. The tree arcs are $13, 32, 26, 65, 14$. The arc $21$ is a back arc, $16$ is a forward arc, and $42$ and $45$ are cross arcs. The cycles $1, 3, 2, 1$ and $1, 4, 2, 1$ give the component $\{1, 2, 3, 4\}$. The vertices 6 and 5 reach no vertex of it, so $\{6\}$ and $\{5\}$ are components too.
:::

::: solution exr:gra-topo-hand
The search from $a$ finishes $g, e, c, a$, and the search from $b$ finishes $f, d, b$. The decreasing order of finish times is $b, d, f, a, c, e, g$. @alg:gra-kahn starts with the queue $a, b$ and outputs $a, b, c, d, e, f, g$.
:::

::: solution exr:gra-bellman-ford-hand
Pass 1 gives $D(a) = 4$, $D(b) = 2$, $D(c) = 6$, and then $D(a) = -1$ through $b$. Pass 2 lowers $D(c)$ to 1 through $a$. Pass 3 changes nothing. So $\delta(s, a) = -1$, $\delta(s, b) = 2$ and $\delta(s, c) = 1$, and the tree has the arcs $sb$, $ba$ and $ac$. The cycles are $a, c, b, a$ of weight $w(c, b) - 1$ and $b, c, b$ of weight $5 + w(c, b)$. So a negative cycle exists exactly when $w(c, b) < 1$.
:::

::: solution exr:gra-count-orders
1. Four. The vertex $a$ comes first and $d$ comes after $b$ and $c$. Then $e$ and $f$ follow in either order, and $b$ and $c$ may change places.
2. An order is fixed by the $k$ places that the first path takes among the $k + \ell$ places. So there are $\binom{k + \ell}{k}$ orders.
3. The sources are $a$ and $b$. If $a$ comes first, the rest is fixed by the order of $b, c, d, e, f, g$, and a count of these gives 5. If $b$ comes first, the count gives 9. So there are 14 orders. A program that tries all $7!$ orders confirms this.
:::

::: solution exr:gra-acyclic-induction
Let $G$ be acyclic. Start at any vertex and follow arcs. If no vertex is a sink, the walk never stops, so some vertex repeats. The closed walk between two visits of it contains a cycle, which is false. So $G$ has a sink $t$. The graph $G - t$ is acyclic, so it has a topological order by induction on $n$. Put $t$ at the end. Every arc into $t$ then goes forward, and no arc leaves $t$.

Conversely, in a topological order each arc goes to a later place. Along a cycle the places would increase all the way round, which is impossible.
:::

::: solution exr:gra-one-source
The component graph is acyclic, so it has a source, a vertex of in-degree 0. Only the vertices of a source component $C$ reach $C$, since no arc enters it. With two sources, no vertex reaches both, so no vertex reaches all. With one source $C$, take any component $D$ and follow the arcs of the component graph backwards from $D$. The walk ends at a source, which is $C$. So $C$ reaches $D$, and each vertex of $C$ reaches all vertices.

The vertex $u$ with the largest finish time lies in the component $C$ with the largest $f(C)$. By @prop:gra-component-graph no arc enters $C$, so $C$ is a source. The test runs one search, takes $u$, and runs a second search from $u$. A vertex that reaches all exists exactly when the second search finds $n$ vertices. Both searches take $O(n + m)$ steps.
:::

::: solution exr:gra-fw-negative
The table starts with $D(1, 2) = D(2, 3) = 1$ and $D(3, 1) = -3$. The rows below are $1, 2, 3$.

- After $k = 1$: $(0, 1, \infty)$, $(\infty, 0, 1)$, $(-3, -2, 0)$.
- After $k = 2$: $(0, 1, 2)$, $(\infty, 0, 1)$, $(-3, -2, -1)$.
- After $k = 3$: $(-1, 0, 1)$, $(-2, -1, 0)$, $(-4, -3, -2)$.

The diagonal is negative, and the algorithm reports the negative cycle. The entries are weights of walks, and a walk may go round the cycle. For example $D(3, 1) = -4$ comes from the walk $3, 1, 2, 3, 1$, while the only path from 3 to 1 has the weight $-3$.

Let a closed walk have a negative weight, and use induction on its length. If no vertex repeats except at the ends, it is a cycle. Otherwise a repeated vertex splits it into two shorter closed walks. Their weights add up to a negative number, so one of them is negative.
:::

::: solution exr:gra-longest-path
Take a vertex for each task, a start $s$ and an end $t$. Add the arcs $(s, A)$ and $(s, B)$ of weight 0, the arcs $AC$, $BC$, $BD$, $CE$, $DE$ with the weight of the duration of the first task, and $(E, t)$ of weight 2. A task can start at the longest weight of a path from $s$ to it, and the project needs $L(t)$ days. A topological order is $s, A, B, C, D, E, t$, and @alg:gra-dag-paths gives $L(C) = 3$, $L(D) = 2$, $L(E) = 7$ and $L(t) = 9$. The longest path is $s, A, C, E, t$, so the project takes 9 days, and a delay of $A$, $C$ or $E$ delays it.
:::

::: solution exr:gra-shortest-cycle
A cycle through $v$ is a path from $v$ to some $u$ followed by an arc $(u, v)$. Run Dijkstra's algorithm from $v$ and take the least $\delta(v, u) + w(u, v)$ over the arcs into $v$. This takes $O((n + m) \log n)$ steps. For the least cycle of the graph, do this for every $v$ in $O(n (n + m) \log n)$ steps. When all weights are 1, breadth-first search replaces Dijkstra's algorithm, and the bound is $O(n (n + m))$.
:::

::: solution exr:gra-white-path
1. Use induction on the steps. A call $\mathrm{visit}(v)$ starts only from inside $\mathrm{visit}(u)$ for the current vertex $u$, and then $\mathrm{parent}(v) = u$. So the new grey vertex extends the path by one tree arc. When a call ends, its vertex turns black, and the current vertex goes back to its parent. A new root starts only when no vertex is grey.
2. Let the list of $w$ be $u, v$. At the time $d(u)$, the vertex $w$ is grey and $v$ is white, so the path $u, w, v$ has no black vertex. But $\mathrm{visit}(u)$ only reads the arc $uw$ and ends. The vertex $v$ is then found from $w$, so it is not a descendant of $u$.
:::

::: solution exr:gra-kosaraju-variants
1. Take the single arc $(a, b)$. The first pass finishes $b$ and then $a$. A second pass on $G$ from $a$ finds $\{a, b\}$, but these are two components.
2. Take the arcs $ab$, $ba$, $ac$ with the list $a: b, c$. The intervals are $a: [1, 6]$, $b: [2, 3]$, $c: [4, 5]$. In increasing order of finish times, the second pass starts at $b$ and finds $\{a, b, c\}$. But $c$ is a component by itself.
3. The graphs $G$ and $G^R$ have the same components. Apply @alg:gra-kosaraju to $H = G^R$. Its first pass runs on $H$ and its second pass on $H^R = G$, and @thm:gra-kosaraju-sharir holds for $H$.
:::

::: solution exr:gra-tarjan-correct
The low link of $u$ is the least of $\mathrm{index}(u)$, $\mathrm{low}(v)$ for tree children $v$, and $\mathrm{index}(v)$ for other arcs $(u, v)$ to stack vertices. Induction on the order in which the calls end turns this into the invariant. Every vertex below $u$ on the stack stays there until $\mathrm{visit}(u)$ ends, since a pop removes only vertices above the vertex that pops. So $\mathrm{low}(u)$ is the number of a vertex $x$ on the stack that $u$ reaches. We prove that the pops are exactly the components, by induction on the pops. Let $r$ be the root of the component $C$ of $u$.

Let $u \ne r$. Then $r$ is a proper ancestor of $u$, and a path from $u$ to $r$ leaves the subtree of $u$ along some arc $(y, z)$. The vertex $z$ lies in $C$, and it has a number when the arc is read. It is not a descendant of $u$, so by @lem:gra-parenthesis $d(z) < d(u)$. It is still on the stack, since $C$ is popped only when $\mathrm{visit}(r)$ ends. So $\mathrm{low}(y) \le \mathrm{index}(z)$, and the tree path from $u$ to $y$ carries this up to $\mathrm{low}(u) < \mathrm{index}(u)$. So $u$ stays on the stack, and $u$ reaches the grey vertex $r$ with a smaller number.

Let $u = r$, and suppose that $\mathrm{low}(r) = \mathrm{index}(x) < \mathrm{index}(r)$. The vertex $x$ is on the stack, so the root $r'$ of its component is grey. By @exr:gra-white-path the grey vertices form a path to the current vertex, so $r'$ is an ancestor of $r$. Then $r$ reaches $x$, $x$ reaches $r'$, and $r'$ reaches $r$. So $x \in C$ has a smaller number than the root, which is false. Hence $\mathrm{low}(r) = \mathrm{index}(r)$. A grey vertex with a smaller number is an ancestor of $r$, and if $r$ reached one, it would lie in $C$. So $r$ reaches none.

When $\mathrm{visit}(r)$ ends, the vertices above $r$ on the stack were discovered after $r$ and are descendants of $r$. The components of those outside $C$ have their roots below $r$, and they were popped already. All of $C$ lies below $r$ by @thm:gra-white-path, and none of it was popped. So the pop gives exactly $C$.
:::

::: solution exr:gra-two-sat
1. The clause $(a \lor b)$ gives the two arcs $(\lnot a, b)$ and $(\lnot b, a)$. So with each arc $(x, y)$ the graph has the arc $(\lnot y, \lnot x)$. Reverse a path from $a$ to $b$ and negate each literal: this is a path from $\lnot b$ to $\lnot a$.
2. In a solution, each arc $(\lnot a, b)$ leads from a true literal to a true literal, so every literal that a true literal reaches is true. If $x_i$ and $\lnot x_i$ reach each other, the true one of the two makes the other true, which is impossible.
3. Let the numbers $c$ of the components be in topological order, so $c(x) \le c(y)$ for each arc $(x, y)$. A literal $a$ is true when $c(a) > c(\lnot a)$, and this sets each variable, since $x_i$ and $\lnot x_i$ lie in different components. Let the clause $(a \lor b)$ be false, so $c(a) < c(\lnot a)$ and $c(b) < c(\lnot b)$. The arcs $(\lnot a, b)$ and $(\lnot b, a)$ give $c(\lnot a) \le c(b)$ and $c(\lnot b) \le c(a)$. So $c(a) < c(\lnot a) \le c(b) < c(\lnot b) \le c(a)$, which is false.
:::

::: solution exr:gra-johnson-potential
The condition $h(v) - h(u) \le w(u, v)$ for each arc is a system of difference constraints in the unknowns $h$. Its constraint graph is $G$ with the extra vertex $v_0$, and no cycle passes through $v_0$. So @prop:gra-difference-constraints gives a potential exactly when $G$ has no negative cycle, and $h(v) = \delta(v_0, v)$ is one. By @prop:gra-johnson each path $p$ from $s$ to $v$ has $w_h(p) = w(p) + h(s) - h(v)$. The shift is the same for all paths from $s$ to $v$. So a path of the tree that is shortest for $w_h$ is shortest for $w$ too.
:::

::: solution exr:gra-tarjan-paper
Let the triangles $1, 2, 3$ and $1, 4, 5$ share the vertex 1, and start at 2 with the lists in increasing order. The numbers are $2: 1$, $1: 2$, $3: 3$, $4: 4$, $5: 5$. The edge $(3, 2)$ gives $\mathrm{LOWPT}(3) = 1$, and the edge $(5, 1)$ gives $\mathrm{LOWPT}(5) = \mathrm{LOWPT}(4) = 2$. Back at 1, the child 4 has $\mathrm{LOWPT}(4) \ge 2$, the number of 1. So 1 separates the graph, and the block $\{1, 4, 5\}$ is removed. The block $\{1, 2, 3\}$ follows at the root.

In both methods the low number is the least number that the subtree reaches by tree edges and one more edge. A graph without directions has no cross edges, so LOWPT needs no stack test. A strong component ends at its root $u$ when $\mathrm{low}(u) = \mathrm{index}(u)$. A block ends at the arc $(u, v)$ when the child $v$ has a low number at least $\mathrm{index}(u)$.
:::

::: solution exr:gra-sharir-paper
A loop is a cycle of the flow graph. Its blocks reach each other, so they lie in one strong component. Take the blocks 1 (entry), 2 (outer test), 3 (inner test), 4 (inner body), 5 (end of the outer body) and 6 (exit), with the jumps $12, 23, 34, 43, 35, 52, 26$. The components are $\{1\}$, $\{2, 3, 4, 5\}$ and $\{6\}$, so both loops lie in one component. Remove the jump $52$ back to the outer test and find the components again. Then $\{3, 4\}$ is a component, and it is the inner loop. Like @alg:gra-kosaraju, Sharir's algorithm runs two depth-first searches, the second one on the reverse graph.
:::

::: solution exr:gra-bellman-routing
Start with $f_i^{(0)} = t_{iN}$ and set $f_i^{(k+1)} = \min_{j \ne i} (t_{ij} + f_j^{(k)})$, with $f_N^{(k)} = 0$. By induction on $k$, $f_i^{(k)}$ is the least time of a walk from $i$ to $N$ with at most $k + 1$ arcs. Such a walk has one arc, which $j = N$ covers, or a first arc to $j$ followed by a walk with at most $k + 1$ arcs. This is the step of a pass of @alg:gra-bellman-ford on the reverse graph.

Let $f$ be the least times and $g$ any solution. From $g_i \le t_{ij} + g_j$ along any walk to $N$, $g_i$ is at most the time of each walk, so $g \le f$. For each $i \ne N$ choose a $j(i)$ with $g_i = t_{i\,j(i)} + g_{j(i)}$, and follow $i, j(i), j(j(i)), \dots$. If this reaches $N$, then $g_i$ is the time of a walk, and $g_i \ge f_i$. Otherwise it closes a cycle, and the sum of the equations round the cycle gives its time 0, against the hypothesis. So $g = f$.
:::

::: solution exr:gra-floyd-warshall-paper
Floyd's outer loop runs over the vertex $i$ that the walks may pass through, and the two inner loops run over the start $j$ and the end $k$. His $m[j, k]$ is our $D(i, j)$, his $i$ is our $k$, and his test $m[j, i] < \infty$ only skips useless rows. Warshall's theorem is the same scheme with $\lor$ and $\land$ for $\min$ and $+$.

With $k$ innermost, $D(i, j)$ is final after one pass over $k$. For the arcs $12, 24, 43$, the entry $D(1, 3)$ is computed before $D(1, 4)$. At that time $D(1, 2) + D(2, 3) = \infty$ and $D(1, 4) + D(4, 3) = \infty$. So $D(1, 3)$ stays $\infty$, but $\delta(1, 3) = 3$ by the path $1, 2, 4, 3$.
:::

::: solution exr:gra-aspvall-paper
The eight arcs of the implication graph give two components, $\{x_1, x_3, \lnot x_2\}$ and $\{\lnot x_1, \lnot x_3, x_2\}$. No variable lies in a component with its negation, so the formula has a solution. No arc joins the two components, so both orders are topological. They give the two solutions $x = (\text{true}, \text{false}, \text{true})$ and $x = (\text{false}, \text{true}, \text{false})$, and a check of all 8 assignments shows that there are no others. For quantified formulas with two literals in each clause, the paper adds conditions on the components and on paths between universal literals, and the test stays linear.
:::

::: solution exr:gra-giant-compute
A Python run of Tarjan's algorithm with 10 random graphs for each $c$ gave these means:

| $c$ | largest component | $\theta^2 n$ | components |
| --- | --- | --- | --- |
| 0.5 | 1.3 | | 9999.7 |
| 0.8 | 3.7 | | 9996.0 |
| 1 | 21.5 | | 9973.1 |
| 1.2 | 957.7 | 984 | 9038.7 |
| 1.5 | 3442.0 | 3397 | 6557.6 |
| 2 | 6314.7 | 6349 | 3685.9 |
| 3 | 8863.1 | 8845 | 1137.9 |

For $c < 1$ the largest component is tiny, and almost every vertex is a component by itself. Above $c = 1$ one giant component appears, and its size is near $\theta^2 n$. A vertex lies in it when it reaches many vertices and many vertices reach it, and each of the two events has the probability about $\theta$.
:::
