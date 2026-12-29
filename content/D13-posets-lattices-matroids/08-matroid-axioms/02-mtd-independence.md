---
title: Independent sets and bases
---

This section turns the three laws of @sec:mtd-opening into a definition. It proves that vectors and the edges of a graph obey them, and it proves the first consequence: all bases of a matroid have the same size, and two bases can exchange elements.

In this chapter every matroid is finite. For a set $A$ and an element $e$ we write $A \cup \{e\}$ and $A \setminus \{e\}$, and $\lvert A \rvert$ is the number of elements of $A$.

## The definition

The word matroid has its home in D12, Section 7.5. We give the definition again here, in the form that this chapter uses.

::: definition def:mtd-matroid (Matroid) {lean="none: Mathlib has the structure `Matroid` and the constructor `IndepMatroid.ofFinset`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
A matroid $M$ is a pair $(E, \mathcal{I})$ of a finite set $E$ and a family $\mathcal{I}$ of subsets of $E$ with three laws:

1. (I1) $\emptyset \in \mathcal{I}$;
2. (I2) if $J \in \mathcal{I}$ and $I \subseteq J$, then $I \in \mathcal{I}$;
3. (I3) if $I, J \in \mathcal{I}$ and $\lvert I \rvert < \lvert J \rvert$, then some $e \in J \setminus I$ has $I \cup \{e\} \in \mathcal{I}$.

The set $E$ is the *ground set* of $M$. The members of $\mathcal{I}$ are the *independent sets*, and the other subsets of $E$ are the *dependent sets*. A maximal independent set, one that is not contained in a larger independent set, is a *base* of $M$.
:::

Law (I3) is the *augmentation law*. Two matroids $(E, \mathcal{I})$ and $(E', \mathcal{I}')$ are *isomorphic* if a bijection $\sigma : E \to E'$ maps $\mathcal{I}$ onto $\mathcal{I}'$. In @sec:mtd-opening the vectors and the edges gave isomorphic matroids, with the bijection that keeps the names.

Each set $E$ has two matroids that need no extra data; for $E = \emptyset$ they are the same. In the *free matroid* every subset is independent, and $E$ is the only base. In the *trivial matroid* only $\emptyset$ is independent, and $\emptyset$ is the only base. Both obey the three laws: (I3) holds in the trivial matroid since no two independent sets have different sizes.

## Vectors

Vectors can repeat in a list, and a list with a repeated vector is dependent. So we let a map choose the vectors.

::: proposition prop:mtd-vectors (Vector matroids) {lean="none: Mathlib has no matroid of a family of vectors at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $\mathbb{K}$ be a field, let $V$ be a vector space over $\mathbb{K}$, and let $\varphi : E \to V$ be a map on a finite set $E$. Call $A \subseteq E$ independent if the vectors $\varphi(e)$ for $e \in A$ are pairwise different and linearly independent. These sets are the independent sets of a matroid $M[\varphi]$ on $E$.
:::

::: proof
The empty family of vectors is independent, so (I1) holds. A subfamily of an independent family is independent, so (I2) holds. For (I3), let $I$ and $J$ be independent with $\lvert I \rvert < \lvert J \rvert$. Suppose that no $e \in J \setminus I$ has $I \cup \{e\}$ independent. Let $W$ be the [[span|span]] of the vectors $\varphi(i)$ for $i \in I$. We show that $\varphi(e) \in W$ for each $e \in J$. For $e \in I$ this is clear. Let $e \in J \setminus I$. If $\varphi(e) = \varphi(i)$ for some $i \in I$, then $\varphi(e) \in W$. If not, the vectors of $I \cup \{e\}$ are pairwise different and dependent. Then the vector $\varphi(e)$ lies in $W$, since otherwise @prop:add-vector would make the vectors of $I \cup \{e\}$ independent. So the $\lvert J \rvert$ independent vectors $\varphi(e)$ for $e \in J$ lie in the span of the $\lvert I \rvert$ vectors $\varphi(i)$ for $i \in I$. The exchange lemma (@thm:exchange) gives $\lvert J \rvert \le \lvert I \rvert$, a contradiction.
:::

The proof uses only the rules of a field, so it holds over $\mathbb{Q}$, over $\mathbb{R}$ and over each finite field $\mathbb{F}_p$. Most often $\varphi$ sends $e$ to the column $e$ of a matrix $A$ with $m$ rows over $\mathbb{K}$. We then write $M[A]$ for the matroid of the columns of $A$. A matroid that is isomorphic to some $M[A]$ over $\mathbb{K}$ is *representable over* $\mathbb{K}$. The same matroid can come from different vectors. The matroid of @eq:mtd-five-vectors is also the matroid of the five columns $u_j - u_i$ of the graph in @sec:mtd-opening.

## Graphs

Now let $G$ be a graph with a finite set $V$ of vertices and a finite set $E$ of edges, where loops and parallel edges are allowed: $G$ is a [[multigraph|multigraph]]. Recall from D1 that in a multigraph a loop is a [[graph-cycle|cycle]] of length 1, and two parallel edges form a cycle of length 2 (@def:cycle and the remark after it). A set of edges is a *forest* if it contains no cycle in this sense. So a forest has no loop and no two parallel edges.

To link edges to vectors, give each edge $e$ an order of its two ends, say from $v$ to $w$, and put
$$ x_e = u_w - u_v \in \mathbb{K}^V , $$ {#eq:mtd-edge-vector}
where $u_v$ is the unit vector of the vertex $v$. A loop has $v = w$ and $x_e = 0$. The vectors $x_e$ are the columns of an oriented [[incidence-matrix|incidence matrix]] of $G$.

::: proposition prop:mtd-graphs (Cycle matroids) {lean="none: Mathlib has no matroid of a graph at commit fc4f59e577f; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $G$ be a multigraph with edge set $E$, and let $\mathbb{K}$ be a field. A set $A \subseteq E$ is a forest exactly when the vectors $x_e$ of @eq:mtd-edge-vector for $e \in A$ are pairwise different and linearly independent over $\mathbb{K}$. So the forests of $G$ are the independent sets of a matroid on $E$. This matroid is the *cycle matroid* $M(G)$. It does not depend on the order of the ends of the edges or on the field.
:::

::: proof
First let $A$ contain a cycle $v_0, e_1, v_1, \dots, e_k, v_k = v_0$ with $k \ge 1$ different edges. Put $\varepsilon_i = 1$ if $e_i$ goes from $v_{i-1}$ to $v_i$ in the chosen order, and $\varepsilon_i = -1$ if not. Then $\varepsilon_i x_{e_i} = u_{v_i} - u_{v_{i-1}}$, and
$$ \sum_{i=1}^{k} \varepsilon_i x_{e_i} = \sum_{i=1}^{k} \left( u_{v_i} - u_{v_{i-1}} \right) = u_{v_k} - u_{v_0} = 0 . $$
This is a relation with nonzero coefficients, so the vectors of $A$ are not independent. (For $k = 1$ it says that a loop has $x_e = 0$. For $k = 2$ the two vectors are equal or opposite.)

Next let the vectors of $A$ be dependent: either two of them are equal, or some coefficients $c_e$, not all zero, give $\sum_{e \in A} c_e x_e = 0$. Two equal vectors give a relation $x_e - x_f = 0$, so in both cases we have such a relation. Let $S$ be the set of the edges with $c_e \neq 0$. If $S$ holds a loop, $A$ contains a cycle. If not, look at the coordinate of a vertex $v$ in the relation. It is a sum of the numbers $\pm c_e$ over the edges $e \in S$ with an end at $v$, and it is zero. A sum with one nonzero term is not zero. So each vertex that is an end of an edge of $S$ is an end of at least two edges of $S$. Take a path $v_0, e_1, v_1, \dots, e_k, v_k$ with edges in $S$, different vertices, and the largest number $k \ge 1$ of edges. The vertex $v_k$ is the end of an edge $f \in S$ with $f \neq e_k$. Let $w$ be the other end of $f$. If $w$ were not on the path, the path would grow with $f$. So $w = v_i$ with $i < k$, and $v_i, e_{i+1}, \dots, e_k, v_k, f, v_i$ is a cycle in $S$ of length $k - i + 1 \ge 2$. In both cases $A$ contains a cycle.

So the forests are exactly the independent sets of the vector matroid $M[x]$ of @prop:mtd-vectors, and they form a matroid. The description by forests uses neither the orders nor the field.
:::

The proof also gives a direct reason for (I3), with no vectors. By @prop:tree-forest-edges a forest with $m$ edges on the $n$ vertices of $G$ has $n - m$ components. If $\lvert I \rvert < \lvert J \rvert$ for two forests, then $I$ has more components than $J$. Suppose that no edge of $J$ joins two components of $I$. Then each component of $J$ lies inside one component of $I$, and $I$ has at most as many components as $J$, which is false. So some edge $e \in J$ joins two components of $I$. This edge is not in $I$, and $I \cup \{e\}$ is a forest.

The bases of $M(G)$ are the maximal forests. If $G$ is connected, they are the [[spanning-tree|spanning trees]] of $G$ (@def:spanning-tree). In general a base is a spanning tree in each [[connected-component|component]] of $G$.

::: example ex:mtd-matchings-not (A family that is not a matroid)
Not every family that obeys (I1) and (I2) is a matroid. Let $G$ be the path with the four vertices $1, 2, 3, 4$ and the edges $y = 12$, $x = 23$, $z = 34$. A [[matching|matching]] is a set of edges with no common end, and the matchings of $G$ are the five sets of @eq:mtd-bad-list. They contain $\emptyset$, and a subset of a matching is a matching. But (I3) fails for $I = \{x\}$ and $J = \{y, z\}$: the edge $y$ shares the end $2$ with $x$, and $z$ shares the end $3$. So the matchings of a graph do not form a matroid in general. The sets of *vertices* that a matching covers do form one, as @sec:mtd-transversals and @exr:mtd-matching-matroid show.
:::

## Bases and exchange

::: proposition prop:mtd-bases (Bases) {lean="none: Mathlib has `Matroid.IsBase.exchange` and `Matroid.IsBase.ncard_eq_ncard_of_isBase`; planned for Math3/D13/Ch08Matroid.lean, which is not written yet"}
Let $M$ be a matroid on $E$, and let $B_1$ and $B_2$ be bases of $M$.

1. $\lvert B_1 \rvert = \lvert B_2 \rvert$. Each independent set lies in a base, so it has at most $\lvert B_1 \rvert$ elements, and an independent set with $\lvert B_1 \rvert$ elements is a base.
2. For each $e \in B_1 \setminus B_2$ some $f \in B_2 \setminus B_1$ makes $(B_1 \setminus \{e\}) \cup \{f\}$ a base.
3. For each $e \in B_1 \setminus B_2$ some $f \in B_2 \setminus B_1$ makes $(B_2 \setminus \{f\}) \cup \{e\}$ a base.
:::

::: proof
Part 1. If $\lvert B_1 \rvert < \lvert B_2 \rvert$, then (I3) gives $e \in B_2 \setminus B_1$ with $B_1 \cup \{e\}$ independent, and $B_1$ is not maximal. So $\lvert B_1 \rvert \ge \lvert B_2 \rvert$, and by symmetry the two sizes are equal; call the size $r$. An independent set $I$ that is not a base lies in a larger independent set. Since $E$ is finite, after a finite number of steps we reach a base that contains $I$. So $\lvert I \rvert \le r$. If $\lvert I \rvert = r$, the base that contains $I$ has $r$ elements too, and it is $I$.

Part 2. The set $B_1 \setminus \{e\}$ is independent by (I2) and has $r - 1 < \lvert B_2 \rvert$ elements. By (I3) some $f \in B_2 \setminus (B_1 \setminus \{e\})$ makes $(B_1 \setminus \{e\}) \cup \{f\}$ independent. Since $e \notin B_2$, we have $f \neq e$, so $f \in B_2 \setminus B_1$. The new set is independent with $r$ elements, so it is a base by part 1.

Part 3. Start with $I_0 = (B_1 \cap B_2) \cup \{e\}$, which is independent as a subset of $B_1$. While $\lvert I_j \rvert < r = \lvert B_2 \rvert$, (I3) gives an element of $B_2 \setminus I_j$ that we add to get $I_{j+1}$. We stop with an independent set $I$ with $r$ elements and $(B_1 \cap B_2) \cup \{e\} \subseteq I \subseteq B_2 \cup \{e\}$. It is a base by part 1. The set $B_2 \cup \{e\}$ has $r + 1$ elements, so $I = (B_2 \cup \{e\}) \setminus \{f\}$ for one element $f$. Here $f \neq e$ since $e \in I$, and $f \notin B_1 \cap B_2$ since $B_1 \cap B_2 \subseteq I$. So $f \in B_2 \setminus B_1$, and $I = (B_2 \setminus \{f\}) \cup \{e\}$.
:::

The common size of the bases is the *rank* $r(M)$ of $M$. For a vector matroid it is the dimension of the span of all the vectors. For a cycle matroid it is $n - c$, where $n$ is the number of vertices and $c$ the number of components of $G$ (@prop:tree-forest-edges).

Part 2 says: remove $e$ from $B_1$ and repair with an element of $B_2$. Part 3 says: put $e$ into $B_2$ and repair by removing an element of $B_2$. For spanning trees, part 2 is the step of D1 in which a tree loses an edge, falls into two parts, and an edge of the other tree joins them. Part 3 is the step in which an edge closes one cycle with a tree (@prop:tree-exchange), and an edge of that cycle is removed. @fig:mtd-exchange shows both steps with the same pair $e$, $f$. The proofs of the two parts can give different elements $f$. @exr:mtd-symmetric-exchange shows that some $f$ always serves both parts at the same time.

::: figure fig:mtd-exchange {fig=d13-mtd-exchange width=0.95}
Exchange in two spanning trees of a grid graph with six vertices and seven edges. First: the tree $B_1$ (thick) and the edge $e \in B_1 \setminus B_2$. Second: the tree $B_2$ (thick) and the edge $f \in B_2 \setminus B_1$. Third: $(B_1 \setminus \{e\}) \cup \{f\}$; removing $e$ cuts $B_1$ into two parts, and $f$ joins them. Fourth: $(B_2 \setminus \{f\}) \cup \{e\}$; the edge $e$ closes a cycle with $B_2$, and $f$ lies on it. Both new sets are spanning trees.
:::

A matroid is fixed by its bases: the independent sets are the subsets of the bases. Conversely, a nonempty family $\mathcal{B}$ of subsets of $E$ in which part 2 holds is the family of bases of a matroid on $E$. We use only the direction proved above. The converse is proved in Oxley's book [@oxley2011, Chapter 1], and the volume does not prove it.

::: check chk:mtd-independence

1. List the bases of the matroid of @sec:mtd-opening, and check part 3 of @prop:mtd-bases for $B_1 = abd$, $B_2 = bce$ and $e = a$.
2. The graph with two vertices and three parallel edges $p, q, s$ has which forests? Describe its cycle matroid.
3. The columns of the matrix with rows $(1, 0, 1, 1)$ and $(0, 1, 1, 3)$ over $\mathbb{F}_2$ and over $\mathbb{Q}$ give two matroids on four elements. Are they the same?
:::
