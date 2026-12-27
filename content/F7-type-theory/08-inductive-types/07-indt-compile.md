---
title: "From pattern matching to recursors"
---

A Lean user defines a function by pattern matching, with recursive calls on smaller arguments. Lean turns the definition into a term built from the recursor, so that the kernel checks only recursors and ι-steps. This section follows the translation for structural recursion ([[structural-recursion|structural recursion]]) and for well-founded recursion.

## Structural recursion through `brecOn`

Take the definition by matching

```lean
def double : Nat → Nat
  | 0 => 0
  | n + 1 => double n + 2
#print double   -- def double : ℕ → ℕ := fun x => Nat.brecOn x double._f
```

and print the function `double._f` that Lean makes on the way (@fig:indt-compile). The recursive call `double n` has become `x.1`, the first entry of `x : Nat.below (n + 1)`. The type `Nat.below` is defined by the recursor as `Nat.rec PUnit (fun n n_ih => motive n ×' n_ih)`, so `Nat.below n` holds the values of the function at `n - 1`, ..., `0`. `Nat.brecOn` computes the value at `n` together with that tuple, by one pass of `Nat.rec`, and the match becomes `Nat.casesOn`.

::: figure fig:indt-compile {fig=f7-indt-compile width=1.0}
A definition by matching and the recursor term that Lean makes from it. The recursive call `double n` becomes the first entry `x.1` of the table `x : Nat.below (n + 1)`, and `Nat.brecOn` fills the table by `Nat.rec`.
:::

The table holds the values at all smaller numbers, so a call may go down by more than one constructor. For lists, `List.below l` is `List.rec PUnit (fun head tail tail_ih => motive tail ×' tail_ih) l`, the values at all tails of `l`.

::: proposition prop:indt-compile (Structural recursion by the recursor)
Let `motive : List α → Sort v` and `F : (l : List α) → List.below l → motive l`. Define $\mathit{go} : (l : \mathrm{List}\,\alpha) \to \mathrm{motive}\,l \times \mathrm{List.below}\,l$ by `List.rec` with
$$ \mathit{go}\,[\,] = \langle F\,[\,]\,(), () \rangle, \qquad \mathit{go}\,(x :: t) = \langle F\,(x :: t)\,(\mathit{go}\,t),\ \mathit{go}\,t \rangle, $$
and let $g\,l$ be the first entry of $\mathit{go}\,l$. Let $b_{[\,]} = ()$ and $b_{x :: t} = \langle g\,t, b_t \rangle$. Then, by ι-steps and projections, $\mathit{go}\,l$ reduces to $\langle g\,l, b_l \rangle$ for each list $l$ given by constructors, and
$$ g\,l \equiv F\,l\,b_l. $$
:::

::: proof
The second entry of $\mathit{go}\,(x :: t)$ has the type $\mathrm{motive}\,t \times \mathrm{List.below}\,t$, which is $\mathrm{List.below}\,(x :: t)$ by one ι-step, so the definition has a type. Prove $\mathit{go}\,l \equiv \langle g\,l, b_l \rangle$ by induction on the length of $l$. For $[\,]$, the ι-rule gives $\mathit{go}\,[\,] \equiv \langle F\,[\,]\,(), () \rangle$, whose first entry is $g\,[\,]$, and $b_{[\,]} = ()$. For $x :: t$, the ι-rule gives $\mathit{go}\,(x :: t) \equiv \langle F\,(x :: t)\,(\mathit{go}\,t), \mathit{go}\,t \rangle$, and by the hypothesis $\mathit{go}\,t \equiv \langle g\,t, b_t \rangle = b_{x :: t}$. So the first entry is $g\,(x :: t) \equiv F\,(x :: t)\,b_{x :: t}$ and the second is $b_{x :: t}$.
:::

::: lean prop:indt-compile
:::

So a definition whose recursive calls land on tails of the argument becomes $g$ for a suitable $F$. A call on the $k$-th tail reads the first entry of $b$ after $k - 1$ steps into the second entry. Lean builds `List.brecOn` in this way. For

```lean
def alt : List Int → Int
  | [] => 0
  | [a] => a
  | a :: b :: l => a - b + alt l
example : alt [5, 3, 2] = 4 := rfl
```

the call `alt l` is on the second tail of `a :: b :: l`, and `#print alt._f` shows it as `x.2.1`. The `rfl` works because each step is an ι-step or a projection.

## Well-founded recursion

The number of binary digits of `n` calls itself on `n / 2`, which is not a part of `n` built by a constructor. Lean asks for a measure that decreases, and builds the function from the well-foundedness of `<` on ℕ:

```lean
def bits (n : Nat) : Nat :=
  if n = 0 then 0 else bits (n / 2) + 1
termination_by n
decreasing_by omega
example : bits 6 = 3 := by simp [bits]
```

Here `#print bits` shows `@[irreducible] def bits : ℕ → ℕ := WellFounded.Nat.fix ...`, and neither `rfl` nor `decide` proves `bits 6 = 3`; `simp` uses the equation that Lean proves for the definition. The reason lies in the predicate behind well-founded relations, accessibility:

```text
inductive Acc {α : Sort u} (r : α → α → Prop) : α → Prop where
  | intro (x : α) (h : (y : α) → r y x → Acc r y) : Acc r x
```

An element is accessible when all elements below it are, and `WellFounded r` says that every element is accessible. A proof of `Acc r x` is a tree with the root `x` and a subtree `Acc r y` for each `y` with `r y x` (@fig:indt-acc).

::: figure fig:indt-acc {fig=f7-indt-acc width=1.0}
The accessibility tree of 3 under `<` on ℕ. Each node $n$ has a branch to each $m < n$, and each branch ends at the leaf 0. The recursor of `Acc` recurses along the tree.
:::

::: proposition prop:indt-acc (Recursion on accessibility)
Let `r : α → α → Prop` and `C : α → Sort v`.

1. If `Acc r x`, there is no sequence $x = x_0, x_1, x_2, \dots$ with $r\,x_{i+1}\,x_i$ for every $i$.
2. Let $\mathit{wf} : \mathrm{WellFounded}\,r$ and $F : (x : \alpha) \to ((y : \alpha) \to r\,y\,x \to C\,y) \to C\,x$. Then the function $\mathit{fix}$, given by `Acc.rec` with the case $\lambda x\,h\,\mathit{ih}.\,F\,x\,\mathit{ih}$ applied to the proof $\mathit{wf}\,x$, satisfies
$$ \mathit{fix}\,x = F\,x\,(\lambda y\,\_.\,\mathit{fix}\,y) $$
for every $x$, as a propositional equality.
:::

::: proof
1. Use `Acc.rec` into `Prop` with the motive "no descending sequence starts at $x$". In the case `intro x h ih`, a sequence from $x$ has $r\,x_1\,x$, and $\mathit{ih}\,x_1$ says that no descending sequence starts at $x_1$, but $x_1, x_2, \dots$ is one.
2. Write $\phi\,x\,a = \mathrm{Acc.rec}\,(\lambda x\,h\,\mathit{ih}.\,F\,x\,\mathit{ih})\,a$ for $a : \mathrm{Acc}\,r\,x$, so that $\mathit{fix}\,x = \phi\,x\,(\mathit{wf}\,x)$. The ι-rule of `Acc` gives $\phi\,x\,(\mathrm{intro}\,x\,h) \equiv F\,x\,(\lambda y\,p.\,\phi\,y\,(h\,y\,p))$. Prove $\phi\,x\,a = F\,x\,(\lambda y\,\_.\,\mathit{fix}\,y)$ for every $a : \mathrm{Acc}\,r\,x$, by case analysis on $a$ into `Prop`, and then take $a = \mathit{wf}\,x$. For $a = \mathrm{intro}\,x\,h$, the proofs $h\,y\,p$ and $\mathit{wf}\,y$ of `Acc r y` are equal by definition, since proof irrelevance is a rule of the definitional equality of Lean. So $\lambda y\,p.\,\phi\,y\,(h\,y\,p) \equiv \lambda y\,\_.\,\mathit{fix}\,y$, and the ι-rule gives the claim.
:::

::: lean prop:indt-acc
:::

The equation of part 2 is a theorem, not a step: the ι-rule of `Acc` fires only on a proof `intro x h`, and $\mathit{wf}\,x$ may use lemmas and axioms that do not reduce to `intro`. Lean has `WellFounded.fix` and the equation `WellFounded.fix_eq`, and `bits` above uses a variant for ℕ. By hand:

```lean
noncomputable def bits' : Nat → Nat :=
  WellFounded.fix (wellFounded_lt (α := Nat)) fun n r =>
    if h : n = 0 then 0 else r (n / 2) (Nat.div_lt_self (Nat.pos_of_ne_zero h) (by decide)) + 1
theorem bits'_eq (n : Nat) : bits' n = if n = 0 then 0 else bits' (n / 2) + 1 := by
  rw [bits', WellFounded.fix_eq]
  split <;> rfl
```

Here `rfl` fails on `bits' 6 = 3`, but four rewrites with `bits'_eq` and then `decide` prove it: the structural recursion of `alt` computes in the kernel, and the well-founded recursion of `bits'` only through its equation. So Lean marks such definitions irreducible and prefers structural recursion. Chapter 10 returns to `Acc`, which may eliminate into any `Sort` though it lives in `Prop`.
