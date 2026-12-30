---
title: Solutions
---

## Check yourself

::: answer chk:ocx-opening

1. The six lines are $\{1\}$ with $\{1, 2\}$, $\{1\}$ with $\{1, 3\}$, $\{2\}$ with $\{1, 2\}$, $\{2\}$ with $\{2, 3\}$, $\{3\}$ with $\{1, 3\}$, and $\{3\}$ with $\{2, 3\}$.
2. Each of the $4$ sets $T$ with three elements contains $3$ sets $S$ with one element, so there are $12$ such pairs. There are $6 \cdot 2 = 12$ pairs with $\lvert S \rvert = 1$, $\lvert T \rvert = 2$, and $4 \cdot 3 = 12$ pairs with $\lvert S \rvert = 2$, $\lvert T \rvert = 3$. So the total is $36$.
3. A triangle $\{i\} \subset \{i, j\} \subset \{i, j, k\}$ contains the point $1$ when $i = 1$, and there are $3 \cdot 2 = 6$ choices of $j$ and $k$. It contains the point $12$ when $\{i, j\} = \{1, 2\}$: there are $2$ choices of $i$ and $2$ of $k$, so $4$ triangles.
:::

::: answer chk:ocx-complexes

1. The hexagon has $\tilde{\chi} = -1$, and two points have $\tilde{\chi} = 1$. By @prop:ocx-join, the suspension has $\tilde{\chi} = -(1)(-1) = 1$. It has $8$ vertices, $6 + 12 = 18$ segments and $12$ triangles, and $-1 + 8 - 18 + 12 = 1$.
2. Exactly the cones. If $\Delta = a * \Gamma$, then $\Delta * \Delta' = a * (\Gamma * \Delta')$. Conversely, take $\Delta' = \{\varnothing\}$; then $\Delta * \Delta' = \Delta$ must be a cone.
3. The filled triangle is a cone, so it has $\tilde{\chi} = 0$; so do the segment and the vertex. So the union has $\tilde{\chi} = 0 + 0 - 0 = 0$.
:::

::: answer chk:ocx-hall

1. The open interval has the divisors $2$, $3$, $5$, $6$, $10$, $15$. The segments join a prime to the two products that it divides, so they form the hexagon $2, 6, 3, 15, 5, 10$.
2. The open interval is the chain $1 < 2$, so $\Delta(0, 3)$ is the segment $\{1, 2\}$, with $\tilde{\chi} = -1 + 2 - 1 = 0$. So $\mu(0, 3) = 0$.
3. The open interval consists of the three partitions $12$, $13$, $23$, which are pairwise incomparable. So $\Delta(\hat{0}, \hat{1})$ is three points, with $\tilde{\chi} = 2$, and @thm:mob-partition-lattice gives $\mu = (-1)^2 \, 2! = 2$.
:::

::: answer chk:ocx-faces

1. The face poset has the $6$ vertices and the $6$ segments, so $12$ elements. Each segment covers its two vertices, so there are $12$ covers. Its order complex is a cycle with $12$ segments.
2. The face poset is an antichain with two elements, and its order complex is again two points.
3. The proper part has $(1, 0) < (2, 0)$, $(1, 0) < (1, 1)$ and $(0, 1) < (1, 1)$. The order complex is the path $(2, 0)$, $(1, 0)$, $(1, 1)$, $(0, 1)$, with $\tilde{\chi} = 0$. On the right side of @eq:ocx-product, $\Delta(\overline{P})$ is one point, with $\tilde{\chi} = 0$, so the product is $0 \cdot (-1) = 0$.
:::

::: answer chk:ocx-dismantling

1. The element $a$ has the one upper cover $b$, and $e$ has the one upper cover $d$. The elements $b$ and $d$ have two lower covers and no upper cover, and $c$ has two upper covers and no lower cover. So exactly $a$ and $e$ are removable.
2. This is the dual of the argument for a greatest element. Remove a minimal element of $P \setminus \{\hat{0}\}$; its only lower cover is $\hat{0}$. The rest still has the least element $\hat{0}$, so repeat until only $\hat{0}$ is left.
3. The triangles are the chains of three elements: $a < c < e$, $a < d < e$, $a < d < f$, $b < c < e$, $b < d < e$ and $b < d < f$.
:::

::: answer chk:ocx-shellable

1. No. The facets $N12$ and $S34$ are disjoint. For $i = 1$, $j = 2$ the only $l < 2$ is $l = 1$, and $\lvert N12 \cap S34 \rvert = 0$, not $2$.
2. The restrictions are $\varnothing$, $\{3\}$, $\{4\}$ and $\{1, 4\}$. The last segment is the one closing facet, and $\tilde{\chi} = (-1)^1 \cdot 1 = -1$, as for a cycle.
3. Take $i = 1$ in @def:ocx-shellable. Each segment $F_j$ with $j \ge 2$ shares a vertex with an earlier segment $F_l$. By induction on $j$, the segments $F_1, \dots, F_j$ form a connected graph. A pure complex of dimension $1$ has no vertex outside the segments.
:::

::: answer chk:ocx-labels

1. A weak descent at the position $1$ means $\lambda_1 \ge \lambda_2$. This holds for the words $213$, $312$ and $321$.
2. It is falling, since $2 \ge 2$. It is not increasing, since $2 < 2$ is false.
3. No. The interval $[0, 3]$ has one maximal chain, with the word $(1, 1, 1)$, which is not strictly increasing. So $[0, 3]$ has no increasing chain. The open interval $(0, 3)$ is a segment, and $\mu(0, 3) = 0$.
:::

::: answer chk:ocx-lattices

1. The labels are $5$, $2$ and $1$. First, $\hat{0} \vee j_a = j_a$, which is $24$ only for $a = 5$. Next, $24 \vee 12 = 124$ and $24 \vee 13 = 13|24$. Last, $13|24 \vee 12 = \hat{1}$.
2. Here $x \vee \{a\} = x \cup \{a\}$. For a cover $x \lessdot x \cup \{b\}$, the only $a$ with $x \cup \{a\} = x \cup \{b\}$ is $a = b$, so the label is $b$.
3. The join-irreducibles are $1$ and $2$, with $1 < 2$. They do not form an antichain, so $\mu(0, 2) = 0$.
:::

::: answer chk:ocx-ranks

1. Every maximal chain of $B_3$ passes through the ranks $1$ and $2$, so $\alpha(\{1, 2\}) = 6$. With $\alpha(\{1\}) = \alpha(\{2\}) = 3$, we get $\beta(\{1, 2\}) = 6 - 3 - 3 + 1 = 1$.
2. A chain has one element of each rank, so $\alpha(S) = 1$ for all $S$. Then $\beta(\varnothing) = 1$, and $\beta(S) = \sum_{T \subseteq S} (-1)^{\lvert S \setminus T \rvert} = 0$ for $S \ne \varnothing$.
3. Here $\alpha(\varnothing) = 1$, $\alpha(\{1\}) = 6$, $\alpha(\{2\}) = 7$ and $\alpha(\{1, 2\}) = 18$. So $\beta = 1, 5, 6, 6$, with the sum $18$. In general $\alpha([n-1]) = \sum_{T} \beta(T)$, and $\alpha([n-1])$ counts the maximal chains of $P$.
:::

## Exercises

::: solution exr:ocx-small

1. The count is $-1 + k - (k - 1) = 0$. For $k \ge 2$ the path is a cone with an end vertex as apex over the path without that vertex, so @prop:ocx-cone gives $0$; for $k = 1$ it is a point.
2. The count is $-1 + k - k = -1$. By gluing: the cycle is a path with $k$ vertices and the segment between its ends. They meet in two points, so $\tilde{\chi} = 0 + 0 - 1 = -1$.
3. The count is $-1 + 3 - 3 + 1 = 0$. The simplex is a cone with apex $1$ over the segment $\{2, 3\}$.
:::

::: solution exr:ocx-antichain
No two elements of $A$ are comparable, so the faces of $\Delta(A)$ are $\varnothing$ and the $k$ points. So $\tilde{\chi}(\Delta(A)) = k - 1$; for $k = 0$ this is $\Delta(A) = \{\varnothing\}$, with $\tilde{\chi} = -1$. If $P$ has length $2$, its proper part has no two comparable elements, since they would give a chain of length $3$ with $\hat{0}$ and $\hat{1}$. So the proper part is an antichain with $k \ge 1$ elements, and $\mu(\hat{0}, \hat{1}) = k - 1$.
:::

::: solution exr:ocx-ordinal
Each element of $P$ is at most $z$, and each element of $Q$ is at least $z$. So $z$ is comparable to all elements. Since $P$ and $Q$ have length at least $1$, $z$ lies in the open interval $(\hat{0}_P, \hat{1}_Q)$. By @cor:ocx-cone-point, $\mu(\hat{0}_P, \hat{1}_Q) = 0$. A chain $0 < 1 < \dots < n$ with $n \ge 2$ is the chain $0 < 1$ glued to the chain $1 < \dots < n$, so $\mu(0, n) = 0$.
:::

::: solution exr:ocx-triangle
The face poset has the $3$ vertices, the $3$ segments and the triangle, so $7$ elements. Its order complex has $7$ vertices. Its segments are the $6$ pairs of a vertex in a segment, the $3$ pairs of a vertex in the triangle and the $3$ pairs of a segment in the triangle, so $12$. Its triangles are the $6$ chains of a vertex, a segment and the triangle. So $\tilde{\chi} = -1 + 7 - 12 + 6 = 0$, which is $\tilde{\chi}(\Delta)$.
:::

::: solution exr:ocx-fence
Yes. The element $a$ has the one upper cover $b$; remove it. Then $b$ has the one lower cover $c$; remove it. Then $c < d$ is left; remove $d$. The order complex is the path $a, b, c, d$, with $\tilde{\chi} = -1 + 4 - 3 = 0$.
:::

::: solution exr:ocx-boundary

1. By the binomial theorem, $\sum_{k=0}^{n} (-1)^{k-1} \binom{n}{k} = -(1 - 1)^n = 0$ for $n \ge 1$. The faces of $\partial_n$ are all subsets except $[n]$, so $\tilde{\chi}(\partial_n) = 0 - (-1)^{n-1} = (-1)^n$. The complex $\partial_1$ is $\{\varnothing\}$.
2. Let $F_j = [n] \setminus \{j\}$. For $v \in F_j$, the set $F_j \setminus \{v\} = [n] \setminus \{j, v\}$ lies in $F_l$ exactly when $l \in \{j, v\}$. So $R_j = \{1, \dots, j - 1\}$. For $i < j$, take $l = i$: then $\lvert F_i \cap F_j \rvert = n - 2 = \lvert F_j \rvert - 1$. So the order is a shelling. Only $F_n$ is closing, and @prop:ocx-shelling-euler gives $(-1)^{n-2} = (-1)^n$ again.
3. The face poset of $\partial_n$ is the proper part of $B_n$. By @prop:ocx-subdivision and part 1, $\tilde{\chi}(\Delta(\overline{B_n})) = (-1)^n$, and @thm:ocx-hall turns this into $\mu_{B_n}(\varnothing, [n]) = (-1)^n$.
:::

::: solution exr:ocx-atoms

1. If $L$ has one element, $\hat{1} = \hat{0}$ is the join of the empty set of atoms. If $L$ has two elements, $\hat{1}$ is an atom. So $L$ has at least three elements, and it has atoms. For $y \in Q$, some atom lies below $y$, so $\hat{0} < g(y) \le y < \hat{1}$. If $y \le y'$, each atom below $y$ is below $y'$, so $g(y) \le g(y')$. The atoms below $g(y)$ are the atoms below $y$, so $g(g(y)) = g(y)$.
2. Let $z < y$ in $Q$. By the minimality of $y$, $g(z) = z$. So $z = g(z) \le g(y)$. Also $g(y) < y$. So $g(y)$ is the greatest element below $y$, and it is the one lower cover of $y$.
3. Remove $y$. The map $g$ still maps the rest into the rest, since its values are fixed points and $y$ is not one. Part 2 works again in the smaller poset, so we can repeat until only the fixed points of $g$ are left. They form $g(Q)$. The join $a$ of all atoms lies in $Q$, since $a \ne \hat{1}$ by assumption, and each fixed point $y = g(y)$ is at most $a$. A poset with a greatest element is dismantlable, so $Q$ is dismantlable.
4. By @cor:ocx-dismantlable-euler and @thm:ocx-hall, $\mu(\hat{0}, \hat{1}) = \tilde{\chi}(\Delta(Q)) = 0$.
:::

::: solution exr:ocx-chains

1. The proper part of $C_1$ is empty, with $\tilde{\chi}(\{\varnothing\}) = -1$. For $a \ge 2$ the proper part of $C_a$ is the chain $1 < \dots < a - 1$, whose order complex is a simplex, with $\tilde{\chi} = 0$. By @eq:ocx-product, $\tilde{\chi}(\Delta(\overline{P})) = (-1)(-1) = 1$ if $a = b = 1$, and $0$ otherwise.
2. For $a = b = 1$, $\Delta(\overline{P})$ is the two points $(1, 0)$ and $(0, 1)$. For $a = b = 2$, the list $(2, 0)$, $(0, 2)$, $(1, 0)$, $(0, 1)$, $(2, 1)$, $(1, 2)$, $(1, 1)$ works. At each step the element has one lower cover or one upper cover in what is left: $(2, 0)$ covers only $(1, 0)$, and after $(2, 0)$ is gone, $(1, 0)$ is covered only by $(1, 1)$.
3. On a chain, $\mu(0, a) = -1$ for $a = 1$ and $0$ for $a \ge 2$. By @thm:mob-product the product has $\mu = 1$ only for $a = b = 1$, and $\mu = 0$ otherwise, as in part 1.
:::

::: solution exr:ocx-crown
The map $a \mapsto b$, $b \mapsto a$, $c \mapsto d$, $d \mapsto c$ is order-preserving, since it sends the four relations $a < c$, $a < d$, $b < c$, $b < d$ to $b < d$, $b < c$, $a < d$, $a < c$. It has no fixed point. The poset $P$ has the greatest element $e$, so it is dismantlable. An extension $f$ has $f(e) \ge f(c) = d$ and $f(e) \ge f(d) = c$, and only $e$ lies above both $c$ and $d$. So $f(e) = e$, and $e$ is the fixed point that @thm:ocx-rival promises.
:::

::: solution exr:ocx-two-triangles

1. The two facets share only the vertex $3$, in either order. So no $l$ has $\lvert F_l \cap F_2 \rvert = 2$. The complex has $5$ vertices, $6$ segments and $2$ triangles, and $\tilde{\chi} = -1 + 5 - 6 + 2 = 0$.
2. Here $123 \cap 234 = 23$ has two elements. For $j = 3$, $123 \cap 345 = \{3\}$ lies in $234 \cap 345 = 34$, which has two elements. So the order is a shelling. The restrictions are $\varnothing$, $\{4\}$ and $\{5\}$. No facet is closing, and $\tilde{\chi} = 0$; directly, $-1 + 5 - 7 + 3 = 0$.
3. Take $i = 1$ in @def:ocx-shellable: each $F_j$ with $j \ge 2$ shares $d$ vertices with some $F_l$, $l < j$. By induction on $j$, each $F_j$ is joined to $F_1$ by such a list, and two lists through $F_1$ join any two facets.
:::

::: solution exr:ocx-boolean

1. A maximal chain of $[S, T]$ adds the elements of $T \setminus S$ in some order, and its word is the list of their values under $\sigma$. Different chains have different words. The increasing word lists the values in increasing order, and it is the only increasing word. It comes strictly first: another word has a larger letter at the first place where they differ.
2. The words of $B_n$ are arrangements of $1, \dots, n$, so a falling word is $n, n-1, \dots, 1$. The falling chain adds $\sigma^{-1}(n)$, then $\sigma^{-1}(n - 1)$, and so on.
3. For $S \subsetneq T$, the interval $[S, T]$ is a copy of $B_k$ with $k = \lvert T \setminus S \rvert$, with a labelling of the same kind. It has one falling chain, so $\mu(S, T) = (-1)^k$ by @thm:ocx-labelling.
:::

::: solution exr:ocx-divisors

1. The join-irreducibles are the prime powers $p_i^c$ with $1 \le c \le e_i$. List them by size; if $p^c$ divides $p^{c'}$, then $p^c$ is smaller, so this list is as required. In a cover $d \lessdot dp$, the one new element of $\varphi(dp) \setminus \varphi(d)$ is $p^{c}$, where $p^{c-1}$ is the largest power of $p$ that divides $d$. The label is the index of $p^c$.
2. The poset $\operatorname{Irr}(D_n)$ is an antichain exactly when all $e_i = 1$. So $\mu(1, n) = (-1)^k$ if $n$ is square-free, and $0$ otherwise, as in @thm:mob-divisor.
3. The list is $2, 3, 4$, with the indices $1, 2, 3$. The chains $1, 2, 4, 12$ and $1, 2, 6, 12$ and $1, 3, 6, 12$ have the words $(1, 3, 2)$, $(1, 2, 3)$ and $(2, 1, 3)$. None of them is falling, and $\mu(1, 12) = 0$.
:::

::: solution exr:ocx-partitions-compute

1. The function `FallingPartitions` of the program counts the falling chains of $\Pi_n$:

```go file=examples/D13/ordercomplex/labels.go region=partitions
// FallingPartitions returns the number of falling chains of the partition lattice of {1, ..., n}, for the labels
// of SemimodularLabels with the join-irreducible elements in the order of IrrExtension.
func FallingPartitions(n int) int {
    l, _ := lattice.Partitions(n)
    p := FromLattice(l)
    lab := SemimodularLabels(l, IrrExtension(l))
    return p.CountFalling(l.Bottom(), l.Top(), lab)
}
```

For $n = 2, \dots, 6$ it returns $1, 2, 6, 24, 120$. On our test machine the whole test of the package takes less than a second.

2. The lattice $\Pi_n$ is semimodular of rank $n - 1$ (@prop:dml-partitions). By @thm:ocx-lattices the number of falling chains is $(-1)^{n-1} \mu(\hat{0}, \hat{1})$, which is $(n-1)!$ by @thm:mob-partition-lattice. So the count does not depend on the order of the list.
3. With the list $12$, $13$, $23$, the chain through $12$ has the word $(1, 2)$, since $12 \vee 13 = \hat{1}$. The chains through $13$ and $23$ have the words $(2, 1)$ and $(3, 1)$, since $13 \vee 12 = 23 \vee 12 = \hat{1}$. These two are falling.
:::

::: solution exr:ocx-fano

1. A plane holds three lines. A line through $0$ lies in three planes: the planes that contain it match the lines of the quotient space $\mathbb{F}_2^3 / \text{line} \cong \mathbb{F}_2^2$, which has three lines.
2. Each segment joins a line and a plane, so a cycle alternates between lines and planes and has an even number of segments. A cycle with four segments would give two lines in two different planes. But two different lines span exactly one plane. So each cycle has at least six segments. The lines spanned by $e_1$, $e_2$, $e_3$ and the planes $\langle e_1, e_2 \rangle$, $\langle e_2, e_3 \rangle$, $\langle e_1, e_3 \rangle$ give a cycle with six segments.
3. Any two lines lie in a common plane, and each plane contains a line, so $G$ is connected. Fix a spanning tree with $13$ segments. Each of the other $21 - 13 = 8$ segments closes one cycle with the tree. So $-\tilde{\chi}(G) = 21 - 14 + 1 = 8$, and $\mu = \tilde{\chi}(G) = -8$ by @thm:ocx-hall.
:::

::: solution exr:ocx-beta-boolean

1. A chain with the ranks $s_1 < \dots < s_k$ chooses a set of $s_1$ elements, then $s_2 - s_1$ more elements, and so on, and the last $n - s_k$ elements are left. This is the multinomial coefficient.
2. By @ex:ocx-boolean-labels the labelling is an EL-labelling, and the words of the maximal chains are the permutations of $[n]$, each once. The letters of a word are distinct, so its weak descents are its descents. Part 2 of @prop:ocx-rank-selection gives the claim.
3. Here $\alpha(\{2\}) = \binom{4}{2} = 6$ and $\alpha(\varnothing) = 1$, so $\beta(\{2\}) = 5$. The permutations with descent set $\{2\}$ are $1324$, $1423$, $2314$, $2413$ and $3412$.
:::

::: solution exr:ocx-closure

1. For each $y$, the elements $y \le f(y) \le f^2(y) \le \dots$ form a chain in $Q$, so they are constant from some point on. With $N = \lvert Q \rvert$ this holds for all $y$ at once, and then $f(f^N(y)) = f^N(y)$. So $f^N(f^N(y)) = f^N(y)$, and $f^N(Q) \subseteq \operatorname{Fix}(f)$. A fixed point $y$ is $f^N(y)$. Compositions of order-preserving maps are order-preserving, and $f^N(y) \ge y$ follows from the chain above.
2. Let $z > y$. By the maximality of $y$, $g(z) = z$, so $z = g(z) \ge g(y)$. Also $g(y) > y$. So $g(y)$ is the least element above $y$, and it is the one upper cover of $y$.
3. Remove $y$. Its value $g(y)$ stays, and the values of $g$ are fixed points, so $g$ maps the rest into the rest. Repeat until only $\operatorname{Fix}(f)$ is left; @prop:ocx-irreducible keeps $\tilde{\chi}$ at each step. If $Q$ is not empty, a maximal element $m$ has $f(m) \ge m$, so $f(m) = m$. So $\operatorname{Fix}(f)$ is empty only when $Q$ is empty.
4. For $y \in Q$, $x \vee y \ne \hat{1}$, and $x \vee y \ge x > \hat{0}$, so $f$ maps $Q$ into $Q$. It is order-preserving with $f(y) \ge y$. Its fixed points are the $y \in Q$ with $y \ge x$, and they have the least element $x$. So $\operatorname{Fix}(f)$ is dismantlable, $\tilde{\chi}(\Delta(Q)) = 0$ by part 3 and @cor:ocx-dismantlable-euler, and $\mu(\hat{0}, \hat{1}) = 0$ by @thm:ocx-hall.
:::

::: solution exr:ocx-lean
The faces are $\varnothing$, three sets with one element and three with two elements. The sum of $(-1)^{\lvert s \rvert}$ is $1 - 3 + 3 = 1$, so the reduced Euler characteristic is $-1$. All sets are finite and small, so `decide` can check the equality by evaluation.

```lean
import Mathlib

/-- The faces of the boundary of a triangle: the subsets of `Fin 3` with at most two elements. -/
def boundaryFaces : Finset (Finset (Fin 3)) :=
  Finset.univ.filter (fun s => s.card ≤ 2)

/-- The reduced Euler characteristic: a face with `k` elements adds `(-1) ^ (k - 1)`. -/
def redEuler (faces : Finset (Finset (Fin 3))) : ℤ :=
  -(∑ s ∈ faces, (-1 : ℤ) ^ s.card)

theorem redEuler_boundaryFaces : redEuler boundaryFaces = -1 := by
  decide
```
:::
