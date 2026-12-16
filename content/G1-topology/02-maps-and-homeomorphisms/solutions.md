---
title: Solutions
---

## Check yourself

::: answer chk:tmap-continuity
1. Only the constant maps. If $f(a) \ne f(b)$, an open interval about $f(b)$ that misses $f(a)$ has the preimage $\{ b \}$, which is not open.
2. The closed sets of the cofinite topology are the finite sets and $\mathbb{R}$. An injective map has a finite preimage for each finite set, and the preimage of $\mathbb{R}$ is $\mathbb{R}$. So it is continuous by (2) of @thm:tmap-equivalent-forms.
3. If $f$ is continuous at $x$ and $V$ is a neighbourhood of $f(x)$, then $f^{-1}(V)$ contains a neighbourhood $U$ of $x$, so it is one. Conversely, take $U = f^{-1}(V)$; then $f(U) \subseteq V$.
:::

::: answer chk:tmap-building
1. The sets $(-\infty, 0]$ and $[0, \infty)$ are closed, the maps $x$ and $x^2$ are continuous on them, and they agree at $0$. Apply @thm:tmap-pasting.
2. The sets $(a, \infty)$ are open for the usual topology, so the identity is continuous. The preimage of $(0, \infty)$ under $x \mapsto -x$ is $(-\infty, 0)$, which is not open in $R$.
3. Take $A = [0, 1)$ and $B = \mathbb{R} \setminus A$, with the maps $0$ on $A$ and $1$ on $B$. Neither set is open or closed, and the pasted map jumps at $0$ and at $1$.
:::

::: answer chk:tmap-homeomorphisms
1. The map $t \mapsto t/(1 - t)$, with the inverse $s \mapsto s/(1 + s)$.
2. No. The identity is a continuous bijection, but its inverse is not continuous: $\{ 0 \}$ is open in the discrete topology and not in the usual one.
3. Since $f$ is continuous, $f(\overline{A}) \subseteq \overline{f(A)}$ by @exr:tmap-closure-image. Apply this to $f^{-1}$ and $f(A)$ to get $f^{-1}(\overline{f(A)}) \subseteq \overline{A}$, so $\overline{f(A)} \subseteq f(\overline{A})$.
:::

::: answer chk:tmap-open-closed
1. The exponential is a homeomorphism from $\mathbb{R}$ onto the open set $(0, \infty)$, so it maps open sets to open sets of $(0, \infty)$, which are open in $\mathbb{R}$. The closed set $\mathbb{R}$ goes to $(0, \infty)$, which is not closed.
2. Each subset of a discrete space is open and closed.
3. If $f$ and $g$ are open and $U$ is open, $f(U)$ is open, and so is $g(f(U))$.
:::

::: answer chk:tmap-initial-final
1. The sets $f^{-1}(V)$ with $V$ open in $\mathbb{R}$. They already form a topology, since preimages keep unions and intersections.
2. The preimages of $\{ 0 \}$, $\{ 1 \}$ are $(-\infty, 0)$ and $[0, \infty)$; only the first is open. So the open sets are $\varnothing$, $\{ 0 \}$ and $\{ 0, 1 \}$, a copy of the Sierpiński space.
3. The initial topology of an empty family is the indiscrete topology, since the empty subbasis generates $\{ \varnothing, X \}$. The final topology of an empty family is the discrete topology, since each set satisfies the empty condition.
:::

::: answer chk:tmap-sequences
1. A sequence converges to $x$ exactly when it is equal to $x$ from some point on, since $\{ x \}$ is a neighbourhood of $x$. Such a sequence goes to a sequence that is equal to $f(x)$ from some point on, which converges to $f(x)$ in each space.
2. By @prop:tsp-cocountable-sequences the convergent sequences of $\mathbb{R}_c$ are equal to their limit from some point on, and part 1 applies.
:::

## Exercises

::: solution exr:tmap-finite-maps
1. $f^{-1}(\{ a \}) = \{ b \}$ is not open, so $f$ is not continuous. For $g$, the preimages of $\{ a \}$ and $\{ a, b \}$ are $\{ a, b \}$ and $X$, so $g$ is continuous. For $h$, both preimages are $\{ a \}$, so $h$ is continuous.
2. A homeomorphism maps the least nonempty open set $\{ a \}$ onto itself, and the open set $\{ a, b \}$ with two points onto itself. So it fixes $a$, then $b$, then $c$.
:::

::: solution exr:tmap-intervals
1. The map is a bijection, and it and its inverse $s \mapsto (s - a)/(b - a)$ are polynomials, so they are continuous.
2. The inverse is $s \mapsto s/(1 + s)$, and both maps are quotients of polynomials with denominators that are not zero.
:::

::: solution exr:tmap-identity
The identity from $(\mathbb{R}, \mathcal{T})$ to $(\mathbb{R}, \mathcal{T}')$ is continuous exactly when $\mathcal{T}' \subseteq \mathcal{T}$. The cofinite topology lies in the three others, and each topology lies in the discrete one. The usual and the cocountable topologies are not comparable. The set $(0, 1)$ is open in the first and not in the second, and the irrational numbers form an open set in the second and not in the first. Besides the four identities of a topology to itself, the continuous ones go from the cocountable, the usual and the discrete topologies to the cofinite one. They also go from the discrete topology to the cocountable and the usual ones.
:::

::: solution exr:tmap-sierpinski
The open sets of $S$ are $\varnothing$, $\{ 1 \}$ and $S$, with the preimages $\varnothing$, $f^{-1}(1)$ and $X$. So $f$ is continuous exactly when $f^{-1}(1)$ is open. A map $X \to S$ is fixed by the set where it is $1$, so the map $U \mapsto \chi_U$ is a bijection from the open sets onto the continuous maps.
:::

::: solution exr:tmap-pasting-proof
1. For $F$ closed in $Y$, $h^{-1}(F) = \bigcup_{j=1}^{k} f_j^{-1}(F)$, where $f_j$ is the map on $A_j$. As in the proof of @thm:tmap-pasting, each $f_j^{-1}(F)$ is closed in $X$, and a finite union of closed sets is closed.
2. For $V$ open in $Y$, $h^{-1}(V) = \bigcup_i f_i^{-1}(V)$. The set $f_i^{-1}(V)$ is open in $U_i$, so it is $O \cap U_i$ for an open $O$ of $X$, and it is open in $X$. Any union of open sets is open.
:::

::: solution exr:tmap-graph-closed
1. Let $(x, y)$ be off the graph, so $y \ne f(x)$. Choose disjoint open sets $V \ni y$ and $W \ni f(x)$. Then $f^{-1}(W) \times V$ is open, holds $(x, y)$, and misses the graph: if $(x', f(x'))$ were in it, $f(x')$ would lie in $W \cap V$. So the complement of the graph is open.
2. The graph is $\{ (0, 0), (1, 1) \}$. Each basic open set $U \times V$ that holds $(1, 0)$ has $1 \in U$ and $0 \in V$, so $V = S$, and it holds $(1, 1)$. So the complement of the graph is not open.
:::

::: solution exr:tmap-closure-image
Let $f$ be continuous and $x \in \overline{A}$. Each open $V \ni f(x)$ has an open preimage that holds $x$, so it meets $A$, and $V$ meets $f(A)$. So $f(x) \in \overline{f(A)}$. Next, let the second form hold, and let $A = f^{-1}(B)$. Then $f(\overline{A}) \subseteq \overline{f(A)} \subseteq \overline{B}$, so $\overline{A} \subseteq f^{-1}(\overline{B})$. Last, let the third form hold, and let $B$ be closed. Then $\overline{f^{-1}(B)} \subseteq f^{-1}(B)$, so $f^{-1}(B)$ is closed, and $f$ is continuous by @thm:tmap-equivalent-forms.
:::

::: solution exr:tmap-open-closed-examples
1. Not open, since $\mathbb{R}$ goes onto $[0, \infty)$. Closed: let $F$ be closed and $x_n^2 \to y$ with $x_n \in F$. The sequence $(x_n)$ is bounded, so a subsequence converges to some $x$, which lies in $F$, and $y = x^2 \in f(F)$.
2. Open, since an open interval of length less than $2\pi$ goes onto an open arc, and each open set is a union of such intervals. Not closed: the set $\{ 2\pi n + 1/n : n \ge 1 \}$ is closed, since it has no limit points, and its image has the limit point $(1, 0)$, which is not in it.
3. Open, since $(a, b) \times (c, d)$ goes onto $(a + c, b + d)$. Not closed: the set $\{ (x, 1/x - x) : x > 0 \}$ is closed, as the graph of a continuous map on $(0, \infty)$ whose values go to $\infty$ as $x \to 0$, and its image is $(0, \infty)$.
:::

::: solution exr:tmap-subbasis-order
1. We have $\{ \max(f, g) > a \} = \{ f > a \} \cup \{ g > a \}$ and $\{ \max(f, g) < b \} = \{ f < b \} \cap \{ g < b \}$, both open. For the minimum, exchange the union and the intersection.
2. If $s = \sup_i f_i$, then $\{ s > a \} = \bigcup_i \{ f_i > a \}$, which is open. The maps $f_n(x) = \min(1, \max(0, nx))$ are continuous, and their supremum is $0$ for $x \le 0$ and $1$ for $x > 0$, which is not continuous.
:::

::: solution exr:tmap-lean
Mathlib proves the closed set form as `continuous_iff_isClosed`, gives the preimage of a closed set as `IsClosed.preimage`, and gives composites as `Continuous.comp`:

```lean
example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] (f : X → Y) :
    Continuous f ↔ ∀ s : Set Y, IsClosed s → IsClosed (f ⁻¹' s) :=
  continuous_iff_isClosed

example {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y] {f : X → Y}
    (hf : Continuous f) {s : Set Y} (hs : IsClosed s) : IsClosed (f ⁻¹' s) :=
  hs.preimage hf

example {X Y Z : Type*} [TopologicalSpace X] [TopologicalSpace Y] [TopologicalSpace Z]
    {f : X → Y} {g : Y → Z} (hf : Continuous f) (hg : Continuous g) : Continuous (g ∘ f) :=
  hg.comp hf
```
:::

::: solution exr:tmap-initial-proof
1. If $g$ is continuous, so are the composites $f_i \circ g$. Conversely, the sets $f_i^{-1}(V)$ form a subbasis of $X$, and $g^{-1}(f_i^{-1}(V)) = (f_i \circ g)^{-1}(V)$ is open. By @prop:tmap-subbasis-test, $g$ is continuous.
2. Let $\mathcal{T}$ be the initial topology. The identity $(X, \mathcal{T}') \to (X, \mathcal{T}')$ is continuous, so each $f_i$ is continuous on $\mathcal{T}'$, and $\mathcal{T} \subseteq \mathcal{T}'$. The identity $g \colon (X, \mathcal{T}) \to (X, \mathcal{T}')$ has $f_i \circ g = f_i$, which is continuous on $\mathcal{T}$, so $g$ is continuous and $\mathcal{T}' \subseteq \mathcal{T}$.
:::

::: solution exr:tmap-cofinite
1. If $f$ is continuous, each fibre $f^{-1}(y)$ is closed, so it is finite or all of $\mathbb{R}$, and in the second case $f$ is constant. Conversely, a constant map is continuous, and if each fibre is finite, the preimage of a finite set is a finite union of finite sets. A polynomial that is not constant has at most its degree of roots in each fibre.
2. Let $f(a) \ne f(b)$, and take disjoint open intervals $V \ni f(a)$ and $W \ni f(b)$. Then $f^{-1}(V)$ and $f^{-1}(W)$ are open and nonempty in $\mathbb{R}_f$, so they have finite complements, and they meet. A point in both has its image in $V \cap W = \varnothing$, which is impossible.
:::

::: solution exr:tmap-interval-not-homeomorphic
1. Let $h \colon [0, 1) \to (0, 1)$ be a homeomorphism. It restricts to a homeomorphism from $(0, 1)$ onto $(0, 1) \setminus \{ h(0) \}$. The first set is connected and the second is not an interval, so it is not connected.
2. Removing either end of $[0, 1]$ leaves an interval, so $[0, 1]$ has two points whose removal leaves a connected set. In $[0, 1)$ only $0$ has this property. A homeomorphism keeps the number of such points.
3. Removing a point from $\mathbb{R}$ leaves a set that is not connected. Removing a point from $\mathbb{R}^2$ leaves a set in which any two points are joined by a path of two segments, so it is connected (@thm:mcon-path-connected).
:::

::: solution exr:tmap-embedding-criterion
1. If $f$ is open and $U$ is open in $X$, then $f(U)$ is open in $Y$, so $f(U) = f(U) \cap f(X)$ is open in $f(X)$. So the bijection $X \to f(X)$ is open, and a homeomorphism by @prop:tmap-open-bijection. The closed case is the same.
2. The inverse of $X \to f(X)$ is the restriction of $r$ to $f(X)$, which is continuous. The inclusion of $\mathbb{R}$ as the axis of $\mathbb{R}^2$, with $r(x, y) = x$, is not open, since the axis is not open.
:::

::: solution exr:tmap-frechet
1. The set $X$ is closed, and $\varnothing$ is closed, since it has no sequences. An intersection of closed sets is closed. Let $A$ and $B$ be closed, and let a sequence of $A \cup B$ have the limit $x$. Infinitely many terms lie in $A$, say, and they form a subsequence with the limit $x$, so $x \in A$. So finite unions of closed sets are closed, and the complements form a topology.
2. Let $F$ be closed in the target, and let a sequence of $f^{-1}(F)$ have the limit $x$. The images lie in $F$ and have the limit $f(x)$, so $f(x) \in F$. So $f^{-1}(F)$ is closed.
3. A convergent sequence is equal to its limit from some point on, so each set holds the limits of its convergent sequences, and each set is closed. So the topology of part 1 is discrete, and it differs from the cocountable topology that gave the limits.
:::
