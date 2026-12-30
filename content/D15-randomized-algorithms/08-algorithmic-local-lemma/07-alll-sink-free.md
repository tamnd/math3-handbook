---
title: Sink-free orientations and spanning trees
---

This section gives two extremal instances. The first comes from orientations of a graph, and the second is the cycle popping of D15 Chapter 5.

## Sink-free orientations

Let $G$ be a finite simple graph with $n$ vertices and $m$ edges, and with no isolated vertex. An [[graph-orientation|orientation]] gives each edge one of its two directions. A vertex $v$ is a sink if all edges at $v$ point to $v$. A **sink-free orientation** is an orientation with no sink. For each edge $e$ let $X_e$ be a fair coin that chooses its direction. For each vertex $v$ let $A_v$ be the event that $v$ is a sink. It depends on the $d(v)$ coins at $v$, and $\mathbb{P}(A_v) = 2^{-d(v)}$.

::: proposition prop:alll-sink-free-extremal (Sinks form an extremal instance) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
The events $A_v$ form an extremal instance, and its dependency graph is $G$.
:::

::: proof
The variables of $A_v$ are the edges at $v$. Since $G$ is simple, the events $A_u$ and $A_v$ with $u \ne v$ share a variable exactly when $uv$ is an edge, and then they share only $X_{uv}$. So the dependency graph of @def:lll-dependency-graph is $G$. Let $uv$ be an edge. If $A_u$ occurs, the edge $uv$ points to $u$, so $v$ has an edge out and is not a sink. So $A_u \cap A_v = \emptyset$, and the instance is extremal.
:::

For this instance @alg:alll-prs has a short form. Guo, Jerrum and Liu give it as their Algorithm 3, and they credit it to Cohn, Pemantle and Propp, who also coined the name partial rejection sampling [@guojerrumliu2019].

::: algorithm alg:alll-sink-popping (Sink popping) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Input: a finite simple graph with no isolated vertex that has a sink-free orientation. Output: a sink-free orientation.

1. Orient each edge by a fair coin, independently.
2. While there is a sink, orient again all edges at all sinks, with new coins. Each pass is a round.
3. Return the orientation.
:::

It is a Las Vegas algorithm. A graph has a sink-free orientation exactly when no component is a tree (@exr:alll-tree-free).

::: corollary cor:alll-sink-free (Uniform sink-free orientations) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Let $G$ be as above, let $Z_0 > 0$ be the number of its sink-free orientations, and let $Z_1$ be the number of orientations with exactly one sink. Then @alg:alll-sink-popping returns each sink-free orientation with probability $1/Z_0$. Its number $L$ of rounds has $\mathbb{E}\,L \le 2^m/Z_0$, and the mean number of resampled sinks is exactly $Z_1/Z_0$.
:::

::: proof
By @prop:alll-sink-free-extremal the instance is extremal, and @alg:alll-sink-popping is @alg:alll-prs for it. The coins give the uniform law $\mu$ on the $2^m$ orientations, and $q = \mu(\text{no sink}) = Z_0/2^m > 0$. So @thm:alll-prs-extremal gives the law $\mu(\,\cdot \mid \text{no sink})$, which is uniform on the sink-free orientations, and $\mathbb{E}\,L \le 1/q = 2^m/Z_0$. In @sec:alll-prs we saw that $q_I = \mu(\operatorname{occ} = I)$ for an extremal instance. So $q_\emptyset = Z_0/2^m$, and $q_v$ is the number of orientations in which $v$ is the only sink, divided by $2^m$. The sum of the $q_v$ is $Z_1/2^m$, and @thm:alll-prs-time gives the mean $Z_1/Z_0$.
:::

This is Theorem 15 of Guo, Jerrum and Liu. Their Theorem 16 shows $Z_1/Z_0 \le n(n - 1)$ for a connected graph that is not a tree. For a graph in which each vertex has degree $3$, @thm:alll-kolipaka-szegedy gives the bound $p/(p_c - p) = 27/5$ per vertex, with $p = 1/8$ and $p_c = 4/27$ [@guojerrumliu2019]. @fig:alll-sink-free shows a sink of $K_4$, and one edge that turns to remove it.

::: figure fig:alll-sink-free {fig=d15-alll-sink-free width=0.7}
Two orientations of $K_4$. On the left the vertex $3$ in the centre is a sink, drawn as a ring. On the right the edge between $2$ and $3$, drawn in colour, points the other way, and there is no sink.
:::

::: example ex:alll-k4 (Sink popping on $K_4$ and $C_4$)
The graph $K_4$ has $64$ orientations. A program that lists them finds $Z_0 = 32$ sink-free orientations and $8$ orientations in which a given vertex is the only sink, so $Z_1 = 32$. Any two vertices are neighbours, so at most one sink occurs at a time, and each round resamples one sink. So the mean number of rounds is exactly $Z_1/Z_0 = 1$, against the bound $4 \cdot \frac{27}{5} = \frac{108}{5}$ of @thm:alll-kolipaka-szegedy.

We ran @alg:alll-sink-popping $10^5$ times with the generator `rand.NewPCG(2026, 8)` of Go. All $32$ sink-free orientations came out, each between $2989$ and $3224$ times, and the $\chi^2$ statistic against the uniform law is $29.5$ on $31$ degrees of freedom. The mean number of rounds is $0.9981 \pm 0.0088$, a $95\%$ interval that contains $1$.

The cycle $C_4$ has $Z_0 = 2$ of $16$ orientations and $Z_1 = 12$, so the mean number of resampled sinks is $6$. The program `TestPRSLaw` computes the exact mean number of rounds, $27/5$, and the exact law of the output on $K_4$ and $C_4$, which is uniform. For $C_4$ we have $p = \frac{1}{4} = p_c$, so @thm:alll-kolipaka-szegedy gives no bound.
:::

::: example ex:alll-cube (The cube)
Let $Q_3$ be the graph of the cube $\{0, 1\}^3$, with $8$ vertices and $12$ edges. Of its $4096$ orientations, $Z_0 = 962$ are sink-free and $Z_1 = 8 \cdot 279 = 2232$ have exactly one sink (@exr:alll-cube-exact). So the mean number of resampled sinks is $2232/962 = 1116/481 \approx 2.320$, against the bound $8 \cdot \frac{27}{5} = \frac{216}{5}$. In $10^5$ runs with the generator `rand.NewPCG(2026, 8)`, all $962$ orientations came out, each between $76$ and $134$ times, with $\chi^2 = 1008.3$ on $961$ degrees of freedom. The mean number of rounds is $1.9049 \pm 0.0122$, and the mean number of resampled sinks is $2.3184 \pm 0.0152$, which contains $1116/481$. @fig:alll-prs shows one run.
:::

::: figure fig:alll-prs {fig=d15-alll-prs width=1.0}
One run of sink popping on the cube, with the generator `rand.NewPCG(2026, 13)`. Round $0$ has the sinks $3$ and $4$, drawn as rings, and the six edges at them, drawn in colour, get new directions. Round $1$ has the sink $6$, and its three edges get new directions. Round $2$ has no sink.
:::

## Cycle popping

Let $G$ be a finite connected simple graph with $n \ge 2$ vertices and a root $r$. For each $x \ne r$ let $Y_x$ be a uniform neighbour of $x$, all independent, and draw the arrow $x \to Y_x$. A cycle of arrows is a list $x_1, \dots, x_k$ of $k \ge 2$ distinct vertices, all different from $r$, with $Y_{x_i} = x_{i+1}$ for $i < k$ and $Y_{x_k} = x_1$. For each such list $C$ in $G$, up to rotation, let $A_C$ be the event that the arrows of $C$ are present.

::: proposition prop:alll-wilson-prs (Cycle popping is partial rejection sampling) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
In this setting:

1. The events $A_C$ form an extremal instance.
2. No event occurs exactly when the arrows form a spanning tree with all paths toward $r$. So @alg:alll-prs returns a uniform spanning tree.
3. Take the stacks of arrows of @sec:rwg-wilson, and let each round of @alg:alll-prs take the next arrow at each vertex from its stack. Then @alg:alll-prs and Wilson's @alg:rwg-wilson stop with probability $1$, pop the same coloured cycles and return the same tree.
:::

::: proof

1. The variables of $A_C$ are the $Y_x$ with $x$ on $C$. Let $C \ne C'$ share a vertex $x$. If both occur, follow the arrows from $x$: each vertex has one arrow out, so both cycles are the same list from $x$, and $C = C'$. So $A_C \cap A_{C'} = \emptyset$.
2. Follow the arrows from any vertex. The path either reaches $r$, which has no arrow, or comes back to a vertex of itself, which closes a cycle of arrows. So with no cycle, every vertex has a path to $r$, and the $n - 1$ arrows form a connected graph on $n$ vertices, which is a [[spanning-tree|spanning tree]]. A tree has no cycle, so the converse holds. Each spanning tree has exactly one orientation toward $r$, and it has the probability $\prod_{x \ne r} d(x)^{-1}$, the same for all trees. So $q > 0$, and by @thm:alll-prs-extremal the output is uniform on the spanning trees.
3. Each vertex has one arrow out, so the visible cycles of a round share no vertex. Popping them one after the other is a sequence of pops, since a pop changes only the top arrows of its own vertices. So the rounds of @alg:alll-prs make one sequence of pops, and the stack entries that it reads are independent and new, as @alg:alll-prs asks. Wilson's algorithm is also a sequence of pops, and it ends with probability $1$, as @sec:rwg-wilson shows. When it ends, @lem:rwg-popping says that every sequence of pops pops exactly the same coloured cycles, each once, and then shows the same tree. So the rounds also stop, with the same cycles and the same tree.
:::

So @prop:alll-wilson-prs gives a second proof of the first part of @thm:rwg-wilson: Wilson's tree is the tree of @alg:alll-prs on the same stacks, and that tree is uniform. The new proof replaces the count of stacks by @thm:alll-prs-extremal. The function `PopRounds` in `lll.go` pops all visible cycles of a round at once.

::: example ex:alll-popping (Cycle popping on four vertices)
Take the vertices $0, 1, 2, 3$, the edges $01$, $03$, $12$, $13$, $23$ and the root $0$. The stacks, top first, are $(2, 3, 0)$ at $1$, $(1, 1, 3)$ at $2$ and $(2, 0)$ at $3$; each entry is the head of the arrow.

1. Round $0$ shows $1 \to 2$, $2 \to 1$ and $3 \to 2$. The cycle $1, 2$ pops.
2. Round $1$ shows $1 \to 3$, $2 \to 1$ and $3 \to 2$. The cycle $1, 3, 2$ pops.
3. Round $2$ shows $1 \to 0$, $2 \to 3$ and $3 \to 0$, a spanning tree.

Wilson's algorithm on the same stacks, from $1$ and then from $2$, gives the same tree. It also pops two arrows at $1$, two at $2$ and one at $3$. The graph has $8$ spanning trees among the $3 \cdot 2 \cdot 3 = 18$ choices of arrows, so $q = 4/9$. @fig:alll-popping shows the three rounds.
:::

::: figure fig:alll-popping {fig=d15-alll-popping width=1.0}
The rounds of @ex:alll-popping, with the root $0$ as a ring. The grey lines are the edges of the graph, and the arrows are the top arrows of the stacks. The arrows of the cycle that pops are in colour.
:::

The program `TestPoppingTrees` checks part 2 on all $208$ graphs with at most $6$ vertices, up to isomorphism, and every root. The number of choices of arrows with no cycle equals the number of spanning trees of the matrix-tree theorem (@thm:gmx-matrix-tree). For at most $4$ vertices it also checks that the exact law of the output is uniform. The program `TestWilsonIsPRS` checks part 3 on $1194$ random connected graphs with $2$ to $7$ vertices, from `rand.NewPCG(2026, 87)`. Each time the two algorithms give the same tree and the same pops.

::: check chk:alll-sink-free

1. What does @alg:alll-sink-popping do on the path with three vertices?
:::
