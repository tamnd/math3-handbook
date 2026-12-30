---
title: Exercises
---

::: exercise exr:ttp-tree-cycle {level=1}
Show that $T(G) = x^m$ for each forest $G$ with $m$ edges, so that all trees with $m$ edges have the same polynomial. Show that $T(C_n) = x^{n-1} + \dots + x^2 + x + y$ for the cycle $C_n$ with $n \ge 2$.
:::

::: exercise exr:ttp-u24-activities {level=1}
Order the elements of $U_{2,4}$ as $1 < 2 < 3 < 4$. Find $\operatorname{In}(B)$ and $\operatorname{Ex}(B)$ for each of the six bases, and compare the sum of @thm:ttp-activities with the table of @sec:ttp-recursion.
:::

::: exercise exr:ttp-double-side {level=1}
Let $G$ be a triangle with one side doubled, so $G$ has four edges. Find $T(G)$ from @eq:ttp-tutte by counting the sets of each rank and size. Then count the acyclic orientations of $G$ with @prop:ttp-acyclic, and directly.
:::

::: exercise exr:ttp-k23 {level=1}
Find $T(K_{2,3})$ by deletion and contraction. Check that $T(K_{2,3}; 1, 1) = 12$ by counting the spanning trees of $K_{2,3}$ directly.
:::

::: exercise exr:ttp-triangle-dual {level=1}
Draw the triangle in the plane, and draw its [[plane-dual-graph|dual graph]]. Find the polynomials of both graphs, and check @prop:ttp-duality.
:::

::: exercise exr:ttp-uniform {level=2}
Let $0 \le r \le n$. Show that
$$ T(U_{r,n}) = \sum_{k=0}^{r-1} \binom{n}{k} (x - 1)^{r - k} + \binom{n}{r} + \sum_{k=r+1}^{n} \binom{n}{k} (y - 1)^{k - r} . $$
:::

::: exercise exr:ttp-x-equals-y {level=2}
Let $M$ be a matroid with at least two elements. Show that the coefficients of $x$ and of $y$ in $T(M)$ are equal. Hint: use induction on $\lvert E \rvert$ and @thm:ttp-recursion, and show first that $T(M)$ has the constant term $0$ when $E$ is not empty.
:::

::: exercise exr:ttp-strong {level=2}
Compute $T(K_4; 0, 2)$. Then show directly that exactly $24$ of the $64$ orientations of $K_4$ are [[strong-orientation|strong]] (@def:dig-strong-orientation). Hint: show that an orientation of $K_4$ is not strong exactly when it has a vertex with no arc in or a vertex with no arc out.
:::

::: exercise exr:ttp-theta-flows {level=2}
Let $\Theta$ be the multigraph with two vertices and three parallel edges. Count its nowhere-zero $\mathbb{Z}_4$-flows and its nowhere-zero $\mathbb{Z}_2 \times \mathbb{Z}_2$-flows directly, and compare with @thm:ttp-flows.
:::

::: exercise exr:ttp-bridge-flow {level=2}
Prove directly from @def:ttp-flow, with no use of $T$, that a multigraph with a bridge has no nowhere-zero flow. Hint: add the conditions at the vertices on one side of the bridge.
:::

::: exercise exr:ttp-hyperbola {level=2}
Let $(x - 1)(y - 1) = 1$. Show that $T(M; x, y) = x^{\lvert E \rvert} (y - 1)^{\lvert E \rvert - r(E)}$ for each matroid $M$ on $E$.
:::

::: exercise exr:ttp-series {level=2}
Let $e$ be an edge of a multigraph $G$ that is neither a loop nor a bridge. Let $G'$ come from $G$ by replacing $e$ with a path of two edges through a new vertex. Show that $T(G') = T(G) + x \, T(G \setminus e)$. Check the formula with the digon and the triangle.
:::

::: exercise exr:ttp-compute {level=2 compute=true}
Use `matroid.Graphic` and `BySubsets` of `examples/D13/tutte` to compute $T$ for each of the $21$ connected simple graphs with five vertices, up to isomorphism. Find the groups of graphs with the same polynomial. Explain each group by @prop:ttp-sum and the remark after it on graphs that share one vertex.
:::

::: exercise exr:ttp-largest {level=3}
Fix a linear order of $E$, and let $e$ be the largest element. Show the following.

1. If $e$ is neither a loop nor a coloop, then a base $B$ of $M$ with $e \notin B$ has the same active elements in $M$ and in $M \setminus e$. A base $B$ with $e \in B$ has the same active elements in $M$ as $B \setminus \{e\}$ in $M / e$, and $e$ is not active.
2. A loop $e$ is externally active in each base, and a coloop $e$ is internally active in each base.

Deduce @thm:ttp-activities by induction on $\lvert E \rvert$, without the intervals. Conclude again that the number of bases with exactly one internally active element and no externally active element does not depend on the order.
:::

::: exercise exr:ttp-fano-code {level=3}
Let $C$ be the code over $\mathbb{F}_2$ of the Fano matroid from @sec:ttp-codes. Count the subsets of the Fano matroid by size and rank. Put the counts into the sum over $S$ in the proof of @thm:ttp-codes, and get $W_C(z) = 1 + 7z^4$ without listing the codewords. Then show that the codewords of weight $3$ of $C^{\perp}$ have the lines of the Fano plane as their sets of nonzero entries.
:::

::: exercise exr:ttp-bicycle {level=4}
Let $C \subseteq \mathbb{F}_2^n$ be a code of dimension $r$ with the matroid $M = M(C)$, and let $d = \dim(C \cap C^{\perp})$. Show that
$$ T(M; -1, -1) = (-1)^{n} (-2)^{d} . $$
Hint: write $T(M; -1, -1)$ as a signed count of pairs $(c, v) \in C \times C^{\perp}$ with $c + v = (1, \dots, 1)$. For the sign, show that $\operatorname{wt}(c) \equiv r - d \pmod 2$ for each such $c$.
:::

::: exercise exr:ttp-lean {level=2 lean=true}
Let $M$ be a matroid on $C \cup L$ in which each element of $C$ is a coloop and each element of $L$ is a loop. In Lean, prove the formula $T(M) = x^{\lvert C \rvert} y^{\lvert L \rvert}$ in the form of a sum over subsets. A set $A = S \cup U$ with $S \subseteq C$ and $U \subseteq L$ has $r(A) = \lvert S \rvert$ and $\lvert A \rvert - r(A) = \lvert U \rvert$.

```lean
import Mathlib

open Finset

theorem tutte_loops_coloops {α R : Type*} [DecidableEq α] [CommRing R]
    (C L : Finset α) (x y : R) :
    ∑ S ∈ C.powerset, ∑ U ∈ L.powerset,
      (x - 1) ^ (C.card - S.card) * (y - 1) ^ U.card = x ^ C.card * y ^ L.card := by
  sorry
```
:::

## Talk about it

- Explain to a friend why the walk of @fig:ttp-tree gives the same answer for every choice of the next edge.
- *Teach it.* Show at a blackboard how the eight subsets of a triangle fall into the three intervals of @fig:ttp-intervals.
- The polynomial does not determine a graph. Which properties of a graph can you read from $T(G)$: the number of edges, of vertices, of components, of bridges?
