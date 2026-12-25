---
title: Exercises
---

::: exercise exr:phie-three-problems {level=1}
Write each problem with its quantifiers over words of polynomial length and a matrix in $\mathrm{P}$, and give the level: (a) the graph $G$ has a cycle through all vertices; (b) the formula $\varphi$ in disjunctive normal form is true for all assignments; (c) no formula with fewer symbols than $\varphi$ has the same value as $\varphi$ for all assignments.
:::

::: exercise exr:phie-sigma-one {level=1}
Prove $\Sigma_1^p = \mathrm{NP}$. A verifier of @def:npc-verifier allows certificates of any length up to $p(|x|)$, but @def:phie-hierarchy asks for the length $q(|x|)$ exactly.
:::

::: exercise exr:phie-ph-pspace {level=1}
Show that $\Sigma_k^p \subseteq \mathrm{PSPACE}$ for each $k$ with a machine that tries all values of the quantified words. How much space does it use?
:::

::: exercise exr:phie-p-p {level=1}
Show that $\mathrm{P}^{\mathrm{P}} = \mathrm{P}$ and $\mathrm{NP}^{\mathrm{P}} = \mathrm{NP}$.
:::

::: exercise exr:phie-p-np {level=2}
Show that $\mathrm{P} = \mathrm{NP}$ implies $\mathrm{PH} = \mathrm{P}$.
:::

::: exercise exr:phie-ph-pspace-collapse {level=2}
Show that $\mathrm{PH} = \mathrm{PSPACE}$ implies $\mathrm{PH} = \Sigma_k^p$ for some $k$.
:::

::: exercise exr:phie-critical {level=2}
A formula in conjunctive normal form is *minimal unsatisfiable* if it is unsatisfiable and becomes satisfiable when any one clause is removed. Show that the set of the codes of these formulas is in $\mathrm{DP}$.
:::

::: exercise exr:phie-last-assignment {level=2}
For a satisfiable formula $\varphi$ with the variables $x_1, \dots, x_n$ let $\mathrm{last}(\varphi)$ be its satisfying assignment $a_1 \cdots a_n$ that is largest as a binary numeral. (a) Show that a deterministic machine with an oracle in $\mathrm{NP}$ computes $\mathrm{last}(\varphi)$ in polynomial time. (b) Let $\mathrm{LASTBIT}$ be the set of the pairs $\langle \varphi, i \rangle$ such that $\varphi$ is satisfiable and $a_i = 1$ in $\mathrm{last}(\varphi)$. Show that $\mathrm{LASTBIT}$ is complete for $\mathrm{P}^{\mathrm{NP}}$ under $\leq_p$.
:::

::: exercise exr:phie-np-cap-conp {level=2}
Show that $\mathrm{NP}^{\mathrm{NP} \cap \mathrm{coNP}} = \mathrm{NP}$.
:::

::: exercise exr:phie-oracle-in-p {level=2}
Let $A \in \mathrm{P}$. Show that $\Sigma_k^{p, A} = \Sigma_k^p$ for each $k$, and that $\mathrm{NP}^{\mathrm{NP}^A} = \Sigma_2^p$.
:::

::: exercise exr:phie-alternating-path {level=2}
A graph $G$ has directed edges, and its vertices are of two kinds, existential and universal. Let $R$ be the least set of vertices that contains $t$, contains each existential vertex with a successor in $R$, and contains each universal vertex that has successors, all of them in $R$. Show that the set of the triples $\langle G, s, t \rangle$ with $s \in R$ is in $\mathrm{AL}$, and give a direct algorithm in polynomial time.
:::

::: exercise exr:phie-turing-complete {level=2}
Let $A \in \mathrm{NP}$ with $\mathrm{SAT} \leq_T^p A$. Show that $\mathrm{NP}^A = \Sigma_2^p$.
:::

::: exercise exr:phie-all-words {level=2}
A deterministic oracle machine $M$ decides correctly, with every oracle $X$, whether $X$ contains a word of length $n$, on the input $1^n$. Show that $M$ asks all $2^n$ words of length $n$ when $X = \emptyset$. How many questions does a nondeterministic machine need on each path?
:::

::: exercise exr:phie-simulation {level=3}
(a) Show that $\Sigma_k^{p, \mathrm{TQBF}} = \mathrm{PSPACE}$ for every $k \geq 1$. (b) Conclude that a proof of $\Sigma_2^p \neq \Sigma_1^p$ cannot relativize. Such proofs include those by simulation and diagonalization only.
:::

::: exercise exr:phie-root-two {level=3}
Let $c \geq 1$ and $\varepsilon > 0$ be rational with $c (c + \varepsilon) < 2$. Show that no machine decides $\mathrm{SAT}$ in time $O(m^c)$ and space $O(m^{\varepsilon})$. Which exponents $c$ does this allow for small $\varepsilon$?
:::

::: exercise exr:phie-sparse {level=4 source=mahaney1982}
Let $S \in \mathrm{NP}$ be sparse with $\mathrm{SAT} \leq_T^p S$. Show that $\mathrm{PH} = \Delta_2^p$. Hint: a machine finds the number of words of $S$ up to a given length by a binary search with an oracle in $\mathrm{NP}$.
:::

::: exercise exr:phie-compute {level=2 compute=true}
Use `Search`, `Doubling` and `Graph.Alpha` of the package `examples/D14/hierarchy` on $100$ random graphs with $n = 16$, $32$ and $64$ vertices, where each edge is present with probability $1/2$. Give the sums of $\alpha(G)$ and of the numbers of questions of both searches. Which search asks fewer questions as $n$ grows?
:::

::: exercise exr:phie-lean {level=2 lean=true}
An abstract hierarchy has classes $\sigma_k$ and $\pi_k$ of sets, with $\pi_k$ the class of the complements of the sets of $\sigma_k$. An operator $E$ on classes is monotone and plays the part of the existential quantifier: $\sigma_{k+1} = E(\pi_k)$ and $E(\sigma_k) \subseteq \sigma_k$. Prove in Lean that $\sigma_k \subseteq \pi_k$ implies $\sigma_j \subseteq \sigma_k$ for all $j \geq k$.

```lean
import Mathlib.Order.Monotone.Basic
import Mathlib.Order.BooleanAlgebra.Set

theorem collapse {β : Type*} (E : Set (Set β) → Set (Set β)) (hE : Monotone E)
    (σ π : ℕ → Set (Set β)) (hπ : ∀ k, π k = {A | Aᶜ ∈ σ k})
    (hσ : ∀ k, σ (k + 1) = E (π k)) (hmerge : ∀ k, E (σ k) ⊆ σ k)
    (k : ℕ) (h : σ k ⊆ π k) : ∀ j, k ≤ j → σ j ⊆ σ k := by
  sorry
```
:::
