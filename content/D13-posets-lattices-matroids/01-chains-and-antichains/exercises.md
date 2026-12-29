---
title: Exercises
---

::: exercise exr:dlw-divisors-36 {level=1}
Order the nine divisors of $36$ by divisibility. Find the width and the height. Give a chain partition with $w$ chains, an antichain with $w$ elements and the levels.
:::

::: exercise exr:dlw-subsets-three {level=1}
Find the width and the height of the Boolean lattice $B_3$ of the subsets of $\{1, 2, 3\}$. Give a cover by three chains.
:::

::: exercise exr:dlw-ten-elements {level=1}
Show that each poset with ten elements has a chain with four elements or an antichain with four elements. Give a poset with nine elements that has neither.
:::

::: exercise exr:dlw-minimal {level=1}
Show that the elements of a finite poset that cover no element form an antichain. Is the same true for the elements that are covered by no element?
:::

::: exercise exr:dlw-two-level-partitions {level=1}
Compute the levels of the numbers 1 to 10 for the order turned upside down, as in @sec:dlw-mirsky. Show that this antichain partition is different from @eq:dlw-four-antichains. Show that, for each finite poset, the two partitions have the same number of members.
:::

::: exercise exr:dlw-one-to-2n {level=2}
Let $n \ge 1$. Show that the numbers $1, 2, \dots, 2n$ under divisibility have the width $n$. Use the numbers $n + 1, \dots, 2n$ and, for each odd $m \le 2n$, the chain $m, 2m, 4m, \dots$.
:::

::: exercise exr:dlw-infinite-width {level=2}
Give an infinite poset in which each antichain is finite, but which is not the union of finitely many chains. Then let $P$ be a countable poset in which no antichain has more than $w$ elements. Show that $P$ is the union of at most $w$ chains.
:::

::: exercise exr:dlw-product {level=2}
Let $a, b \ge 1$, and order the pairs $(i, j)$ with $1 \le i \le a$ and $1 \le j \le b$ by $(i, j) \le (i', j')$ when $i \le i'$ and $j \le j'$. Show that the width is $\min(a, b)$ and the height is $a + b - 1$.
:::

::: exercise exr:dlw-hall {level=2}
Derive the theorem of Hall (@thm:hall) from Dilworth's theorem. Let $G$ be a bipartite graph with the sides $X$ and $Y$ and $\lvert N(S) \rvert \ge \lvert S \rvert$ for each $S \subseteq X$. Use the poset of @prop:dlw-konig, and show first that its width is $\lvert Y \rvert$.
:::

::: exercise exr:dlw-two-chains {level=2}
Let $P$ be the disjoint union of a chain with $a$ elements and a chain with $b$ elements, with $a, b \ge 1$. Show that $P$ has exactly $ab$ maximum antichains, and that $\mathfrak{A}(P)$ is the product of a chain with $a$ elements and a chain with $b$ elements.
:::

::: exercise exr:dlw-hundred {level=2 compute=true}
Use `Divisibility`, `ChainCover` and `Height` of `examples/D13/chaincover` to compute a least chain cover of the numbers 1 to 100 under divisibility, and an antichain of the same size. How many chains does the program find, and what is the height? Check both numbers by hand with @exr:dlw-one-to-2n and with powers of $2$.
:::

::: exercise exr:dlw-finite-height {level=2}
Let $P$ be a poset, possibly infinite, in which each chain has at most $h$ elements. Show that $P$ is the union of $h$ antichains. Where does the proof of @thm:dlw-mirsky use that $P$ is finite, and why is that use not needed here?
:::

::: exercise exr:dlw-six {level=3}
Find a poset with six elements in which no least chain cover contains a longest chain. So the greedy rule "remove a longest chain and repeat" can fail. A program finds no such poset with five or fewer elements; prove this for nonempty posets with four or fewer elements.
:::

::: exercise exr:dlw-not-a-grid {level=3}
Let $P$ be a poset with $ab$ elements, height $a$ and width $b$.

1. Show that each chain partition of $P$ with $b$ chains has only chains with $a$ elements. Show also that each antichain partition with $a$ antichains has only antichains with $b$ elements.
2. Show that $P$ need not be the disjoint union of $b$ chains with $a$ elements. Find all three such posets for $a = b = 2$, up to isomorphism.
:::

::: exercise exr:dlw-square-free {level=3}
Let $n$ be the product of $k$ different primes, and order its divisors by divisibility.

1. Show that this poset is isomorphic to $B_k$.
2. Find the greatest and the least maximum antichain. Use the argument of @cor:dlw-sperner for the least one too.
3. Show that for $k$ even the maximum antichain is unique, and for $k$ odd there are at least two.
:::

::: exercise exr:dlw-gallai-milgram {level=4 source=diestel2025}
This exercise proves the theorem of T. Gallai and A. N. Milgram [@diestel2025, Theorem 2.5.1], and from it Dilworth's theorem, as in [@diestel2025, Corollary 2.5.2]. Let $D$ be a finite directed graph. A *path* is a directed path, possibly with one vertex. A *path cover* is a set of disjoint paths that together contain all vertices. For a path cover $\mathcal{P}$, let $T(\mathcal{P})$ be the set of the last vertices of its paths. A set of vertices is *independent* if no arc joins two of its vertices.

1. Show that $D$ has a path cover. Choose a path cover $\mathcal{P}$ such that no path cover $\mathcal{P}'$ has $T(\mathcal{P}') \subsetneq T(\mathcal{P})$.
2. You prove by induction on the number of vertices that such a $\mathcal{P}$ has an independent set with exactly one vertex on each path. If $T(\mathcal{P})$ is independent, you are done. Otherwise there is an arc from $v_2$ to $v_1$, where $v_1$ is the last vertex of a path $P_1$ and $v_2$ the last vertex of a different path $P_2$. Show that $P_1$ has more than one vertex.
3. Let $v$ be the vertex before $v_1$ on $P_1$. Remove $v_1$ from $D$ and from $P_1$. Show that the new path cover $\mathcal{P}_0$ of $D - v_1$ has the same choice property in $D - v_1$. Use the arcs $v v_1$ and $v_2 v_1$, and the trivial path $v_1$, to treat each path cover of $D - v_1$ whose last vertices form a proper subset of $T(\mathcal{P}_0)$.
4. Apply the induction hypothesis to $\mathcal{P}_0$, and show that its independent set works for $\mathcal{P}$.
5. Deduce Dilworth's theorem: apply the result to the directed graph on a finite poset $P$ with an arc from $x$ to $y$ for each pair $x < y$.
:::

::: exercise exr:dlw-lean-easy {level=2 lean=true}
In Lean, state and prove the easy half of Dilworth's theorem (@prop:dlw-easy). An antichain $A$, given as a finite set, has at most as many elements as a family of chains that covers it, with the family indexed by a finite type. Mathlib's `IsAntichain` and `IsChain` take the relation as their first argument.

```lean
example {α ι : Type*} [PartialOrder α] [Fintype ι] (A : Finset α)
    (hA : IsAntichain (· ≤ ·) (A : Set α)) (C : ι → Set α)
    (hC : ∀ i, IsChain (· ≤ ·) (C i)) (hcover : ∀ a ∈ A, ∃ i, a ∈ C i) :
    A.card ≤ Fintype.card ι := by
  sorry
```
:::

## Talk about it

- Tell a friend why each chain cover gives an upper bound for the width, and why the theorem of Dilworth says that the best bound is always reached. Use the numbers 1 to 10.
- The proof of Mirsky's theorem takes one paragraph, and the proof of Dilworth's theorem takes a page. Is one theorem harder than the other, or only its proof? Discuss with @sec:dlw-matchings in mind, where both come from matchings.
- An algorithm that returns a cover and an antichain of the same size proves its own answer. Which other algorithms that you know return such a certificate?
- *Teach it.* Explain Galvin's induction at a blackboard with the two cases of @fig:dlw-galvin. Ask your listener why $a$ must be a maximal element, and what goes wrong in Case 1 if it is not.
- Project: For each $n \le 7$, count the posets with $n$ elements, up to isomorphism, and sort them by width and height. Then find the posets for which a greedy rule, "remove a longest chain and repeat", gives a least chain cover, and compare the counts.
