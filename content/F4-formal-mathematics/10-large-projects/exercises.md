---
title: Exercises
---

The exercises with Lean use Mathlib at the pin of this book. The exercises with Go use the program `examples/F4/blueprint` of Section 10.2.

::: exercise exr:blue-read-frontier {level=1}
In the blueprint of the fundamental theorem of arithmetic of Section 10.2 (@fig:blue-frontier), the nodes `def:divides`, `thm:well-ordering` and `def:gcd` are proved, and no other node is. Which nodes are ready? Which nodes wait, and for what?
:::

::: exercise exr:blue-draw-short {level=1}
Write a blueprint for Euclid's theorem that there are infinitely many primes (@thm:infinitely-many-primes), with its proof from F1. Use at most six nodes. Draw its dependency graph and give a topological order.
:::

::: exercise exr:blue-colours {level=1}
A node of a blueprint has a statement in Lean but no proof. It uses two nodes. One of them is proved, and the other has a statement in Lean but no proof. In which state of this chapter is the node? Can the work on its proof start under the rule of `leanblueprint`?
:::

::: exercise exr:blue-history-order {level=1}
Put these in the order of time, and give the proof system of each. The list: the odd order theorem, Landau's *Grundlagen*, the Liquid Tensor Experiment, the four colour theorem, Flyspeck, and the PFR conjecture. For each, take the year in which its formal proof was complete.
:::

::: exercise exr:blue-write-chapter {level=2}
Write three nodes of a blueprint for Chapter 9 in the LaTeX form of `leanblueprint`: the rank-nullity theorem (@thm:fla-rank-nullity), the criterion of @thm:fla-kernel-injective, and @cor:fla-injective-iff-surjective, the corollary on operators. Use the Mathlib names `LinearMap.finrank_range_add_finrank_ker`, `LinearMap.ker_eq_bot` and `LinearMap.injective_iff_surjective` in `\lean`. Which `\uses` does each proof need?
:::

::: exercise exr:blue-orders {level=2}
A blueprint has five nodes $a, b, c, d, e$. The node $b$ uses $a$, the node $c$ uses $a$, the node $d$ uses $b$ and $c$, and $e$ uses nothing. How many topological orders does it have? List those that start with $e$.
:::

::: exercise exr:blue-workers-bound {level=2}
A blueprint has $n$ nodes, and its longest path has $L$ nodes. Each node takes one worker one day. Prove that $k$ workers need at least $\max(L, \lceil n/k \rceil)$ days. Check the bound against the days of the PFR graph in Section 10.4, with $n = 94$, $L = 17$ and $k = 2$, $4$ and $8$.
:::

::: exercise exr:blue-eight-days {level=3}
Prove that two workers cannot finish the blueprint of the fundamental theorem of arithmetic of Section 10.2 in seven days, although its longest path has seven nodes. So the plan of eight days of the program is the best one.
:::

::: exercise exr:blue-leanblueprint-ready {level=2}
On day zero someone states all 13 nodes of the blueprint of the fundamental theorem of arithmetic in Lean, each with `sorry` as its proof. Under the rule of `leanblueprint`, which proofs can start? How many days do two workers then need? Why does this not contradict @exr:blue-workers-bound?
:::

::: exercise exr:blue-frontier-run {level=2 compute=true}
Run the tests of `examples/F4/blueprint` with `go test`. Then write a test that proves all ready nodes of the PFR graph at once, round after round, and prints the size of each frontier. How many rounds are there, and why is this number the length of the longest path?
:::

::: exercise exr:blue-ready-lean {level=3 lean=true}
Formalize @prop:blue-ready-nodes, the proposition on ready nodes. Take a type `α` of nodes, a relation `uses : α → α → Prop` for the arcs and a set `done : Set α`. Define `Ready uses done b`. Prove that two ready nodes do not use each other. Then prove that some node is ready when `α` is finite, `uses` has no cycle, and some node is not done. Say that there is no cycle with `Relation.TransGen`.
:::

::: exercise exr:blue-two-nodes {level=3 lean=true}
Prove two nodes of the blueprint of Section 10.2 in Lean, over the integers. First `lem:div-coprime-divides`: if `IsCoprime a b` and `a ∣ b * c`, then `a ∣ c`. Use only the definition of `IsCoprime`. Then Euclid's lemma for an irreducible `p : ℤ`, with the first lemma and `Irreducible.coprime_iff_not_dvd`.
:::

::: exercise exr:blue-kepler {level=4 source=hales2017}
Read the introduction of the paper on Flyspeck [@hales2017]. Which parts of the proof of 1998 were computations? How did the project check each of them, and why did it use two proof systems? What does the paper say about the time that the project took?
:::

::: exercise exr:blue-lte-lessons {level=4 source=commelin2024}
Read the paper of Commelin and Topaz on the Liquid Tensor Experiment [@commelin2024]. What is an abstraction boundary, and what is the development driven by a specification that they describe? Find an example of each in Chapter 9 of this book.
:::
