---
title: Solutions
---

## Answers to the checks

::: answer chk:blue-history
1. He checked Landau's *Grundlagen der Analysis*, which builds the number systems from the natural numbers to the complex numbers. He finished in 1977, in his thesis.
2. HOL Light checked most of the proof. The list of the planar graphs came from a program, and Nipkow and others had checked in Isabelle that the list is complete.
3. First: a large proof needs a large library, and the library is often worth more than the theorem. Second: a large proof needs many people, and so a plan that lets them share the work.
:::

::: answer chk:blue-blueprint
1. The nodes `def:gcd` and `def:prime`.
2. A cycle would make some node depend, through other nodes, on itself. Then no order lists each node after the nodes that it uses, and the proof of that node would be circular.
3. Yes. Take a node whose proof uses a lemma that is stated in Lean but not proved. For `leanblueprint` its proof is ready, since it can use the lemma through its `sorry`. In this chapter it is not ready until the lemma is proved.
:::

::: answer chk:blue-lte
1. The proof was long and delicate, few people had read it in full, and he had small doubts about it. A formal proof would check each step, also the steps that nobody else had read.
2. It held the hardest part of the proof, and it could be stated and proved without the rest of condensed mathematics. Once it was done, the doubts about the main argument were gone.
3. A part of the work with an exact formal statement. People can prove it without knowing how it is used, and others can use it before it is proved.
:::

::: answer chk:blue-pfr
1. If $A$ is a subspace, then $A + A = A$, so $K = 1$ works, and $A$ is covered by one translate of itself. The conjecture says that sets that are close to this case are close to a subspace.
2. The Ruzsa distance needs only the statements of the laws of entropy. In Lean a lemma can be used while its proof is still `sorry`, so the work on the Ruzsa distance could start as soon as these statements were in Lean.
3. The longest path has 17 nodes. Each node on it can start only after the node before it is done, so the path takes 17 days, with any number of workers.
:::

::: answer chk:blue-flt
1. If $a^n + b^n = c^n$ and $p$ divides $n$, then $(a^{n/p})^p + (b^{n/p})^p = (c^{n/p})^p$. Each $n \ge 3$ has a prime factor $p \ge 3$ or is divisible by 4. The cases $n = 4$ and $n = 3$ are old theorems of Fermat and Euler, so only primes $p \ge 5$ are left.
2. It means that the project proves the theorem in Lean from a list of statements that were published by the end of 1989, and states these statements in Lean without proofs. Mazur's theorem of 1977, a grey node of the figure, is such a statement.
3. To bring the main objects of modern number theory into Mathlib, in a form that others can use. Or: to give a document in which people can follow the modern proof node by node.
:::

::: answer chk:blue-contribute
1. The blueprint tells which nodes are ready, which nobody works on, and what the proof on paper is. Without the proof on paper, the Lean code of a node is hard to write.
2. Run `#print axioms` on your node. If `sorryAx` is in the list, find the `sorry`: in your proof, or in a node that your proof uses. If it is in a node that you use, your node is fine, but the warning comes from the other node.
3. A small pull request is quick to review, and a mistake in it is easy to find. A large one waits longer, and it can clash with the work of others while it waits.
:::

## Solutions

::: solution exr:blue-read-frontier
The ready nodes are `prop:divides-rules`, `thm:division-algorithm`, `def:coprime` and `def:prime`: all the nodes that they use are proved. The others wait. The node `thm:bezout` waits for `prop:divides-rules` and `thm:division-algorithm`. The node `lem:div-coprime-divides` waits for `thm:bezout` and `def:coprime`. Euclid's lemma waits for `lem:div-coprime-divides` and `def:prime`, and `cor:pc-euclid-many` waits for Euclid's lemma. The node `prop:ind-prime-product` waits for `def:prime`, and the fundamental theorem waits for `cor:pc-euclid-many` and `prop:ind-prime-product`.
:::

::: solution exr:blue-draw-short
One blueprint with five nodes: `def:divides`; `prop:divides-rules`, which uses `def:divides`; `def:prime`, which uses `def:divides`; `ex:ind-prime-divisor`, each $N \ge 2$ has a prime divisor, which uses `def:prime`; and `thm:infinitely-many-primes`, which uses `prop:divides-rules`, `def:prime` and `ex:ind-prime-divisor`. The proof of the theorem needs the rule that $q \mid N$ and $q \mid M$ give $q \mid N - M$, and the fact that no prime divides 1. Both come from the rules and the definition of a prime. One topological order is the order of the list above. The graph has six arcs: from `def:divides` to `prop:divides-rules` and to `def:prime`, from `def:prime` to `ex:ind-prime-divisor` and to the theorem, and from `prop:divides-rules` and `ex:ind-prime-divisor` to the theorem.
:::

::: solution exr:blue-colours
In the states of this chapter the node is stated: it is not ready, because one of the nodes that it uses is not proved, but its statement is in Lean. Under the rule of `leanblueprint` the proof can start: both nodes that it uses are stated, and that is enough.
:::

::: solution exr:blue-history-order
The check of the *Grundlagen* in Automath (1977). The four colour theorem in Coq (2005). The odd order theorem in Coq (2012). The end of Flyspeck in HOL Light and Isabelle (2014). The end of the Liquid Tensor Experiment in Lean 3 (2022). The PFR conjecture in Lean 4 (2023).
:::

::: solution exr:blue-write-chapter
The kernel criterion uses only the definitions, rank-nullity uses the dimension theory, and the corollary uses both.

```latex
\begin{theorem}[Rank-nullity]\label{thm:fla-rank-nullity}
  \lean{LinearMap.finrank_range_add_finrank_ker} \leanok
  \uses{def:fla-kernel, def:fla-image}
  If $V$ has finite dimension, then $\dim \operatorname{im} T + \dim \ker T = \dim V$.
\end{theorem}
\begin{proof}
  \leanok \uses{thm:fla-kernel-image-subspaces}
  Extend a basis of the kernel to a basis of $V$.
\end{proof}

\begin{theorem}\label{thm:fla-kernel-injective}
  \lean{LinearMap.ker_eq_bot} \leanok \uses{def:fla-kernel}
  $T$ is injective exactly when $\ker T = \{0\}$.
\end{theorem}
\begin{proof}
  \leanok
  If $T u = T v$, then $u - v$ is in the kernel.
\end{proof}

\begin{corollary}\label{cor:fla-injective-iff-surjective}
  \lean{LinearMap.injective_iff_surjective} \leanok
  An operator of a space of finite dimension is injective exactly when it is surjective.
\end{corollary}
\begin{proof}
  \leanok \uses{thm:fla-rank-nullity, thm:fla-kernel-injective}
  $T$ is injective iff $\dim \ker T = 0$ iff $\dim \operatorname{im} T = \dim V$.
\end{proof}
```

The proof of rank-nullity in Section 9.6 also uses the existence of complements. In a full blueprint that would be one more node, or a `\mathlibok` node that points to Mathlib.
:::

::: solution exr:blue-orders
The node $a$ comes before $b$ and $c$, and both come before $d$. So without $e$ there are two orders, $a, b, c, d$ and $a, c, b, d$. The node $e$ can go into any of the five places of such an order, so there are $2 \cdot 5 = 10$ orders. Two of them start with $e$: $e, a, b, c, d$ and $e, a, c, b, d$.
:::

::: solution exr:blue-workers-bound
Each day the workers prove at most $k$ nodes, so after $t$ days at most $kt$ nodes are proved. All $n$ nodes are proved only when $kt \ge n$, that is $t \ge \lceil n/k \rceil$. Let $v_1, \dots, v_L$ be the nodes of a longest path, with an arc from $v_i$ to $v_{i+1}$. The node $v_{i+1}$ can start only on a day after $v_i$ is proved, so $v_i$ is proved on day $i$ or later, and $v_L$ on day $L$ or later. For the PFR graph the bound is $\max(17, 47) = 47$ for two workers, $\max(17, 24) = 24$ for four, and $\max(17, 12) = 17$ for eight. The program needs 47, 24 and 17 days, so its plans are the best ones.
:::

::: solution exr:blue-eight-days
The longest path is `thm:well-ordering`, `thm:division-algorithm`, `thm:bezout`, `lem:div-coprime-divides`, `thm:euclid-lemma`, `cor:pc-euclid-many` and the fundamental theorem. In a plan of seven days the $i$-th node of this path must be proved on day $i$ exactly. So `thm:bezout` is proved on day 3, and all the nodes that it uses are proved by day 2: `prop:divides-rules`, `thm:division-algorithm`, `thm:well-ordering`, and with `def:gcd` also `def:divides`. The nodes `prop:divides-rules` and `def:gcd` use `def:divides`, so `def:divides` is proved on day 1 and both of them on day 2. The node `thm:division-algorithm` is also proved on day 2. That is three nodes on day 2 for two workers, which is impossible. So two workers need at least eight days.
:::

::: solution exr:blue-leanblueprint-ready
All 13 proofs can start at once: each node is stated, so each node that a proof uses is stated. Two workers need $\lceil 13/2 \rceil = 7$ days, and 13 workers need one day. This does not contradict @exr:blue-workers-bound, because that bound assumes that a proof can start only when the nodes that it uses are proved. With `sorry` in Lean, a proof can use a lemma that has no proof yet, so the chains no longer force an order on the work. The day of the last proof is the first day on which the whole theorem has a proof without `sorry`.
:::

::: solution exr:blue-frontier-run
The run of `go test -v` passes the tests `TestFTA`, `TestPFR`, `TestFrontierAllAtOnce`, `TestCycle` and `TestParseErrors`. The test below proves all the ready nodes in each round and checks the sizes of the frontiers.

```go file=examples/F4/blueprint/blueprint_test.go region=rounds
func TestFrontierAllAtOnce(t *testing.T) {
    g := load(t, "pfr.txt")
    done := map[string]bool{}
    var sizes []int
    for len(done) < len(g.Nodes) {
        front := Ready(g, done)
        sizes = append(sizes, len(front))
        for _, v := range front {
            done[v] = true
        }
    }
    want := []int{13, 14, 9, 11, 8, 4, 5, 9, 5, 5, 3, 2, 1, 1, 1, 1, 2}
    if len(sizes) != len(want) {
        t.Fatalf("sizes %v", sizes)
    }
    for i := range want {
        if sizes[i] != want[i] {
            t.Fatalf("sizes %v, want %v", sizes, want)
        }
    }
}
```

There are 17 rounds, with frontiers of 13, 14, 9, 11, 8, 4, 5, 9, 5, 5, 3, 2, 1, 1, 1, 1 and 2 nodes. In round $i$ the test proves the nodes whose longest path that ends in them has $i$ nodes, as an induction on $i$ shows. So the number of rounds is the number of nodes on a longest path, 17.
:::

::: solution exr:blue-ready-lean
The Lean code of the solutions forms one file. A node is ready when it is not done and each node that it uses is done. The first claim follows from the definition. For the second, the relation `uses` has no cycle on a finite type, so it is well founded, and a node that is not done and minimal for `uses` is ready.

```lean
namespace F4.Sol

def Ready {α : Type} (uses : α → α → Prop) (done : Set α) (b : α) : Prop :=
  b ∉ done ∧ ∀ a, uses a b → a ∈ done

theorem ready_independent {α : Type} (uses : α → α → Prop) (done : Set α) (a b : α)
    (ha : Ready uses done a) (hb : Ready uses done b) : ¬ uses a b :=
  fun hab => ha.1 (hb.2 a hab)

theorem exists_ready {α : Type} [Finite α] (uses : α → α → Prop)
    (acyclic : ∀ a, ¬ Relation.TransGen uses a a) (done : Set α) (h : ∃ b, b ∉ done) :
    ∃ b, Ready uses done b := by
  have : Std.Irrefl (Relation.TransGen uses) := ⟨acyclic⟩
  have wf : WellFounded uses :=
    (Finite.wellFounded_of_trans_of_irrefl (Relation.TransGen uses)).mono
      (fun _ _ hab => Relation.TransGen.single hab)
  obtain ⟨b, hb, hmin⟩ := wf.has_min doneᶜ h
  refine ⟨b, hb, fun a hab => ?_⟩
  by_contra ha
  exact hmin a ha hab
```

The relation `Relation.TransGen uses` is transitive, and `acyclic` says that it is irreflexive. On a finite type such a relation is well founded by `Finite.wellFounded_of_trans_of_irrefl`, and `WellFounded.mono` passes this to `uses`, which is contained in it. Then `WellFounded.has_min` gives a node `b` outside `done` such that `b` uses no node outside `done`. This is the walk of the proof on paper, in a form that Mathlib has already done.
:::

::: solution exr:blue-two-nodes
The definition of `IsCoprime a b` is `∃ u v, u * a + v * b = 1`. Multiply by `c`: then `c = a * (u * c) + v * (b * c)`, and `a` divides both terms.

```lean
theorem coprime_dvd (a b c : ℤ) (hab : IsCoprime a b) (h : a ∣ b * c) : a ∣ c := by
  obtain ⟨u, v, huv⟩ := hab
  have hc : c = a * (u * c) + v * (b * c) := by linear_combination (-c) * huv
  rw [hc]
  exact dvd_add (dvd_mul_right a _) (dvd_mul_of_dvd_right h v)

theorem euclid_lemma (p a b : ℤ) (hp : Irreducible p) (h : p ∣ a * b) :
    p ∣ a ∨ p ∣ b := by
  by_cases ha : p ∣ a
  · exact Or.inl ha
  · exact Or.inr (coprime_dvd p a b ((Irreducible.coprime_iff_not_dvd hp).2 ha) h)

end F4.Sol
```

The lemma `Irreducible.coprime_iff_not_dvd` says that an irreducible `p` is coprime to `a` exactly when it does not divide `a`. These two theorems are two nodes of the blueprint, and the second one uses the first, as its arc in @fig:blue-frontier says.
:::

::: solution exr:blue-kepler
The proof of 1998 had three kinds of computation: a large number of linear programs, the check of many nonlinear inequalities with interval arithmetic, and the list of the tame planar graphs. Flyspeck checked the inequalities and the linear programs in HOL Light. For the linear programs, an outside solver found the answers, and HOL Light checked short certificates of them. Nipkow and his coauthors checked the list of graphs in Isabelle, and the two parts meet at one statement about this list. So the result rests on two systems, because the work on the graphs had happened in Isabelle. Compare your reading with the introduction of the paper [@hales2017].
:::

::: solution exr:blue-lte-lessons
An abstraction boundary is a definition or a statement in Lean that splits the work. On one side people prove it, on the other side people use it, and neither side needs the details of the other. In the development driven by a specification, the team writes the formal statement first, as the specification, and the proof later. In Chapter 9, the dimension `Module.finrank` of Mathlib is an abstraction boundary: the proof of rank-nullity uses its laws, not its definition. The formal statements of Section 9.1, checked with `sorry` before their proofs, are a small case of a specification that comes first. Compare your answer with the paper [@commelin2024].
:::
