---
title: Solutions
---

## Check yourself

::: answer chk:mtd-opening

1. The spanning trees are the eight sets of three edges other than the triangles $abc$ and $cde$. They are the same eight sets as the bases of the vectors: $abd$, $acd$, $bcd$, $abe$, $ace$, $bce$, $ade$, $bde$.
2. Now $e' = a + d$, so the dependent triples are $abc$ and $ade'$; the other eight triples are independent. Every set of four vectors is dependent. The graph with $a = 12$, $b = 13$, $c = 23$, $d = 14$, $e' = 24$ has the triangles $abc$ and $ade'$, and four edges on four vertices always contain a cycle. So it has the same list.
3. In $\{\emptyset, \{x\}, \{y\}\}$ two members of different sizes are $\emptyset$ and a single element, and the element can join $\emptyset$. In the second list, $I = \{z\}$ and $J = \{x, y\}$ fail: neither $\{x, z\}$ nor $\{y, z\}$ is on the list.
:::

::: answer chk:mtd-independence

1. The bases are $abd$, $acd$, $bcd$, $abe$, $ace$, $bce$, $ade$, $bde$. For $B_2 = bce$ and $e = a$ we have $B_2 \setminus B_1 = \{c, e\}$. The choice $f = c$ gives $abe$, a base, and $f = e$ gives $abc$, which is dependent. So only $f = c$ works, and $C(a, bce) = abc$ contains $c$ but not $e$.
2. Each set of two of the edges is a cycle of length 2. So the forests are $\emptyset$, $\{p\}$, $\{q\}$, $\{s\}$, and the cycle matroid is $U_{1,3}$ of @sec:mtd-small: rank 1, with each two elements parallel.
3. No. Over $\mathbb{F}_2$ the last column is $(1, 1)$, equal to the third, so the third and the fourth elements are parallel. Over $\mathbb{Q}$ the columns $(1, 1)$ and $(1, 3)$ are independent, and each two columns are independent. One matroid has a parallel pair and the other does not.
:::

::: answer chk:mtd-rank

1. With $n = 4$: a triangle leaves one vertex with no edge, so $c = 2$ and the rank is $2$. A path with three edges through all vertices has $c = 1$ and rank $3$. A perfect matching has $c = 2$ and rank $2$.
2. If $e \in A$ or $f \in A$ or $e = f$, there is nothing to show. Otherwise apply (R3) to $A \cup \{e\}$ and $A \cup \{f\}$. Their union is $A \cup \{e, f\}$ and their intersection is $A$, so $r(A \cup \{e, f\}) + r(A) \le 2 r(A)$, that is, $r(A \cup \{e, f\}) \le r(A)$. The other inequality is (R2).
3. $r(A \cup B) + r(A \cap B) = 2 + 0 \le 2 + 2$. The independent sets are the sets with at most two elements; this is $U_{2,4}$.
:::

::: answer chk:mtd-circuits

1. The loop $\ell$ at the vertex $1$ gives the circuit $\{\ell\}$, and the triangle gives $\{12, 23, 13\}$. There are no others.
2. $c = a + b$ gives $C(c, abd) = abc$, and $e = a + b + d$ gives $C(e, abd) = abde$.
3. Let $\lambda$ be a relation with support $C_1$ and $\mu$ a relation with support $C_2$, so $\lambda_e \neq 0$ and $\mu_e \neq 0$. The relation $\mu_e \lambda - \lambda_e \mu$ is zero at $e$. It is not the zero relation: some $f \in C_1 \setminus C_2$ exists by (C2), and its coefficient is $\mu_e \lambda_f \neq 0$. Its support lies in $(C_1 \cup C_2) \setminus \{e\}$ and is dependent, so it contains a circuit.
:::

::: answer chk:mtd-closure

1. $\operatorname{cl}(\{a, b\}) = \{a, b, c\}$, $\operatorname{cl}(\{a, d\}) = \{a, d\}$, $\operatorname{cl}(\{c, d\}) = \{c, d, e\}$. The hyperplanes are the flats of rank 2: $abc$, $cde$, $ad$, $ae$, $bd$, $be$.
2. $e \in \operatorname{cl}(\emptyset)$ exactly when $r(\{e\}) = r(\emptyset) = 0$, that is, when $\{e\}$ is dependent. For a flat $F$, $\operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(F) = F$.
3. Let $e \notin \operatorname{cl}(A)$ and $e \in \operatorname{cl}(A \cup \{f\})$. Then $\operatorname{cl}(A) \neq E$, so $\lvert A \rvert \le 1$. If $A = \emptyset$, then $e \in \operatorname{cl}(\{f\}) = \{f\}$, so $e = f$ and $f \in \operatorname{cl}(\{e\})$. If $A = \{x\}$, then $e \neq x$, and $f \in E = \operatorname{cl}(\{x, e\})$. The matroid is $U_{2,3}$.
:::

::: answer chk:mtd-greedy

1. The algorithm takes $a$ and $b$, rejects $c$ (the circuit $abc$), takes $d$ and rejects $e$: the base $abd$ with weight $11$. With $w(c) = 6$ the order is $c, a, b, d, e$. It takes $c$ and $a$, rejects $b$, takes $d$ and rejects $e$: the base $acd$ with weight $13$.
2. All four deadlines are now at most 2, so a set is on time exactly when it has at most two jobs, and $b$ is the only job with deadline 1. The matroid is $U_{2,4}$, and the greedy algorithm returns $\{a, b\}$ with profit $14$.
3. In the difference of the two sums, the last term is $w_n(\lvert X \rvert - \lvert Y \rvert)$. For a base $Y$ it is zero. For an independent $Y$ the bracket is at least 0, but $w_n$ can be negative.
:::

::: answer chk:mtd-transversals

1. The rank is 3, with the base $\{1, 2, 3\}$. The element $4$ lies in no set, so it is a loop. There are no parallel pairs: $\{1, 2\}$ is independent, since $1 \in A_1$ and $2 \in A_2$.
2. The elements $3$ and $4$ lie only in $A_2$, so $\{3, 4\}$ is a circuit. The elements of $\{1, 2, 3\}$ and of $\{1, 2, 4\}$ lie only in $A_1$ and $A_2$, so both sets are dependent, and they are circuits. Every dependent set contains one of these three, so they are all the circuits. The element $5$ lies in no circuit.
3. The order is $1, 2, 5, 4, 3$. The algorithm takes $1$, $2$ and $5$, with $1 \mapsto A_1$, $2 \mapsto A_2$, $5 \mapsto A_3$, and rejects $4$ and $3$. The value is $20$.
:::

::: answer chk:mtd-small

1. Without $a$ the only circuit with three elements is $cde$: the picture is the line $cde$ and the point $b$ off the line. The picture of $M(K_4)$ has six points and four lines with three points each, one for each triangle; each point lies on two lines.
2. $U_{2,3}$ is the cycle matroid of a triangle. $U_{2,4}$ is not a cycle matroid. In it, each three elements form a circuit, so in a graph each three of the four edges would form a triangle. The edges $1, 2, 3$ form a triangle, and the edges $1$ and $2$ meet in a vertex. The edges $1, 2, 4$ also form a triangle, so the edge $4$ joins the other ends of $1$ and $2$, like the edge $3$. Then $\{3, 4\}$ is a circuit, which is false in $U_{2,4}$.
3. $\{a, b, c, c'\}$ has four elements and is not in $\mathcal{H}$, so it is a base. The set $\{a, a', b, b', c\}$ contains $aa'bb' \in \mathcal{H}$, so it is dependent but not a minimal dependent set.
:::

## Exercises

::: solution exr:mtd-u24-bases
The bases are the six sets with two elements: $12$, $13$, $14$, $23$, $24$, $34$. For $B_1 = 12$, $B_2 = 34$ and $e = 1$, both $f = 3$ and $f = 4$ work, since $23$ and $24$ are bases.
:::

::: solution exr:mtd-four-cycle-circuits
The circuits are the cycles of the graph. The edges $a$ and $a'$ form a cycle of length 2. A cycle through more than two vertices must go around $1, 2, 3, 4$, since there are no other edges, and it uses $a$ or $a'$ between $1$ and $2$. So the circuits are $\{a, a'\}$, $\{a, b, c, d\}$ and $\{a', b, c, d\}$. The graph is connected with four vertices, so the rank is $4 - 1 = 3$.
:::

::: solution exr:mtd-triangle-ranks
The graph is connected with three vertices, so the rank of $E$ is 2. The empty set has rank 0. A set has rank 1 if it is a single edge or the parallel pair $\{a, a'\}$: these are five sets. Each of the other ten sets contains two edges that are not parallel, and two such edges form a forest, so its rank is 2. The flats are $\emptyset$, $\{a, a'\}$, $\{b\}$, $\{c\}$ and $E$. The set $\{a\}$ is not a flat, since $a'$ does not raise its rank. Each set of rank 2 has the closure $E$.
:::

::: solution exr:mtd-vector-loops
The element $2$ is a loop. The vectors of $1$, $3$, $6$ are nonzero multiples of $(1, 2, 0)$, so $\{1, 3\}$, $\{1, 6\}$ and $\{3, 6\}$ are parallel pairs. The vector of $5$ is $(1, 2, 0) + (0, 1, 1)$, so all vectors lie in the span of $(1, 2, 0)$ and $(0, 1, 1)$, and the rank is 2. The circuits are $\{2\}$, the three parallel pairs, and the sets $\{x, 4, 5\}$ for $x \in \{1, 3, 6\}$. A set with no loop and no parallel pair has at most one element of $\{1, 3, 6\}$, so it lies in some $\{x, 4, 5\}$. Each such set with three elements is dependent, since the rank is 2, and its pairs are independent.
:::

::: solution exr:mtd-uniform-flats
Let $k \ge 1$. A set $A$ with $\lvert A \rvert < k$ has rank $\lvert A \rvert$, and each $e \notin A$ raises the rank to $\lvert A \rvert + 1 \le k$. So $A$ is a flat. A set with at least $k$ elements has rank $k = r(E)$, so its closure is $E$. The flats are the sets with fewer than $k$ elements, and $E$. The hyperplanes are the sets with $k - 1$ elements. For $k = 0$ each element is a loop, the only flat is $E$, and there are no hyperplanes.
:::

::: solution exr:mtd-symmetric-exchange
Let $C = C(e, B_2)$ be the fundamental circuit of $e$ in $B_2 \cup \{e\}$. The set $B_1 \setminus \{e\}$ does not span $e$, since $B_1$ is independent. If each element of $C \setminus \{e\}$ were in $\operatorname{cl}(B_1 \setminus \{e\})$, then $e \in \operatorname{cl}(C \setminus \{e\}) \subseteq \operatorname{cl}(B_1 \setminus \{e\})$, since $C$ is a circuit; this is false. So some $f \in C \setminus \{e\}$ is not in $\operatorname{cl}(B_1 \setminus \{e\})$. Then $f \in B_2$, and $f \notin B_1$, since $B_1 \setminus \{e\} \subseteq \operatorname{cl}(B_1 \setminus \{e\})$ and $f \neq e$. Since $f$ raises the rank of $B_1 \setminus \{e\}$, the set $(B_1 \setminus \{e\}) \cup \{f\}$ is independent with $r$ elements, so it is a base. Since $f \in C(e, B_2)$, the set $(B_2 \setminus \{f\}) \cup \{e\}$ is a base by @prop:mtd-fundamental.
:::

::: solution exr:mtd-hyperplanes
(H1): $r(E) \neq r(E) - 1$. (H2): if $H_1 \subsetneq H_2$, then $r(H_1) < r(H_2)$ by @prop:mtd-flats, but both have rank $r(E) - 1$. (H3): let $F = H_1 \cap H_2$, a flat. Since $H_1 \neq H_2$, (H2) gives $F \neq H_1$, so $r(F) < r(H_1) = r(E) - 1$. The flat $G = \operatorname{cl}(F \cup \{e\})$ has rank at most $r(F) + 1 \le r(E) - 1$, so $r(G) \le r(E) - 1$. Let $I$ be a base of $G$. By part 1 of @prop:mtd-bases, $I$ lies in a base $B$ of $M$, and $\lvert I \rvert \le r(E) - 1$. Take $J$ with $I \subseteq J \subseteq B$ and $\lvert J \rvert = r(E) - 1$, and let $H_3 = \operatorname{cl}(J)$. It is a flat of rank $r(E) - 1$, so a hyperplane. Since $r(I) = r(G)$, we have $G \subseteq \operatorname{cl}(I) \subseteq \operatorname{cl}(J) = H_3$, so $H_3$ contains $(H_1 \cap H_2) \cup \{e\}$. In $M(K_4)$ the triangles $\{12, 13, 23\}$ and $\{12, 14, 24\}$ meet in $\{12\}$, and the edge in neither is $34$. The hyperplane $\{12, 34\}$ contains both.
:::

::: solution exr:mtd-graph-closure
By @sec:mtd-closure, an edge $e \notin A$ lies in $\operatorname{cl}(A)$ exactly when some circuit $C$ has $e \in C \subseteq A \cup \{e\}$. The circuits of $M(G)$ are the cycles. A loop $e$ is a cycle by itself. Let $e$ have two different ends $u$ and $v$. A cycle through $e$ inside $A \cup \{e\}$ is $e$ together with a path from $v$ to $u$ in $A$. Such a path exists exactly when $u$ and $v$ lie in one component of $(V, A)$. So $\operatorname{cl}(A)$ is $A$ together with the loops and the edges whose ends lie in one component of $(V, A)$. So a set $F$ is a flat exactly when it holds all loops and each edge whose two ends lie in one component of $(V, F)$. In other words, let the blocks be the vertex sets of the components of $(V, F)$; then $F$ is a flat exactly when it is the set of all edges whose ends lie in one block.
:::

::: solution exr:mtd-parallel-classes
Let $e \notin L$. Then $r(\{e\}) = 1$, and $\operatorname{cl}(\{e\})$ is a flat of rank 1 that contains $e$. If $F$ is a flat of rank 1 with $e \in F$, then $\operatorname{cl}(\{e\}) \subseteq F$, and both flats have rank 1. By @prop:mtd-flats a flat strictly inside $F$ has smaller rank, so $F = \operatorname{cl}(\{e\})$. So each element outside $L$ lies in exactly one flat of rank 1. Each flat $F$ of rank 1 contains $L = \operatorname{cl}(\emptyset)$ and differs from it, since $r(L) = 0$. So the sets $F \setminus L$ are nonempty, and they partition $E \setminus L$. For different $e, f \notin L$: they lie in one part exactly when $f \in \operatorname{cl}(\{e\})$, that is, $r(\{e, f\}) = 1$. This means that $\{e, f\}$ is dependent, and since neither element is a loop, that $\{e, f\}$ is a circuit. When $M$ is simple, $L = \emptyset$ and each part has one element.
:::

::: solution exr:mtd-partition-transversal
Let the family hold $k_i$ copies of $E_i$ for each $i$. An element of $E_i$ lies only in the copies of $E_i$, since the blocks are disjoint. If a matching covers $I$, the elements of $I \cap E_i$ go to different copies of $E_i$, so $\lvert I \cap E_i \rvert \le k_i$. Conversely, if $\lvert I \cap E_i \rvert \le k_i$ for each $i$, send the elements of $I \cap E_i$ to different copies of $E_i$. So the independent sets are the partial transversals of this family, and @thm:mtd-transversal shows that they form a matroid.
:::

::: solution exr:mtd-uniform-transversal
Take the family of $k$ copies of $\{1, \dots, n\}$. Each element lies in all $k$ sets. So a set is a partial transversal exactly when it has at most $k$ elements: send its elements to different copies. These are the independent sets of $U_{k,n}$. For $k = 0$ the family is empty, and only $\emptyset$ is a partial transversal.
:::

::: solution exr:mtd-small-count
Code a family as a bit mask with $2^n$ bits, one for each subset. For $n \le 4$ there are at most $2^{16}$ families, so we test all of them. A family passes if it holds $\emptyset$, holds each subset of each member, and has (I3) for each pair of members. Two families are isomorphic if a permutation of $\{1, \dots, n\}$ maps one to the other; take as the canonical form the least mask over all $n!$ permutations, and count the different canonical forms. The Go package `examples/D13/matroid` does this in `AllMatroids` and `IsoClasses`, and its tests check the results. The numbers of families with the three laws are $1, 2, 5, 16, 68$ for $n = 0, \dots, 4$. Up to isomorphism they are $1, 2, 4, 8, 17$. For $n = 4$ the ranks $0, 1, 2, 3, 4$ give $1, 4, 7, 4, 1$ classes. For example, the four classes of rank 1 are one class of parallel elements with $1, 2, 3$ or $4$ members, and the rest loops.
:::

::: solution exr:mtd-greedy-min
Apply @thm:mtd-greedy to the weight $-w$. Sorting by $-w$ from the largest is sorting by $w$ from the smallest, so the algorithm of the exercise is the greedy algorithm for $-w$. It returns a base $X$ with $-w(X) \ge -w(B)$, that is, $w(X) \le w(B)$, for each base $B$. In a connected graph the bases of $M(G)$ are the spanning trees, and $X \cup \{e\}$ is a forest exactly when the ends of $e$ lie in different components of $(V, X)$. So Kruskal's algorithm (@alg:kruskal) is this greedy algorithm, and it returns a minimum spanning tree. It does not find an independent set of smallest weight in general: if all weights are positive, then $\emptyset$ has the smallest weight 0, but the algorithm returns a base. If all weights are at most 0, the last statement of @thm:mtd-greedy for $-w \ge 0$ shows that it does.
:::

::: solution exr:mtd-k4-not-transversal
Suppose that $M(K_4)$ is the transversal matroid of $A_1, \dots, A_m$. For a set $S$ of edges let $N(S) = \bigcup_{e \in S} N(e)$, the neighbours of $S$ in the bipartite graph $\Delta$. Hall's theorem (@thm:hall), for the part of $\Delta$ at the vertices $S$, says: $S$ is independent exactly when $\lvert N(S') \rvert \ge \lvert S' \rvert$ for each $S' \subseteq S$.

Let $T$ be a triangle. It is dependent, and its proper subsets are independent. So the subset $S'$ that breaks Hall's condition is $T$ itself, and $\lvert N(T) \rvert \le 2$. Each pair in $T$ is independent, so $\lvert N(T) \rvert \ge 2$. So $P_T = N(T)$ is a set of two indices.

Suppose some edge, say $12$, has $\lvert N(12) \rvert = 2$. It lies in the triangles $T = \{12, 13, 23\}$ and $T' = \{12, 14, 24\}$, so $N(12) \subseteq P_T \cap P_{T'}$ forces $P_T = P_{T'} = N(12)$. Then the edges $13$, $14$, $23$ all have their indices in this set of two indices. But $\{13, 14, 23\}$ is a path, so a spanning tree, and an independent set of three edges needs three indices, a contradiction. By symmetry each edge has at most one index, and exactly one, since there are no loops. Now the three edges of a triangle $T$ have pairwise different indices, since each pair is independent. These are three indices inside the set $P_T$ of two, a contradiction.
:::

::: solution exr:mtd-greedy-bottleneck
Part 1. Let $x \in B$ have the smallest weight in $B$, and suppose that a base $B'$ has all weights greater than $w(x)$. Then $x \notin B'$, so $x \in B \setminus B'$. By part 2 of @prop:mtd-bases some $f \in B' \setminus B$ makes $(B \setminus \{x\}) \cup \{f\}$ a base. Its weight is $w(B) - w(x) + w(f) > w(B)$, against the choice of $B$.

Part 2. Let the greedy algorithm take $x_1, x_2, \dots, x_r$ in this order, with $w(x_i) = b_i$. Suppose $c_i > b_i$ for some $i$. Let $J$ be the set of the $i$ elements of the other base with the weights $c_1, \dots, c_i$, all at least $c_i$, and let $I = \{x_1, \dots, x_{i-1}\}$. By (I3) some $e \in J \setminus I$ makes $I \cup \{e\}$ independent. Its weight is at least $c_i > b_i$, so the algorithm looks at $e$ before $x_i$. At that moment it holds a subset of $I$, and adding $e$ gives a subset of $I \cup \{e\}$, which is independent. So the algorithm takes $e$, and $e$ is one of $x_1, \dots, x_{i-1}$, that is, $e \in I$. This is false. Part 2 with $i = r$ gives part 1 again for the greedy base.
:::

::: solution exr:mtd-matching-matroid
Call $S$ matchable if some matching covers it. (I1) and (I2) are clear. Let $I$ and $J$ be matchable with $\lvert I \rvert < \lvert J \rvert$, with matchings $M_I$ and $M_J$ that cover them. If $M_I$ covers some $x \in J \setminus I$, then $I \cup \{x\}$ is matchable. So suppose that each $x \in J \setminus I$ is free for $M_I$. Let $H$ be the graph with the edges $M_I \mathbin{\triangle} M_J$; its components are paths and cycles whose edges alternate. A vertex $x \in J \setminus I$ is covered by an edge of $M_J$ that is not in $M_I$, and by no edge of $M_I$, so $x$ has degree 1 in $H$. Let $P_x$ be the path of $H$ that starts at $x$, and $y$ its other end. The end $y$ is free for the matching to which the last edge of $P_x$ does not belong, as in the proof of @thm:mtd-transversal. Then $M' = M_I \mathbin{\triangle} E(P_x)$ is a matching.

If the last edge of $P_x$ is in $M_J$, then $y$ is free for $M_I$, and $M'$ covers the vertices of $M_I$ and also $x$ and $y$. So $I \cup \{x\}$ is matchable. If the last edge is in $M_I$, then $M'$ covers the vertices of $M_I$ and $x$, but not $y$. If $y \notin I$, again $I \cup \{x\}$ is matchable. In the remaining case $y \in I$, and $y$ is free for $M_J$, so $y \in I \setminus J$.

So if no $x \in J \setminus I$ can be added to $I$, each $x \in J \setminus I$ is the end of a path $P_x$ whose other end lies in $I \setminus J$. Different $x$ give different paths, since a path has two ends and its second end is not in $J \setminus I$. So $\lvert J \setminus I \rvert \le \lvert I \setminus J \rvert$, and $\lvert J \rvert \le \lvert I \rvert$, a contradiction. The result is due to Edmonds and Fulkerson [@edmondsfulkerson1965].
:::

::: solution exr:mtd-rado
Part 1. Let $t_1, \dots, t_m$ be different elements with $t_i \in A_i$ that form an independent set. For each $K$ the set $\{t_i : i \in K\}$ is independent, lies in $A(K)$ and has $\lvert K \rvert$ elements, so $r(A(K)) \ge \lvert K \rvert$.

Part 2. If the condition fails after $A_1$ is replaced by $A_1 \setminus \{x\}$, the failing set of indices contains $1$. So some $K \subseteq \{2, \dots, m\}$ has $r(X) \le \lvert K \rvert$ for $X = (A_1 \setminus \{x\}) \cup A(K)$. If it also fails for $y$, some $L \subseteq \{2, \dots, m\}$ has $r(Y) \le \lvert L \rvert$ for $Y = (A_1 \setminus \{y\}) \cup A(L)$. Since $x \neq y$, we get $X \cup Y = A_1 \cup A(K \cup L)$, and $X \cap Y \supseteq A(K \cap L)$. By (R2), (R3) and the condition for $\{1\} \cup K \cup L$ and for $K \cap L$:
$$ 1 + \lvert K \cup L \rvert + \lvert K \cap L \rvert \le r(X \cup Y) + r(X \cap Y) \le r(X) + r(Y) \le \lvert K \rvert + \lvert L \rvert . $$
The left side is $1 + \lvert K \rvert + \lvert L \rvert$, a contradiction.

Part 3. The same holds for each $A_i$ in place of $A_1$. Each step keeps the condition and makes one set smaller, so after finitely many steps no set has two elements. The condition for $K = \{i\}$ gives $r(A_i) \ge 1$, so each set is now a single element $\{t_i\}$, with $t_i$ in the old $A_i$. The condition for $K = \{1, \dots, m\}$ says that $\{t_1, \dots, t_m\}$ has rank at least $m$. It has at most $m$ elements, so the $t_i$ are different and form an independent set: an independent transversal.

Part 4. In the free matroid $r(X) = \lvert X \rvert$, and the theorem says that $(A_1, \dots, A_m)$ has a transversal exactly when $\lvert A(K) \rvert \ge \lvert K \rvert$ for each $K$. This is Hall's theorem (@thm:hall) for the bipartite graph $\Delta$, with the side $\{1, \dots, m\}$.
:::

::: solution exr:mtd-lean-uniform
Take an element $e$ of $J$ that is not in $I$; it exists since $J$ has more elements. Then $I \cup \{e\}$ has $\lvert I \rvert + 1 \le \lvert J \rvert \le k$ elements, and it lies in $E$ since $e \in J \subseteq E$ and $I \subseteq E$.

```lean
import Mathlib

open Finset

abbrev unifIndep {α : Type*} (E : Set α) (k : ℕ) (I : Finset α) : Prop :=
  I.card ≤ k ∧ (I : Set α) ⊆ E

theorem unifIndep_aug {α : Type*} [DecidableEq α] (E : Set α) (k : ℕ) ⦃I J : Finset α⦄
    (hI : unifIndep E k I) (hJ : unifIndep E k J) (hIJ : I.card < J.card) :
    ∃ e ∈ J, e ∉ I ∧ unifIndep E k (insert e I) := by
  obtain ⟨hJk, hJE⟩ := hJ
  obtain ⟨e, heJ, heI⟩ := exists_mem_notMem_of_card_lt_card hIJ
  refine ⟨e, heJ, heI, ?_, ?_⟩
  · rw [card_insert_of_notMem heI]
    omega
  · rw [coe_insert]
    exact Set.insert_subset (hJE (mem_coe.2 heJ)) hI.2

/-- The uniform matroid of rank `k` on `E`, built from its independent sets. -/
def unif {α : Type*} [DecidableEq α] (E : Set α) (k : ℕ) : IndepMatroid α :=
  IndepMatroid.ofFinset E (unifIndep E k) ⟨by simp, by simp⟩
    (fun _ _ hJ hIJ => ⟨(card_le_card hIJ).trans hJ.1, (coe_subset.2 hIJ).trans hJ.2⟩)
    (unifIndep_aug E k) (fun _ hI => hI.2)
```
:::
