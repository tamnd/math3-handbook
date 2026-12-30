---
title: Examples
---

By @thm:glt-correspondence, each matroid gives a geometric lattice. This section finds the lattices of four families of matroids: free matroids, graphs, vectors and points of an affine space. Then it shows that each interval of a geometric lattice is again geometric.

## Graphs and their bond lattices

Let $G$ be a multigraph with the vertex set $V$. For a set $F$ of edges, let $\pi(F)$ be the partition of $V$ into the components of the graph $(V, F)$. For a partition $\sigma$ of $V$, let $E(\sigma)$ be the set of the edges of $G$, loops included, whose ends lie in one block of $\sigma$.

::: definition def:glt-bond-lattice (Bond lattice) {lean="none: Mathlib has `Finpartition`, but no bond lattices; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $G$ be a multigraph with the vertex set $V$. The **bond lattice** $L_G$ is the set of the partitions $\sigma$ of $V$ such that each block of $\sigma$ induces a connected subgraph of $G$, ordered by refinement.
:::

The partition into single points is in $L_G$, and so is $\pi(F)$ for each set $F$ of edges, since each component of $(V, F)$ is connected by edges of $G$. For the complete graph $K_n$ each block is connected, so $L_{K_n} = \Pi_n$. For a graph with no edges, $L_G$ has one element. D2 meets the bond lattice in @exr:mob-rota-chromatic.

::: proposition prop:glt-examples (Four lattices of flats) {lean="none: Mathlib has `Matroid.IsFlat`, `Finpartition` and `Submodule`, but not these statements; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}

1. The lattice of flats of the free matroid $U_{n,n}$ is the Boolean lattice $B_n$.
2. For each multigraph $G$, the map $F \mapsto \pi(F)$ is an isomorphism from $L(M(G))$ onto $L_G$, with the inverse $\sigma \mapsto E(\sigma)$. In particular $L(M(K_n)) \cong \Pi_n$.
3. Let $p$ be a prime and $n \ge 0$, and let $N$ be the vector matroid of the nonzero vectors of $\mathbb{F}_p^n$. Then $U \mapsto U \setminus \{0\}$ is an isomorphism from the lattice $L_n(p)$ of the subspaces of $\mathbb{F}_p^n$ onto $L(N)$.
4. Let $p$ be a prime and $n \ge 0$, and let $A_n(p)$ be the matroid on the points $x$ of $\mathbb{F}_p^n$ in which a set is independent when the vectors $(1, x)$ of $\mathbb{F}_p^{n+1}$ are linearly independent. Its flats are the affine subspaces of $\mathbb{F}_p^n$ and the empty set.

So $\Pi_n$, $L_G$ and $L_n(p)$ are geometric lattices, and so are the affine subspaces, together with $\emptyset$, ordered by inclusion.
:::

::: proof
Part 1. In $U_{n,n}$ each set is independent, so $r(A) = \lvert A \rvert$ and each set is a flat.

Part 2. Each block of $\pi(F)$ is connected by edges of $F$, so $\pi(F) \in L_G$. By @eq:mtd-graph-rank, an edge raises the rank of a set $A$ exactly when it joins two components of $(V, A)$. Let $F$ be a flat. Each edge of $F$ has its ends in one component, and the loops of $G$ lie in $\operatorname{cl}(\emptyset) \subseteq F$. So $F \subseteq E(\pi(F))$. An edge of $E(\pi(F))$ does not join two components of $(V, F)$, so it lies in $\operatorname{cl}(F) = F$. Hence $E(\pi(F)) = F$.

Now let $\sigma \in L_G$. Each block $B$ of $\sigma$ induces a connected subgraph, and all edges of this subgraph lie in $E(\sigma)$. So the components of $(V, E(\sigma))$ are the blocks of $\sigma$, and $\pi(E(\sigma)) = \sigma$. An edge outside $E(\sigma)$ joins two blocks, which are two components, so it raises the rank. So $E(\sigma)$ is a flat. The two maps are inverse bijections. They keep the order: $F \subseteq F'$ gives $\pi(F) \le \pi(F')$, and $\sigma \le \tau$ gives $E(\sigma) \subseteq E(\tau)$.

Part 3. For a set $A$ of nonzero vectors and a nonzero vector $e$, $r(A \cup \{e\}) = r(A)$ exactly when $e$ lies in the span of $A$. So $\operatorname{cl}(A) = \operatorname{span}(A) \setminus \{0\}$. The flats are the sets $U \setminus \{0\}$ for the subspaces $U$, and $U$ is the span of $U \setminus \{0\}$. So the map is a bijection, and it keeps the order in both directions.

Part 4. Write $\hat{x} = (1, x)$. These vectors are not zero, so the empty set is the flat $\operatorname{cl}(\emptyset)$. Let $A \neq \emptyset$. A vector $\hat{x}$ lies in the span of the $\hat{a}$, $a \in A$, exactly when $x = \sum_{a} \lambda_a a$ with $\sum_a \lambda_a = 1$, by the first coordinate. Such an $x$ is an *affine combination* of $A$. For a fixed $a_0 \in A$, these are the points
$$ x = a_0 + \sum_{a \in A} \lambda_a (a - a_0) , $$
so they form the affine subspace $a_0 + \operatorname{span}\{ a - a_0 : a \in A \}$. Hence $\operatorname{cl}(A)$ is an affine subspace. Conversely, an affine subspace $X = x_0 + W$ contains each affine combination of its points, since $\sum_a \lambda_a a = x_0 + \sum_a \lambda_a (a - x_0)$. So $\operatorname{cl}(X) = X$ for each nonempty affine subspace $X$.
:::

In part 3 a subspace of dimension $k$ is a flat of rank $k$. For $p > 2$ and $n \ge 1$ the matroid $N$ is not simple: a vector $v$ and its multiple $2v$ are parallel. The simple matroid $M_{L(N)}$ of @thm:glt-correspondence keeps one vector on each line through $0$. In part 4 an affine subspace of dimension $k$ is a flat of rank $k + 1$. A single point is a flat of rank 1, so $A_n(p)$ has no loops and no parallel elements, and it is simple. For $n = 2$ the flats of rank 2 are the lines of the plane $\mathbb{F}_p^2$.

::: example ex:glt-four-cycle-bond (The bond lattice of a 4-cycle)
Let $C_4$ be the 4-cycle with the vertices $1, 2, 3, 4$ and the edges $12, 23, 34, 14$. Its bond lattice holds the partitions of $\{1, 2, 3, 4\}$ whose blocks are connected in $C_4$. The partitions $13|2|4$, $24|1|3$ and $13|24$ of $\Pi_4$ are missing, since $13$ and $24$ are not edges. So $L_{C_4}$ has $1, 4, 6, 1$ elements of the ranks $0, 1, 2, 3$ (@fig:glt-bond). By @prop:glt-examples each two edges form a flat: for two edges with a common end, such as $12$ and $23$, the third edge $13$ that would close a triangle is absent.
:::

::: figure fig:glt-bond {fig=d13-glt-bond width=0.95}
Left: the 4-cycle $C_4$. Right: its bond lattice $L_{C_4}$. Each element is a partition of the vertices. The number to the right of each partition $\sigma$ is the Möbius value $\mu(\hat{0}, \sigma)$, computed by the recursion @eq:mob-recursion.
:::

## Intervals

::: proposition prop:glt-intervals (Intervals are geometric) {lean="none: Mathlib has `Set.Icc` and `IsAtomistic`, but not this statement; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Let $L$ be a geometric lattice, and let $x \le y$ in $L$. Then the interval $[x, y]$ is a geometric lattice. Its atoms are the elements that cover $x$ and lie below $y$.
:::

::: proof
The interval $[x, y]$ is a lattice with the meet and the join of $L$. An element $v$ covers $u$ in $[x, y]$ exactly when it covers $u$ in $L$, since each element between $u$ and $v$ lies in $[x, y]$. So the cover condition @eq:dml-cover-condition of $L$ holds in $[x, y]$, and $[x, y]$ is semimodular. Its atoms are the elements of $[x, y]$ that cover $x$.

Let $z \in [x, y]$, and let $S$ be the set of the atoms $a$ of $L$ with $a \le z$ and $a \not\le x$. For $a \in S$ we have $x < x \vee a$, and $\rho(x \vee a) \le \rho(x) + 1$ by @eq:glt-atom-step. So $x \vee a$ covers $x$, and $x \vee a \le z \le y$. Since $L$ is atomistic, $z$ is the join of the atoms below it. Those of them that lie below $x$ add nothing to a join with $x$, so
$$ z = x \vee \textstyle\bigvee S = \bigvee_{a \in S} (x \vee a) . $$
If $S$ is empty, then $z = x$, which is the join of no atoms in $[x, y]$. So $z$ is a join of atoms of $[x, y]$, and $[x, y]$ is atomistic.
:::

For $L = L(M)$ and a flat $F$, the interval $[F, E]$ is the lattice of flats of a matroid on $E \setminus F$, the contraction of $F$. Chapter 10 defines it. In $\Pi_n$ the interval $[\sigma, \hat{1}]$ is $\Pi_k$, where $k$ is the number of blocks of $\sigma$ (@prop:mob-partition-intervals).

::: check chk:glt-examples

1. List the bond lattice of the path with the edges $12$ and $23$. Which lattice is it?
2. In $L_2(3)$, how many flats of rank 1 are there, and how many elements has the matroid $N$ of @prop:glt-examples, part 3?
3. In $\Pi_4$, take $x = 12|3|4$. Find the atoms of $[x, \hat{1}]$, and check that $[x, \hat{1}] \cong \Pi_3$.
:::
