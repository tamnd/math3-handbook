---
title: Solutions
---

## Check yourself

::: answer chk:fctr-factors
1. Round 2: the edges $5\,2$, $1\,3$ and $0\,4$.
2. Each edge has one end in $X$ and one in $Y$. So $k \lvert X \rvert = m = k \lvert Y \rvert$, and $k \ge 1$ gives $\lvert X \rvert = \lvert Y \rvert$.
3. A 1-factor needs $n$ even. Then any $r$ with $1 \le r \le n - 1$ works: the union of $r$ factors of a 1-factorization of $K_n$ is $r$-regular and contains a 1-factor.
:::

::: answer chk:fctr-petersen
1. The bound $\lvert F \rvert \le r - 1$ gives $rq - 2 \lvert F \rvert \ge rq - 2(r - 1)$. The edge connectivity gives $\lvert [K, \overline{K}] \rvert \ge r - 1$ for each odd component $K$.
2. Only to $z'$. Every perfect matching contains the bridge, by @prop:fctr-bridge-no-matching.
3. For example $\{0\,1, 2\,3, 4\,9, 5\,7, 6\,8\}$.
:::

::: answer chk:fctr-two-factors
1. The arcs $0 \to 1 \to 2 \to 3 \to 4 \to 5 \to 0$ give the perfect matching $\{0^+ 1^-, 1^+ 2^-, \dots, 5^+ 0^-\}$ of $H$. Its 2-factor is the hexagon $0\,1\,2\,3\,4\,5$.
2. The Euler circuit of each cycle goes around it. Each $u^+$ and each $u^-$ then has one edge in $H$, so $H$ is itself a perfect matching. The proof returns $G$.
3. $C_1 = 6, 1, 2, 0, 3, 5, 4, 6$. It is the middle cycle of @fig:fctr-walecki, with the chords $1\,2$, $2\,0$, $0\,3$, $3\,5$ and $5\,4$.
:::

::: answer chk:fctr-claw-free
1. $K_{2,3}$ is not claw-free: a vertex on the side with two vertices has three neighbours, and they are not adjacent. The octahedron is claw-free: the four neighbours of a vertex form a 4-cycle, and any three vertices of a 4-cycle contain two adjacent ones.
2. The new component has $1$ vertex for $s$, an odd number of vertices from each of the $a$ odd components, and an even number from the others. So its size has the parity of $1 + a$.
3. The Petersen graph has no triangle, so the three neighbours of a vertex are pairwise not adjacent and form a claw with it. @fig:fctr-every-edge shows a perfect matching.
:::

::: answer chk:fctr-f-factor
1. $4m - n = 60 - 10 = 50$: each vertex gives three outer and two inner vertices.
2. There are no inner vertices. $G_f$ is a set of $m$ disjoint edges, one for each edge of $G$, and it is its own perfect matching. The $f$-factor is $G$ itself.
3. No. The sum 14 is even, but for $k = 2$ the condition reads $8 \le 2 + 2 + 1 + 1 = 6$.
:::

## Exercises

::: solution exr:fctr-small
1. For $K_4$: $\{01, 23\}$, $\{02, 13\}$, $\{03, 12\}$. For $K_{3,3}$ with sides $a_0, a_1, a_2$ and $b_0, b_1, b_2$: the factor $F_t = \{a_i b_{i+t}\}$, with indices modulo 3, for $t = 0, 1, 2$.
2. A 2-factor is a set of cycles of length at least 3 through all 5 vertices, and $5$ is not a sum of two such lengths. So it is one 5-cycle. Walecki's construction with $k = 2$ gives the cycles $4\,0\,1\,3\,2$ and $4\,1\,2\,0\,3$.
3. The perfect matchings of $K_4$ are the three of part 1. The triangle $012$ contains $01$, $02$ and $12$, one edge of each.
:::

::: solution exr:fctr-figures
1. `Walecki(3)` returns $6\,0\,1\,5\,2\,4\,3$, $\ 6\,1\,2\,0\,3\,5\,4$ and $6\,2\,3\,1\,4\,0\,5$, the three cycles of the figure.
2. The result depends on the Euler circuit and the matching that the programs find, so it may differ from the figure. In all cases the program returns two 2-regular factors that partition the 12 edges.
3. With $f(v) = 1$ the result is a perfect matching with 5 edges. With $f(v) = 2$ it is a 2-factor with 10 edges. The Petersen graph has no Hamiltonian cycle, so the 2-factor is two 5-cycles.
:::

::: solution exr:fctr-claw-check
The cycle $C_n$, the complete graph $K_n$ and $K_{2,2} = C_4$ are claw-free: in a cycle each vertex has only two neighbours, and in $K_n$ all neighbours are adjacent. The cube $Q_3$ is not: it is bipartite, so the three neighbours of a vertex are pairwise not adjacent. The line graph of $K_4$ is the octahedron, which is claw-free, as every line graph is.
:::

::: solution exr:fctr-count-k6
Each 1-factorization has exactly one factor that contains $01$. This factor is $01$ together with a perfect matching of $K_4$ on $\{2, 3, 4, 5\}$, so there are three choices. By symmetry take $\{01, 23, 45\}$. The rest is the octahedron with the opposite pairs $\{0, 1\}$, $\{2, 3\}$ and $\{4, 5\}$.

The factor of the octahedron through $02$ is $\{02, 14, 35\}$ or $\{02, 15, 34\}$. The exchange of 4 and 5 maps one to the other, so take the first. The factor through $03$ must avoid $14$, so it is $\{03, 15, 24\}$. The factor through $04$ must avoid $35$ and $15$, so it is $\{04, 13, 25\}$. The last factor is $\{05, 12, 34\}$. So the octahedron has exactly two 1-factorizations, and $K_6$ has $3 \cdot 2 = 6$. A search by computer confirms this.
:::

::: solution exr:fctr-hamiltonian-cubic
A cubic graph has $3n = 2m$, so $n$ is even. A Hamiltonian cycle $C$ has $n$ edges, and its edges in odd and even positions form two perfect matchings $M_1$ and $M_2$. Each vertex has one edge outside $C$, so the rest $M_3 = E(G) \setminus E(C)$ is a perfect matching too. Then $\{M_1, M_2, M_3\}$ is a 1-factorization.
:::

::: solution exr:fctr-gadget-count
Let $N$ be a perfect matching of $G_f$ that gives the $f$-factor $H$. For an edge of $H$ its two outer vertices are matched to each other. For an edge outside $H$ each outer vertex is matched to an inner vertex. So $N$ is fixed except for the bijection between the $\deg_G(v) - f(v)$ free outer vertices of $v$ and the inner vertices of $v$. Each bijection works, so there are $\prod_v (\deg_G(v) - f(v))!$ of them. For a cubic graph and $f(v) = 1$ this is $2^n$.
:::

::: solution exr:fctr-claw-critical
Let $G$ be 2-connected and claw-free with $n$ odd, and let $v$ be a vertex. Then $G - v$ is connected, it is claw-free as an induced subgraph of $G$, and it has $n - 1$ vertices, an even number. By @thm:fctr-sumner it has a perfect matching. So $G$ is factor-critical.
:::

::: solution exr:fctr-paths-two
We may assume that $H$ has an edge. Let $L$ be the line graph of $H$. Two edges of $H$ joined by a path of $H$ are joined by a path of $L$, so $L$ is connected. It is claw-free, as @sec:fctr-claw-free shows, and it has an even number of vertices. By @thm:fctr-sumner it has a perfect matching. Each matched pair is two edges $uv$ and $vw$ with a common end, and $u \ne w$ in a simple graph. So the pair is a path of length 2, and these paths partition the edges.
:::

::: solution exr:fctr-erdos-gallai-small
1. $3, 3, 2, 2, 2$: the sum is 12, and the conditions for $k = 1, \dots, 5$ read $3 \le 4$, $6 \le 8$, $8 \le 10$, $10 \le 14$ and $12 \le 20$. A 5-cycle $v_1 \dots v_5$ with the chord $v_1 v_3$ has these degrees.
2. $5, 5, 4, 3, 2, 1$: for $k = 2$ the condition reads $10 \le 2 + 2 + 2 + 2 + 1 = 9$, which is false. Directly: the two vertices of degree 5 are adjacent to all others, so no vertex has degree 1.
3. $3, 3, 3, 3, 3, 3$: the sum is 18 and all conditions hold. The graph $K_{3,3}$ has these degrees.

`FFactor` on $K_5$ and $K_6$ with $f(v_i) = d_i$ returns a factor in cases 1 and 3, and `nil` in case 2.
:::

::: solution exr:fctr-plesnik-sharp
Let $S = \{s_1, \dots, s_{r-2}\}$. Take $r$ blobs. Each blob is $K_{r+2}$ minus two disjoint paths through all its vertices: a path $a_1 a_2 \dots a_r$ and an edge $b_1 b_2$. The vertices $a_2, \dots, a_{r-1}$ then have degree $r - 1$ and the others degree $r$. In each blob join $s_j$ to $a_{j+1}$. Now every vertex has degree $r$, and $n = (r - 2) + r(r + 2)$ is even, since $r$ is odd. The graph $G - S$ has $r$ components with $r + 2$ vertices each, all odd, and $r > \lvert S \rvert$. So $G$ has no perfect matching. For $r = 3$ this is @fig:tutte-odd.

Let $F$ be a set of fewer than $r - 2$ edges. A blob has $r + 2$ vertices of degree at least $r - 1$ inside it. Let an edge cut of a blob have $j$ vertices on its smaller side. Each of them has at most $j - 1$ neighbours on that side, so the cut has at least $j(r - j)$ edges. For $1 \le j \le (r + 1)/2$ this is at least $r - 1$. So each blob stays connected in $G - F$. Contract each blob to a point. The result is $K_{r-2, r}$, whose edge connectivity is $r - 2$. So $G - F$ is connected, and $G$ is $(r - 2)$-edge-connected.
:::

::: solution exr:fctr-bipartite-coloring
1. Add isolated vertices to make the two sides of the same size. The degrees on each side add up to the number of edges. So while some vertex $x$ has degree less than $\Delta$, some vertex $y$ on the other side also has degree less than $\Delta$. Add an edge $xy$, maybe parallel to an old one. The process ends with a $\Delta$-regular bipartite multigraph that contains $G$.
2. By @thm:fctr-regular-bipartite, which holds for multigraphs, the larger graph splits into $\Delta$ perfect matchings. Their traces on $G$ are $\Delta$ matchings that partition $E(G)$, an edge coloring with $\Delta$ colors.
:::

::: solution exr:fctr-petersen-paper
Petersen answered a question from the theory of invariants. A graph on the vertices $1, \dots, n$ stands for the product of the linear forms $x_i - x_j$ over its edges $ij$. In a regular graph of degree $r$ each variable occurs with degree $r$. The question was whether such a product splits into products of the same kind with smaller degree. A product of that kind is the product over the edges of a regular spanning subgraph. So a factor of the polynomial is a factor of the graph, and this is the origin of the word. Petersen showed that a regular graph of even degree splits into 2-factors (@cor:fctr-two-factorable), and that a cubic graph needs a condition such as the absence of bridges to have a 1-factor.
:::

::: solution exr:fctr-tutte-paper
Let $R = V(G) \setminus (S \cup T)$, and let $C$ be a component of $G - S - T$. The edges of $G$ that leave $C$ go to $S$ or to $T$. The degrees in $H$ give $f(C) = 2 e_H(C) + e_H(C, S) + e_H(C, T)$. Since $e_G(C, T) + e_H(C, T) \equiv e_G(C, T) - e_H(C, T) \pmod 2$,
$$ f(C) + e_G(C, T) \equiv e_H(C, S) + e_{G - H}(C, T) \pmod 2 . $$
So an odd component has an edge of $H$ to $S$ or an edge of $G - H$ to $T$. Add over the odd components:
$$ q(S, T) \le e_H(S, R) + e_{G - H}(T, R) . $$
The vertices of $S$ have $f(S)$ edges of $H$, so $e_H(S, R) \le f(S) - e_H(S, T)$. A vertex $v \in T$ has $\deg_{G - S}(v)$ edges in $G - S$, and $f(v) - e_H(v, S)$ of them lie in $H$. So $e_{G - H}(T, R) \le \sum_{v \in T} \deg_{G - S}(v) - f(T) + e_H(S, T)$. The sum of the two bounds is the condition. Tutte's paper proves the converse from the gadget: it applies Tutte's theorem to $G_f$, and a careful choice of the set in $G_f$ gives the sets $S$ and $T$.
:::

::: solution exr:fctr-sumner-square
1. Take a vertex $v$ with three legs $v\,a_1\,a_2$, $v\,b_1\,b_2$ and $v\,c_1\,c_2$. In the square, $v$ is adjacent to $a_2$, $b_2$ and $c_2$, which are at distance 4 from each other in $G$. So they form a claw with $v$.
2. A spanning tree $T$ has $T^2 \subseteq G^2$, so it is enough to match $T^2$. Use induction on the even number $n$; the case $n = 2$ is one edge. Root $T$ at a vertex $r$, and let $u$ be a vertex of the largest depth, with parent $p$. All children of $p$ are leaves. If $p$ has a second child $u'$, then $u$ and $u'$ have distance 2: match them and remove both. Otherwise $u$ is the only child of $p$, and $p \ne r$ since $n > 2$: match $u$ with $p$ and remove both. In both cases the rest is a tree with $n - 2$ vertices, and the square of a subtree is a subgraph of $T^2$. Induction finishes the proof.
:::
