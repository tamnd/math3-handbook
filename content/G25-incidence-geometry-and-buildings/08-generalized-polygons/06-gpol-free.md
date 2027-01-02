---
title: Free polygons
---

The finite generalized polygons are rare. @sec:gpol-known states the theorem of Feit and Higman: a finite generalized $n$-gon with $n \ge 3$ has $n = 3$, $4$, $6$ or $8$. In this section we show that nothing of this kind holds for infinite polygons. For each $n \ge 3$ we build a generalized $n$-gon with countably many points. The construction is the same idea as the free completion of @def:plax-free-completion: start with a small graph, and add what the axioms ask for, and nothing more.

## The construction

In this section a graph has no loops and no multiple edges. We write $d_i$ for the distance in a graph $\Gamma_i$, and $d$ for the distance in $\Gamma$. Let $n \ge 3$.

::: definition def:gpol-free (Free generalized polygon) {lean="none: the tie waits for Math3/G25/Ch08GeneralizedPolygons.lean"}
The stages $\Gamma_0 \subseteq \Gamma_1 \subseteq \Gamma_2 \subseteq \cdots$ are graphs with black and white vertices, defined as follows.

- The stage $\Gamma_0$ is a cycle $c_0, c_1, \dots, c_{2n + 1}$ of length $2n + 2$. The vertex $c_j$ is black if $j$ is even and white if $j$ is odd.
- For $i \ge 0$, the stage $\Gamma_{i + 1}$ is $\Gamma_i$ with one new path for each pair $\{x, y\}$ of vertices with $d_i(x, y) = n + 1$. This path $x = p_0, p_1, \dots, p_{n - 1} = y$ has length $n - 1$, and its $n - 2$ inner vertices $p_1, \dots, p_{n - 2}$ are new. The vertex $p_k$ has the colour of $x$ if $k$ is even, and the other colour if $k$ is odd.

Let $\Gamma$ be the union of all stages. The **free generalized polygon** $\mathcal{F}_n$ is the point-line geometry whose points are the black vertices of $\Gamma$ and whose lines are the white vertices. A point lies on a line if the two vertices are adjacent in $\Gamma$.
:::

The new paths of one stage have no common inner vertex. A new path leaves the old vertices and the old edges as they are, so each stage is a subgraph of the next one. Each edge of a new path has a new end, since $n - 2 \ge 1$. So no new edge joins two old vertices, and no multiple edge appears. The inner vertices of a new path have exactly two neighbours in the stage where they appear. A new path of length $n - 1$ between two vertices at distance $n + 1$ closes a cycle of length $(n - 1) + (n + 1) = 2n$, which is the length of an apartment. So each stage makes some distances shorter, and it adds no short cycle.

@fig:gpol-free shows the stage $\Gamma_1$ for $n = 5$.

::: figure fig:gpol-free {fig=g25-gpol-free width=0.62}
The stage $\Gamma_1$ of the free pentagon. The outer cycle is $\Gamma_0$, of length $12$. Each of the six new paths has length $4$ and joins two opposite vertices of the cycle. The black vertices are the points and the white vertices are the lines. The thick edges form one new cycle of length $10$: the new path from $c_0$ to $c_6$ and the half $c_6, c_5, \dots, c_0$ of the outer cycle.
:::

## The free polygon is a polygon

The plan:

1. Show that each stage is finite and connected, that each edge joins two colours, and that no stage has a cycle shorter than $2n$.
2. Show that one stage makes each distance greater than $n$ shorter by at least $2$.
3. Show that each stage after $\Gamma_0$ has two vertices at distance $n + 1$, so the construction never stops.
4. Pass to the union. It has girth $2n$ and diameter $n$, and it contains the cycle $\Gamma_0$ of length $2n + 2$. So @prop:gpol-thick makes it thick.

::: lemma lem:gpol-free-stages (The stages) {lean="none: this library has not stated it yet"}
Let $n \ge 3$ and $i \ge 0$.

1. The graph $\Gamma_i$ is finite and connected, and each edge of it joins a black vertex and a white vertex.
2. The graph $\Gamma_i$ has no cycle of length less than $2n$. If $i \ge 1$, it has a cycle of length $2n$.
3. If $x$ and $y$ are vertices of $\Gamma_i$, then $d_{i + 1}(x, y) \le d_i(x, y)$. If $d_i(x, y) > n$, then $d_{i + 1}(x, y) \le d_i(x, y) - 2$.
4. There are two vertices $x$ and $y$ of $\Gamma_i$ with $d_i(x, y) = n + 1$. If $i \ge 1$, some vertex of $\Gamma_i$ has exactly two neighbours in $\Gamma_i$.
:::

::: proof
We prove parts 1 and 2 by induction on $i$. Then we prove parts 3 and 4.

Part 1. The cycle $\Gamma_0$ is finite and connected. Its edges join $c_j$ and $c_{j + 1}$, with the indices taken modulo $2n + 2$, and these two vertices have different colours because $2n + 2$ is even. Now let part 1 hold for $\Gamma_i$. It has finitely many pairs of vertices, so $\Gamma_{i + 1}$ has finitely many new vertices. Each new vertex lies on a path to an old vertex, so $\Gamma_{i + 1}$ is connected. In a graph whose edges join two colours, the colours alternate along each path. So a path of even length joins two vertices of one colour, and a path of odd length joins two vertices of different colours. Let $x = p_0, p_1, \dots, p_{n - 1} = y$ be a new path. The colours alternate along it up to $p_{n - 2}$, by the definition. Its last edge joins $p_{n - 2}$ and $y$. The vertex $p_{n - 2}$ has the colour of $x$ if and only if $n - 2$ is even, that is, if and only if $n$ is even. A shortest path from $x$ to $y$ in $\Gamma_i$ has length $n + 1$, so $y$ has the colour of $x$ if and only if $n + 1$ is even, that is, if and only if $n$ is odd. So $p_{n - 2}$ and $y$ have different colours, and each edge of $\Gamma_{i + 1}$ joins two colours.

Part 2. The only cycle in the graph $\Gamma_0$ is $\Gamma_0$ itself, of length $2n + 2$. Now let $\Gamma_i$ have no cycle of length less than $2n$, and let $C$ be a cycle in $\Gamma_{i + 1}$. If $C$ has no new vertex, then $C$ has no new edge, so $C$ is a cycle in $\Gamma_i$ and its length is at least $2n$. So let $C$ have a new vertex $p_k$ on the new path $P = p_0, \dots, p_{n - 1}$. The vertex $p_k$ has only the two neighbours $p_{k - 1}$ and $p_{k + 1}$ in $\Gamma_{i + 1}$, so these are its two neighbours on $C$. We repeat this argument for $p_{k - 1}$ and $p_{k + 1}$ while they are inner vertices. So $C$ contains all of $P$. Thus $C$ consists of $m \ge 1$ new paths $P^{(1)}, \dots, P^{(m)}$, in this order along $C$, and of $m$ paths $Q^{(1)}, \dots, Q^{(m)}$ in $\Gamma_i$. Here $Q^{(j)}$ goes from the end of $P^{(j)}$ to the start of $P^{(j + 1)}$, with $P^{(m + 1)} = P^{(1)}$, and it can have length $0$. The length of $C$ is $m(n - 1) + \sum_j |Q^{(j)}|$, where $|Q|$ is the length of $Q$.

- If $m \ge 3$, the length of $C$ is at least $3(n - 1) = 2n + (n - 3) \ge 2n$, since $n \ge 3$.
- If $m = 2$, let $P^{(1)}$ go from $x$ to $y$, and $P^{(2)}$ from $x'$ to $y'$. The pairs $\{x, y\}$ and $\{x', y'\}$ are different, since each pair has at most one new path. If $|Q^{(1)}| = |Q^{(2)}| = 0$, then $x' = y$ and $y' = x$, and the two pairs are equal. So $|Q^{(1)}| + |Q^{(2)}| \ge 1$. By part 1 the colours alternate along $C$, so the length $2(n - 1) + |Q^{(1)}| + |Q^{(2)}|$ of $C$ is even. So $|Q^{(1)}| + |Q^{(2)}| \ge 2$, and the length of $C$ is at least $2n$.
- If $m = 1$, let $P^{(1)}$ go from $x$ to $y$. Then $Q^{(1)}$ is a path in $\Gamma_i$ from $y$ to $x$, so $|Q^{(1)}| \ge d_i(x, y) = n + 1$. The length of $C$ is at least $(n - 1) + (n + 1) = 2n$.

So $\Gamma_{i + 1}$ has no cycle of length less than $2n$. For the second claim, $c_0, c_1, \dots, c_{n + 1}$ is a path without return of length $n + 1$ in $\Gamma_0$, and $c_0, c_{2n + 1}, c_{2n}, \dots, c_{n + 1}$ is the other path of this kind, also of length $n + 1$. Any path from $c_0$ to $c_{n + 1}$ in the cycle $\Gamma_0$ has length at least $n + 1$, so $d_0(c_0, c_{n + 1}) = n + 1$. So $\Gamma_1$ has a new path of length $n - 1$ from $c_0$ to $c_{n + 1}$. With $c_{n + 1}, c_n, \dots, c_0$ it forms a closed path of length $2n$. Its vertices are all different, since the inner vertices of the new path are new. So it is a cycle of length $2n$ in $\Gamma_1$, and hence in each $\Gamma_i$ with $i \ge 1$.

Part 3. Each path in $\Gamma_i$ is a path in $\Gamma_{i + 1}$, so $d_{i + 1}(x, y) \le d_i(x, y)$. Let $d_i(x, y) = l > n$, and let $x = v_0, v_1, \dots, v_l = y$ be a path of length $l$ in $\Gamma_i$. A part of a shortest path is a shortest path, so $d_i(v_0, v_{n + 1}) = n + 1$. So $\Gamma_{i + 1}$ has a new path of length $n - 1$ from $v_0$ to $v_{n + 1}$. This path, followed by $v_{n + 1}, \dots, v_l$, goes from $x$ to $y$ and has length $(n - 1) + (l - n - 1) = l - 2$.

Part 4. We use induction on $i$. For $i = 0$ we have $d_0(c_0, c_{n + 1}) = n + 1$ by the proof of part 2. Now let $i \ge 1$, and let $\Gamma_{i - 1}$ have two vertices at distance $n + 1$. Then $\Gamma_i$ has a new path between them, and its inner vertices are new. Each of them has exactly two neighbours in $\Gamma_i$. Let $w$ be one of them. This is the second claim. It remains to find two vertices of $\Gamma_i$ at distance $n + 1$.

Suppose that no two vertices of $\Gamma_i$ have distance $n + 1$. Then no two vertices have a distance $l > n$: otherwise the vertices $v_0$ and $v_{n + 1}$ of a shortest path, as in part 3, have distance $n + 1$. So the diameter of $\Gamma_i$ is at most $n$. By parts 1 and 2, $\Gamma_i$ is the incidence graph of a point-line geometry, with the black vertices as points, and it is connected with girth $2n$. Take a cycle $C$ of length $2n$ in $\Gamma_i$. Half of $C$ is a path without return of length $n$. By part 3 of @lem:gpol-paths, its two ends have distance $n$. So the diameter is $n$, and the geometry is a weak generalized $n$-gon. It contains the cycle $\Gamma_0$ of length $2n + 2$, so it is thick by @prop:gpol-thick. But $w$ has only two neighbours. This is a contradiction. So $\Gamma_i$ has two vertices at distance $n + 1$.
:::

::: theorem thm:gpol-free (Free polygons) {lean="none: this library has not stated it yet"}
For each $n \ge 3$ the geometry $\mathcal{F}_n$ is a generalized $n$-gon. It has infinitely many points and infinitely many lines, and its set of points and its set of lines are countable.
:::

::: proof
Each edge of $\Gamma$ is an edge of some stage, so by part 1 of @lem:gpol-free-stages it joins a black vertex and a white vertex. So $\Gamma$ is the incidence graph of $\mathcal{F}_n$.

The graph $\Gamma$ is connected. Indeed, two vertices lie in some common stage $\Gamma_i$, and $\Gamma_i$ is connected.

The girth of $\Gamma$ is $2n$. A cycle in $\Gamma$ has finitely many vertices and edges, so it lies in some stage. Its length is at least $2n$ by part 2 of the lemma. The stage $\Gamma_1$ has a cycle of length $2n$, and this is a cycle in $\Gamma$.

The diameter of $\Gamma$ is $n$. Let $x$ and $y$ be two vertices, and let $\Gamma_i$ be a stage that contains both. By part 3 of the lemma, the numbers $d_i(x, y), d_{i + 1}(x, y), \dots$ do not increase, and each number greater than $n$ is followed by a number that is smaller by at least $2$. So $d_j(x, y) \le n$ for some $j \ge i$. A path in $\Gamma_j$ is a path in $\Gamma$, so $d(x, y) \le d_j(x, y) \le n$. Thus the diameter is at most $n$. Now $\Gamma$ has no cycle shorter than $2n$, and it has a cycle $C$ of length $2n$. Half of $C$ is a path without return of length $n$, so its ends have distance $n$ by part 3 of @lem:gpol-paths. Thus the diameter is $n$, and $\mathcal{F}_n$ is a weak generalized $n$-gon.

The geometry $\mathcal{F}_n$ is thick. Its incidence graph contains the cycle $\Gamma_0$ of length $2n + 2$, so this follows from @prop:gpol-thick.

By part 4 of the lemma, each stage $\Gamma_i$ has two vertices at distance $n + 1$, so $\Gamma_{i + 1}$ has more vertices than $\Gamma_i$. So $\Gamma$ has infinitely many vertices. Each stage is finite, so the set of the vertices of $\Gamma$ is a countable union of finite sets, and it is countable. Suppose that $\mathcal{F}_n$ has only finitely many points. Each line has at least two points, and two different lines have at most one common point, since the girth is $2n > 4$. So a line is determined by any two of its points, and there are only finitely many lines. Then $\Gamma$ is finite, and this is not the case. So there are infinitely many points. In the same way there are infinitely many lines.
:::

Thickness comes from @prop:gpol-thick alone. No finite stage is thick, since its new vertices have only two neighbours. So each vertex gets a third neighbour at some later stage. The proposition shows that this happens, but it does not say at which stage.

## The order of the free polygon

The free polygon is infinite, but the theorem does not say whether its lines have finitely many points. The next proposition answers this. Its proof uses a symmetry of the construction.

::: proposition prop:gpol-free-order (Order of the free polygon) {lean="none: this library has not stated it yet"}
Let $n \ge 3$. There is a bijection $\tau$ from the set of the vertices of $\Gamma$ onto itself that maps the edges onto the edges and exchanges the two colours. So $\mathcal{F}_n$ is isomorphic to its dual. Each line of $\mathcal{F}_n$ has infinitely many points, and each point lies on infinitely many lines.
:::

::: proof
Let $\sigma_0$ be the map $c_j \mapsto c_{j + 1}$ of $\Gamma_0$, with the indices taken modulo $2n + 2$. It is a bijection, it maps the edges onto the edges, and it exchanges the two colours, since $j$ and $j + 1$ have different parities. A bijection of this kind we call a duality of the graph.

Let $\sigma_i$ be a duality of $\Gamma_i$. It keeps distances, so it maps the pairs at distance $n + 1$ onto the pairs at distance $n + 1$. Let $x = p_0, \dots, p_{n - 1} = y$ be the new path of the pair $\{x, y\}$, and let $\sigma_i(x) = p'_0, \dots, p'_{n - 1} = \sigma_i(y)$ be the new path of the pair $\{\sigma_i(x), \sigma_i(y)\}$. We put $\sigma_{i + 1}(p_k) = p'_k$ for $1 \le k \le n - 2$, and $\sigma_{i + 1} = \sigma_i$ on the old vertices. This does not depend on the end from which we count. If we count from $y$, the vertex $p_k$ is the vertex number $n - 1 - k$ on the path from $y$ to $x$. Its image is then the vertex number $n - 1 - k$ on the path from $\sigma_i(y)$ to $\sigma_i(x)$, and this is $p'_k$. The map $\sigma_{i + 1}$ maps the edges of the new paths onto the edges of the new paths. The same construction with $\sigma_i^{-1}$ gives its inverse, so $\sigma_{i + 1}$ is a bijection. The vertex $p_k$ has the colour of $x$ if and only if $k$ is even, and $p'_k$ has the colour of $\sigma_i(x)$ if and only if $k$ is even. Since $\sigma_i(x)$ and $x$ have different colours, $\sigma_{i + 1}$ exchanges the colours. So $\sigma_{i + 1}$ is a duality of $\Gamma_{i + 1}$, and it agrees with $\sigma_i$ on $\Gamma_i$.

Let $\tau$ be the map on $\Gamma$ that agrees with $\sigma_i$ on each $\Gamma_i$. It is well defined, since the maps agree on the common vertices. It is a duality of $\Gamma$, since each vertex and each edge lies in some stage. So $\tau$ maps the points of $\mathcal{F}_n$ onto the lines, and the lines onto the points, and it keeps incidence. This is an isomorphism from $\mathcal{F}_n$ onto its dual.

By @thm:gpol-order the geometry $\mathcal{F}_n$ has an order $(s, t)$. Let $L$ be a line. The map $\tau$ is a bijection from the set of the points on $L$ onto the set of the lines through the point $\tau(L)$. So $s + 1 = t + 1$, and all vertices of $\Gamma$ have equally many neighbours. Suppose that this number $D$ is finite. Then at most $D^k$ vertices have distance $k$ from $c_0$, and all vertices have distance at most $n$ from $c_0$. So $\Gamma$ has at most $1 + D + \dots + D^n$ vertices. This contradicts @thm:gpol-free. So $s$ and $t$ are infinite.
:::

For odd $n$ the duality $\tau$ is not needed. Then $s = t$ by part 3 of @thm:gpol-order, and the last step of the proof applies. For even $n$ the duality is needed: without it, the argument shows only that $s$ or $t$ is infinite.

## The free pentagon

We follow the construction for $n = 5$. We call $\mathcal{F}_5$ the free pentagon.

::: example ex:gpol-free-pentagon (Two stages of the free pentagon)
The stage $\Gamma_0$ is a cycle $c_0, \dots, c_{11}$ with $12$ vertices and $12$ edges. The pairs at distance $6$ are the six pairs $\{c_i, c_{i + 6}\}$ for $0 \le i \le 5$. So $\Gamma_1$ has six new paths of length $4$. We name the new path of $\{c_i, c_{i + 6}\}$ as
$$ c_i, \; u_i, \; m_i, \; u_{i + 6}, \; c_{i + 6} \qquad (0 \le i \le 5). $$
So $u_j$ is adjacent to $c_j$ for $0 \le j \le 11$, and $m_i$ is the middle vertex of the path. This stage has $12 + 6 \cdot 3 = 30$ vertices and $12 + 6 \cdot 4 = 36$ edges. @fig:gpol-free shows it.

Three pairs of $\Gamma_1$ have distance $7$. They are $\{m_i, m_{i + 3}\}$ for $i = 0, 1, 2$. We show that $d_1(m_0, m_3) = 7$. The vertex $m_0$ has only the neighbours $u_0$ and $u_6$, and these have only the neighbours $m_0, c_0$ and $m_0, c_6$. So a path from $m_0$ to $m_3$ passes through $c_0$ or $c_6$ after at least two steps. In the same way it passes through $c_3$ or $c_9$ at least two steps before its end. The four pairs $\{c_0, c_3\}$, $\{c_0, c_9\}$, $\{c_6, c_3\}$ and $\{c_6, c_9\}$ are joined by paths without return of length $3$ on the outer cycle. By @lem:gpol-free-stages the stage $\Gamma_1$ has no cycle shorter than $10$, so each of these pairs has distance $3$ by part 3 of @lem:gpol-paths. So each path from $m_0$ to $m_3$ has a length of at least $2 + 3 + 2 = 7$. The path $m_0, u_0, c_0, c_1, c_2, c_3, u_3, m_3$ has length $7$.

The test of the listing below finds that $30$ pairs of $\Gamma_1$ have distance $6$. With the indices of $m$ taken modulo $6$ and those of $u$ modulo $12$, they form three families:

- the $6$ pairs $\{m_i, m_{i + 2}\}$, for example with the path $m_0, u_0, c_0, c_1, c_2, u_2, m_2$;
- the $12$ pairs $\{u_j, m_{j + 3}\}$, for example with the path $u_0, c_0, c_1, c_2, c_3, u_3, m_3$;
- the $12$ pairs $\{u_j, u_{j + 4}\}$, for example with the path $u_0, c_0, c_1, c_2, c_3, c_4, u_4$.

The test also checks that all other pairs, except the three pairs at distance $7$, have a distance of at most $5$. So $\Gamma_2$ has $30$ new paths of length $4$, with $3$ new vertices and $4$ new edges each. It has $30 + 30 \cdot 3 = 120$ vertices and $36 + 30 \cdot 4 = 156$ edges.

The pair $\{m_0, m_3\}$ shows part 3 of @lem:gpol-free-stages at work. The path $m_0, u_0, c_0, c_1, c_2, c_3, u_3, m_3$ of length $7$ starts with the part $m_0, \dots, u_3$ of length $6$. This is the pair $\{u_3, m_0\}$ of the second family, since $m_{3 + 3} = m_0$. So $\Gamma_2$ has a path of length $4$ from $m_0$ to $u_3$, and then $d_2(m_0, m_3) \le 4 + 1 = 5$.
:::

The numbers grow fast. The stage $\Gamma_2$ of the free pentagon has $1590$ pairs at distance $6$. So $\Gamma_3$ has $120 + 1590 \cdot 3 = 4890$ vertices and $156 + 1590 \cdot 4 = 6516$ edges. The next table gives the sizes of the first stages for $n = 3$, $4$ and $5$, as the program finds them. Each entry is the number of vertices and the number of edges.

| $n$ | $\Gamma_0$ | $\Gamma_1$ | $\Gamma_2$ | $\Gamma_3$ |
|---|---|---|---|---|
| $3$ | $8$, $8$ | $12$, $16$ | $14$, $20$ | $18$, $28$ |
| $4$ | $10$, $10$ | $20$, $25$ | $40$, $55$ | $300$, $445$ |
| $5$ | $12$, $12$ | $30$, $36$ | $120$, $156$ | $4890$, $6516$ |

For $n = 3$ the growth is slow at first. The stage $\Gamma_0$ is a cycle of length $8$ with four pairs $\{c_i, c_{i + 4}\}$ at distance $4$. Each new path has length $2$ and one new vertex, so $\Gamma_1$ has $8 + 4 = 12$ vertices and $8 + 4 \cdot 2 = 16$ edges. A new path of length $2$ between two points is a new line through them. Between two lines it is a new point on both. This is the step of @def:plax-free-completion, with two differences: a pair gets a new element only at distance $4$, and points and lines get new elements in the same stage. In a later stage a vertex reaches degree $4$, as the largest degree in $\Gamma_3$ shows.

The listing builds the stages. For each pair at distance $n + 1$ it adds a path with $n - 2$ new vertices.

```go file=examples/G25/polygon/polygon.go region=free
```

The test `TestFree` builds the stages $\Gamma_0, \dots, \Gamma_3$ for $n = 3$, $4$, $5$. It checks that the girth is $2n + 2$ for $\Gamma_0$ and $2n$ for the later stages, and that each distance greater than $n$ drops by at least $2$ from one stage to the next. For $n = 5$ the largest degree is $3$ in $\Gamma_1$, $6$ in $\Gamma_2$ and $35$ in $\Gamma_3$. @exr:gpol-subpolygon asks you to find a smaller polygon inside a larger one.

## No theorem for infinite polygons

For finite polygons the theorem of Feit and Higman in @sec:gpol-known leaves only $n = 3$, $4$, $6$ and $8$. @thm:gpol-free shows that for infinite polygons there is no theorem of this kind: each $n \ge 3$ occurs. Cameron writes that there is no hope to classify the infinite generalized $n$-gons, since they exist for all $n$. He leaves their construction as an exercise [@cameronpps, §8.8, Exercise 2], and for quadrangles too [@cameronpps, §7.1, Exercise 6].

To get a classification, one needs more hypotheses. The Moufang condition of @sec:gpol-known is a condition of symmetry. Cameron writes that Tits and Weiss proved, under this condition, that again $n = 3$, $4$, $6$ or $8$ [@cameronpps, §8.8]. The free polygons have $s$ and $t$ infinite, by @prop:gpol-free-order. Polygons with $s$ finite and $t$ infinite are another matter. For them $n$ is even, by part 3 of @thm:gpol-order. In the version of his notes of 2015, Cameron calls the existence of such a thick generalized $n$-gon with $n \ge 3$ completely open [@cameronpps, §8.8].

::: check chk:gpol-free
1. Let $n = 4$. Which pairs of $\Gamma_0$ get a new path in $\Gamma_1$, and how many vertices and edges does $\Gamma_1$ have?
2. In the proof of part 2 of @lem:gpol-free-stages, why can a cycle that contains exactly one new path not be shorter than $2n$?
3. For $n = 5$, is the stage $\Gamma_1$ the incidence graph of a weak generalized $5$-gon?
:::
