---
title: "Types that depend on terms"
---

F4 met families of types in Lean (@sec:typ-dependent): `Fin n` holds the numbers below `n`, `Vector α n` holds the lists of length `n`, and a statement `P n` gives a type of proofs for each `n`. A function that returns a term of such a family has a dependent function type (@def:typ-dependent-function-type): the type of its result names its argument.

```lean
#check @Vector.replicate
example : Vector Nat 3 := Vector.replicate 3 0
example (n : Nat) : Fin (n + 1) := 0
example : ∀ n : Nat, n + 0 = n := fun _ => rfl
```

```text
@Vector.replicate : {α : Type u_1} → (n : Nat) → α → Vector α n
```

System F has no such type: a term such as `3` never appears inside its types.

Three things change: there are new type formers Π (@sec:dept-pi) and Σ (@sec:dept-sigma), the earlier systems become corners of one cube (@sec:dept-cube, @sec:dept-coc), and a checker must compute. The last line above type-checks because `n + 0` computes to `n`. @sec:dept-checking shows how a checker decides such equalities, and @sec:dept-lean returns to Lean.

The running examples in the formal systems use these constants:

$$ \mathrm{Nat} : \mathrm{Type}, \quad \mathrm{zero} : \mathrm{Nat}, \quad \mathrm{succ} : \mathrm{Nat} \to \mathrm{Nat}, \quad \mathrm{Vec} : \mathrm{Nat} \to \mathrm{Type}, $$ {#eq:dept-signature}

$$ \mathrm{nil} : \mathrm{Vec}\,\mathrm{zero}, \qquad \mathrm{cons} : \Pi n{:}\mathrm{Nat}.\ \mathrm{Nat} \to \mathrm{Vec}\,n \to \mathrm{Vec}\,(\mathrm{succ}\,n). $$

The vectors hold numbers, and $\mathrm{cons}$ takes the length of the tail first. The function `Vectors` of `examples/F7/dept` declares these constants, with the definition $\mathrm{one} := \mathrm{succ}\,\mathrm{zero}$.

::: check chk:dept-why
1. Which of these types depend on a term: `Nat → Nat`, `Fin 3`, `(n : Nat) → Fin (n + 1)`, `(α : Type) → α → α`?
2. Write the type of $\mathrm{cons}\,\mathrm{zero}$.
:::
