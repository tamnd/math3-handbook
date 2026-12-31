---
title: Exercises
---

::: exercise exr:indd-countable {level=1}
Let $X$ be a countable metric space. For $x \in X$, show that only countably many numbers $r > 0$ are distances $d(x, y)$ with $y \in X$. Deduce that the balls $B(x, r)$ with $r$ not such a distance have empty boundary, and that $\operatorname{ind} X \le 0$.
:::

::: exercise exr:indd-rational-plane {level=1}
Show that $\operatorname{ind} \mathbb{Q}^n = 0$ and $\operatorname{ind} \mathbb{P}^n = 0$ for $n \ge 1$, where $\mathbb{P}$ is the set of the irrationals. Use open cubes whose corners have irrational coordinates for $\mathbb{Q}^n$, and rational coordinates for $\mathbb{P}^n$.
:::

::: exercise exr:indd-open-union {level=1}
Let $X$ be a regular space and $X = X_1 \cup X_2$ with $X_1$ and $X_2$ open and disjoint. Show that $\operatorname{ind} X = \max(\operatorname{ind} X_1, \operatorname{ind} X_2)$.
:::

::: exercise exr:indd-ind-closed {level=1}
Let $X$ be a normal space and $F \subseteq X$ closed. Show that $\operatorname{Ind} F \le \operatorname{Ind} X$. Use induction on $n = \operatorname{Ind} X$, and for an open set $V'$ of $F$ use the open set $V'' \cup (X \setminus F)$ of $X$, where $V'' \cap F = V'$.
:::

::: exercise exr:indd-irrationals-nn {level=2}
Let $\mathcal{N} = \mathbb{N}^{\mathbb{N}}$ be the Baire space (@def:cplt-baire-sequence-space).

1. Find a homeomorphism of $\mathbb{R}$ onto $(0, 1)$ that maps $\mathbb{Q}$ onto $\mathbb{Q} \cap (0, 1)$. Use maps that are linear on each interval $[k, k + 1]$.
2. Deduce from @thm:cplt-nn-irrationals that $\mathbb{P}$ is homeomorphic to $\mathcal{N}$.
3. Show directly that the cylinders of $\mathcal{N}$ are clopen and form a base, so that $\operatorname{ind} \mathcal{N} = 0$.

@thm:cplt-irrationals says only that $\mathbb{P}$ is completely metrizable; part 2 gives more.
:::

::: exercise exr:indd-cantor-square-brouwer {level=2}
Prove again that $C \times C$ is homeomorphic to $C$, this time with @prop:indd-cantor-unique. Show that $C \times C$ is compact and metric, has a base of clopen sets, and has no isolated points.
:::

::: exercise exr:indd-rn-pieces {level=2}
For $0 \le k \le n$ let $Z_k$ be the set of the points of $\mathbb{R}^n$ with exactly $k$ rational coordinates.

1. For a set $S$ of $k$ indices and $q \in \mathbb{Q}^S$, let $Z_{S, q}$ be the set of the points $x \in Z_k$ with $x_i = q_i$ for $i \in S$. Show that $Z_{S, q}$ is closed in $Z_k$ and homeomorphic to $\mathbb{P}^{n-k}$.
2. Deduce with @thm:indd-sum that $\operatorname{ind} Z_k \le 0$, and that $\operatorname{ind} \mathbb{R}^n \le n$.
:::

::: exercise exr:indd-two-pieces {level=2}
Show that $\mathbb{R}$ is the union of two zero-dimensional subspaces, although $\operatorname{ind} \mathbb{R} = 1$. Show that $\mathbb{R}$ is not a countable union of closed zero-dimensional subspaces. Which hypothesis of @thm:indd-sum fails for the first union?
:::

::: exercise exr:indd-exactly-one {level=2}
Let $Z_1$ be the set of the points of the plane with exactly one rational coordinate.

1. Let $r$ be rational. Show that the lines $x + y = r$ and $x - y = r$ contain no point of $Z_1$.
2. Deduce that $\operatorname{ind} Z_1 \le 0$, with open squares whose sides lie on such lines [@hurewicz1941, Chapter II, Example II 6].
3. Show that the set $Z_1 \cup \mathbb{Q}^2$ of the points with at least one rational coordinate has $\operatorname{ind} = 1$.
:::

::: exercise exr:indd-erdos-clopen {level=2}
Let $E$ be Erdős space. Show that each nonempty clopen set of $E$ is unbounded. Use the proof of @prop:indd-erdos, translations by points of $E$, and the maps $z \mapsto q z$ with $q$ rational.
:::

::: exercise exr:indd-cantor-compute {level=2 compute=true}
The package examples/G27/cantor works with finite words of zeros and ones. `Interval(w)` returns the interval of $C$ that the cylinder $[w]$ gives under $h$, with ends as fractions over $3^L$ for $L = \lvert w \rvert$. `Split(w)` returns the words of the even and the odd letters of $w$, and `Merge(x, y)` is its inverse. `Cover(L)` lists the $2^L$ words of length $L$.

1. Run `Cover(6)`. How many intervals are there, what is their total length, and why do they form a clopen cover of $C$ by disjoint sets?
2. Find `Interval` of $w = 010011$, and `Split(w)` with the intervals of the two halves. Check that the alternate-digit map sends $C \cap$ `Interval(w)` onto the product of the two intervals with $C \times C$.
3. Explain why the test of the package, which checks `Merge(Split(w)) = w` for all $4096$ words of length $12$, also checks that $\alpha$ maps the cover of level $12$ onto the products of covers of level $6$.
:::

::: exercise exr:indd-cantor-products {level=2}
Use @prop:indd-cantor-unique to show that the countable product $C^{\mathbb{N}}$ and the space $\{ 0, 1, 2 \}^{\mathbb{N}}$ are homeomorphic to $C$. For the compactness use @thm:cpt-countable-product.
:::

::: exercise exr:indd-erdos-square {level=3}
Let $E$ be Erdős space. Show that $(x, y) \mapsto (x_1, y_1, x_2, y_2, \dots)$ is a homeomorphism of $E \times E$ onto $E$. Deduce that $\operatorname{ind} (E \times E) = 1$. So the dimension of a product can be less than the sum of the dimensions of its factors.
:::

::: exercise exr:indd-fan-vertex {level=3}
Let $F$ be the Cantor fan with vertex $v$ (@ex:indd-fan).

1. Show that $F$ is connected.
2. Show that $\operatorname{ind} F = 1$. At $v$, use the sets $\{ (x, y) \in F : y > 1 - s \}$.
3. Show that each open $U$ of $F$ with $v \in U$ and $\operatorname{diam} U < \frac12$ has an uncountable boundary.
:::

::: exercise exr:indd-compact-zero {level=4 source=hurewicz1941}
Let $X$ be a compact metric space. Show that $\operatorname{ind} X \le 0$ exactly when $X$ is totally disconnected [@hurewicz1941, Chapter II, §4, Proposition A]. For a point $p$, show first that the intersection $Q$ of all clopen sets that contain $p$ is connected. Then let $B$ be closed with $p \notin B$, and suppose that for each $q \in B$ some clopen set contains $q$ and misses $p$. Show that one clopen set contains $B$ and misses $p$.
:::

::: exercise exr:indd-lean-discrete {level=2 lean=true}
A discrete space has a base of clopen sets, the singletons. Prove in Lean that it is a `ZeroDimensionalSpace` in the sense of Mathlib, which also allows the empty space.

```lean
import Mathlib

example (X : Type*) [TopologicalSpace X] [DiscreteTopology X] :
    ZeroDimensionalSpace X := by
  sorry
```
:::

## Talk about it

- The plane $\mathbb{R}^2$ is the union of three zero-dimensional pieces. Explain to a friend why a union of two zero-dimensional sets can have dimension $1$, with $\mathbb{Q}$ and the irrationals.
- *Teach it.* Draw the first four levels of the binary tree on a board, and let the class find the cylinder $[0110]$ and its image in $C \times C$ under the alternate-digit map.
