---
title: Solutions
---

## Check yourself

::: answer chk:mati-opening
1. The chain is $i, d, f, a, e, b, h$. The edges $i, f, e, h$ go in, and $d, a, b$ go out. The result is $\{c, e, f, h, i\}$.
2. Yes. It takes $i$ and $h$, refuses $g$ (color 4 is used), takes $f$ and $e$, refuses $d$ (color 4), takes $c$, and then the tree $\{c, e, f, h, i\}$ is complete.
3. For example $\{a, c, d, g, h\}$. The colors are 1, 3, 4, 4, 5, and the edges join all six villages.
4. A spanning tree has five edges, so it needs five colors. Take $k = 4$: the removal of all edges leaves $6 > 4 + 1$ parts.
:::

::: answer chk:mati-rank
1. $r(S) = \min \{\lvert S \rvert, k\}$. The circuits are all sets with $k + 1$ elements. For $k = n$ there are none.
2. The circuit is $\{a, c, d, f\}$, the cycle $1, 2, 3, 5$. The forests are $I - a + f$, $I - c + f$ and $I - d + f$.
3. By submodularity for $S + e$ and $T$ we have $r(T + e) + r(S) \le r(S + e) + r(T)$, if $e \notin T$. So $r(T + e) \le r(T)$.
4. Each dependent set contains a circuit. So all subsets of $E$ are independent.
:::

::: answer chk:mati-dual
1. The complements of the sets with $k$ elements are the sets with $n - k$ elements. So the dual is $U_{n-k,n}$.
2. $r^*(\{b, h\}) = 2 + r(E \setminus \{b, h\}) - r(E) = 2 + 4 - 5 = 1$. So $\{b, h\}$ is a circuit of the dual matroid. These are the two edges at the vertex 4, and each spanning tree contains at least one of them.
3. A set $I$ is independent in $M / a$ if $I + a$ is a forest. The bases are $\{b\}$ and $\{c\}$. So $b$ and $c$ are parallel, as in the graph after the ends of $a$ are merged.
4. By @eq:mati-dual-rank $r^*(E) = \lvert E \rvert + r(\emptyset) - r(E)$, and $r(\emptyset) = 0$. For a plane graph with $n$ vertices, $m$ edges and $f$ faces this is $(n - 1) + (f - 1) = m$, the formula of Euler.
:::

::: answer chk:mati-polytope
1. $y_{\{a\}} = 0$, $y_{\{a, b\}} = 3$, $y_{\{a, b, c\}} = 1$. The value is $3 \cdot 2 + 1 \cdot 2 = 8 = 4 + 4$. All sets except $\{a, b\}$ and $\{a, b, c\}$ have the number 0.
2. Yes. Let $S$ be the set of all elements with a weight of at least $t$. If some element has a smaller weight, then the factor $y_S$ in the bound is positive, and each heaviest base $B$ has $\lvert B \cap S \rvert = r(S)$. So the number of elements of $B$ with a weight of at least $t$ is the same for all heaviest bases.
3. The inequalities $0 \le x_e \le 1$ and $x(E_i) \le d_i$ are enough. By @eq:mati-partition-rank the inequality for a set $S$ is a sum of such inequalities, one or more for each class.
4. $x = \tfrac13 (1, 1, 0) + \tfrac13 (1, 0, 1) + \tfrac13 (0, 1, 1)$.
:::

::: answer chk:mati-intersection
1. $S = E$ gives $r_1(E) + r_2(\emptyset) = 5$. Also $S = \emptyset$ works, because there are five colors.
2. The maximum is $r(E)$, and the minimum is attained for $S = E$ and for $S = \emptyset$. For the other sets $r(S) + r(E \setminus S) \ge r(E)$ is submodularity.
3. A common base $B$ is a base of $M_1$, and as a base of $M_1^*$ it is the complement of a base. So $B$ and $E \setminus B$ are both bases of $M_1$.
4. $k = 1$ with the color 4: the removal leaves $3 > 2$ parts.
:::

::: answer chk:mati-algorithm
1. The path $i, d, f, a, e, b, h$. It gives $\{c, e, f, h, i\}$.
2. The starts and the ends are the same elements. So each path has only one element, and the algorithm is the greedy choice without weights.
3. None from the first matroid, since $I - y + x$ is never independent in $M_1$. The arcs of the second matroid do not enter elements outside $I$. So no arc enters $x$, and $x$ is not a start.
4. Each search except the last one adds an element, and $I$ has at most $\lvert E \rvert$ elements.
:::

::: answer chk:mati-union
1. The union has the independent sets with at most $1 + 2 = 3$ elements. It is $U_{3,4}$.
2. The partition into four single vertices. There are $6$ edges, and three trees need $3 \cdot 3 = 9$.
3. A forest on 7 vertices has at most 6 edges, and $13 > 12$.
4. A loop is in no forest, so no number of forests covers it. A loop is also in no spanning tree, and it never joins two classes. So loops change nothing in both sides of @thm:mati-tree-packing.
:::

::: answer chk:mati-weighted
1. A spanning tree has three edges. Only $a, b, c$ have $w_1 = 1$, and they form a triangle, so no tree has more than 2. A base of the partition matroid has one edge of each color. The best values of $w_2$ are 0 for the color 3, 5 for the color 1 and 1 for the color 2. The sum is 6. The set $\{a, b, d\}$ has the weights $1 + 1 + 0 = 2$ and $0 + 5 + 1 = 6$.
2. For $S = \{a, b, c\}$ with $y^1_S = 1$ and zeros for all other sets.
3. For example the midpoint of the vectors of $\{a, b, d\}$ and $\{a, c, e\}$, which is $(1, \tfrac12, \tfrac12, \tfrac12, \tfrac12)$. No solution has a value larger than 8. By @thm:mati-intersection-polytope each solution is a mean of common independent sets, and none of them has a weight above 8.
4. $w_1 = w$ and $w_2 = 0$.
:::

::: answer chk:mati-computing
1. Count the elements of $S$, and answer yes if there are at most $k$. This needs at most $\lvert S \rvert$ steps.
2. The set $I$ is a forest on $n$ vertices. There are also only $n - 1$ colors.
3. The algorithm returns one largest set for the first two matroids. It can fail for the third one, although another set of the same size is good, or although a smaller set would be the right answer. To try all common independent sets of two matroids can take exponential time.
4. The elements are the six pairs $(e, u)$ of an edge and one of its ends. A set is independent if each vertex occurs at most once. The pairs are $\{(e, u), (e, v)\}$. Any two edges of a triangle have a common vertex, so the answer is one pair.
:::

## Exercises

::: solution exr:mati-double-edge-ranks
The rank is $\min \{\lvert S \rvert, 2\}$ for each set except $\{a, b\}$, and $r(\{a, b\}) = 1$. The circuits are $\{a, b\}$, $\{a, c, d\}$ and $\{b, c, d\}$. The bases are all pairs except $\{a, b\}$: there are five of them.
:::

::: solution exr:mati-cycle-dual
The bases of $M$ are the sets with $n - 1$ edges. So the bases of $M^*$ are the sets with one element, $r^*(S) = 1$ for $S \neq \emptyset$, and the circuits of $M^*$ are all pairs. This is the matroid of a graph with two vertices and $n$ parallel edges. It is also the dual graph of the cycle: the cycle has two faces, and each edge lies between them.
:::

::: solution exr:mati-not-a-matroid
The matchings are $\emptyset$, $\{a\}$, $\{b\}$, $\{c\}$ and $\{a, c\}$. Neither $a$ nor $c$ can be added to $\{b\}$, so the exchange axiom fails for $\{b\}$ and $\{a, c\}$. With the weights $2, 3, 2$ the greedy algorithm takes $b$ and stops with the value 3, but $\{a, c\}$ has the value 4. The path is bipartite with the vertices $1, 3$ on one side and $2, 4$ on the other. In the first partition matroid $b$ and $c$ have a common end 3 and are in one class, and $a$ is in the other class. In the second one $a$ and $b$ have the common end 2 and are in one class. All limits are 1.
:::

::: solution exr:mati-arboricity-k7
A forest on 7 vertices has at most 6 edges, and $K_7$ has 21. Since $21 > 3 \cdot 6$, we need at least 4 forests. In general a set $U$ with $u$ vertices gives $\binom{u}{2} / (u - 1) = u / 2$. So by @thm:mati-arboricity the arboricity of $K_n$ is $\lceil n / 2 \rceil$ for $n \ge 2$.

For $K_7$ take the vertices $0, \dots, 6$. These four forests cover all edges:

- the edge $0, 1$ and the path $2, 6, 3, 5, 4$;
- the paths $1, 2, 0, 3$ and $4, 6, 5$;
- the path $2, 3, 1, 4, 0, 5$;
- the path $3, 4, 2, 5, 1, 6, 0$.

They have $5 + 5 + 5 + 6 = 21$ edges. They come from four zigzag paths in $K_8$ after the removal of the vertex 7. The first zigzag path is $0, 1, 7, 2, 6, 3, 5, 4$, and we get the others by adding $1$, $2$ and $3$ modulo 8.
:::

::: solution exr:mati-circuit-elimination
1. Suppose that $J = (C_1 \cup C_2) - e$ is independent. Then $J + e$ contains exactly one circuit, by @lem:mati-unique-circuit. But it contains $C_1$ and $C_2$, a contradiction.
2. Let $W = C_1 \cup C_2$. The element $f$ does not raise the rank of $C_1 - f$, so it does not raise the rank of $W - f$. Hence $r(W - f) = r(W)$. The element $e$ is in $C_2 \subseteq W - f$, and it does not raise the rank of $C_2 - e$. So the set $S = W - e - f$ has the rank $r(S) = r(W - f) = r(W)$. Thus $f$ does not raise the rank of $S$. Let $K$ be a maximal independent subset of $S$. The set $K + f$ is dependent, and its circuit contains $f$ and not $e$.
:::

::: solution exr:mati-rank-to-independent
*Small steps.* By the first property $r(\emptyset) = 0$. The third one for $S$ and $\{e\}$ with $e \notin S$ gives $r(S + e) \le r(S) + r(\{e\}) \le r(S) + 1$.

*No gain.* Let $r(S + e) = r(S)$ for each $e \in T$. We add the elements of $T$ one by one to $S$. Let $S'$ be the set at some time, with $r(S') = r(S)$, and let $e \in T \setminus S'$. The third property for $S'$ and $S + e$ gives $r(S' + e) + r(S) \le r(S') + r(S + e)$. So $r(S' + e) \le r(S)$, and by the second property there is equality.

*The axioms.* The empty set is independent. Let $r(S) = \lvert S \rvert$ and $e \in S$. By the small steps $r(S - e) \ge \lvert S \rvert - 1$, so $S - e$ is independent. By repetition each subset of $S$ is independent. Now let $I$ and $J$ be independent with $\lvert I \rvert < \lvert J \rvert$, and suppose that $I + e$ is dependent for each $e \in J \setminus I$. Then $r(I + e) = \lvert I \rvert = r(I)$ for these $e$. Since there is no gain, $r(I \cup J) = \lvert I \rvert < \lvert J \rvert = r(J)$. This contradicts the second property.

*The rank.* Let $K$ be a maximal independent subset of $S$. Then $r(K + e) = r(K)$ for each $e \in S \setminus K$, so $r(S) = r(K) = \lvert K \rvert$. So $r$ is the rank function of this matroid.
:::

::: solution exr:mati-common-representatives
1. Let $M$ be the transversal matroid in which a set is independent if its elements represent different sets $B_j$. By @exr:mati-transversal, with $X = E$ and $Y = \{1, \dots, n\}$, its rank function is the minimum over $T \subseteq S$ of $\lvert S \setminus T \rvert + \lvert N(T) \rvert$, where $N(T)$ is the set of the $j$ for which $B_j$ meets $T$. Let $J$ be the set of the other $j$. For a fixed $J$ the best $T$ is $S \setminus B(J)$. So
$$ r(S) = \min_J \big( \lvert S \cap B(J) \rvert + n - \lvert J \rvert \big) . $$
By @prop:mati-rado the elements exist if and only if $r(A(I)) \ge \lvert I \rvert$ for each $I$. This is the condition $\lvert A(I) \cap B(J) \rvert + n - \lvert J \rvert \ge \lvert I \rvert$ for all $I$ and $J$.
2. Here $\lvert A(I) \rvert = d \lvert I \rvert$ and $\lvert B(J) \rvert = d \lvert J \rvert$, and there are $nd$ children. So $\lvert A(I) \cap B(J) \rvert \ge d(\lvert I \rvert + \lvert J \rvert - n)$. If the number in the brackets is positive, this is at least $\lvert I \rvert + \lvert J \rvert - n$. If not, the condition holds anyway.
:::

::: solution exr:mati-arborescence
Let $M_1$ be the matroid of the graph that we get when we forget the directions. In $M_2$ at most one arc may enter each vertex $v \neq r$, and no arc may enter $r$. This is a partition matroid with the limits 1 and one limit 0. A set of $n - 1$ arcs that is independent in both has no cycle, and exactly one arc enters each $v \ne r$. So it is an arborescence with the root $r$: from $v$ go back along the entering arcs. Since there is no cycle, the way ends in $r$. Conversely each arborescence is independent in both.

Let each vertex be reachable from $r$. Then $r_1(E) = r_2(E) = n - 1$. Let $S$ be a set of arcs, and let $c$ be the number of components of the graph $(V, S)$. Each component without $r$ is entered by an arc from outside, because its vertices can be reached from $r$. This arc is not in $S$. So arcs of $E \setminus S$ enter at least $c - 1$ different vertices other than $r$, and $r_1(S) + r_2(E \setminus S) \ge (n - c) + (c - 1) = n - 1$. By @cor:mati-common-base a common base exists.
:::

::: solution exr:mati-greedy-half
Let $e_1, \dots, e_m$ be the order, $w(e_{m+1}) = 0$ and $S_i = \{e_1, \dots, e_i\}$. Let $I$ be the result, and let $J$ be a heaviest common independent set. An element $x \in S_i \setminus I$ was refused, so $(I \cap S_i) + x$ is dependent in $M_1$ or in $M_2$. Let $A$ be the set of the first kind, and let $B$ be the rest of $S_i \setminus I$. Then $I \cap S_i$ is a maximal independent subset of $(I \cap S_i) \cup A$ in $M_1$. So $J$ has at most $\lvert I \cap S_i \rvert$ elements there, and in the same way at most $\lvert I \cap S_i \rvert$ elements in $B$. Hence $\lvert J \cap S_i \rvert \le 2 \lvert I \cap S_i \rvert$, and
$$ w(J) = \sum_{i=1}^{m} (w(e_i) - w(e_{i+1})) \lvert J \cap S_i \rvert \le 2 \sum_{i=1}^{m} (w(e_i) - w(e_{i+1})) \lvert I \cap S_i \rvert = 2 w(I) . $$
For the path of @exr:mati-not-a-matroid with the weights $1, 1 + \varepsilon, 1$ the greedy choice gives $1 + \varepsilon$, and the optimum is 2. For three matroids the same proof has three sets $A, B, C$, and it gives one third.
:::

::: solution exr:mati-red-edges
Let $T$ have $p$ red edges and $T'$ have $q$ red edges. If $T \neq T'$, take an edge $e \in T' \setminus T$. The cycle in $T + e$ contains an edge $f \notin T'$, and $T + e - f$ is a spanning tree with one more edge of $T'$ (@prop:tree-exchange). We repeat this until we reach $T'$. In each step the number of red edges changes by at most 1. So each number between $p$ and $q$ occurs.

Let $R$ be the set of the red edges. A largest forest of red edges can be extended to a spanning tree, so $q = r(R)$. A largest forest of blue edges can be extended too, so $p = r(E) - r(E \setminus R)$.
:::

::: solution exr:mati-dual-minors
Both matroids in the first equation have the ground set $E \setminus S$. Let $T \subseteq E \setminus S$. By @eq:mati-dual-rank for $M \setminus S$, the first one has the rank
$$ \lvert T \rvert + r(E \setminus (S \cup T)) - r(E \setminus S) . $$
By @eq:mati-contraction-rank the second one has the rank $r^*(T \cup S) - r^*(S)$. This is
$$ \big( \lvert T \rvert + \lvert S \rvert + r(E \setminus (S \cup T)) - r(E) \big) - \big( \lvert S \rvert + r(E \setminus S) - r(E) \big) , $$
the same number. So the matroids are equal. Use this for $M^*$ in the place of $M$: $(M^* \setminus S)^* = M / S$. The dual of both sides is the second equation.

For a connected plane graph with the edge $e$: if we delete $e$ in $G$, then we contract $e^*$ in $G^*$, because the two faces at $e$ become one. If we contract $e$ in $G$, then we delete $e^*$ in $G^*$.
:::

::: solution exr:mati-edge-connected
Take a partition into $p \ge 2$ classes. At least $2k$ edges leave each class, and each edge between classes is counted at two classes. So at least $\tfrac12 \cdot 2k p = kp$ edges run between the classes. This is more than $k(p - 1)$. After the removal of any $k$ edges at least $kp - k = k(p - 1)$ of them are left. For $p = 1$ nothing is needed. So @thm:mati-tree-packing gives the trees in both cases.

For $k \ge 2$ take the complete bipartite graph with $2k - 1$ vertices on each side. It is $(2k - 1)$-edge-connected. It has $(2k - 1)^2 = 4k^2 - 4k + 1$ edges, and $k$ trees need $k(4k - 3) = 4k^2 - 3k$ edges, which is more. For $k = 2$ this is $K_{3,3}$ with 9 edges, and two trees need 10.
:::

::: solution exr:mati-shannon
*Join wins.* After each move of Join, contract the fixed edges, so that the ends of a fixed edge become one vertex. We show: if the graph has two spanning trees $T_1, T_2$ without a common edge before a move of Cut, then Join can restore this. The graph becomes smaller, and in the end it has one vertex. Then the fixed edges contain a spanning tree.

Let Cut remove $e$. If $e \in T_1$, then $T_1 - e$ has two parts, and $T_2$ contains an edge $f$ between them. Join fixes $f$. After the contraction of $f$, both $T_1 - e$ and $T_2 - f$ are spanning trees, and they have no common edge. If $e \in T_2$, exchange the names. If $e$ is in neither tree, Join fixes an edge $f \in T_1$. After the contraction $T_1 - f$ is a spanning tree. The edges of $T_2$ still join all vertices, and we remove one edge of the cycle that the contraction made in $T_2$.

*Cut wins.* If two such trees do not exist, then by @thm:mati-tree-packing there is a partition into $p$ classes with at most $2(p - 1) - 1 = 2p - 3$ edges between the classes. Here $p \ge 2$. Cut always removes an edge between the classes that is not fixed. Cut begins, so Join fixes at most $p - 2$ of these edges. But a spanning tree needs at least $p - 1$ of them.

Lehman studied such games on matroids [@lehman1964].
:::

::: solution exr:mati-base-exchange-edges
1. Let $C$ be the circuit in $B' + x$. Suppose that $B - x + y$ is dependent for each $y \in C \setminus B$. Then no element of $C - x$ raises the rank of $B - x$, so $(B - x) \cup (C - x)$ has the rank $\lvert B \rvert - 1$ (@lem:mati-no-gain). The element $x$ does not raise the rank of $C - x$. So $(B - x) \cup C$ has the rank $\lvert B \rvert - 1$ too, but it contains $B$. This is a contradiction. So there is a $y \in C \setminus B$ for which $B - x + y$ is a base. Then $y \in B'$, and $B' - y + x$ is a base by @lem:mati-unique-circuit.
2. Let $B' = B - x + y$. Give the elements of $B \cap B'$ the weight 2, the elements $x$ and $y$ the weight 1, and all others the weight 0. Let $r$ be the size of a base. The bases $B$ and $B'$ have the weight $2r - 1$. A base that does not contain all of $B \cap B'$ has at most $2(r - 2) + 2 = 2r - 2$. A base that contains $B \cap B'$ and is not $B$ or $B'$ has $2r - 2$. So the points of the polytope with the largest weight are the segment from $\chi^B$ to $\chi^{B'}$ (@prop:pldy-linear-over-hull), and it is an edge.

   Now let $\lvert B \setminus B' \rvert \ge 2$. Take $x$ and $y$ from part 1, and put $B_1 = B - x + y$ and $B_2 = B' - y + x$. Then $\chi^{B_1} + \chi^{B_2} = \chi^B + \chi^{B'}$. The bases $B_1$ and $B_2$ are different from $B$ and $B'$. If the segment were an edge, it would be a face that contains the midpoint of $\chi^{B_1}$ and $\chi^{B_2}$. A face that contains the midpoint of two points of the polytope contains both points. But the only corners of the polytope in this segment are $\chi^B$ and $\chi^{B'}$.
:::

::: solution exr:mati-transversal
For $y \in Y$ let $M_y$ be the matroid on $X$ whose independent sets are $\emptyset$ and the sets $\{x\}$ with $xy \in E(G)$. This is a matroid of rank at most 1. A set $I$ is a union of sets $I_y$ with $I_y$ independent in $M_y$ if and only if we can give each $x \in I$ its own neighbor $y$. This is a matching that covers $I$. So by @thm:mati-union the family is a matroid.

The rank $r_y(T)$ is 1 if $y$ has a neighbor in $T$, and 0 otherwise. The sum over all $y$ is $\lvert N(T) \rvert$. So
$$ r(S) = \min_{T \subseteq S} \big( \lvert S \setminus T \rvert + \lvert N(T) \rvert \big) . $$
Some matching covers $X$ if and only if $r(X) = \lvert X \rvert$, that is, $\lvert N(T) \rvert \ge \lvert T \rvert$ for each $T \subseteq X$. This is the theorem of Hall.
:::

::: solution exr:mati-weighted-algorithm
1. For an arc $y \to x$ the set $I - y + x$ is independent in $M_1$ with $k$ elements. So $w_1(I) - w_1(y) + w_1(x) \le w_1(I)$, and the length is not negative. The same holds for $M_2$. On the path $x_0, y_1, \dots, y_m, x_m$ the sum of the arcs is
$$ \sum_{i=1}^{m} \big( w_2(y_i) - w_2(x_{i-1}) \big) + \sum_{i=1}^{m} \big( w_1(y_i) - w_1(x_i) \big) = \sum_{i=1}^{m} w(y_i) - \sum_{i=0}^{m} w(x_i) + w_1(x_0) + w_2(x_m) . $$
2. If the arc $y \to x$ exists, then $d(x) \le d(y) + w_1(y) - w_1(x)$. This says that $w_1'(x) \le w_1'(y)$. If the arc $x \to y$ exists, then $d(y) \le d(x) + w_2(y) - w_2(x)$, and this says that $w_2'(x) \le w_2'(y)$. If the first element of the arc is not reachable, its $d$ is the large number, and the inequality holds too. The beginning of a shortest path is a shortest path to each of its elements, so there is equality on the path.
3. For a start $x$ the path with the one element $x$ gives $d(x) \le -w_1(x)$, so $w_1'(x) \le 0$. For the first element $x_0$ of the path there is equality. Let $y \in I$. Since $I + x_0$ is independent in $M_1$, the arc $y \to x_0$ exists, and $w_1'(y) \ge w_1'(x_0) = 0$.

   Let $J$ be independent in $M_1$. For $t > 0$ let $E_t$ be the set of the elements with $w_1' \ge t$. It contains no start. For $x \in E_t \setminus I$ the set $I + x$ has a circuit, and each $y \neq x$ in it has the arc $y \to x$. So $w_1'(y) \ge t$, and the circuit is in $(I \cap E_t) + x$. So $I \cap E_t$ is a maximal independent subset of $E_t$, and $\lvert J \cap E_t \rvert \le \lvert I \cap E_t \rvert$. Let $t_1 > \dots > t_s > 0$ be the positive values of $w_1'$, and $t_{s+1} = 0$. Then
$$ w_1'(J) \le \sum_{j=1}^{s} (t_j - t_{j+1}) \lvert J \cap E_{t_j} \rvert \le \sum_{j=1}^{s} (t_j - t_{j+1}) \lvert I \cap E_{t_j} \rvert = w_1'(I) . $$
The last equation holds because $w_1' \ge 0$ on $I$.

   For $M_2$ let $\lambda$ be the smallest length of a path from a start to an end. For an end $x$ we have $w_2'(x) = -(d(x) - w_2(x)) \le -\lambda$, with equality for $x_m$. For $y \in I$ the arc $x_m \to y$ exists, so $w_2'(y) \ge -\lambda$. The same proof for the weights $w_2' + \lambda$ shows that no independent set of $M_2$ has a larger weight $w_2' + \lambda$ than $I$.
4. *The first matroid.* Join $y_i$ and $x_j$ for $i, j \ge 1$ if the arc $y_i \to x_j$ exists. The pairs $y_i, x_i$ are a perfect matching with $w_1'(y_i) = w_1'(x_i)$. Suppose that there is a second one. The sum of $w_1'(y) - w_1'(x)$ over its pairs is also 0, and no term is negative. So there is equality in each pair. Some pair is $y_i, x_j$ with $j > i$. The path that goes from $y_i$ directly to $x_j$ has the same length and fewer arcs. This contradicts the choice. So the perfect matching is unique, and $I' - x_0$ is independent in $M_1$ (@lem:mati-exchange).

   No $x_i$ with $i \ge 1$ is a start. Otherwise $w_1'(x_i) \le 0$ by part 3, and also $w_1'(x_i) = w_1'(y_i) \ge 0$. So $d(x_i) = -w_1(x_i)$, and the path that begins at $x_i$ would have the same length and fewer arcs. Now the last step in the proof of @lem:mati-path shows that $I'$ is independent in $M_1$. For $M_2$ we use the pairs $x_{i-1}, y_i$ and the weights $w_2' + \lambda$ in the same way.
5. On the path the weights $w_1'$ of $y_i$ and $x_i$ are equal, and $w_1'(x_0) = 0$. So $w_1'(I') = w_1'(I)$, and no independent set of $M_1$ is heavier. Also $w_2' + \lambda$ has the same sum on $I'$ and on $I$. So $I'$ has the largest weight $w_2' + \lambda$ among all independent sets of $M_2$, and the largest weight $w_2'$ among those with $k + 1$ elements. For each common independent set $J$ with $k + 1$ elements we get $w(J) = w_1'(J) + w_2'(J) \le w_1'(I') + w_2'(I') = w(I')$. So $I'$ is a heaviest one, and $w = w_1' + w_2'$ is a split for the next step.
:::

::: solution exr:mati-random-rainbow
The function `Try` in `examples/C7/matroid` gives, for 1000 graphs in each row:

| $m$ | Connected with 9 colors | With a tree of all colors | Greedy finds one |
| ---: | ---: | ---: | ---: |
| 15 | 104 | 92 | 18 |
| 20 | 359 | 343 | 74 |
| 25 | 554 | 552 | 178 |
| 30 | 766 | 766 | 250 |
| 40 | 918 | 918 | 447 |

If the graph is connected and has all colors, then a tree with all colors exists in nearly all cases. But the greedy choice misses it more often than it finds it. Your numbers will be different, since they depend on the random numbers.
:::

::: solution exr:mati-lean-bound
Split $I$ into $I \cap S$ and $I \setminus S$. Both parts are independent, and an independent subset of a set has at most as many elements as its rank. The sizes and the ranks are in $\mathbb{N} \cup \{\infty\}$, so $E$ may be infinite.

```lean
import Mathlib

/-- The easy half of the matroid intersection theorem. -/
theorem encard_le_eRk_add_eRk {α : Type*} {M₁ M₂ : Matroid α} {E I : Set α}
    (hE : M₂.E = E) (h₁ : M₁.Indep I) (h₂ : M₂.Indep I) (S : Set α) :
    I.encard ≤ M₁.eRk S + M₂.eRk (E \ S) := by
  have hI : I ⊆ E := hE ▸ h₂.subset_ground
  have hS : (I ∩ S).encard ≤ M₁.eRk S :=
    (h₁.subset Set.inter_subset_left).encard_le_eRk_of_subset Set.inter_subset_right
  have hT : (I \ S).encard ≤ M₂.eRk (E \ S) :=
    (h₂.subset Set.sdiff_subset).encard_le_eRk_of_subset (Set.sdiff_subset_sdiff_left hI)
  calc I.encard = (I \ S).encard + (I ∩ S).encard := (Set.encard_sdiff_add_encard_inter I S).symm
    _ ≤ M₂.eRk (E \ S) + M₁.eRk S := add_le_add hT hS
    _ = M₁.eRk S + M₂.eRk (E \ S) := add_comm _ _
```
:::
