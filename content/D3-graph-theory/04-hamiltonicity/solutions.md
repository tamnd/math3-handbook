---
title: Solutions
---

## Check yourself

::: answer chk:ham-ore
1. In $K_{3,3}$ two vertices that are not adjacent lie on the same side and have degrees $3 + 3 = 6 = n$, so the theorem applies. In $K_{3,4}$ two vertices on the side with 4 vertices have degrees $3 + 3 = 6 < 7$, so it does not. In fact $K_{3,4}$ is not Hamiltonian, by @prop:ham-bipartite-count.
2. The index $n - 1$ lies in $A$ exactly when $v_1 v_n$ is an edge, and the lemma assumes that it is not.
3. The graph has $n = 7$, and $\deg(x) + \deg(y) = 4 < 7$, so Ore's theorem does not apply. The graph is not Hamiltonian: the removal of $a$ and $b$ leaves three components, a triangle, $x$ and $y$, and @prop:conn-hamilton-components allows at most two.
:::

::: answer chk:ham-closure
1. In $P_4$ the degree sums of pairs that are not adjacent are 2 and 3, less than 4. In $C_5$ they are 4, less than 5. So both graphs are their own closures.
2. Let the sides be $\{u, x_1, x_2\}$ and $\{v, y_1, y_2\}$, with $uv$ removed. First $x_1 x_2$ and $y_1 y_2$ have the sum $3 + 3 = 6$, so they are added. Then $x_1$, $x_2$, $y_1$, $y_2$ have degree 4, and the edges $u x_1$, $u x_2$, $v y_1$, $v y_2$ follow, with the sum $2 + 4 = 6$. Last, $u$ and $v$ have degree 4, so $uv$ is added. The closure is $K_6$.
3. For $2, 2, 4, 4, 4, 4$: $d_1 = 2 > 1$, and $d_2 = 2 \le 2$ with $d_4 = 4 \ge 4$. It passes. For eight 3s: $d_3 = 3 \le 3$ but $d_5 = 3 < 5$. It fails. The cube $Q_3$ has these degrees and is Hamiltonian; two disjoint copies of $K_4$ have them and are not.
:::

::: answer chk:ham-chvatal-erdos
1. For $C_n$: $\kappa = 2$ and $\alpha = \lfloor n/2 \rfloor$, so the theorem applies for $n \le 5$. For $W_n$: $\kappa = 3$, and $\alpha = \lfloor n/2 \rfloor$ for $n \ge 4$, while $W_3 = K_4$ has $\alpha = 1$. The theorem applies for $n \le 7$. For $Q_3$: $\kappa = 3$ and $\alpha = 4$, so it does not apply, though $Q_3$ is Hamiltonian.
2. Each $u_i^+$ lies on $C$, and $x$ does not.
3. @cor:ham-path-chvatal-erdos, since $\kappa = 3 \ge \alpha - 1 = 3$.
:::

::: answer chk:ham-toughness
1. The removal of $s$ vertices from $C_n$ leaves at most $s$ components, and two vertices that are not adjacent leave two. So $t(C_n) = 1$. The removal of $s$ vertices from $P_n$ leaves at most $s + 1$ components, so the ratio is at least $s/(s + 1) \ge 1/2$. One inner vertex gives $1/2$, so $t(P_n) = 1/2$.
2. Let $v$ have degree $\delta = \delta(G)$. If $\delta = n - 1$, every vertex has degree $n - 1$ and $G$ is complete. So $v$ has a vertex that is not a neighbour, and $G - N(v)$ has the component $\{v\}$ and at least one more. This gives $t(G) \le \delta/2$.
3. For example $f, s, d, e, t, c, a, b$.
:::

::: answer chk:ham-obstructions
1. The grid is bipartite. Color $(i, j)$ by the parity of $i + j$. The sides have 5 vertices (the corners and the center) and 4 vertices. By @prop:ham-bipartite-count the grid is not Hamiltonian.
2. The spokes are all the edges between the outer and the inner vertices, and a cycle crosses between two sets an even number of times. One and five are odd.
3. Inside the cycle, $\sum (k - 2) f'_k = 2 f'_4 = n - 2 = 6$. So three faces lie inside and three outside.
:::

::: answer chk:ham-algorithms
1. There are $2^{19}$ sets that contain $0$ and 20 choices of $v$, so about $10^7$ values. This is much less than $19! \approx 1.2 \cdot 10^{17}$.
2. The end $6$ is adjacent to $3$, so the new path is $1, 2, 3, 6, 5, 4$, with the new end $4$.
3. A rotation at the vertex before $v$ reverses a part with one vertex. The path does not change.
:::

## Exercises

::: solution exr:ham-small
The star $K_{1,3}$ is not traceable: the removal of the center leaves three components, more than $1 + 1$ (@thm:ham-tough-necessary). The graph $K_{2,3}$ is traceable, by the path $y_1 x_1 y_2 x_2 y_3$, but not Hamiltonian, since its sides differ in size. The wheel $W_n$ is Hamiltonian: with the hub $h$ and the rim $v_1 \dots v_n$, take $h, v_1, \dots, v_n, h$. The cube is Hamiltonian, by the Gray code $000, 001, 011, 010, 110, 111, 101, 100$. The prism is Hamiltonian, by the cycle of @fig:ham-grinberg. Every Hamiltonian graph is traceable.
:::

::: solution exr:ham-closure-small
1. `Closure` returns a graph with $\binom{7}{2} = 21$ edges. `Chvatal` returns false, since the degrees $2, 3, 3, 3, 3, 4, 4$ fail at $i = 3$.
2. `HeldKarp` returns a Hamiltonian cycle for the first graph, as @cor:ham-dirac-again predicts, and nil for the Petersen graph, as @thm:ham-petersen predicts.
3. `Toughness` returns a fraction equal to 1 for $C_8$ and to $3/5$ for $K_{3,5}$.
:::

::: solution exr:ham-tough-kmn
Let $X$ and $Y$ be the sides, with $\lvert X \rvert = m$. Removing $X$ leaves $n$ isolated vertices, so $t \le m/n$. Let $S$ be a set with $c(G - S) \ge 2$. If both sides keep a vertex, then $G - S$ is a complete bipartite graph and connected. So $S$ contains a whole side. If $X \subseteq S$ and $a = \lvert S \cap Y \rvert$, then the ratio is $(m + a)/(n - a) \ge m/n$. If $Y \subseteq S$ and $b = \lvert S \cap X \rvert$, then the ratio is $(n + b)/(m - b) \ge n/m \ge m/n$. So $t(K_{m,n}) = m/n$, and $K_{m,n}$ is 1-tough exactly when $m = n$.
:::

::: solution exr:ham-ore-edges
Let $u$ and $v$ be two vertices that are not adjacent. The graph $G - u - v$ has at most $\binom{n-2}{2}$ edges, and the other edges of $G$ meet $u$ or $v$, but not both. So
$$ \binom{n-1}{2} + 2 \le e(G) \le \binom{n-2}{2} + \deg(u) + \deg(v) = \binom{n-1}{2} - (n - 2) + \deg(u) + \deg(v) . $$
This gives $\deg(u) + \deg(v) \ge n$, and @thm:ham-ore applies. The graph $K_{n-1}$ with one more vertex adjacent to one of its vertices has $\binom{n-1}{2} + 1$ edges. It has a vertex of degree 1, so it is not Hamiltonian.
:::

::: solution exr:ham-kmn
If $K_{m,n}$ is Hamiltonian, then $m = n$ by @prop:ham-bipartite-count, and $n \ge 2$, since a cycle has at least 3 vertices. If it is traceable, then $\lvert m - n \rvert \le 1$. Conversely, let $X = \{x_1, \dots, x_m\}$ and $Y = \{y_1, \dots, y_n\}$. For $m = n \ge 2$, the cycle $x_1 y_1 x_2 y_2 \dots x_n y_n x_1$ is Hamiltonian. For $n = m + 1$, the path $y_1 x_1 y_2 x_2 \dots x_m y_{m+1}$ is Hamiltonian. For $m = n$, remove an edge from the cycle, or take the edge $x_1 y_1$ when $m = n = 1$.
:::

::: solution exr:ham-petersen-path
The path $u_0 u_1 u_2 u_3 u_4 v_4 v_1 v_3 v_0 v_2$ works: $v_4 v_1$, $v_1 v_3$, $v_3 v_0$ and $v_0 v_2$ join inner vertices whose indices differ by 2. If a Hamiltonian path had adjacent ends, then the edge between them would close it to a Hamiltonian cycle, against @thm:ham-petersen.
:::

::: solution exr:ham-herschel
1. Removing the side with 5 vertices leaves 6 isolated vertices, so $t(G) \le 5/6$.
2. A path alternates between the sides. A path through 11 vertices that starts on the side with 5 vertices uses at most 5 vertices of the other side. So it starts, and by the same argument ends, on the side with 6 vertices.
3. No. The corollary needs $\kappa \ge \alpha - 1 = 5$, and $\kappa = 3$. The graph is traceable all the same.
:::

::: solution exr:ham-degree-sequences
The second sequence passes, and the others fail: $2, 2, 2, 2, 2$ at $i = 2$, since $d_3 = 2 < 3$; $1, 3, 3, 3, 4, 4$ at $i = 1$, since $d_5 = 4 < 5$; and $2, 2, 3, 4, 4, 5, 5, 5$ at $i = 2$, since $d_6 = 5 < 6$. For the second, take a 5-cycle $v_1 \dots v_5$ and a vertex $h$ adjacent to $v_1, \dots, v_4$. The cycle $v_5 v_1 h v_2 v_3 v_4 v_5$ is Hamiltonian. The first sequence belongs to $C_5$, which is Hamiltonian. So the failure of Chvátal's condition tells nothing: the condition is sufficient, not necessary.
:::

::: solution exr:ham-closure-traceable
Let $G' = G \vee K_1$, with $n + 1 \ge 3$ vertices. In $G'$, the degrees of $u$ and $v$ are one larger, so their sum is at least $n + 1$. By @thm:ham-closure, $G'$ is Hamiltonian if and only if $G' + uv$ is. Since $G' + uv = (G + uv) \vee K_1$, @prop:ham-traceable gives the claim. Under the condition of the last sentence, all missing edges can be added, so $G$ is traceable if and only if $K_n$ is, and $K_n$ is traceable.
:::

::: solution exr:ham-posa
We check Chvátal's condition. Let $1 \le i < n/2$ with $d_i \le i$. Then at least $i$ vertices have degree at most $i$. By the first condition this is impossible for $i < (n - 1)/2$. So $i = (n - 1)/2$, and $n$ is odd. By the second condition, at most $i$ vertices have degree at most $i$, so $d_{i+1} \ge i + 1$. Since $n - i = i + 1$, this is $d_{n-i} \ge n - i$. @thm:ham-chvatal-degree finishes the proof.
:::

::: solution exr:ham-grinberg-mod3
The values of $k - 2$ are 3, 6 and 7. Suppose that $G$ has a Hamiltonian cycle, and put the face of length 9 on one side. Then
$$ \sum_k (k - 2)(f'_k - f''_k) = 3 (f'_5 - f''_5) + 6 (f'_8 - f''_8) \pm 7 \equiv \pm 7 \equiv \pm 1 \pmod 3 . $$
This is not 0, against @thm:ham-grinberg.
:::

::: solution exr:ham-petersen-minus
1. The cycle $u_1 u_2 u_3 u_4 v_4 v_2 v_0 v_3 v_1 u_1$ passes through all vertices except $u_0$. An automorphism carries it to a Hamiltonian cycle of $G - v$ for each $v$. With @thm:ham-petersen, the Petersen graph is hypohamiltonian.
2. Let $G$ be hypohamiltonian. It is not complete, since $K_n$ is Hamiltonian. For a vertex $a$, the graph $G - a$ has a Hamiltonian cycle on $n - 1 \ge 3$ vertices, so it is 2-connected. Hence $G - a - b$ is connected for every two vertices $a, b$, and $G - a$ is connected. So no set of at most two vertices separates $G$, and $\kappa(G) \ge 3$.
:::

::: solution exr:ham-line-graph
Let $T = e_1 e_2 \dots e_k$, where $e_i$ and $e_{i+1}$ share the vertex $x_i$, with indices modulo $k$. A closed trail of a simple graph has $k \ge 3$. Each edge $f$ that is not on $T$ has an end on $T$, and this end is some $x_i$. Put $f$ into a set $F_i$ for one such $i$. List the edges in the order $e_1, F_1, e_2, F_2, \dots, e_k, F_k$. Two edges that come next to each other in the list both contain the vertex $x_i$, for the right $i$, and so do $F_k$ and $e_1$. So the list is a Hamiltonian cycle of $L(G)$. Harary and Nash-Williams proved this criterion, with a converse.
:::

::: solution exr:ham-tough-bounds
Let $S$ be a set with $c(G - S) \ge 2$. Then $S$ separates $G$, so $\lvert S \rvert \ge \kappa(G)$. One vertex from each component of $G - S$ gives an independent set, so $c(G - S) \le \alpha(G)$. Hence $\lvert S \rvert / c(G - S) \ge \kappa/\alpha$. A separating set of size $\kappa$ leaves at least two components, so $t \le \kappa/2$. For the Petersen graph, $3/4 \le 4/3 \le 3/2$, and neither bound is attained.
:::

::: solution exr:ham-bondy-paper
If $G$ is Hamiltonian-connected, so is $G + uv$. Conversely, let $x \ne y$, and let $G'$ be $G$ with a new vertex $z$ adjacent to $x$ and $y$. A Hamiltonian cycle of $G'$ uses both edges at $z$, so $G'$ is Hamiltonian if and only if $G$ has a Hamiltonian path from $x$ to $y$. The same holds for $G' + uv = (G + uv) + z$. The graph $G'$ has $n + 1$ vertices, and $\deg_{G'}(u) + \deg_{G'}(v) \ge n + 1$. By @thm:ham-closure, $G'$ is Hamiltonian if and only if $G' + uv$ is. So a Hamiltonian $x$, $y$ path of $G + uv$ gives one of $G$.
:::

::: solution exr:ham-chvatal-erdos-paper
If $G$ is complete, it is Hamiltonian-connected. Otherwise $\alpha \ge 2$ and $k = \kappa(G) \ge 3$. Let $x \ne y$, let $P$ be a longest path from $x$ to $y$, and suppose that a vertex $w$ is not on $P$. Order $P$ from $x$ to $y$, and let $u^+$ be the vertex after $u$.

If $P$ has fewer than $k$ vertices, the fan lemma (@lem:kcon-fan) gives paths from $w$ to all vertices of $P$, and two of their ends are consecutive on $P$. Otherwise it gives $k$ paths $P_1, \dots, P_k$ from $w$ to $P$, with ends $u_1, \dots, u_k$ in order along $P$. The vertices $u_1^+, \dots, u_{k-1}^+$ exist and are distinct. As in the proof of @thm:ham-chvatal-erdos, each of the following gives a longer path from $x$ to $y$:

1. Some $u_i^+$ is an end $u_j$: go from $u_i$ along $P_i$ to $w$ and along $P_j$ to $u_j$.
2. Some $u_i^+$ is adjacent to $w$: go from $u_i$ along $P_i$ to $w$ and then to $u_i^+$.
3. Some $u_i^+$ and $u_j^+$ with $i < j$ are adjacent. Go from $x$ along $P$ to $u_i$, along $P_i$ and $P_j$ to $u_j$, back along $P$ to $u_i^+$, along the edge to $u_j^+$, and along $P$ to $y$.

So $\{w, u_1^+, \dots, u_{k-1}^+\}$ is an independent set with $k \ge \alpha + 1$ vertices, a contradiction. Hence $P$ is a Hamiltonian path.
:::

::: solution exr:ham-posa-lemma
Every path in the process has the vertex set of $P$, so it is a longest path, and all neighbours of its end lie on it. A rotation at $x_i$ removes the edge between $x_i$ and the next vertex, and this next vertex becomes an end, so it lies in $R$. Hence an edge of $P$ with no end in $R$ stays on every path of the process.

Let $u \in N(R)$, and suppose that $u \notin R^- \cup R^+$. Then the neighbours of $u$ on $P$ are not in $R$, and $u \notin R$, so the edges of $P$ at $u$ lie on every path of the process. Let $v \in R$ be a neighbour of $u$, and let $Q$ be a path of the process with the end $v$. The edges of $Q$ at $u$ go to its neighbours on $P$, which differ from $v$. So $u$ is not the vertex before $v$ on $Q$, and we can rotate $Q$ at $u$. The new end is the vertex after $u$ on $Q$, a neighbour of $u$ on $P$. It lies in $R$, a contradiction.

So $N(R) \subseteq R^- \cup R^+$. Each vertex of $R$ has at most one vertex before it and one after it, and $x_k \in R$ has none after it. So $\lvert R^- \cup R^+ \rvert \le \lvert R \rvert + \lvert R \rvert - 1$.
:::
