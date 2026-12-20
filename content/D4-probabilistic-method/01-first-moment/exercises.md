---
title: Exercises
---

::: exercise exr:fmm-triangles-k6 {level=1}
Color the 15 edges of $K_6$ red or blue by fair coins. Find the mean number of monochromatic triangles. Does the mean prove that every coloring of $K_6$ has a monochromatic triangle?
:::

::: exercise exr:fmm-three-players {level=1}
In a random tournament on $n$ players, find the probability that a fixed set of 3 players has no common winner. For $n = 19$, find the mean number of 3-sets with no common winner. The tournament $Q_{19}$ has property $S_3$. What does this say about the union bound?
:::

::: exercise exr:fmm-count-ksets {level=1}
Show that a set of $n$ elements has $\binom{n}{k}$ subsets of $k$ elements, and that $\binom{n}{k} \le n^k/k! \le (en/k)^k$. Compute both bounds for $n = 21$ and $k = 2$.
:::

::: exercise exr:fmm-ramsey-ten {level=1}
Compute the bound of @prop:fmm-ramsey-sharper for $k = 10$, and compare it with the bound $2^{k/2}$ of @thm:erdos-lower-bound.
:::

::: exercise exr:fmm-size-sk {level=2}
Let $T$ be a tournament on $n$ players with property $S_k$, $k \ge 2$. Choose a player $v$ beaten by at most $(n-1)/2$ players, and let $W$ be the set of players who beat $v$. Show that the tournament on $W$ has property $S_{k-1}$. Conclude that a tournament with $S_k$ has at least $2^{k+1} - 1$ players.
:::

::: exercise exr:fmm-r-colors {level=2}
Let $r \ge 2$. Show that every $k$-uniform hypergraph with fewer than $r^{k-1}$ edges has a coloring of its points in $r$ colors with no monochromatic edge. This extends @thm:fmm-property-b-lower.
:::

::: exercise exr:fmm-m-k-strict {level=2}
Show that $m(k) \ge 2^{k-1} + 1$ for $k \ge 2$. *Hint:* if $|E| = 2^{k-1}$, the mean number of monochromatic edges is 1; look at the coloring with all points red.
:::

::: exercise exr:fmm-cyclic-triangles {level=2}
A cyclic triangle of a tournament is a set of 3 players in which each beats one of the other two. Use the method of @prop:fmm-szele to show that some tournament on $n$ players has at least $\binom{n}{3}/4$ cyclic triangles.
:::

::: exercise exr:fmm-bipartite-half {level=2}
Show that every graph with $m$ edges has a bipartite subgraph with at least $m/2$ edges. Compare your proof with @prop:large-cut.
:::

::: exercise exr:fmm-sum-free-real {level=2}
Give a second proof of a version of @thm:fmm-sum-free with a random real number. Choose $\alpha$ uniformly in $[0, 1)$, and keep the $b \in B$ for which the fractional part of $\alpha b$ lies in the open interval $(1/3, 2/3)$. Show that some $\alpha$ gives a sum-free subset of at least $n/3$ elements.
:::

::: exercise exr:fmm-property-b-best-v {level=3}
Redo the proof of @thm:fmm-property-b-upper with an arbitrary number $v \ge 2k$ of points, even or odd. Show that $m(k) \le \lfloor v \ln 2/p_v \rfloor + 1$, where $p_v$ is the least value of $\big(\binom{a}{k} + \binom{v-a}{k}\big)/\binom{v}{k}$ over $0 \le a \le v$. For $k = 3$, find the $v \le 12$ that gives the best bound.
:::

::: exercise exr:fmm-critical-graphs {level=3}
A vertex cover of a graph is a set of vertices that meets every edge. Let $G$ be a graph whose least vertex cover has $b + 1$ vertices, such that removing any edge leaves a graph with a vertex cover of $b$ vertices. Use @thm:fmm-set-pairs to show that $G$ has at most $\binom{b+2}{2}$ edges, and find a graph where this is sharp.
:::

::: exercise exr:fmm-multipartite {level=3}
Let $r \ge 2$, and let $K_{r \times n}$ be the complete $r$-partite graph with $n$ vertices in each part. Show that $K_{r \times n}$ is $k$-choosable when $r n (1 - 1/r)^k < 1$. What does this give for $r = 2$?
:::

::: exercise exr:fmm-transitive {level=3}
Show that for every $n \ge 2$ some tournament on $n$ players has no transitive subtournament on more than $2 \log_2 n + 1$ players. Compare with the fact that every tournament on $n$ players has a transitive subtournament on $\lfloor \log_2 n \rfloor + 1$ players.
:::

::: exercise exr:fmm-tournament-constant {level=4}
Sharpen the second part of @thm:fmm-erdos-tournament. Show that for every $\varepsilon > 0$ there is $k_0$ such that for $k \ge k_0$ every $n \ge (1 + \varepsilon) (\ln 2) k^2 2^k$ satisfies @eq:fmm-tournament-bound. (Source: [@erdos1963].)
:::

::: exercise exr:fmm-local-coloring {level=4}
Let $H$ be a $k$-uniform hypergraph in which each edge meets at most $d$ other edges, with $e (d + 1) 2^{1-k} \le 1$. Show that $H$ has property B, although $H$ may have far more than $2^{k-1}$ edges. (Source: [@erdoslovasz1975].)
:::

::: exercise exr:fmm-compute-s2 {level=2 compute=true}
Use @alg:fmm-tournament-search to check that none of the $2^{15}$ tournaments on 6 players has property $S_2$. Then check with @alg:fmm-property-sk that the quadratic residue tournament $Q_7$ has $S_2$ and not $S_3$, and that every pair of its players has exactly one common winner.
:::

::: exercise exr:fmm-lean-union {level=2 lean=true}
In Mathlib, `MeasureTheory.measure_biUnion_finset_le` says that the measure of a finite union is at most the sum of the measures. Use it to prove the union bound in the form that this chapter uses. If each of the events $A_i$, $i \in s$, has measure at most $q$, then their union has measure at most $|s| \, q$.

```lean
open MeasureTheory

example {Ω ι : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (s : Finset ι) (A : ι → Set Ω)
    (q : ENNReal) (h : ∀ i ∈ s, μ (A i) ≤ q) :
    μ (⋃ i ∈ s, A i) ≤ s.card * q := by
  sorry
```
:::
