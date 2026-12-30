---
title: Solutions
---

## Check yourself

::: answer chk:mdm-opening
1. The edges $a$ and $c$ are left over. The edge $a^{*}$ joins the outer vertex to the vertex of the triangle $abc$, and $c^{*}$ joins the two triangle vertices. So $\{a^{*}, c^{*}\}$ is a spanning tree of $G^{*}$.
2. The edge $c^{*}$ joins the vertices of the triangles $abc$ and $cde$. The spanning trees of $G^{*}$ that contain $c^{*}$ are $\{c^{*}, x^{*}\}$ for $x = a, b, d, e$, four trees. The spanning trees of $G$ that omit $c$ are the four paths that we get from the cycle $a, d, e, b$ by removing one edge. The bijection matches $\{c^{*}, x^{*}\}$ with the tree $E \setminus \{c, x\}$.
3. The new edge $f$ lies inside one face, and both of its sides are that face. So $f^{*}$ is a loop at the vertex of that face. Each spanning tree contains $f$, so none omits it.
:::

::: answer chk:mdm-dual
1. A tree is its only spanning tree, so each of its $n - 1$ edges lies in every base and is a coloop. The dual has the empty set as its only base, so it is $U_{0,n-1}$.
2. Here $r(E) = 3$. The set $E \setminus \{c\}$ is the cycle $a, d, e, b$ of rank 3, so $r^{*}(\{c\}) = 1 - 3 + 3 = 1$. The set $\{c, d, e\}$ is a triangle of rank 2, so $r^{*}(\{a, b\}) = 2 - 3 + 2 = 1$. So $a$ and $b$ are parallel in $M(G)^{*}$, like $a^{*}$ and $b^{*}$ in $G^{*}$.
3. A loop lies in no base, so it lies in every complement of a base, that is, in every base of the dual. In a plane graph a loop $e$ separates the faces inside it from the faces outside it, and $e^{*}$ joins one of each. So $e^{*}$ is a bridge of $G^{*}$, an edge on no cycle.
:::

::: answer chk:mdm-minors
1. In $U_{2,4} \setminus e$ each set of at most 2 of the 3 remaining elements is independent, so $U_{2,4} \setminus e = U_{2,3}$. In $U_{2,4} / e$ the rank of a set $A$ is $\min(\lvert A \rvert + 1, 2) - 1 = \min(\lvert A \rvert, 1)$, so $U_{2,4} / e = U_{1,3}$.
2. Part 1 gives $(M \setminus e)^{*} = M^{*} / e$. Since $e$ is a loop of $M^{*}$, contracting it is the same as deleting it, so $M^{*} / e = M^{*} \setminus e$.
3. The flats above $\{12, 34\}$ are $\{12, 34\}$ and $E$. Contracting $12$ and $34$ leaves two vertices joined by the four edges $13, 14, 23, 24$. So $M(K_4) / \{12, 34\} = U_{1,4}$, and its two flats match the two flats above $\{12, 34\}$.
:::

::: answer chk:mdm-planar
1. Draw $C_n$ as a circle. Its dual graph $H$ has two vertices, inside and outside, joined by $n$ edges. So $M(H) = U_{1,n} = U_{n-1,n}^{*}$.
2. $M(K_4)$ has rank 3 and 6 elements, so $H'$ would have 4 vertices and 6 edges. The degrees add up to $12 = 4 \cdot 3$, so no vertex of degree at most 2 is forced. There is no contradiction, and indeed $K_4$ is planar.
3. Each minor of a cographic matroid is cographic: if $N$ is a minor of $M^{*}$, then $N^{*}$ is a minor of $M$ by part 1 of @prop:mdm-minors, and minors of graphic matroids are graphic. Not every minor is graphic: $M(K_{3,3})^{*}$ is a minor of itself and is not graphic.
:::

::: answer chk:mdm-representations
1. The element 3 is a loop, and the elements 1 and 2 are parallel, since $(2) = 2 \cdot (1)$. The matrix is already in standard form for the base $\{1\}$.
2. Here $D = (2 \;\; 0)$ and $-D^{\mathsf{T}}$ has the column $(1, 0)$ over $\mathbb{F}_3$. So the dual has the matrix with rows $(1, 1, 0)$ and $(0, 0, 1)$. The element 3, a loop of the matroid, is a coloop of the dual.
3. By @prop:mdm-line, at most $5 + 1 = 6$ elements.
:::

::: answer chk:mdm-binary
1. The columns of $12, 13, 14$ are the unit vectors. The fundamental circuits are $\{12, 13, 23\}$, $\{12, 14, 24\}$ and $\{13, 14, 34\}$, so the columns of $23, 24, 34$ are $(1, 1, 0)$, $(1, 0, 1)$ and $(0, 1, 1)$.
2. The only circuit of $U_{2,3}$ is $E$. The cocircuits are the circuits of $U_{2,3}^{*} = U_{1,3}$, the three pairs. Each pair meets $E$ in 2 elements.
3. No. In $U_{3,5} / e$ the rank of $A$ is $\min(\lvert A \rvert + 1, 3) - 1 = \min(\lvert A \rvert, 2)$, so $U_{3,5} / e \cong U_{2,4}$.
:::

::: answer chk:mdm-fano-vamos
1. $\det(4, 5, 6) = 1 \cdot (0 \cdot z - 1 \cdot y) - 1 \cdot (x z - 0) = -(y + x z)$. With $x = y = z = 1$ it is $-2$.
2. Yes for both, by @prop:mdm-fano, since $1 + 1 \neq 0$ in $\mathbb{F}_5$ and in $\mathbb{Q}$.
3. The left side is $2 + 2 + 4 + 4 + 3 = 15$, since $aa'bb' \in \mathcal{H}$. The right side is $4 + 3 + 3 + 3 + 3 = 16$. The inequality holds for this choice.
:::

::: answer chk:mdm-connected
1. Each triangle is a circuit. A cycle cannot pass through the common vertex twice, so no circuit meets both triangles. The two triangles are the components.
2. Both. $K_4 \setminus e$ and $K_4 / e$ are 2-connected, with 4 and 3 vertices and no loops, so @prop:mdm-graph-connected applies.
3. No and no. $U_{0,2}$ has two loops, and $U_{1,1} \oplus U_{1,1}$ has two coloops, each a component by part 4 of @prop:mdm-components.
:::

::: answer chk:mdm-frontier
1. By @prop:mdm-line, $U_{2,5}$ is not ternary. By parts 2 and 3 of @prop:mdm-minors, each minor other than $U_{2,5}$ is a minor of $U_{2,5} \setminus e \cong U_{2,4}$ or of $U_{2,5} / e \cong U_{1,4}$ for some $e$. Both are ternary, by @prop:mdm-line and the matrix $(1 \; 1 \; 1 \; 1)$. Minors of ternary matroids are ternary by part 3 of @prop:mdm-representable-dual.
2. $M(K_4)$ is graphic, so it is regular by @sec:mdm-binary and in particular ternary. $F_7^-$ is not binary by @prop:mdm-fano, so it is not regular.
3. Put $B_1$ in the order $e_1, e_2$ and $B_2$ in the order $e_1 + e_2, e_1$. The columns $\{e_1, e_1 + e_2\}$ and $\{e_2, e_1\}$ are bases. The other order of $B_2$ fails, since its first column would be $\{e_1, e_1\}$.
:::

## Exercises

::: solution exr:mdm-u25-dual
Each set of at most 2 elements is independent and each set of 3 is dependent, so the circuits are the $\binom{5}{3} = 10$ sets of size 3. The cocircuits are the circuits of $U_{2,5}^{*} = U_{3,5}$, the $5$ sets of size 4. Check with part 3: no two elements of $U_{2,5}$ are parallel, so the flats of rank 1, the hyperplanes, are the five single elements, and their complements are the sets of size 4.
:::

::: solution exr:mdm-coloops
Let $e$ lie in a circuit $C$. The set $C \setminus \{e\}$ spans $e$, so $r(E \setminus \{e\}) = r(E)$ and $E \setminus \{e\}$ contains a base. So $e$ is not in every base, and $e$ is no coloop. Conversely, let $e$ be no coloop, and take a base $B$ with $e \notin B$. By @prop:mtd-fundamental, $B \cup \{e\}$ contains a circuit $C(e, B)$ through $e$. In a graph the coloops are the bridges, the edges on no cycle.
:::

::: solution exr:mdm-k4-cocircuits
By @prop:mdm-bonds the cocircuits are the bonds. A bond splits the vertices into two sets that each stay connected. Taking one vertex off gives the 4 stars with 3 edges each. Splitting the vertices into two pairs gives 3 sets of 4 edges, the 4-cycles. So there are 7 cocircuits. Their complements are the 4 triangles and the 3 pairs of edges with no common end, the 7 flats of rank 2, which are the hyperplanes since $r(E) = 3$.
:::

::: solution exr:mdm-binary-dual
The matrix is $(I_2 \mid D)$ with $D = \left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$. Over $\mathbb{F}_2$ we have $-D^{\mathsf{T}} = D^{\mathsf{T}}$, so $M^{*}$ has the matrix with rows $(1, 1, 1, 0)$ and $(1, 0, 0, 1)$. Each row of $A$ has the dot product $0$ with each of these rows. In $M$ the columns of 1 and 4 are equal, so $\{1, 4\}$ is the parallel pair. In $M^{*}$ the columns of 2 and 3 are equal, so $\{2, 3\}$ is the parallel pair.
:::

::: solution exr:mdm-loop-components
The element 4 is a loop, and $\{4\}$ is a component. The elements 1 and 2 are parallel. Since $(1, 0) + (0, 1) = (1, 1)$, the sets $\{1, 3, 5\}$ and $\{2, 3, 5\}$ are circuits. So the components are $\{1, 2, 3, 5\}$ and $\{4\}$. Part 2 holds: $r(E) = 2 = r(\{1, 2, 3, 5\}) + r(\{4\}) = 2 + 0$.
:::

::: solution exr:mdm-circuit-cocircuit
Let $C$ be a circuit and $D$ a cocircuit with $C \cap D = \{e\}$. By part 3 of @prop:mdm-cocircuits, $H = E \setminus D$ is a hyperplane, so a flat. Since $C \setminus \{e\}$ is independent and $C$ is dependent, $r(C) = r(C \setminus \{e\})$, so $e \in \operatorname{cl}(C \setminus \{e\})$ by @eq:mtd-closure. Since $C \setminus \{e\} \subseteq H$, @thm:mtd-closure gives $e \in \operatorname{cl}(H) = H$. But $e \in D$, a contradiction.
:::

::: solution exr:mdm-uniform-minors
The rank function of $U_{k,n}$ is $r(A) = \min(\lvert A \rvert, k)$. On $E \setminus \{e\}$ the deletion keeps it, so $U_{k,n} \setminus e \cong U_{k,n-1}$ if $k \le n - 1$, and $U_{n,n} \setminus e \cong U_{n-1,n-1}$. For $k \ge 1$ the contraction has the rank $\min(\lvert A \rvert + 1, k) - 1 = \min(\lvert A \rvert, k - 1)$, so it is $U_{k-1,n-1}$. For $k = 0$ the element $e$ is a loop and $U_{0,n} / e = U_{0,n} \setminus e \cong U_{0,n-1}$. By parts 2 and 3 of @prop:mdm-minors each minor arises by deleting or contracting one element at a time, so induction shows that it is uniform.
:::

::: solution exr:mdm-rank-two-f3
The four columns must be nonzero, and no two may be parallel. The column $(1, x)$ is parallel to $(1, 0)$ exactly when $x = 0$, and never to $(0, 1)$. The columns $(1, x)$ and $(1, y)$ are parallel exactly when $x = y$. So $x, y \in \{1, 2\}$ with $x \neq y$: $(x, y) = (1, 2)$ or $(2, 1)$. For the second claim, rename the elements so that $\{1, 2\}$ is a base and take the standard form $(I_2 \mid D)$ of @prop:mdm-standard-form. No entry of $D$ is $0$, since otherwise a column would be $0$ or parallel to a unit column. Scaling columns 3 and 4 makes the first row $(1, 0, 1, 1)$.
:::

::: solution exr:mdm-k4-self-dual
The circuits of $M(K_4)$ are the 4 triangles and the 3 cycles of length 4. The three edges of the triangle on $\{u, v, w\}$ avoid the fourth vertex $z$, so their images are the three edges at $z$, the bond $\delta(z)$. The 4-cycle $1, 2, 3, 4$ has the edges $12, 23, 34, 14$, and $\sigma$ swaps $12$ with $34$ and $23$ with $14$. So it maps this cycle to itself, and this set is also the bond between $\{1, 3\}$ and $\{2, 4\}$. So $\sigma$ maps the 7 circuits onto the 7 cocircuits found in @exr:mdm-k4-cocircuits. A matroid is determined by its circuits (@thm:mtd-circuits), so $\sigma$ is an isomorphism from $M(K_4)$ to $M(K_4)^{*}$.
:::

::: solution exr:mdm-two-drawings
The graph has 6 vertices and 8 edges, so a drawing has $8 - 6 + 2 = 4$ faces by @thm:euler-formula. Each face lies between two paths that are next to each other around $u$ (part 2 of @thm:kur-plane-facts), and its boundary has the sum of their lengths. The order $1, 2, 2, 3$ gives the face lengths $3, 4, 5, 4$, and the order $1, 2, 3, 2$ gives $3, 5, 5, 3$. Each edge lies on a cycle, so it borders two different faces (part 1 of @thm:kur-plane-facts). So the degree of a vertex of the dual graph is the length of its face (@prop:kur-dual-faces), and the degree lists differ. By @prop:mdm-plane-dual both dual graphs have the cycle matroid $M(G)^{*}$.
:::

::: solution exr:mdm-binary-count
The counts for $0, 1, \dots, 5$ elements are $1, 2, 4, 8, 16, 32$, as in the table of @sec:mdm-frontier. On 5 elements six matroids are not binary. Three have rank 2: $U_{2,5}$, $U_{2,4}$ with one more element parallel to an element, and $U_{2,4}$ with a loop. The other three are their duals, of rank 3: $U_{3,5}$, the dual of the second, and $U_{2,4} \oplus U_{1,1}$. Deleting or contracting the extra element gives $U_{2,4}$. Our program confirms this list.
:::

::: solution exr:mdm-ingleton-graph
In the 4-cycle each set of at most 3 edges is independent. So the left side is $1 + 1 + 3 + 3 + 2 = 10$, and the right side is $2 \cdot 5 = 10$: equality. In $U_{2,4}$ the left side is $1 + 1 + 2 + 2 + 2 = 8$ and the right side is $10$.
:::

::: solution exr:mdm-sum-flats
Let $X = A_1 \cup A_2$ with $A_i \subseteq E_i$. For $e \in E_1$, @def:mdm-direct-sum gives $r(X \cup \{e\}) - r(X) = r_1(A_1 \cup \{e\}) - r_1(A_1)$. So $\operatorname{cl}(X) = \operatorname{cl}_1(A_1) \cup \operatorname{cl}_2(A_2)$, and $X$ is a flat exactly when $A_1$ and $A_2$ are flats. The map $(F_1, F_2) \mapsto F_1 \cup F_2$ is a bijection from pairs of flats to flats, and $F_1 \cup F_2 \subseteq F_1' \cup F_2'$ holds exactly when $F_1 \subseteq F_1'$ and $F_2 \subseteq F_2'$. So it is an isomorphism from the product, ordered in each coordinate, onto $L(M_1 \oplus M_2)$.
:::

::: solution exr:mdm-mod-p
Let $S$ be a set of $s$ columns, and let $A_S$ be the matrix of these columns. Over any field, $S$ is independent exactly when $A_S$ has rank $s$. By @thm:row-rank-column-rank this holds exactly when some $s$ rows of $A_S$ are independent, that is, when some $s \times s$ submatrix has a determinant that is not $0$ (@thm:det-invertible). A determinant is a sum of products of entries up to signs (@thm:det-formula), so over $\mathbb{F}_p$ it is the integer determinant modulo $p$. If $S$ is independent over $\mathbb{F}_p$, some such integer determinant is not divisible by $p$, so it is not $0$, and $S$ is independent over $\mathbb{Q}$. For each $S$ that is independent over $\mathbb{Q}$, choose one nonzero determinant $d_S$. Only finitely many primes divide some $d_S$. For every other prime the independent sets agree. For the matrix of @def:mtd-fano the determinants are $0$, $\pm 1$ or $\pm 2$, as in the proof of @prop:mdm-fano. So only $p = 2$ is exceptional: it gives $F_7$, and every odd prime gives $F_7^-$.
:::

::: solution exr:mdm-wheel
Draw the rim as a circle with the hub inside. The faces are the $n$ triangles $t_i = h v_i v_{i+1}$, with $v_{n+1} = v_1$, and the outer face $o$. The rim edge $v_i v_{i+1}$ separates $t_i$ from $o$, and the spoke $h v_{i+1}$ separates $t_i$ from $t_{i+1}$. So the dual graph has the cycle $t_1 t_2 \cdots t_n$ and the hub $o$ joined to each $t_i$: it is $W_n$. By @prop:mdm-plane-dual, $M(W_n)^{*} \cong M(W_n)$. Removing $h$ leaves a cycle, and removing $v_i$ leaves a connected graph, so $W_n$ is 2-connected. By @prop:mdm-graph-connected, $M(W_n)$ is connected. Each edge lies in a triangle $h v_i v_{i+1}$. The three edges at a rim vertex $v_i$ form a bond, since $W_n - v_i$ is connected, and each edge lies at some rim vertex. By @prop:mdm-bonds these bonds are cocircuits with three elements.
:::

::: solution exr:mdm-whitney
1. Removing $\delta(v)$ leaves the components $\{v\}$ and $G - v$, which is connected. Each proper subset of $\delta(v)$ leaves an edge from $v$ to $G - v$. So $\delta(v)$ is a bond. The matroid $M(G) \setminus \delta(v)$ is the cycle matroid of $G - v$. This graph has at least 3 vertices, and removing one more vertex leaves it connected, so it is 2-connected. By @prop:mdm-graph-connected, $M(G - v)$ is connected.
2. If $G \setminus D$ had three or more components, an edge $f \in D$ would join two of them, and $D \setminus \{f\}$ would still raise the number of components. So $G \setminus D$ has two components, with vertex sets $X$ and $Y$, and each edge of $D$ joins $X$ to $Y$. If $X = \{x\}$, then $D$ holds all edges at $x$, so $D = \delta(x)$. So $X$ and $Y$ each have at least 2 vertices, and each side has an edge. Each cycle of $G \setminus D$ lies inside $X$ or inside $Y$. So no circuit of $M(G) \setminus D$ meets both sides, and $M(G) \setminus D$ is not connected.
3. By @prop:mdm-bonds the bonds are the cocircuits, so steps 1 and 2 give the first claim. Each vertex has at least 3 neighbors: otherwise removing its at most 2 neighbors cuts it off from the other vertices, and there are at least 4 vertices. If $\delta(u) = \delta(v)$ with $u \neq v$, then each edge at $u$ goes to $v$, so $u$ has only one neighbor, a contradiction.
4. An isomorphism of matroids maps bases to bases, so it maps $M(G)^{*}$ to $M(H)^{*}$ and $M(G) \setminus D$ to $M(H) \setminus \varphi(D)$. By step 3, $\varphi$ maps the sets $\delta(v)$ of $G$ onto those of $H$. This gives a bijection $\psi$ of vertices with $\varphi(\delta(v)) = \delta(\psi(v))$. An edge $e = uv$ lies in exactly the two sets $\delta(u)$ and $\delta(v)$. So $\varphi(e)$ lies in exactly $\delta(\psi(u))$ and $\delta(\psi(v))$, and joins $\psi(u)$ to $\psi(v)$. So $\psi$ and $\varphi$ form an isomorphism of graphs.

The path and the star with three edges have vertices with one neighbor, so they are not 3-connected.
:::

::: solution exr:mdm-lean-dual-dual
Mathlib proves this as `Matroid.dual_dual`.

```lean
import Mathlib

example {α : Type*} (M : Matroid α) : M.dual.dual = M :=
  Matroid.dual_dual M
```
:::
