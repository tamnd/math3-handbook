---
title: Even cycles
---

To force an odd cycle we need more than $\lfloor n^2/4 \rfloor$ edges, since a complete bipartite graph has no odd cycle. For an even cycle $C_{2k}$ the order is much smaller. The bound of this section has the exponent $1 + 1/k$, which tends to 1 when $k$ grows.

A graph with large degrees and *without any* cycle of length at most $2k$ is easy to bound. From a vertex we can walk $k$ steps, and all walks that do not turn back end at different vertices. So $\delta^k$ is about the number of vertices that we reach, where $\delta$ is the smallest degree. If only $C_{2k}$ is forbidden, then shorter cycles may bring the walks together again. We need a tool that turns a crowd of short cycles into one cycle of length $2k$.

## Paths between two parts of a cycle

Let $F$ be a cycle with one *chord*, that is, one more edge between two vertices that are not neighbors on the cycle. Color its vertices with two colors. Which lengths can a path have that starts in one color and ends in the other? @fig:zara-chord shows an example in which all lengths occur.

::: figure fig:zara-chord {fig=d7-zara-chord width=1}
A cycle with 6 vertices and a chord. The filled vertices are the part $A$, the hollow ones the part $B$. The five panels show paths of the lengths 1 to 5 with one end in $A$ and one end in $B$. The colors alternate on the cycle, so the paths of the lengths 2 and 4 need the chord.
:::

::: lemma lem:zara-ab-paths (Paths between two parts)
Let $F$ be a cycle with a chord and $v(F)$ vertices. Let $V(F) = A \cup B$ with $A$ and $B$ disjoint and not empty. Suppose that $F$ is not bipartite with the classes $A$ and $B$. Then for each length $\ell$ with $1 \le \ell \le v(F) - 1$ there is a path of length $\ell$ in $F$ with one end in $A$ and the other end in $B$.
:::

We must exclude this case: in a bipartite graph a path of even length has both ends in the same class. For the proof we suppose that a length $\ell$ is missing. The paths on the cycle then show that the coloring is periodic. The paths over the chord show that the period is 2, and then $F$ is bipartite with the classes $A$ and $B$.

::: proof
Let $N = v(F)$, and let the cycle be $v_0 v_1 \dots v_{N-1}$, with indices modulo $N$. Let the chord be $v_0 v_r$. We may assume $2 \le r \le N/2$, since we can go around the cycle in the other direction and start at the other end of the chord. Write $\chi(i)$ for the color of $v_i$, which is $A$ or $B$. Suppose that no path of length $\ell$ has ends of different colors.

*The period.* The path $v_i v_{i+1} \dots v_{i + \ell}$ has length $\ell \le N - 1$. So $\chi(i + \ell) = \chi(i)$ for all $i$. Let $m \ge 1$ be the least number with $\chi(i + m) = \chi(i)$ for all $i$. The set of all periods is closed under sums and differences and contains $\ell$ and $N$. So $m$ divides $\ell$ and $N$, and it divides every other period. Since both colors occur, $m \ge 2$. A statement about $\chi(i)$ for $m$ consecutive numbers $i$ is then true for all $i$. We show that $m = 2$ and that $r$ is odd. Then the colors alternate on the cycle and the ends of the chord have different colors. So $F$ is bipartite with the classes $A$ and $B$, against the assumption.

*Four types of paths over the chord.* A path of length $\ell$ that uses the chord has $j$ edges before the chord and $\ell - 1 - j$ edges after it, for some $j$ with $0 \le j \le \ell - 1$. It can leave each end of the chord in two directions. For example, the path $v_{-j} \dots v_{-1} v_0 v_r v_{r+1} \dots v_{r + \ell - 1 - j}$ is of this kind. It is a path if its two pieces do not meet. The ends have the same color, and we may drop $\ell$ from an index since $m$ divides $\ell$. This gives

1. $\chi(-j) = \chi(r - 1 - j)$, if $\ell \le N - r$;
2. $\chi(j) = \chi(r + 1 + j)$, if $\ell \le r$;
3. $\chi(-j) = \chi(r + 1 + j)$, if $j \le N - r - 1$ and $\ell - 1 - j \le r - 1$;
4. $\chi(j) = \chi(r - 1 - j)$, if $j \le r - 1$ and $\ell - 1 - j \le N - r - 1$.

In the types 1 and 2 both pieces lie on the same side of the chord. In the types 3 and 4 they lie on different sides.

*Case $\ell \le r$.* Since $r \le N - r$, the types 1 and 2 hold for the $\ell \ge m$ numbers $j = 0, \dots, \ell - 1$. So $r - 1$ and $r + 1$ are periods. Hence $m$ divides $(r + 1) - (r - 1) = 2$. So $m = 2$, and $r - 1$ is even.

*Case $\ell > r$.* The type 3 holds for the $j$ with $\ell - r \le j \le \min(\ell - 1, N - r - 1)$. The type 4 holds for the $j$ with $\max(0, \ell - N + r) \le j \le r - 1$. Each range has $\min(r, N - \ell)$ numbers. We claim that this is at least $m$. The number $N - \ell$ is positive and divisible by $m$, so $N - \ell \ge m$. If $r < N - \ell$, then $\ell < N - r$, and the type 1 holds for $j = 0, \dots, \ell - 1$. So $r - 1$ is a positive multiple of $m$, and $r > m$. This proves the claim. So the equations of the types 3 and 4 hold for all integers $j$. We replace $j$ by $-j$ in the type 4 and get $\chi(-j) = \chi(r - 1 + j)$. With the type 3 this gives $\chi(r + 1 + j) = \chi(r - 1 + j)$ for all $j$. So 2 is a period, and $m = 2$. The type 4 for $j = 0$ gives $\chi(0) = \chi(r - 1)$, so $r - 1$ is even.
:::

A program can check the lemma for all colorings of small cycles, and the tests of this chapter do so up to $v(F) = 9$.

## The theorem

::: theorem thm:zara-bondy-simonovits (Bondy and Simonovits)
Let $k \ge 2$ and $n \ge 1$. Every graph on $n$ vertices that has no $C_{2k}$ has fewer than $8k \, n^{1 + 1/k}$ edges.
:::

The plan of the proof is this. We pass to a bipartite subgraph in which all degrees are large. From one vertex we look at the levels of a [[breadth-first-search|breadth-first search]]. @lem:zara-ab-paths shows that there are few edges between two consecutive levels. Then each level must be much larger than the level before, and after $k$ steps there are more than $n$ vertices. First we need two facts about graphs with many edges.

::: lemma lem:zara-dense (Dense subgraphs)
1. Let $a > 0$ be a real number. A graph with $n \ge 1$ vertices and at least $an$ edges has a nonempty subgraph in which every degree is larger than $a$.
2. Let $k \ge 2$. A bipartite graph with $N \ge 1$ vertices and at least $kN$ edges contains a cycle with a chord with at least $2k$ vertices.
:::

::: proof
1. As long as there is a vertex of degree at most $a$, delete it. Each step deletes one vertex and at most $a$ edges, so the number of edges stays at least $a$ times the number of vertices. At a single vertex this would give $0 \ge a$, which is false. So the process stops before that, and then all degrees are larger than $a$.
2. By part 1 there is a subgraph in which every degree is at least $k + 1$. Let $v_0 v_1 \dots v_M$ be a longest path in it. All neighbors of $v_0$ are on the path, since otherwise a longer path exists. The graph is bipartite, so they are vertices $v_i$ with odd $i$. There are at least $k + 1$ of them, so the last one is $v_i$ with $i \ge 2k + 1$. The cycle $v_0 v_1 \dots v_i$ has at least $2k + 2$ vertices. Another neighbor $v_h$ of $v_0$ with $1 < h < i$ exists since $k + 1 \ge 3$, and $v_0 v_h$ is a chord.
:::

::: proof (Proof of @thm:zara-bondy-simonovits)
Let $G$ be a graph with $n$ vertices and at least $8k \, n^{1 + 1/k}$ edges. We show that $G$ contains $C_{2k}$.

*Preparation.* A graph has a bipartite subgraph with at least half of its edges: put the vertices one after the other into the class that contains fewer of their earlier neighbors. So $G$ has a bipartite subgraph with $n$ vertices and at least $4k \, n^{1/k} \cdot n$ edges. By part 1 of @lem:zara-dense it contains a nonempty subgraph $G'$ in which every degree is larger than $\delta = 4k \, n^{1/k}$. Suppose that $G'$ has no $C_{2k}$. Choose a vertex $x$ of $G'$, and let $V_i$ be the set of the vertices at distance $i$ from $x$ in $G'$. Since $G'$ is bipartite, each edge that meets $V_i$ goes to $V_{i-1}$ or to $V_{i+1}$.

*Claim: if $1 \le i \le k - 1$ and $V_i$ is not empty, there are fewer than $k (\lvert V_i \rvert + \lvert V_{i+1} \rvert)$ edges between $V_i$ and $V_{i+1}$.* Suppose not. By part 2 of @lem:zara-dense the graph between $V_i$ and $V_{i+1}$ contains a cycle with a chord, $F$, with $v(F) \ge 2k$. Let $Y = V(F) \cap V_i$. Then $\lvert Y \rvert \ge k \ge 2$. Let $T$ be a tree of a breadth-first search from $x$, so each vertex of a level $V_j$ with $j \ge 1$ has its parent in $V_{j-1}$. Let $y$ be the vertex of $T$ with the largest distance from $x$ such that all vertices of $Y$ are descendants of $y$. Since $\lvert Y \rvert \ge 2$, the vertex $y$ is in a level $V_j$ with $j < i$. By the choice of $y$, each vertex of $Y$ is a child of $y$ or below one, and at least two children occur. Let $z$ be one of these children, let $A$ be the set of the vertices of $Y$ that are $z$ or below $z$, and let $B = V(F) \setminus A$ (@fig:zara-levels (a)).

Then $A$ and $B$ are not empty. The graph $F$ is connected and bipartite, and its only pair of classes is $Y$ and $V(F) \setminus Y$. Since $A$ is a nonempty proper subset of $Y$, the parts $A$ and $B$ are not these classes. Let $\ell = 2k - 2(i - j)$. From $1 \le i - j \le i \le k - 1$ we get $2 \le \ell \le 2k - 2 \le v(F) - 1$. By @lem:zara-ab-paths, $F$ has a path $P$ of length $\ell$ with one end $a \in A$ and one end $b \in B$. The number $\ell$ is even, so both ends are in the same class of $F$. Since $a \in Y$, we have $b \in Y \setminus A$. The path in $T$ from $a$ up to $y$ goes through $z$, and the path from $b$ up to $y$ does not. Both have length $i - j$, and they meet only in $y$. All their vertices except $a$ and $b$ are in levels before $V_i$, so they are not on $P$. Together with $P$ they form a cycle of length $\ell + 2(i - j) = 2k$. This is a contradiction, and the claim is proved.

*The levels grow.* We show by induction that for $0 \le i \le k - 1$
$$ \lvert V_{i+1} \rvert > n^{1/k} \, \lvert V_i \rvert . $$ {#eq:zara-growth}
For $i = 0$ this holds, since $\lvert V_1 \rvert$ is the degree of $x$, which is larger than $4k \, n^{1/k}$. Let $1 \le i \le k - 1$ and suppose that @eq:zara-growth holds for $i - 1$. Then $\lvert V_{i-1} \rvert \le \lvert V_i \rvert$, and $V_i$ is not empty. The edges at $V_i$ go to $V_{i-1}$ or $V_{i+1}$. There are at most $k (\lvert V_{i-1} \rvert + \lvert V_i \rvert)$ edges between $V_{i-1}$ and $V_i$: for $i \ge 2$ this is the claim, and for $i = 1$ there are $\lvert V_1 \rvert$ edges. So
$$ \delta \, \lvert V_i \rvert \le k \left( \lvert V_{i-1} \rvert + \lvert V_i \rvert \right) + k \left( \lvert V_i \rvert + \lvert V_{i+1} \rvert \right) \le 3k \, \lvert V_i \rvert + k \, \lvert V_{i+1} \rvert , $$
and the first inequality is strict by the claim, applied to $i$. We divide by $k$ and get $\lvert V_{i+1} \rvert > (4 n^{1/k} - 3) \lvert V_i \rvert \ge n^{1/k} \lvert V_i \rvert$, since $n^{1/k} \ge 1$.

*The end.* By @eq:zara-growth, $\lvert V_k \rvert > (n^{1/k})^k \lvert V_0 \rvert = n$. But $G'$ has at most $n$ vertices. So $G'$ has a $C_{2k}$.
:::

@fig:zara-levels (b) shows the growth of the levels in a graph without short cycles.

::: figure fig:zara-levels {fig=d7-zara-levels width=1}
(a) The claim for $k = 4$, $i = 3$ and $j = 1$. The levels $V_1$, $V_2$, $V_3$, $V_4$ go from left to right. The root $x$ is on the left. The thick path $P$ of length 4 between $V_3$ and $V_4$ joins $a \in A$ to $b \in B$, and the tree joins both to $y$ by paths of length 2. Together they are a cycle of length 8. (b) The sizes of the levels from a point in the graph of @sec:zara-wenger with $k = 3$ and $p = 5$, which has no $C_4$ and no $C_6$. The levels 0 to 6 have 1, 5, 20, 80, 100, 40, 4 vertices. The dashed line has the values $5 \cdot 4^{i-1}$: up to level $k = 3$ every walk that does not turn back ends at a new vertex.
:::

The proof uses a weak lower bound for the degrees, and the constant can be improved. J. Verstraëte uses the same lemma to find cycles of many consecutive even lengths [@verstraete2000]. It is not known whether $\operatorname{ex}(n, C_{2k})$ has the order $n^{1 + 1/k}$ for $k = 4$ or for any $k \ge 6$. For $k = 2, 3, 5$ it has, as the next section shows.

::: pitfall pit:zara-girth (One forbidden length is not large girth)
The theorem forbids one length only. A graph without $C_6$ may have many triangles and many 4-cycles. An example is $K_{2, n-2}$ with one more edge between the two vertices of the small class. It has $2(n - 2) + 1$ edges. Now forbid all cycles of length at most $2k$, that is, let the [[girth|girth]] be larger than $2k$. Then the count of the levels needs no lemma, and at most $n^{1 + 1/k} + n$ edges are possible (@exr:zara-girth-deletion). The exponent is the same in both upper bounds.
:::

## Theta graphs

::: definition def:zara-theta (Theta graph)
Let $k \ge 2$ and $\ell \ge 2$. The **theta graph** $\theta_{k, \ell}$ consists of two vertices and $\ell$ paths of length $k$ between them that have no other vertices in common.
:::

So $\theta_{k,2} = C_{2k}$ and $\theta_{2,\ell} = K_{2,\ell}$. The graph $\theta_{k,\ell}$ has $2 + \ell (k - 1)$ vertices and $k \ell$ edges. R. J. Faudree and M. Simonovits proved that $\operatorname{ex}(n, \theta_{k,\ell}) \le c \, n^{1 + 1/k}$ with a constant $c$ that depends on $k$ and $\ell$ [@faudreesimonovits1983]. @exr:zara-theta gives a proof for $\theta_{3,3}$. So we may forbid the graph with many paths, and the exponent stays the same. For theta graphs with many paths the exponent is known to be right for every $k$: D. Conlon proved that for each $k \ge 2$ there is an $\ell$ such that $\operatorname{ex}(n, \theta_{k,\ell}) \ge c \, n^{1 + 1/k}$ with a constant $c > 0$ [@conlon2019]. We state both facts without proof.

::: check chk:zara-even-cycles
1. Color the vertices of a cycle with 8 vertices and the chord $v_0 v_3$ so that no path of length 2 has ends of different colors. How many such colorings with both colors are there?
2. Where does the proof of @thm:zara-bondy-simonovits use that $G'$ is bipartite?
3. Which bound does the theorem give for $\operatorname{ex}(n, C_4)$, and how does it compare with @thm:tur-kst?
:::
