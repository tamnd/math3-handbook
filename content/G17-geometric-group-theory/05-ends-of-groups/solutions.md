---
title: Solutions
---

## Check yourself

::: answer chk:gend-opening
1. Two. An edge has the length $1$ or $3$, so no edge jumps over $\{ 0, 1, 2 \}$. The numbers above $2$ are connected by steps of $1$, and so are the numbers below $0$.
2. Two. Each vertex lies on one triangle and on one $c$-edge. One component contains the other two vertices of the triangle, and the other one contains the other end point of the $c$-edge.
3. For example, remove all neighbours of the points $(0, 0)$, $(10, 0)$, $(20, 0)$ and $(30, 0)$. The four points become components, and the rest is connected.
:::

::: answer chk:gend-graph
1. The set $K$ that contains only the centre leaves infinitely many components, and all of them are finite. So an infinite $C \setminus K$ need not contain an infinite component. This step uses that there are only finitely many components.
2. The map $f(x) = 2x$. Neighbours go to points with the distance $2$. The map $f_*$ is the identity on the two ends.
:::

::: answer chk:gend-number
1. $F_2 \times \mathbb{Z}$ has one end by @prop:gend-product. $F_2 \times \mathbb{Z}/2$ contains $F_2$ with index $2$, so it has infinitely many ends.
2. The set $K$ lies in one component of $X \setminus gK$. We need two others for the two new ends $\eta_1$ and $\eta_2$. If there are only two infinite components, then one new end remains, and it can be $\varepsilon$.
3. Three: two steps of the man to the left, and then he lights the lamp at $3$. The places $5, 4, 3$ are larger than $2$, so the path stays outside $K_2$. The man needs at least two steps, and one lamp changes, so there is no shorter path.
4. Both graphs are quasi-isometric to $F_2$ (@prop:qiso-trees). So by @thm:gend-invariant and @thm:gend-number both spaces are Cantor sets, and they are homeomorphic.
:::

::: answer chk:gend-two
1. $hA = \{ (n, i) : n \geq 6 \}$, so $\varphi(h) = |A \setminus hA| = 5 \cdot 2 = 10$.
2. $H$ consists of the translations $x \mapsto x + n$, since the reflections exchange the two ends. For the generators $x \mapsto -x$ and $x \mapsto 1 - x$ the Cayley graph is a line, and $x \mapsto x + 1$ moves it by two steps. So $\varphi(x \mapsto x + n) = 2n$ for one choice of $\varepsilon^+$, and $-2n$ for the other choice.
3. Yes, for example $\mathbb{Z} \times (\mathbb{Z}/2)^3$. It cannot contain $\mathbb{Z}^2$. If $\langle g \rangle$ has finite index in $G$, then $\langle g \rangle \cap \mathbb{Z}^2$ has finite index in $\mathbb{Z}^2$. But a cyclic subgroup of $\mathbb{Z}^2$ has infinite index.
:::

::: answer chk:gend-cuts
1. Yes, both sides are infinite. The boundary has five edges: from $-1$ to $0$, from $-1$ to $1$, from $-2$ to $-1$, from $-2$ to $-3$ and from $-2$ to $-4$. The edge from $-2$ to $0$ is inside the set.
2. $k = 5$. The five lines $\{ (n, i) : n \in \mathbb{Z} \}$ have no common edge, and each has an edge in the boundary of each cut. The cut $\{ n \geq 0 \}$ has five boundary edges.
3. The set of the elements whose reduced word begins with $a$, and its complement.
:::

::: answer chk:gend-nested
1. The first set $A$ has the boundary edges from $-1$ to $0$ and two at $-3$, and the second set $B$ has one, so both are cuts. The corners are $A \cap B = \{ x \geq 0 \}$, $A \cap B^* = \{ -3 \}$, $A^* \cap B = \{ -1 \}$, and $A^* \cap B^*$ with the numbers $-2$ and $x \leq -4$. None is empty. The two corners with one point are finite.
2. $A \cap B^* = \emptyset$. Here $A \cap B = A$ and $A \cup B = B$, so there is equality.
3. It uses that $B$ and $B^*$ are connected (@prop:gend-connected-sides). The finiteness in @lem:gend-finitely-many also needs this.
:::

::: answer chk:gend-tree
1. Two cuts: $C = \{ x \geq 0 \}$ and $D = \{ x \leq 0 \}$. We have $C^* = \{ x \leq -1 \} \subsetneq D$, and there is nothing between them. So the vertex of the tree is the number $0$ with one edge on each side.
2. All vertices have the valence $2$. The narrow cuts are the sides of single edges of the line, and $A$ gives the $c$-edges. So $T$ is a line, and so is $T'$.
3. A finite group that acts on a tree without inversions fixes a vertex. Chapter 6 proves this. Here you can also see it directly. The edges form one orbit, so the tree is finite. Remove all leaves again and again, until one vertex or one edge remains. The group keeps it, and without inversions it fixes a vertex.
:::

::: answer chk:gend-computing
1. $c(5) \leq 4$. We know nothing about the number of ends. The parts can grow together for a larger $R$, and there can be more components outside a larger ball.
2. It proves $c(n) \leq 1$ for this $n$. For a larger ball there can be more components. For $\mathbb{Z}$ with the generators $1$ and $2$ nothing falls apart after we remove the point $0$, but there are two ends.
3. $n = 2$ and each larger number, since the only two ends are separated by a narrow cut.
:::

## Exercises

::: solution exr:gend-comb
Let $B_n$ be the set of the vertices $(m, j)$ with $m, j \leq n$. Outside $B_n$ there are these components: for each $m \leq n$ the rest $T_m = \{ (m, j) : j > n \}$ of a tooth, and the set $R_n$ of all vertices with $m > n$, which is connected along the row $j = 0$. All are infinite. Each finite set lies in some $B_n$, so an end is a decreasing sequence of such components. If one of them is the rest of the tooth $m$, then the later ones are too. This gives one end $\tau_m$ for each $m \geq 0$. Otherwise the sequence is $R_0 \supseteq R_1 \supseteq \cdots$, and this is one more end $\sigma$.

The set $U(B_n, T_m) = \{ \tau_m \}$ is open for $m \leq n$, so each $\tau_m$ is isolated. The set $U(B_n, R_n)$ consists of $\sigma$ and all $\tau_m$ with $m > n$. So $\sigma$ is not isolated, and $\tau_m \to \sigma$ for $m \to \infty$. The space of ends is homeomorphic to $\{ 0 \} \cup \{ \frac1n : n \geq 1 \}$.
:::

::: solution exr:gend-prism
Take the generators $(1, 0)$ and $(0, 1)$, and let $K_n = \{ (x, i) : |x| \leq n \}$. No edge joins a point with $x > n$ to a point with $x < -n$. The points with $x > n$ are connected: change $i$ first and then $x$. The same holds for $x < -n$. So $X \setminus K_n$ has two components, and both are infinite.

Each finite set $K$ lies in some $K_n$. Each infinite component of $X \setminus K$ contains points outside $K_n$, so it contains one of the two components of $X \setminus K_n$. So $K$ never leaves more than two infinite components. The sequences of components outside $K_0, K_1, \dots$ are the two constant choices of the side, so there are two ends.
:::

::: solution exr:gend-free-parts
The graph is the tree $T_{2r}$. Let $g$ have the length $n + 1$, and let $W_g$ be the set of the elements whose reduced word begins with the reduced word of $g$. Each element of length more than $n$ lies in exactly one $W_g$. The set $W_g$ is connected, since you can remove the last letter of a longer word and stay in $W_g$. An edge that leaves $W_g$ ends in the element with the reduced word of $g$ without its last letter, and this has the length $n$. So the sets $W_g$ are the components. There are $2r$ choices for the first letter and $2r - 1$ for each of the next $n$ letters. So the number is $2r(2r - 1)^n$, and all components are infinite. For $r = 2$ it is $4 \cdot 3^n$. If we remove only the vertices of length less than $n$ with $n \geq 1$, we remove the ball $B(n - 1)$. So the number is $2r(2r - 1)^{n - 1}$.
:::

::: solution exr:gend-ladder
Choose $n$ such that all end points of the edges of $\partial A$ have $|x| \leq n$. The sets $\{ x > n \}$ and $\{ x < -n \}$ are connected, so each of them lies in $A$ or in $A^*$. They lie on different sides, since otherwise one side is finite. Each of the two rails goes from one set to the other. So each rail has at least one edge in $\partial A$, and $|\partial A| \geq 2$. If a rung lies in $\partial A$ too, then $|\partial A| \geq 3$. But $\{ x \geq 0 \}$ has only two boundary edges, so $A$ is not narrow.

Let $A$ be narrow. Then no rung lies in $\partial A$, and each rail has exactly one edge in $\partial A$. After replacing $A$ by $A^*$, if necessary, $\{ x > n \} \subseteq A$. Then $A$ consists of the points $(x, 0)$ with $x \geq n_0$ and $(x, 1)$ with $x \geq n_1$. No rung leaves $A$, so $n_0 = n_1$. The narrow cuts are the sets $\{ x \geq n \}$ and their complements.
:::

::: solution exr:gend-finite-normal
The projection $G \to G/N$ is a quasi-isometry by @prop:qiso-first. So by @thm:gend-invariant it gives a homeomorphism of the spaces of ends.

Let $n \in N$, and let $M$ be the largest length of an element of $N$. The word metric does not change under multiplication from the left, so
$$ d(g, ng) = |g^{-1}ng| \leq M \quad \text{for all } g \in G , $$
since $g^{-1}ng \in N$. So the map $f(g) = ng$ has a bounded distance from the identity. In the proof of @thm:gend-invariant we saw that two such maps give the same map of the ends. So $n\varepsilon = f_*(\varepsilon) = \varepsilon$ for each end $\varepsilon$.
:::

::: solution exr:gend-no-group
Take the line $\mathbb{Z}$, and for each $n \neq 0$ attach a path with $|n|$ edges at the vertex $n$. Outside the finite set of all points that belong to $-n, \dots, n$ and their paths there are two components. So the graph has two ends.

The vertex $n \neq 0$ of the line has the valence $3$. The free end point of its path has the valence $1$, and all other vertices have the valence $2$. An automorphism keeps valences and distances. So for a vertex of valence $1$ it keeps the distance to the nearest vertex of valence $3$. For the end point of the path at $n$ this distance is $|n|$. So the end points of the paths at $1, 2, 3, \dots$ lie in different orbits of each group that acts.
:::

::: solution exr:gend-torsion
If $G$ has two ends, then by @thm:gend-two it contains an element of infinite order. So an infinite group in which each element has finite order does not have two ends.

Let $G$ have two ends, and let $H$ be the subgroup of the elements that fix both ends. If $H = G$, then by the proof of @thm:gend-two the elements of finite order form the subgroup $N$. Let $H \neq G$. The proof shows that each $x \in G \setminus H$ satisfies $x^2 \in N$, so $x$ has finite order. Let $g \in H$ be an element of infinite order and $x \in G \setminus H$. Then $gx \notin H$, so $gx$ and $x^{-1}$ have finite order. But their product $g$ does not. So the elements of finite order are not a subgroup.
:::

::: solution exr:gend-hyperbolic-plane
Fix a point $0$. Each bounded set $K$ lies in a disc of some radius $r$ about $0$. Let $p$ and $q$ be points with distances $s \geq s' > r$ from $0$. Go from $q$ along the geodesic from $0$ through $q$, away from $0$, to the distance $s$. Then go along the circle of radius $s$ about $0$ to $p$. The circle is a path, since it is the image of the continuous map that sends an angle to the point at the distance $s$ in this direction. The whole path stays outside the disc. So the outside of the disc is path connected. Each unbounded path component of $\mathbb{H}^2 \setminus K$ contains a point outside the disc, so it contains the whole outside. So there is only one such component for each $K$, and $\mathbb{H}^2$ has one end.
:::

::: solution exr:gend-bs
The pair $(k, d)$ is the map $u \mapsto 2^ku + d$ with $d \in \mathbb{Z}[\frac12]$. The edges at $(k, d)$ go to $(k \pm 1, d)$ and to $(k, d \pm 2^k)$. The sets $Q_n$ are finite, and each finite set lies in one of them. We show that the outside of $Q_n$ is connected. Then each infinite component of $X \setminus K$ with $K \subseteq Q_n$ contains the whole outside, and there is one end.

Call $d$ *free* if $|d| > n$ or $2^nd \notin \mathbb{Z}$. If $d$ is free, then $(k, d)$ is outside $Q_n$ for each $k$, and we can change $k$ as we like.

*Each point outside $Q_n$ is joined to a point with $k = n + 1$.* If $d$ is free or $k > n$, we change $k$ to $n + 1$. The remaining case is $k < -n$. All points with this $k$ are outside $Q_n$. We change $d$ by steps of $2^k$ until it is larger than $n$. Now it is free.

*Each point $(n + 1, d)$ is joined to $(n + 1, n + 1)$.* All points with $k = n + 1$ are outside $Q_n$. Add $2^{n+1}$ to $d$ until $d > n$, so that it is free. Choose $j > n$ with $2^jd \in \mathbb{Z}$, and go to $(-j, d)$. All points with $k = -j$ are outside $Q_n$. The difference of $d$ and $n + 1$ is a multiple of $2^{-j}$, so we can go to $(-j, n + 1)$. The number $n + 1$ is free, and we go up to $(n + 1, n + 1)$.
:::

::: solution exr:gend-free-product
We may assume $|G_2| \geq 3$. Choose $a \in G_1 \setminus \{ 1 \}$ and two different elements $b, b' \in G_2 \setminus \{ 1 \}$. Take the union of finite generating sets of $G_1$ and $G_2$ as generators. Each element of $G_1 * G_2$ has a reduced form, a product of nontrivial elements that come from $G_1$ and $G_2$ in turn. We call them its syllables.

Let $W$ be the set of the elements whose reduced form begins with a syllable from $G_1$. The product with a generator from the right changes, removes or adds only the last syllable. So an edge that leaves $W$ ends at $1$. It follows that each edge that leaves $bW$ ends at $b$, and each edge that leaves $b'W$ ends at $b'$. The elements of $bW$ have the first syllable $b$ and at least two syllables, and in the same way for $b'$. So $W$, $bW$ and $b'W$ are disjoint, and they do not contain $1, b, b'$. They are infinite, since $W$ contains $a, aba, ababa, \dots$.

Let $K = \{ 1, b, b' \}$. No edge of $X \setminus K$ leaves one of the three sets, so each is a union of components of $X \setminus K$. There are only finitely many components, so each of the three sets contains an infinite one. So there are at least three ends, and by @thm:gend-number there are infinitely many.
:::

::: solution exr:gend-normal
Choose a finite generating set of $G$ that contains a finite generating set of $N$. The number of ends does not depend on this choice. A coset $gN$ is connected, since you can go from $gn$ to each $gn'$ by the generators of $N$. Since $N$ is normal, $gN = Ng$.

Let $K$ be a finite set of vertices. We call a coset *free* if it does not meet $K$. There are infinitely many cosets, and only finitely many are not free.

Let $g, h \in G$, and let $\pi$ be a path from $g$ to $h$. For $n \in N$ the path $n\pi$ goes from $ng \in gN$ to $nh \in hN$. The group acts freely on the vertices, so each pair of a vertex of $\pi$ and a point of $K$ excludes at most one $n$. So $n\pi$ avoids $K$ for all but finitely many $n \in N$. We use this twice.

- Let $gN$ and $hN$ be free. $N$ is infinite, so there is an $n$ such that $n\pi$ avoids $K$. So the two cosets lie in the same component of $X \setminus K$. So all free cosets lie in one component $D$.
- Let $gN$ be a coset that is not free, and let $hN$ be free. Then all but finitely many points $ng$ of $gN$ are joined to $hN$ outside $K$. So they lie in $D$.

A component of $X \setminus K$ different from $D$ contains no point of a free coset and only finitely many points of each of the finitely many others. So it is finite, and $D$ is the only infinite component. This holds for each $K$, so $G$ has one end.
:::

::: solution exr:gend-dunwoody
In this solution we call $A$ a *thick cut* if $\partial A$ is finite and $A$ and $A^*$ both contain a ray. Let $k$ be the least number of edges in the boundary of a thick cut, and let the *narrow* cuts be the thick cuts with $k$ boundary edges. We go through Sections 5.5 to 5.7 and replace "is infinite" by "contains a ray". The basic remark is this. If $B$ has a finite boundary and a set $P$ contains a ray, then $P \cap B$ or $P \cap B^*$ contains a ray. For the ray uses each edge of $\partial B$ at most once, so from some point on it stays on one side of $B$.

*Connected sides.* Let $A$ be narrow. Without the edges of $\partial A$ the set $A$ falls into components, and each of them has an edge of $\partial A$ in its boundary. A ray in $A$ lies in one component $D$. The complement of $D$ contains $A^*$, so it contains a ray, and $D$ is a thick cut. If there were a second component, then $|\partial D| < |\partial A| = k$, which is false. So $A$ is connected, and so is $A^*$.

*Finitely many cuts.* The proof of @lem:gend-finitely-many uses only that the graph is connected. So each edge lies in the boundary of only finitely many narrow cuts.

*Corners.* Part 1 of @lem:gend-corners holds for all sets with finite boundaries. Let $A$ and $B$ be narrow. By the basic remark for $P = A$ and $P = A^*$, and with $A$ and $B$ exchanged, a corner without a ray has two neighbouring corners that contain a ray. These two are opposite. So there is always a pair of opposite corners that both contain a ray. Let $C$ and $D$ be such a pair. Then $C^* \supseteq D$ and $D^* \supseteq C$, so both are thick cuts. By part 1 their boundaries have together at most $2k$ edges, so both are narrow.

*Crossings.* Let $m(A)$ be the number of narrow cuts that cross $A$. There is a finite connected set $K$ that contains the end points of the edges of $\partial A$. As in @thm:gend-nested, each narrow cut that crosses $A$ has a boundary edge between two vertices of $K$. There are finitely many such edges, so $m(A)$ is finite. The comparison of crossings in part 2 uses only that all cuts, and $C$ and $D$, are nonempty. So @eq:gend-crossings holds, and any two narrow cuts with the least $m(A)$ are nested. If $A$ is one of them and $g$ is an automorphism, then $gA$ is also one. So $A$ is nested with each $gA$.

*The tree.* Let $\mathcal{E}$ be the set of all $gA$ and $gA^*$ for the automorphisms $g$ of $X$. These cuts are pairwise nested. If $C \subseteq E \subseteq D$ in $\mathcal{E}$, then a path from $C$ to $D^*$ contains an edge of $\partial E$. So there are only finitely many such $E$ for given $C$ and $D$. So $\mathcal{E}$ has the three properties of Section 5.7. The proof of @prop:gend-structure-tree uses only these and that the members of $\mathcal{E}$ and their complements are nonempty. So $T(\mathcal{E})$ is a tree. The automorphisms act on it by $g[C] = [gC]$, and the edges form one orbit.
:::

::: solution exr:gend-extra-generator
The program `Cuts` of Section 5.8 finds no set with one or two boundary edges through the edges at $1$. For three edges it finds, up to complements, one set through the edges from $1$ to $c$ and to $cu$, and one set through the edge from $1$ to $u^{-1}c$. It finds no set through the edges from $1$ to $u$ and to $u^{-1}$. The first set has the boundary edges $\{ 1, c \}$, $\{ 1, cu \}$ and $\{ u, c \}$.

Now the proof for the infinite graph $X$. The *triangle* at $g$ is $\{ g, gu, gu^{-1} \}$. Each vertex $g$ gives two neighbouring triangles, the one at $g$ and the one at $gc$. Three edges join them: from $g$ to $gc$, from $g$ to $gcu$, and from $gu$ to $gc$. The last one belongs to the generator $cu$, since $gc \cdot cu = gu$. For $gc$ in place of $g$ these are the same three edges. There are no other edges between different triangles. The triangles with these pairs of neighbours form the tree $T_3$, as for the generators $c$ and $u$.

Let $A$ be a cut of $X$.

- *No triangle has points on both sides.* Then $A$ is a union of triangles, and there are neighbouring triangles on different sides. All three edges between them lie in $\partial A$. So $|\partial A| \geq 3$. If there is equality, then only one pair of neighbouring triangles lies on different sides. So $A$ is one of the two sides of this place of the tree.
- *Some triangle has points on both sides.* Then two of its edges lie in $\partial A$. One of its points, say $v$, is on one side and the other two are on the other side. The path from $v$ over $vc$ to $vu$ and the path from $vu^{-1}$ over $vu^{-1}c$ to $v$ join $v$ to the other two points. They have no common edge and use no edge of the triangle, so each contains an edge of $\partial A$. So $|\partial A| \geq 4$.

So $k = 3$, and the narrow cuts are the sides of the places between two neighbouring triangles. These are the same sets as the narrow cuts for the generators $c$ and $u$, although $k$ is now $3$ and not $1$. They are nested, and the structure tree does not change.
:::

::: solution exr:gend-lean-corners
Mathlib has the pairs of adjacent vertices $(x, y)$ with $x \in A$ and $y \in B$ as `G.interedges A B`. So $|\partial A|$ is the number of elements of `G.interedges A Aᶜ`. The first theorem writes it as a sum over all pairs of vertices with the terms $0$ and $1$. Then it is enough to compare the terms for each pair, and this is a list of $32$ cases.

```lean
open Finset

theorem card_boundary {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (A : Finset V) :
    #(G.interedges A Aᶜ) = ∑ p : V × V,
      if p.1 ∈ A ∧ p.2 ∉ A ∧ G.Adj p.1 p.2 then 1 else 0 := by
  rw [← card_filter]
  congr 1
  ext p
  simp [SimpleGraph.mem_interedges_iff]

theorem card_boundary_corners {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (A B : Finset V) :
    #(G.interedges (A ∩ B) (A ∩ B)ᶜ) + #(G.interedges (A ∪ B) (A ∪ B)ᶜ)
      ≤ #(G.interedges A Aᶜ) + #(G.interedges B Bᶜ) := by
  simp only [card_boundary, ← sum_add_distrib]
  refine sum_le_sum fun p _ => ?_
  by_cases h₁ : p.1 ∈ A <;> by_cases h₂ : p.1 ∈ B <;>
    by_cases h₃ : p.2 ∈ A <;> by_cases h₄ : p.2 ∈ B <;>
    by_cases h₅ : G.Adj p.1 p.2 <;> simp [h₁, h₂, h₃, h₄, h₅]
```
:::
