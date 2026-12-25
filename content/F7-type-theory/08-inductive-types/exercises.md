---
title: Exercises
---

::: exercise exr:indt-bool-rec {level=1}
Write the type of `Bool.rec` by @def:indt-recursor, and its two ι-rules. Show that with the motive `fun _ => A` it is the conditional.
:::

::: exercise exr:indt-iota-tree {level=1}
Let `t = Tree.node Tree.leaf 7 Tree.leaf`. Write the term after one ι-step of `Tree.rec z s t`, and the term with no recursor that the ι-steps reach. Does the number of steps agree with @prop:indt-iota?
:::

::: exercise exr:indt-which-positive {level=1}
Which of these constructors of `T` are strictly positive? For each one that is not, name the bad occurrence.

1. `c : (Nat → T) → T`
2. `c : (T → Nat) → T`
3. `c : ((Nat → T) → Nat) → T`
4. `c : (n : Nat) → Fin n → T → T`
5. `c : Prod T T → T`
:::

::: exercise exr:indt-cases-on {level=1}
Define `casesOn : {motive : Nat → Sort u} → (n : Nat) → motive 0 → ((k : Nat) → motive (k + 1)) → motive n` from `Nat.rec`, and check its two ι-rules. Use it to define the predecessor.
:::

::: exercise exr:indt-add-mul {level=2}
Write addition and multiplication as terms $\mathit{add}$ and $\mathit{mul}$ of System T that recurse on the second argument, as $\mathit{pred}$ does in @sec:indt-system-t. Count the β-steps and the ι-steps that the evaluator of `examples/F7/indt` takes on $\mathit{add}\,\underline{m}\,\underline{n}$ and on $\mathit{mul}\,\underline{m}\,\underline{n}$, as functions of $m$ and $n$, and compare with `indt -t`.
:::

::: exercise exr:indt-tree-rec {level=2}
Define with `Tree.rec` the number of nodes `size : Tree α → Nat` and the mirror image `mirror : Tree α → Tree α`, which swaps the two subtrees at each node. Prove `size (mirror t) = size t` with `Tree.rec` into `Prop`.
:::

::: exercise exr:indt-nat-w-bool {level=2}
Let $A = \mathrm{Bool}$, $B\,\mathrm{false} = \mathrm{Empty}$ and $B\,\mathrm{true} = \mathrm{Unit}$, and let $N = \mathrm{W}_{a : A}\,B\,a$.

1. Define $\mathrm{zero}, \mathrm{succ}$ and, by $\mathrm{W.rec}$, a function $\mathit{dbl} : N \to N$ with $\mathit{dbl}\,\mathrm{zero} = \mathrm{zero}$ and $\mathit{dbl}\,(\mathrm{succ}\,w) = \mathrm{succ}\,(\mathrm{succ}\,(\mathit{dbl}\,w))$.
2. Compute $\mathit{dbl}\,(\mathrm{succ}\,\mathrm{zero})$ by ι-steps.
3. Show that $\mathit{dbl}\,(\mathrm{sup}\,\mathrm{false}\,f)$ and $\mathrm{zero}$ are equal by definition for every $f : \mathrm{Empty} \to N$, but that $\mathrm{sup}\,\mathrm{false}\,f$ and $\mathrm{zero}$ are not, and that function extensionality proves them equal.
:::

::: exercise exr:indt-ev {level=2}
For the family `Ev` of @sec:indt-families:

1. Write the type of `Ev.rec` by the recipe with indices.
2. Prove `Ev n → ∃ k, n = k + k` with `Ev.rec`.
3. Prove `¬ Ev 3` with `Ev.rec` and a motive that fails at the index 3.
:::

::: exercise exr:indt-sigma {level=2}
The dependent pair `Sigma β`, for `β : α → Type`, has the one constructor `mk : (a : α) → β a → Sigma β`. Define its projections by @prop:indt-projection, write the motive of each one, and say why the second projection needs the ι-rule of the first one to have a type.
:::

::: exercise exr:indt-acc-nat {level=2}
Prove `∀ n : Nat, Acc (· < ·) n` with `Nat.rec`. Use the motive `fun n => ∀ m, m < n → Acc (· < ·) m`.
:::

::: exercise exr:indt-compute {level=2 compute=true}
Run `indt -all`, which checks the sixteen declarations of `Chapter` and prints the recursor and the ι-rules of each good one. Compare each recursor type with the output of `#check @T.rec` in Lean, and explain each difference.
:::

::: exercise exr:indt-lean-wtype {level=2 lean=true}
With the binary trees `WTree α` of @sec:indt-w-types, define `WTree.size : WTree α → Nat`, the number of nodes, by `WType.elim`. Prove `WTree.size (WTree.node l a r) = WTree.size l + WTree.size r + 1` by `rfl`, and compute the size of the tree of @fig:indt-w-tree. Then read `#check @WType.equivSigma`, and prove that its inverse sends `⟨a, f⟩` to `WType.mk a f`.
:::

::: lean exr:indt-lean-wtype
:::

::: exercise exr:indt-family-rec-type {level=3}
Extend @thm:indt-recursor-type to the inductive families of @def:indt-family: write the minor premise of a constructor with indices, and show that each ι-rule keeps the type. Check the step of `Vec.rec` at `Vec.cons a v` in full.
:::

::: exercise exr:indt-negative-bool {level=3}
Let `E` have the one constructor `mk : (E → Bool) → E`, and let `unmk : E → E → Bool` be its case analysis, with the step `unmk (mk f) → f`. Prove that `False` follows. Note that `E` lives in `Type`.
:::

::: exercise exr:indt-w-initial-list {level=3}
State @thm:indt-w-initial for `List α`, with the functor $X \mapsto 1 + \alpha \times X$, and prove it with `List.rec`. Show that the uniqueness needs no function extensionality here.
:::

::: exercise exr:indt-compile-alt {level=3}
Compile `alt` of @sec:indt-compile by hand: give `motive` and `F` as in @prop:indt-compile, so that $g$ satisfies the equations of `alt`, and compute $g\,[5, 3, 2]$ from $b_l$.
:::

::: exercise exr:indt-dybjer1994 {level=4 source=dybjer1994}
Dybjer gives a scheme of rules for inductive families. Write it for one index of type $I$: a constructor takes non-recursive arguments $\vec{a}$ and recursive arguments $(\vec{y} : \vec{B}) \to T\,(e(\vec{a}, \vec{y}))$, and returns $T\,(e_0(\vec{a}))$. Read off the elimination and equality rules, check that `Vec`, `Fin` and `Ev` fit, and say why an index may not use a recursive argument.
:::

::: exercise exr:indt-paulinmohring1993 {level=4 source=paulinmohring1993}
In the calculus of inductive constructions, an inductive proposition with two constructors eliminates only into propositions. Show why: with an eliminator of `Or` into `Type`, define `f : A ∨ A → Bool` with `f (Or.inl a) = true` and `f (Or.inr a) = false`, and use proof irrelevance to prove `False` from a proof of `A`. Which inductive propositions may eliminate into `Type` without this fault?
:::
