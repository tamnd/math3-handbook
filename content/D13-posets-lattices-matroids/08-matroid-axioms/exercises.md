---
title: Exercises
---

::: exercise exr:mtd-u24-bases {level=1}
List the bases of the uniform matroid $U_{2,4}$. Check part 2 of @prop:mtd-bases for the bases $\{1, 2\}$ and $\{3, 4\}$ and the element $1$.
:::

::: exercise exr:mtd-four-cycle-circuits {level=1}
A graph has the vertices $1, 2, 3, 4$ and five edges: $a = 12$, a second edge $a'$ between $1$ and $2$, $b = 23$, $c = 34$ and $d = 14$. Find all circuits of its cycle matroid, and its rank.
:::

::: exercise exr:mtd-triangle-ranks {level=1}
A triangle on the vertices $1, 2, 3$ has the edges $a = 12$, $b = 23$, $c = 13$, and one more edge $a'$ parallel to $a$. Find the rank of each of the 16 sets of edges, and list the flats.
:::

::: exercise exr:mtd-vector-loops {level=1}
Over $\mathbb{Q}$ take the vectors $1 \mapsto (1, 2, 0)$, $2 \mapsto (0, 0, 0)$, $3 \mapsto (2, 4, 0)$, $4 \mapsto (0, 1, 1)$, $5 \mapsto (1, 3, 1)$, $6 \mapsto (3, 6, 0)$. Find the loops, the pairs of parallel elements, the rank and all circuits of the vector matroid.
:::

::: exercise exr:mtd-uniform-flats {level=1}
Find all flats and all hyperplanes of the uniform matroid $U_{k,n}$.
:::

::: exercise exr:mtd-symmetric-exchange {level=2}
Let $B_1$ and $B_2$ be bases of a matroid, and let $e \in B_1 \setminus B_2$. Show that some $f \in B_2 \setminus B_1$ makes both $(B_1 \setminus \{e\}) \cup \{f\}$ and $(B_2 \setminus \{f\}) \cup \{e\}$ bases. (Look for $f$ in the fundamental circuit $C(e, B_2)$, outside $\operatorname{cl}(B_1 \setminus \{e\})$.)
:::

::: exercise exr:mtd-hyperplanes {level=2}
Let $M$ be a matroid on $E$ with $r(M) \ge 1$, and let $\mathcal{H}$ be its family of hyperplanes. Show three laws: (H1) $E \notin \mathcal{H}$; (H2) if $H_1, H_2 \in \mathcal{H}$ and $H_1 \subseteq H_2$, then $H_1 = H_2$; (H3) if $H_1 \neq H_2$ are in $\mathcal{H}$ and $e \in E$, then some $H_3 \in \mathcal{H}$ contains $(H_1 \cap H_2) \cup \{e\}$. Check (H3) in $M(K_4)$ for two triangles and the edge that lies in neither.
:::

::: exercise exr:mtd-graph-closure {level=2}
Let $G$ be a multigraph with vertex set $V$ and edge set $E$, and let $A \subseteq E$. Show that in $M(G)$ the closure $\operatorname{cl}(A)$ consists of $A$, the loops of $G$, and the edges whose two ends lie in one component of the graph $(V, A)$. Describe the flats of $M(G)$ in the same terms.
:::

::: exercise exr:mtd-parallel-classes {level=2}
Let $M$ be a matroid on $E$, and let $L = \operatorname{cl}(\emptyset)$ be its set of loops. Show that the sets $F \setminus L$, for the flats $F$ of rank 1, partition $E \setminus L$. Show that two different elements outside $L$ lie in the same part exactly when they are parallel. What are the parts when $M$ is simple?
:::

::: exercise exr:mtd-partition-transversal {level=2}
Let $E$ be the disjoint union of nonempty sets $E_1, \dots, E_m$, and let $k_1, \dots, k_m \ge 0$ be integers. Call $I \subseteq E$ independent if $\lvert I \cap E_i \rvert \le k_i$ for each $i$. Show that this defines a transversal matroid, a *partition matroid*, by a family in which each $E_i$ appears $k_i$ times.
:::

::: exercise exr:mtd-uniform-transversal {level=2}
Show that the uniform matroid $U_{k,n}$ is a transversal matroid.
:::

::: exercise exr:mtd-small-count {level=2 compute=true}
Write a program that lists all families of subsets of $\{1, \dots, n\}$ with (I1), (I2) and (I3), for $n \le 4$. Count them, and count them up to isomorphism. Check the numbers $1, 2, 4, 8, 17$ of @sec:mtd-small and the numbers $1, 4, 7, 4, 1$ by rank for $n = 4$.
:::

::: exercise exr:mtd-greedy-min {level=2}
Show that the greedy algorithm that sorts the elements from the smallest weight to the largest returns a base of smallest weight in a matroid, for each weight. Explain why this proves the correctness of Kruskal's algorithm of D1 (@alg:kruskal). Does it also find an independent set of smallest weight?
:::

::: exercise exr:mtd-k4-not-transversal {level=2}
Show that the cycle matroid $M(K_4)$ is not a transversal matroid. (Suppose it is, for a family $A_1, \dots, A_m$, and let $N(e) = \{ i : e \in A_i \}$. Use Hall's theorem (@thm:hall) to show that the three edges of a triangle have together exactly two indices. Then show that no edge has two indices.)
:::

::: exercise exr:mtd-greedy-bottleneck {level=3}
Let $M$ be a matroid with a weight $w$.

1. Let $B$ be a base of largest weight. Show that the smallest weight of an element of $B$ is at least the smallest weight of an element of any base.
2. Let $b_1 \ge \dots \ge b_r$ be the weights of the base that the greedy algorithm returns, and $c_1 \ge \dots \ge c_r$ the weights of any base. Show that $b_i \ge c_i$ for each $i$. This is a result of Gale [@gale1968].
:::

::: exercise exr:mtd-matching-matroid {level=3}
Let $G$ be any graph with vertex set $V$. Show that the sets $S \subseteq V$ for which some matching covers each vertex of $S$ are the independent sets of a matroid on $V$. (Compare a matching for $I$ with a matching for $J$ through their symmetric difference, as in the proof of @thm:mtd-transversal.)
:::

::: exercise exr:mtd-rado {level=4 source=rado1942}
Let $M$ be a matroid on $E$ with rank function $r$, and let $A_1, \dots, A_m \subseteq E$. For $K \subseteq \{1, \dots, m\}$ write $A(K) = \bigcup_{i \in K} A_i$. Prove Rado's theorem: some transversal of $(A_1, \dots, A_m)$ is independent in $M$ exactly when $r(A(K)) \ge \lvert K \rvert$ for each $K$.

1. Prove that the condition is necessary.
2. Let the condition hold, and let $x \neq y$ be elements of $A_1$. Show that the condition still holds when $A_1$ is replaced by $A_1 \setminus \{x\}$ or when it is replaced by $A_1 \setminus \{y\}$. (If both fail, find sets $K, L \subseteq \{2, \dots, m\}$ and apply (R3).)
3. Shrink the sets until each has one element, and finish the proof.
4. Which theorem of D1 is the case of the free matroid?
:::

::: exercise exr:mtd-lean-uniform {level=2 lean=true}
The uniform matroid of rank $k$ on a set $E$ has the finite subsets of $E$ with at most $k$ elements as its independent sets. Prove its augmentation law in Lean, so that `IndepMatroid.ofFinset` can build it.

```lean
import Mathlib

open Finset

abbrev unifIndep {α : Type*} (E : Set α) (k : ℕ) (I : Finset α) : Prop :=
  I.card ≤ k ∧ (I : Set α) ⊆ E

theorem unifIndep_aug {α : Type*} [DecidableEq α] (E : Set α) (k : ℕ) ⦃I J : Finset α⦄
    (hI : unifIndep E k I) (hJ : unifIndep E k J) (hIJ : I.card < J.card) :
    ∃ e ∈ J, e ∉ I ∧ unifIndep E k (insert e I) := by
  sorry
```
:::

## Talk about it

- Tell a friend what the five vectors and the five edges of @sec:mtd-opening have in common, without the word matroid. Then show them the list @eq:mtd-bad-list and ask what is missing.
- This chapter gives matroids by independent sets, rank, circuits, closure and the greedy algorithm. Which description is the best one to check that a family is a matroid? Discuss with the jobs of @sec:mtd-greedy and the transversals of @sec:mtd-transversals.
- The matroid of Vámos obeys all the laws of this chapter, but no vectors give it. What does this say about the laws? Is there a list of laws that captures exactly the vector matroids?
- *Teach it.* Explain the proof that the greedy algorithm is correct, with the sum @eq:mtd-abel on a small example with four elements. Ask your listener where the proof uses the augmentation law.
- Project: For each $n \le 6$, list the simple matroids of rank 3 on $n$ elements as pictures of points and lines. Find which of them are cycle matroids of graphs, which are transversal, and which are representable over $\mathbb{F}_2$.
