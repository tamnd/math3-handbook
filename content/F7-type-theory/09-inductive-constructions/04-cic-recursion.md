---
title: "Recursors against guarded fixpoints"
---

Lean and Coq give two answers to one question: which recursive definitions may the kernel accept? Lean's kernel knows only the recursors, and the front end compiles each definition to them (@prop:indt-compile). Coq's kernel has a general fixpoint `fix` and a pattern match `match`, and it accepts a fixpoint when its recursive calls pass a syntactic test. Addition, recursive on the second argument, reads in Coq

```text
fix add (n m : nat) {struct m} : nat := match m with O => n | S k => S (add n k) end
```

with the call `add n k` on `k`, a part of `m`.

::: definition def:cic-guard (Guard condition) {lean="none: the terms in Lean have no fixpoints and no match"}
Take a fixpoint $\mathrm{fix}\,f\,(x_1 : A_1) \cdots (x_k : A_k) : B := t$ with the recursive argument $x_i$, where $A_i$ is an inductive type $T\,\vec{p}$. Take a branch of a `match` on $x_i$ or on a term structurally smaller than $x_i$. A variable bound to a recursive argument in it is structurally smaller than $x_i$, and so is such a variable applied to arguments. The fixpoint satisfies the **guard condition** when each occurrence of $f$ in $t$ is applied to at least $i$ arguments, and its $i$-th argument is structurally smaller than $x_i$. The fixpoint steps to its body, with $f$ replaced by the fixpoint, only when its $i$-th argument is a constructor applied to arguments.
:::

A fixpoint that unfolds at any time would unfold without end, even when guarded. With the restriction, each unfolding is followed by a `match` on a constructor, and the recursive calls in the result are on parts of that constructor. @fig:cic-guard shows a fixpoint that passes and one that fails.

::: figure fig:cic-guard {fig=f7-cic-guard width=1.0}
Two fixpoints on `nat`. Above, `add` calls itself on `k`, which the `match` on `m` binds in the branch `S k`, so the call passes the guard. Below, `f` calls itself on `S k`, which is not a part of `m`, and the kernel refuses it. Without the guard, `f 1` would unfold for ever.
:::

::: proposition prop:cic-recursor-guard (Recursors and guarded fixpoints) {lean="none: the terms in Lean have no fixpoints and no match"}
1. For each admissible inductive type $T$ with no indices, $T.\mathrm{rec}$ is definable by a guarded fixpoint and a `match`, and its ι-rules hold by conversion.
2. Conversely, each fixpoint that satisfies the guard condition of Giménez can be written with recursors [@gimenez1995].
:::

::: proof
Part 1. Let
$$ R = \lambda \vec{p}\,M\,\vec{f}.\,\mathrm{fix}\,r\,(t : T\,\vec{p}) : M\,t := \mathrm{match}\,t\,\mathrm{with}\,\big(c_j\,\vec{a} \Rightarrow f_j\,\vec{a}\,h_{l_1} \cdots h_{l_q}\big)_j, \qquad h_l = \lambda \vec{y}.\,r\,(a_l\,\vec{y}). $$
Each recursive call is on $a_l\,\vec{y}$, a variable bound to a recursive argument in a branch of the `match` on $t$, applied to arguments, so the fixpoint is guarded. On $c_j\,\vec{a}$ the fixpoint steps to its body, and the `match` picks the branch of $c_j$. This gives $f_j\,\vec{a}\,h_{l_1} \cdots h_{l_q}$ with $h_l = \lambda \vec{y}.\,R\,\vec{p}\,M\,\vec{f}\,(a_l\,\vec{y})$, which is the right side of the ι-rule of @def:indt-recursor. Part 2 is the theorem of [@gimenez1995], stated here without proof. Its translation builds, as `brecOn` does in @prop:indt-compile, a table of the values at all the parts of the argument, and reads each recursive call from the table.
:::

Giménez showed also that the guard conditions proposed for Martin-Löf's type theory are not enough for the calculus of constructions, and changed them [@gimenez1995]. Both approaches keep normalization, for different reasons. A recursor is a constant with fixed ι-rules, so a proof of normalization treats it once, as in the theorem of Werner. A fixpoint is a new term each time, and the guard is a test on the syntax, so a definition that passes in one form may fail in a form that is equal by conversion. Fixpoints allow nested patterns and calls through other functions, such as `List.map` on a nested type. Recursors keep the kernel small, and the front end must produce `brecOn` or `WellFounded.fix` terms. Lean takes this choice, for a short list of rules to trust.
