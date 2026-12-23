---
title: "The three axioms"
---

Lean declares four safe axioms in its library `Init`, and eight `unsafe` ones, such as `lcProof`, for the compiler only, which the kernel refuses in a safe declaration. Of the four, `sorryAx` stands for a missing proof (@sec:lkern-trust). The other three are the [[standard-axioms|standard axioms]] of F4 (@def:tac-standard-axioms). This section proves Diaconescu's theorem, which F4 promised (@prop:tac-em-from-choice): choice, with the other two, gives the excluded middle.

## The axioms

These are the three declarations, as they are in the files `Init/Core.lean` and `Init/Prelude.lean` of Lean 4.36.0:

```lean
axiom propext {a b : Prop} : (a ↔ b) → a = b
axiom Quot.sound : ∀ {α : Sort u} {r : α → α → Prop} {a b : α},
    r a b → Eq (Quot.mk r a) (Quot.mk r b)
axiom Classical.choice {α : Sort u} : Nonempty α → α
```

For the kernel, each is an `axiomDecl` (@def:lkern-environment), with a type and no value, which nothing unfolds.

The axiom `propext` (@def:sfq-propext) says that two equivalent propositions are equal. The axiom `Classical.choice` takes a proof that $A$ has an element, a proof of the proposition `Nonempty A`, and gives an element of $A$. Since all proofs of `Nonempty A` are equal (@prop:lkern-proof-irrelevance), `Classical.choice` picks one element of each nonempty type, the same each time.

The library defines `Classical.choose` from it. For a predicate $P$ on $A$ and a proof $h$ of $\exists x,\ P\,x$, the term `Classical.choose h` is an element of $A$, and `Classical.choose_spec h` proves that it has the property $P$.

## Diaconescu's theorem

::: theorem thm:lkern-diaconescu (Diaconescu)
In the type theory of Lean, with the axioms `Classical.choice` and `propext` and with function extensionality, each proposition $p$ satisfies $p \vee \neg p$.
:::

::: proof
Define two predicates on `Prop`:

$$
U\,x := (x = \mathrm{True}) \vee p, \qquad V\,x := (x = \mathrm{False}) \vee p .
$$ {#eq:lkern-diaconescu-uv}

Both have an element: $U\,\mathrm{True}$ holds by its left side, and $V\,\mathrm{False}$ holds by its left side. Let $h_U$ and $h_V$ be these two proofs of existence, and let $u := \mathrm{choose}\,h_U$ and $v := \mathrm{choose}\,h_V$, so that $U\,u$ and $V\,v$ hold by `choose_spec`.

First, $p$ implies $u = v$. Assume $p$. Then for each $x$, both $U\,x$ and $V\,x$ hold by their right sides, so $U\,x \leftrightarrow V\,x$, and `propext` gives $U\,x = V\,x$. Function extensionality gives $U = V$. Now rewrite $U$ to $V$ in the term $\mathrm{choose}\,h_U$: it becomes $\mathrm{choose}\,h'$, with $h'$ a proof of $\exists x,\ V\,x$. By proof irrelevance $h' \equiv h_V$, so $u = \mathrm{choose}\,h' = \mathrm{choose}\,h_V = v$.

Next, look at the two facts $U\,u$ and $V\,v$. If the right side of either holds, then $p$ holds, and $p \vee \neg p$ follows. Otherwise $u = \mathrm{True}$ and $v = \mathrm{False}$. Then $u \neq v$, since $\mathrm{True} = \mathrm{False}$ would turn the proof of `True` into a proof of `False`. By the first part, $p$ would give $u = v$, so $\neg p$ holds, and $p \vee \neg p$ follows again.
:::

::: lean thm:lkern-diaconescu
:::

The proof uses each of the three axioms: `Classical.choice` in $u$ and $v$, `propext` in $U\,x = V\,x$, and `Quot.sound` in function extensionality, through @thm:lkern-funext. It uses proof irrelevance too, a rule of the kernel and not an axiom. @fig:lkern-diaconescu draws the two cases. The choice function cannot tell which case it is in, but its two answers tell us. This is the theorem that **Diaconescu's theorem** names; Diaconescu proved it for toposes [@diaconescu1975], where choice makes the logic of the topos Boolean.

::: figure fig:lkern-diaconescu {fig=f7-lkern-diaconescu width=1.0}
The two predicates of Diaconescu's proof, each drawn as the region of the propositions where it holds, with `True` and `False` marked. On the left, $p$ is false: $U$ holds only of `True` and $V$ only of `False`, and choice picks $u = \mathrm{True}$ and $v = \mathrm{False}$, which differ. On the right, $p$ is true: $U$ and $V$ hold of every proposition and are equal, so the choices are equal.
:::

So the logic of Lean is classical. The instance `Classical.propDecidable` makes each proposition decidable by `Classical.choice`, with no algorithm behind it, so code that uses it must be marked `noncomputable`.

## Classical.em, line by line

The library proves the theorem with the name `Classical.em`, in the file `Init/Classical.lean`, by the same argument:

```lean
theorem em (p : Prop) : p ∨ ¬p :=
  let U (x : Prop) : Prop := x = True ∨ p
  let V (x : Prop) : Prop := x = False ∨ p
  have exU : ∃ x, U x := ⟨True, Or.inl rfl⟩
  have exV : ∃ x, V x := ⟨False, Or.inl rfl⟩
  let u : Prop := choose exU
  let v : Prop := choose exV
  have u_def : U u := choose_spec exU
  have v_def : V v := choose_spec exV
  have not_uv_or_p : u ≠ v ∨ p :=
    match u_def, v_def with
    | Or.inr h, _ => Or.inr h
    | _, Or.inr h => Or.inr h
    | Or.inl hut, Or.inl hvf =>
      have hne : u ≠ v := by simp [hvf, hut]
      Or.inl hne
  have p_implies_uv : p → u = v :=
    fun hp =>
    have hpred : U = V :=
      funext fun x =>
        have hl : (x = True ∨ p) → (x = False ∨ p) :=
          fun _ => Or.inr hp
        have hr : (x = False ∨ p) → (x = True ∨ p) :=
          fun _ => Or.inr hp
        show (x = True ∨ p) = (x = False ∨ p) from
          propext (Iff.intro hl hr)
    have h₀ : ∀ exU exV, @choose _ U exU = @choose _ V exV := by
      rw [hpred]; intros; rfl
    show u = v from h₀ _ _
  match not_uv_or_p with
  | Or.inl hne => Or.inr (mt p_implies_uv hne)
  | Or.inr h   => Or.inl h
```

::: proposition prop:lkern-em-classical (Classical.em) {lean="none: the statement is about a proof term and the output of print axioms, which a statement in Lean cannot express"}
The term `Classical.em` of Lean 4.36.0 is the proof of @thm:lkern-diaconescu, and `#print axioms Classical.em` prints `[propext, Classical.choice, Quot.sound]`.
:::

::: proof
Read the term line by line. The two `let`s define $U$ and $V$ of @eq:lkern-diaconescu-uv; for the kernel, they are `letE` nodes, removed by ζ-steps. The two `have`s are the proofs of existence $h_U$ and $h_V$, and `u`, `v`, `u_def` and `v_def` are the choices and their properties. The term `not_uv_or_p` is the case analysis of the second part of the proof: the `match` becomes an application of the recursor of `Or`, and the tactic `simp` proves $u \neq v$ from $u = \mathrm{True}$ and $v = \mathrm{False}$. The term `p_implies_uv` is the first part: `hpred` is $U = V$ by `funext` and `propext`, and `h₀` rewrites $U$ to $V$ with `rw`. After the rewrite both sides are `choose` of a proof of $\exists x,\ V\,x$, and `rfl` closes the goal by proof irrelevance. The last `match` puts the two parts together, with `mt` for the contrapositive. The constants `choose` and `choose_spec` depend on `Classical.choice`, `funext` on `Quot.sound` (@thm:lkern-funext), and `propext` is used by name. The other constants of the term, among them those of the proof by `simp`, add no other axiom, as `#print axioms` shows on each of them. So the list has these three axioms.
:::

::: check chk:lkern-axioms
1. Which of the three axioms does the proof of @thm:lkern-diaconescu use in the step $U = V$?
2. Why does the proof need $\mathrm{choose}\,h' = \mathrm{choose}\,h_V$ for two proofs $h'$ and $h_V$, and which rule of the kernel gives it?
:::
