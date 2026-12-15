---
title: Solutions
---

## Check yourself

::: answer chk:graph-models
1. It is the number of roads that leave the town, its degree.
2. The parity argument does not forbid it. Only two pieces, with 3 and 5 bridges, have an odd number, so such a walk must start at one of them and end at the other. By the converse that Hierholzer proved, the walk exists when one can get from each piece to each other piece over the bridges.
3. An edge records only that some student takes both exams, which forbids the same time slot. One student or many give the same rule, so one edge is enough.
:::

::: answer chk:graph-simple
1. $N(1) = \{2, 3\}$, $N(2) = \{1, 3\}$, $N(3) = \{1, 2, 4\}$, $N(4) = \{3, 5\}$, $N(5) = \{4\}$, with the sizes $2, 2, 3, 2, 1$.
2. The vertices $b$ and $c$ have degree 3, and $a$ and $d$ have degree 2. The degree sequence is $(3, 3, 2, 2)$, with $\delta(G) = 2$ and $\Delta(G) = 3$.
3. No. It is symmetric, since $uv$ and $vu$ are the same edge. It is not reflexive, since no vertex is its own neighbour, and it is not transitive in general: in $P_3$ the ends are neighbours of the middle vertex but not of each other.
:::

::: answer chk:graph-handshake
1. The sum of the degrees is $16$, so there are $8$ edges.
2. No. Five vertices of odd degree would be an odd number of odd vertices, against @thm:odd-degree-even.
3. $(3, 3, 3, 3)$: remove 3 to get $(2, 2, 2)$, then remove 2 to get $(1, 1)$, then $(0)$. It is graphic, and the graph is $K_4$. $(3, 3, 1, 1)$: remove 3 to get $(2, 0, 0)$, then remove 2: the next two entries are 0 and become $-1$. It is not graphic.
:::

::: answer chk:graph-special
1. $K_{10}$ has $\binom{10}{2} = 45$ edges, $C_{10}$ has 10, $P_{10}$ has 9 and $K_{4,6}$ has $24$.
2. $K_3$ is not bipartite: two of its three vertices would lie on one side, and they are adjacent. $K_{1,5}$ is bipartite by definition. $Q_1$ is $K_2$, which is bipartite.
3. The neighbours of $\{1, 2\}$ are the 2-subsets of $\{3, 4, 5\}$: $\{3, 4\}$, $\{3, 5\}$, $\{4, 5\}$. A common neighbour of $\{1, 2\}$ and $\{1, 3\}$ avoids $1, 2, 3$, so it is $\{4, 5\}$ only.
:::

::: answer chk:graph-subgraphs
1. $G[\{3, 4, 5\}]$ has the edges $34$, $35$, $45$: it is a triangle. $G - 3$ has the vertices $1, 2, 4, 5$ and the edges $12$, $14$, $45$.
2. $C_6$ has 6 edges and $\binom{6}{2} = 15$ pairs, so its complement has $9$ edges. Each vertex has degree $5 - 2 = 3$, so the degree sequence is $(3, 3, 3, 3, 3, 3)$.
3. Yes: a bipartition of $G$ restricted to $S$ is a bipartition of $G[S]$, since $G[S]$ has no new edges. The same argument works for every subgraph.
:::

::: answer chk:graph-isomorphism
1. No. $K_{1,3}$ has a vertex of degree 3, and $P_4$ has none.
2. There are $\binom{6}{2} = 15$ such graphs. Two edges either share an end, a path $P_3$ and an isolated vertex, or they do not, two disjoint edges. So there are 2 classes, with 12 and 3 labelled graphs.
3. Let $P_4$ have the edges $12$, $23$, $34$. Its complement has the edges $13$, $14$, $24$, which form the path $3, 1, 4, 2$. The map $1 \mapsto 3$, $2 \mapsto 1$, $3 \mapsto 4$, $4 \mapsto 2$ sends $12, 23, 34$ to $31, 14, 42$, so it is an isomorphism from $P_4$ to $\overline{P_4}$.
:::

::: answer chk:graph-adjacency
1. The lists are $1\colon 2, 4$; $2\colon 1, 3$; $3\colon 2, 4$; $4\colon 1, 3$. The table has the rows $0101$, $1010$, $0101$, $1010$.
2. The lists hold $2 \cdot 3000 = 6000$ entries together, plus 1000 list heads. The table has $10^6$ cells.
3. Add all the entries and divide by 2, since each edge gives two 1s.
:::

## Exercises

::: solution exr:graph-degrees
1. $\deg a = 2$, $\deg b = 3$, $\deg c = 3$, $\deg d = 3$, $\deg e = 2$, $\deg f = 1$. The degree sequence is $(3, 3, 3, 2, 2, 1)$, with $\delta(G) = 1$ and $\Delta(G) = 3$.
2. The sum is $14 = 2 \cdot 7$, and there are 7 edges.
3. The odd vertices are $b$, $c$, $d$, $f$: four of them, an even number.
:::

::: solution exr:graph-complement-count
1. The degrees add up to $22$, so $G$ has $11$ edges, and $\overline{G}$ has $\binom{8}{2} - 11 = 28 - 11 = 17$.
2. By @eq:graph-complement-counts, each degree $d$ becomes $7 - d$. The degree sequence of $\overline{G}$ is $(6, 5, 5, 4, 4, 4, 3, 3)$.
3. No. Isomorphic graphs have the same number of edges, and $11 \ne 17$.
:::

::: solution exr:graph-special-counts
$K_n$: $n$ vertices, $\binom{n}{2}$ edges, each degree $n - 1$. $P_n$: $n$ vertices, $n - 1$ edges, the two ends of degree 1 and the others of degree 2 (for $n \ge 2$). $C_n$: $n$ vertices, $n$ edges, each degree 2. $K_{p,q}$: $p + q$ vertices, $pq$ edges, degree $q$ on the side with $p$ vertices and $p$ on the other side. $Q_d$: $2^d$ vertices, each of degree $d$, so $d \, 2^{d-1}$ edges by @thm:handshake. The Petersen graph: 10 vertices, 15 edges, each degree 3. The regular ones are $K_n$, $C_n$, $Q_d$, the Petersen graph, $K_{p,q}$ when $p = q$, and $P_n$ only for $n \le 2$.
:::

::: solution exr:graph-iso-small
1. No: $C_4$ is 2-regular and $K_{1,3}$ has a vertex of degree 3.
2. Yes. Let $C_4$ be $1, 2, 3, 4$. Its edges are the four pairs of an element of $\{1, 3\}$ and an element of $\{2, 4\}$, so $C_4$ is $K_{2,2}$ with the sides $\{1, 3\}$ and $\{2, 4\}$.
3. No. Both are 2-regular with 6 vertices and 6 edges, but $C_6$ has no triangle and the other graph has two.
4. Yes. Both have 4 vertices and 5 edges, so both are $K_4$ with one edge removed. Let the first miss the edge $uv$ and the second the edge $xy$. Any bijection that sends $u$ and $v$ to $x$ and $y$ maps the missing pair to the missing pair, so it maps the five edges onto the five edges and is an isomorphism.
:::

::: solution exr:graph-adjacency-matrix
1. The lists are $1\colon 2, 3, 4$; $2\colon 1$; $3\colon 1$; $4\colon 1$. The table has the rows $0111$, $1000$, $1000$, $1000$.
2. The rows give the edges $12$, $15$, $23$, $34$, $45$. This is the cycle $1, 2, 3, 4, 5$, the graph $C_5$.
:::

::: solution exr:graph-no-3331
1. A graph with 4 vertices has degrees at most 3. The three vertices of degree 3 are adjacent to all others, so each other vertex has degree at least 3. The fourth vertex has degree 1, a contradiction.
2. The two vertices of degree 5 are adjacent to all 5 others, so every other vertex has degree at least 2. But one vertex has degree 1.
3. Yes. Take a double edge $ab$ and the edges $ac$, $bc$, $cd$. Then $a$, $b$ and $c$ have degree 3 and $d$ has degree 1.
:::

::: solution exr:graph-labelled-count
1. A graph with $m$ edges on $\{1, \dots, n\}$ is a subset of size $m$ of the $\binom{n}{2}$ pairs. So there are $\binom{\binom{n}{2}}{m}$ of them.
2. Sum over $m$: $\sum_{m} \binom{N}{m} = 2^N$ with $N = \binom{n}{2}$, by the binomial theorem with $x = y = 1$.
3. $\binom{10}{5} = 252$. A cycle on $\{1, \dots, 5\}$ is a cyclic order of the 5 vertices with no start and no direction. There are $5!/(5 \cdot 2) = 12$ of them.
:::

::: solution exr:graph-same-degree
1. Each degree lies in $\{0, 1, \dots, n - 1\}$, a set of $n$ values. A vertex of degree $n - 1$ is adjacent to all others, so then no vertex has degree 0. So the $n$ degrees take at most $n - 1$ values, and by the pigeonhole principle two of them are equal.
2. Let $G_2 = K_2$. Given $G_n$ with no isolated vertex and exactly one pair of equal degrees, let $G_{n+1}$ be $\overline{G_n}$ with one new vertex adjacent to all others. An old vertex $v$ gets the degree $(n - 1 - \deg v) + 1 = n - \deg v$, which lies in $\{1, \dots, n - 1\}$. These values have exactly one pair of equal ones, as the degrees of $G_n$ do. The new vertex has degree $n$, which no other vertex has, and $G_{n+1}$ has no isolated vertex. This gives $P_3$ for $n = 3$ and the triangle $\{1,2,3\}$ with a tail for $n = 4$.
:::

::: solution exr:graph-bipartite-edges
1. Let the sides have $p$ and $q = n - p$ vertices. Each edge joins the two sides, so $m \le pq$. Since $(p - q)^2 \ge 0$, we get $4pq \le (p + q)^2 = n^2$, so $m \le n^2 / 4$.
2. Equality needs $m = pq$ and $p = q$. So $n$ is even and the graph is $K_{n/2, n/2}$.
:::

::: solution exr:graph-regular-exists
If an $r$-regular graph on $n$ vertices exists, then $nr = 2m$ by @thm:handshake, so $nr$ is even. Conversely, place the vertices $0, \dots, n - 1$ around a circle. If $r = 2s$ is even, join each vertex $i$ to $i \pm 1, \dots, i \pm s$, with the numbers taken mod $n$. These are $2s$ different vertices, since $2s \le n - 1$, so each degree is $r$. If $r = 2s + 1$ is odd, then $n$ is even. Join each $i$ as before and also to $i + n/2$. Since $2s + 1 \le n - 1$, we have $s < n/2$, so the opposite vertex is new and each degree is $2s + 1$.
:::

::: solution exr:graph-petersen
1. There are $\binom{5}{2} = 10$ vertices. A 2-subset $\{a, b\}$ is disjoint from the 2-subsets of the other three elements, and there are $\binom{3}{2} = 3$ of them. So the graph is 3-regular and has $10 \cdot 3 / 2 = 15$ edges.
2. A triangle would be three pairwise disjoint 2-subsets of $\{1, \dots, 5\}$, which need 6 elements.
3. Two vertices that are different and not adjacent share one element, say $\{a, b\}$ and $\{a, c\}$. A common neighbour is disjoint from $\{a, b, c\}$, so it is the 2-subset of the other two elements, and it is unique. Suppose $u, v, w, x$ is a cycle $C_4$. The vertices $u$ and $w$ are not adjacent, since otherwise $u, v, w$ is a triangle. But $v$ and $x$ are two different common neighbours of $u$ and $w$, a contradiction.
:::

::: solution exr:graph-triangle-six
1. Take a vertex $v$. Each of the other 5 vertices is a neighbour of $v$ in $G$ or in $\overline{G}$, so in one of them, say $G$, the vertex $v$ has at least 3 neighbours $a, b, c$. If one of the pairs $ab$, $ac$, $bc$ is an edge of $G$, it forms a triangle of $G$ with $v$. If none is, then $a, b, c$ is a triangle of $\overline{G}$. The case of $\overline{G}$ is the same with the roles exchanged.
2. $C_5$. It has no triangle, and its complement is again a $C_5$ by @ex:graph-c5-self-complementary.
:::

::: solution exr:graph-self-complementary
1. $G$ and $\overline{G}$ have the same number $m$ of edges, and $2m = \binom{n}{2}$. So $m = n(n-1)/4$, and 4 divides $n(n - 1)$. One of $n$ and $n - 1$ is odd, so 4 divides the other one, and $n \equiv 0$ or $1 \pmod 4$.
2. $P_4$, by @chk:graph-isomorphism, and $C_5$, by @ex:graph-c5-self-complementary.
3. Take four sets $A$, $B$, $C$, $D$ of two vertices each. Join the two vertices of $B$ and the two of $C$. Join each vertex of $A$ to each of $B$, each of $B$ to each of $C$, and each of $C$ to each of $D$. This gives $1 + 1 + 4 + 4 + 4 = 14 = 28/2$ edges. In the complement, $A$ and $D$ are the sets with an inner edge, and the sets are joined in the order $C$, $A$, $D$, $B$. So the map that sends $A, B, C, D$ to $C, A, D, B$ in this order, pair by pair, is an isomorphism from $G$ to $\overline{G}$.
:::

::: solution exr:graph-hypercube
1. Two adjacent words differ in one position, so their numbers of 1s differ by 1 and have different parities. So each edge joins an even word to an odd word.
2. Let $x$ and $y$ differ in $k \ge 1$ positions. A common neighbour differs from $x$ in one position and from $y$ in one position, so $k \le 2$. If $k = 1$, then $x$ and $y$ lie on different sides of the bipartition, and a common neighbour would lie on both sides, so there is none. If $k = 2$, the common neighbours are the two words that agree with $x$ in one of the two positions and with $y$ in the other.
3. In a cycle $u, v, w, x$, the vertices $u$ and $w$ differ in two positions, and $v$ and $x$ are their two common neighbours. So each pair of words that differ in two positions gives exactly one $C_4$, and each $C_4$ arises from its two diagonals. There are $2^d \binom{d}{2} / 2$ such pairs, so $Q_d$ has $2^{d-2} \binom{d}{2}$ cycles $C_4$. For $Q_3$ this gives the 6 faces of the cube.
:::

::: solution exr:graph-unlabelled-four
1. With 0 edges: the empty graph. With 1 edge: one edge and two isolated vertices. With 2 edges: two disjoint edges, or a path $P_3$ and an isolated vertex. With 3 edges: the triangle and an isolated vertex, the star $K_{1,3}$, or the path $P_4$. With 4 edges: the cycle $C_4$, or a triangle with a tail. With 5 edges: $K_4$ minus an edge. With 6 edges: $K_4$. These are $1 + 1 + 2 + 3 + 2 + 1 + 1 = 11$ graphs.
2. The complement of a graph with $m$ edges has $6 - m$. The pairs are the empty graph and $K_4$, one edge and $K_4$ minus an edge, and two disjoint edges and $C_4$. Also $P_3$ with an isolated vertex pairs with the triangle with a tail, and the triangle with an isolated vertex with $K_{1,3}$. The path $P_4$ is its own complement, and it is the only self-complementary one.
3. The counts are 1; 6; 3 and 12; 4, 4 and 12; 3 and 12; 6; 1, in the order of part 1. Their sum is $1 + 6 + 15 + 20 + 15 + 6 + 1 = 64 = 2^6$.
:::

::: solution exr:graph-havel-hakimi-compute
1. The program lists the non-increasing lists of length $n$ with entries in $\{0, \dots, n - 1\}$ and calls `IsGraphic` on each. The counts of graphic lists for $n = 1, \dots, 9$ are $1, 2, 4, 11, 31, 102, 342, 1213, 4361$.
2. The numbers of candidates are $\binom{2n - 1}{n}$, that is $1, 3, 10, 35, 126, 462, 1716, 6435, 24310$. The candidates with an even sum number $1, 2, 6, 19, 66, 236, 868, 3235, 12190$. For $n = 9$ the share is $4361 / 12190 \approx 0.36$, and it falls as $n$ grows.
3. For $n = 4$ the 11 graphs of @exr:graph-unlabelled-four have the 11 different degree sequences $(0,0,0,0)$, $(1,1,0,0)$, $(1,1,1,1)$, $(2,1,1,0)$, $(2,2,2,0)$, $(3,1,1,1)$, $(2,2,1,1)$, $(2,2,2,2)$, $(3,2,2,1)$, $(3,3,2,2)$ and $(3,3,3,3)$.
:::

::: solution exr:graph-erdos-gallai
1. Let $S$ be the first $k$ vertices. The left side counts the ends of edges in $S$. An edge inside $S$ gives 2 ends, and there are at most $\binom{k}{2}$ of them, which gives at most $k(k - 1)$. A vertex $i > k$ has at most $\min(d_i, k)$ edges into $S$.
2. For $(3, 3, 3, 3)$ the four inequalities read $3 \le 3$, $6 \le 6$, $9 \le 9$ and $12 \le 12$. For $(4, 4, 4, 1, 1)$ at $k = 2$ the left side is $8$ and the right side is $2 + 2 + 1 + 1 = 6$, so the condition fails at $k = 2$.
3. Write $L(k)$ and $R(k)$ for the two sides. We use induction on $\sum d_i$. Entries 0 at the end change no inequality for a smaller $k$, so we remove them and add isolated vertices at the end. If no entry is left, the empty graph works. So let $d_n \ge 1$. The inequality for $k = 1$ gives $d_1 \le n - 1$, so $n \ge 2$.

Let $t$ be the largest index with $t \le n - 1$ and $d_t = d_1$. Let $d'$ be $d$ with $d_t$ and $d_n$ lowered by 1. Then $d'_1 \ge \dots \ge d'_n$ still holds, and $d'$ has an even sum. We show that $d'$ satisfies the condition. Note that $\min(d - 1, k) = \min(d, k) - 1$ if $d \le k$, and $\min(d - 1, k) = \min(d, k)$ if $d > k$.

If $k \ge t$, then $L'(k) \le L(k) - 1$ and $R'(k) \ge R(k) - 1$, since only the entry $n$ can change the sum. If $k = n$, then $L'(n) = L(n) - 2$ and $R'(n) = R(n)$.

If $k < t$, then $L'(k) = L(k) = k d_1$. If $d_1 \le k - 1$, then $L'(k) \le k(k - 1)$, and the sum in $R'(k)$ is not negative. If $d_1 = k$, all entries are at most $k$, and $R'(k) = k(k - 1) + \sum_{i > k} d_i - 2$. We need $\sum_{i > k} d_i \ge k + 2$. If $t \ge k + 2$, then $d_{k+1} = d_{k+2} = k$ and $d_n \ge 1$ give $2k + 1$. If $t = k + 1$, then $d_{k+1} = k$, and the entries after $t$ give at least 2: there are two of them, or there is one, $d_n$, and it is even because the sum $(k + 1)k + d_n$ is even.

If $k < t$ and $d_1 > k$, the entry $t$ keeps $\min(d_t - 1, k) = k$, and $R'(k) \ge R(k) - 1$. A failure needs $L(k) = R(k)$, that is $k(d_1 - t + 1) = \sum_{i > t} \min(d_i, k)$. The inequality for $k + 1 \le t$ gives $(k + 1)(d_1 - t + 1) \le \sum_{i > t} \min(d_i, k + 1)$. Let $m$ be the number of $i > t$ with $d_i \ge k + 1$. Subtracting gives $d_1 - t + 1 \le m$. Those $m$ entries give $k m$ to the sum, so $m = d_1 - t + 1$, and the other entries $i > t$ give 0. But a failure also needs $d_n \le k$, and then $d_n$ gives $d_n \ge 1$ to the sum, a contradiction.

By induction a graph $G'$ on $v_1, \dots, v_n$ has the degrees $d'$. If $v_t v_n$ is not an edge, add it. If it is an edge, $\deg v_t = d_t - 1 \le n - 2$, so some $v_r \ne v_t$ is not adjacent to $v_t$, and $r \ne n$. Then $\deg v_r = d_r \ge d_n > \deg v_n$, and $v_t$ is a neighbour of $v_n$ but not of $v_r$. So $v_r$ has at least two neighbours that are not neighbours of $v_n$, and one of them, $w$, is not $v_n$. Remove $v_r w$ and add $v_r v_t$ and $w v_n$. The degrees of $v_r$ and $w$ stay the same, and those of $v_t$ and $v_n$ go up by 1.
:::
