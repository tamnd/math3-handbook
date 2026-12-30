---
title: Exercises
---

::: exercise exr:ocx-small {level=1}
Compute $\tilde{\chi}$ for each complex, from the definition and again with @prop:ocx-cone or @prop:ocx-gluing.

1. A path with $k \ge 1$ vertices and $k - 1$ segments.
2. A cycle with $k \ge 3$ vertices and $k$ segments.
3. A triangle with its inside, that is, the simplex $2^{\{1, 2, 3\}}$.
:::

::: exercise exr:ocx-antichain {level=1}
Let $A$ be an antichain with $k \ge 0$ elements. Describe $\Delta(A)$, and compute $\tilde{\chi}(\Delta(A))$; do not forget $k = 0$. Let $P$ be a bounded poset of length $2$ whose proper part has $k$ elements. Use @thm:ocx-hall to find $\mu(\hat{0}, \hat{1})$.
:::

::: exercise exr:ocx-ordinal {level=1}
Let $P$ and $Q$ be bounded posets, each of length at least $1$. Glue them: put $Q$ on top of $P$, and make the greatest element of $P$ the same element $z$ as the least element of $Q$. Show that $z$ is comparable to all elements of the glued poset, and find $\mu(\hat{0}_P, \hat{1}_Q)$. What does this give for a chain with $n + 1 \ge 3$ elements?
:::

::: exercise exr:ocx-triangle {level=1}
Let $\Delta = 2^{\{1, 2, 3\}}$. Draw the face poset $\mathcal{F}(\Delta)$, and draw its order complex as a triangle cut into small triangles. Count its vertices, segments and triangles, and check @prop:ocx-subdivision.
:::

::: exercise exr:ocx-fence {level=1}
The fence with four elements is the poset $a < b > c < d$, with no other relations. Is it dismantlable? Find its order complex, and check @cor:ocx-dismantlable-euler.
:::

::: exercise exr:ocx-boundary {level=2}
Let $n \ge 1$, and let $\partial_n$ be the complex of all proper subsets of $[n]$, the boundary of the simplex $2^{[n]}$.

1. Show that $\tilde{\chi}(\partial_n) = (-1)^n$. What is $\partial_1$?
2. Show that $\partial_n$ is shellable for $n \ge 2$: take its facets $[n] \setminus \{i\}$ in the order $i = 1, \dots, n$, and find the restrictions.
3. Explain how part 1 gives $\mu_{B_n}(\varnothing, [n]) = (-1)^n$ through @prop:ocx-subdivision and @thm:ocx-hall.
:::

::: exercise exr:ocx-atoms {level=2}
Let $L$ be a finite lattice in which $\hat{1}$ is not a join of atoms. This exercise shows $\mu(\hat{0}, \hat{1}) = 0$ by dismantling. Let $Q = L \setminus \{\hat{0}, \hat{1}\}$, and for $y \in Q$ let $g(y)$ be the join of the atoms below $y$.

1. Show that $L$ has at least three elements, that $g$ maps $Q$ into $Q$, that $g$ is order-preserving, and that $g(y) \le y$ and $g(g(y)) = g(y)$.
2. Let $y \in Q$ with $g(y) \ne y$, and let $y$ be minimal with this property. Show that every $z < y$ in $Q$ satisfies $z \le g(y)$, so that $y$ is removable in $Q$.
3. Remove such elements one at a time, and show that $Q$ is dismantlable. Use that $g(Q)$ has a greatest element.
4. Conclude that $\mu(\hat{0}, \hat{1}) = 0$. @cor:mfl-atoms proves the same fact by crosscuts.
:::

::: exercise exr:ocx-chains {level=2}
Let $a, b \ge 1$, and let $P = C_a \times C_b$, where $C_a = \{0 < 1 < \dots < a\}$.

1. Use @eq:ocx-product to show that $\tilde{\chi}(\Delta(\overline{P})) = 1$ if $a = b = 1$, and $0$ otherwise.
2. For $a = b = 1$, draw $\Delta(\overline{P})$. For $a = b = 2$, find a list that dismantles $\overline{P}$.
3. Check part 1 against @thm:mob-product and the values of $\mu$ on a chain.
:::

::: exercise exr:ocx-crown {level=2}
The crown is the poset $a, b < c, d$ with no other relations. Find an order-preserving map from the crown to itself without a fixed point. Then let $P$ be the crown with a new greatest element $e$ added. Show that $P$ is dismantlable. Show that each order-preserving map from $P$ to $P$ that agrees with your map on the crown sends $e$ to $e$.
:::

::: exercise exr:ocx-two-triangles {level=2}

1. Let $\Delta$ have the two facets $123$ and $345$. Show from @def:ocx-shellable that $\Delta$ is not shellable, but that $\tilde{\chi}(\Delta) \ge 0$.
2. Add the facet $234$. Show that the order $123$, $234$, $345$ is a shelling, and find the restrictions and $\tilde{\chi}$.
3. Let $\Delta$ be shellable of dimension $d$. Show that any two facets are joined by a list of facets in which each two neighbours share $d$ vertices.
:::

::: exercise exr:ocx-boolean {level=2}
Let $\sigma$ be a permutation of $[n]$, with $n \ge 1$.

1. In $B_n$, give the cover $S \lessdot S \cup \{a\}$ the label $\sigma(a)$. Show that this is an EL-labelling.
2. Find its only falling chain.
3. Use the labelling on each interval $[S, T]$ to find $\mu(S, T)$.
:::

::: exercise exr:ocx-divisors {level=2}
Let $n = p_1^{e_1} \cdots p_k^{e_k}$ with distinct primes $p_i$ and $e_i \ge 1$.

1. List the join-irreducible elements of $D_n$ in an order as in @thm:ocx-lattices, and describe the label of a cover $d \lessdot dp$.
2. Use @cor:ocx-distributive to find $\mu(1, n)$, and compare with @thm:mob-divisor.
3. For $n = 12$, write down the words of the three maximal chains, and find the falling ones.
:::

::: exercise exr:ocx-partitions-compute {level=2 compute=true}

1. Use `SemimodularLabels`, `IrrExtension` and `CountFalling` of `examples/D13/ordercomplex` with `lattice.Partitions` to count the falling chains of $\Pi_n$ for $n = 2, \dots, 6$. You should get $1, 2, 6, 24, 120$.
2. Explain the numbers with @thm:ocx-lattices and @thm:mob-partition-lattice.
3. For $\Pi_3$, find the two falling chains by hand.
:::

::: exercise exr:ocx-fano {level=3}
Let $G$ be the order complex of the proper nonzero subspaces of $\mathbb{F}_2^3$, a graph with $14$ vertices and $21$ segments, as in @sec:ocx-hall.

1. Show that each vertex of $G$ lies on exactly three segments.
2. Show that $G$ has no cycle with fewer than six segments, and find a cycle with six segments.
3. Show that $G$ is connected. A connected graph with $V$ vertices and $E$ segments has a spanning tree with $V - 1$ segments. Use this to explain $-\tilde{\chi}(G) = E - V + 1 = 8$ as the number of segments outside a spanning tree, each of which closes one cycle, and find $\mu$ again.
:::

::: exercise exr:ocx-beta-boolean {level=3}
Let $n \ge 1$, and let $S = \{s_1 < \dots < s_k\} \subseteq [n-1]$.

1. Show that $\alpha_{B_n}(S)$ is the multinomial coefficient $\binom{n}{s_1, s_2 - s_1, \dots, n - s_k}$.
2. Use @prop:ocx-rank-selection and @ex:ocx-boolean-labels to show that $\beta_{B_n}(S)$ is the number of permutations of $[n]$ with descent set $S$.
3. Check part 2 for $n = 4$ and $S = \{2\}$ from part 1, and by a list of permutations.
:::

::: exercise exr:ocx-closure {level=3}
Let $Q$ be a finite poset, and let $f : Q \to Q$ be order-preserving with $f(y) \ge y$ for all $y$. Let $\operatorname{Fix}(f)$ be the set of fixed points of $f$.

1. Show that $f^{N}$ is order-preserving, that $f^{N}(y) \ge y$, and that $f^{N}(f^{N}(y)) = f^{N}(y)$ for all large $N$. Show that $f^{N}(Q) = \operatorname{Fix}(f)$.
2. Let $g = f^N$ as in part 1, and let $y$ be maximal among the elements with $g(y) \ne y$. Show that $y$ has the one upper cover $g(y)$.
3. Show that $\tilde{\chi}(\Delta(Q)) = \tilde{\chi}(\Delta(\operatorname{Fix}(f)))$. When is $\operatorname{Fix}(f)$ empty?
4. Let $L$ be a finite lattice, and let $x \in Q = L \setminus \{\hat{0}, \hat{1}\}$ with $x \vee y \ne \hat{1}$ for all $y \in Q$. Use $f(y) = x \vee y$ to show $\mu(\hat{0}, \hat{1}) = 0$. Such an $x$ has no complement, so this is a special case of @thm:mfl-crapo.
:::

::: exercise exr:ocx-lean {level=2 lean=true}
In Lean, show that the boundary of a triangle has reduced Euler characteristic $-1$. The faces are the subsets of `Fin 3` with at most two elements, and a face with $k$ elements adds $(-1)^{k-1}$.

```lean
import Mathlib

/-- The faces of the boundary of a triangle: the subsets of `Fin 3` with at most two elements. -/
def boundaryFaces : Finset (Finset (Fin 3)) :=
  Finset.univ.filter (fun s => s.card ≤ 2)

/-- The reduced Euler characteristic: a face with `k` elements adds `(-1) ^ (k - 1)`. -/
def redEuler (faces : Finset (Finset (Fin 3))) : ℤ :=
  -(∑ s ∈ faces, (-1 : ℤ) ^ s.card)

theorem redEuler_boundaryFaces : redEuler boundaryFaces = -1 := by
  sorry
```
:::
