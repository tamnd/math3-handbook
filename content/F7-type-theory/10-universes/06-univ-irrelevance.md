---
title: "Proof irrelevance and subsingleton elimination"
---

Lean keeps proof irrelevance, and it builds it into conversion. This section states the rule, finds the propositions that may still eliminate into every sort, and shows that `∃` hides its witness.

## Irrelevance in conversion

The conversion check of Lean has a rule that looks at types: if `p : Prop` and `h₁ h₂ : p`, then `h₁ ≡ h₂`. This rule is **definitional proof irrelevance**. F4 stated proof irrelevance as a theorem (@prop:typ-proof-irrelevance); in Lean it holds by `rfl`.

::: proposition prop:univ-irrelevance (Proof irrelevance in Lean)
1. If `p : Prop` and `h₁ h₂ : p`, then `rfl : h₁ = h₂`. The theorem `proof_irrel : ∀ {a : Prop} (h₁ h₂ : a), h₁ = h₂` states this.
2. For each type `α` of a class `Subsingleton α`, `Subsingleton.elim : ∀ (a b : α), a = b`, and each proposition is in this class.
:::

::: proof
For part 1, `rfl : h₁ = h₁`, and the type `h₁ = h₁` is definitionally equal to `h₁ = h₂` by the rule, so the conversion rule gives `rfl : h₁ = h₂`. For part 2, the class `Subsingleton α` holds one field, a proof that any two terms of `α` are equal, and `Subsingleton.elim` returns it. For a proposition `p`, part 1 gives this field.
:::

::: lean prop:univ-irrelevance
:::

For `Eq`, the rule makes each proof of `a = a` equal to `rfl`, and transport along it does nothing (@exr:univ-subsingleton-proof). Chapter 11 returns to this rule, which type theory calls K.

## Which propositions eliminate into Type

::: definition def:univ-subsingleton-elim (Subsingleton elimination)
An inductive declaration in `Prop` (@def:indt-declaration), not part of a mutual block, allows **subsingleton elimination** if it has no constructor, or if it has one constructor whose arguments are all proofs or indices. Here a proof is an argument whose type is a proposition, and an index is one of the indices of the result type of the constructor. Lean gives such a proposition a recursor with a motive into `Sort u` for each level `u`. Every other inductive proposition gets a recursor with a motive into `Prop` only.
:::

::: lean def:univ-subsingleton-elim
:::

So `False` (no constructor), `True`, `And` (two proofs), `Eq` (no argument) and `Acc` allow large elimination. For `Acc.intro (x : α) (h : ∀ y, r y x → Acc r y) : Acc r x`, the argument `x` is the index of the result and `h` is a proof. This is the large elimination that @prop:indt-acc used to define functions by well-founded recursion. `Or` has two constructors. In `Exists.intro (w : α) (h : p w)` the witness `w` is data, and it is not an index, since `Exists p` has no index. @fig:univ-elimination gives the table.

::: figure fig:univ-elimination {fig=f7-univ-elimination width=1.0}
Which inductive propositions eliminate into `Type`. Each row gives a proposition, its number of constructors, the arguments of its constructor that are data and not indices, and the verdict. The first five rows, in blue, eliminate into every sort. The last four, in orange, eliminate into `Prop` only.
:::

::: theorem thm:univ-subsingleton (Subsingleton elimination is safe) {lean="none: the terms and the definitional equality of inductive propositions are not defined in Lean"}
Let an inductive proposition $T$ allow subsingleton elimination, with one constructor $c$. If $c\,\vec{a}$ and $c\,\vec{b}$ have the same type $T\,\vec{p}\,\vec{\imath}$, then $a_k \equiv b_k$ for each $k$. So the ι-reducts of $T.\mathrm{rec}\,\vec{f}\,(c\,\vec{a})$ and of $T.\mathrm{rec}\,\vec{f}\,(c\,\vec{b})$ are definitionally equal.
:::

::: proof
We show $a_k \equiv b_k$ by induction on $k$. If $a_k$ is a proof, then its type is the type of the $k$-th argument with $a_1, \dots, a_{k-1}$ put in, and the type of $b_k$ is the same with $b_1, \dots, b_{k-1}$. These types are equal by the induction hypothesis, so $a_k \equiv b_k$ by irrelevance. Otherwise $a_k$ is the $j$-th index of the result, so the $j$-th index of the type of $c\,\vec{a}$ is $a_k$, and that of $c\,\vec{b}$ is $b_k$. Both types are $T\,\vec{p}\,\vec{\imath}$, so $a_k \equiv \imath_j \equiv b_k$. Here we use that arguments of the constant $T$ are equal when the applications are, which holds for the normal forms by the theorem of Church and Rosser. The ι-reduct is $f\,\vec{a}$ followed by one recursive call for each recursive argument (@def:indt-recursor). Each piece for $\vec{a}$ is equal to the piece for $\vec{b}$, so the reducts are equal.
:::

Irrelevance makes $c\,\vec{a} \equiv c\,\vec{b}$, and the theorem says that the recursor agrees. For `Or` the two reducts in @thm:univ-no-large-or are `true` and `false`, and this agreement fails. The condition is a syntactic test, so it rejects some safe declarations. `Ev n` has at most one proof for each `n`, but it has two constructors, and Lean gives it no large elimination. Large elimination of `Acc` also has a cost: with definitional proof irrelevance, it makes the conversion of Lean undecidable [@carneiro2019].

The test is `LargeElim` in `examples/F7/univ`, on the declarations of `examples/F7/indt`:

::: algorithm alg:univ-subsingleton (The subsingleton test)
Input: an inductive declaration. Output: whether it may eliminate into every sort, with a reason.

1. If the declaration is not in `Prop`, answer yes.
2. If it has no constructor, answer yes. If it has two or more, answer no.
3. For each argument of the one constructor: if its type is a proposition, go on; if it is one of the indices of the result, go on; else answer no, and name the argument.
4. Answer yes.
:::

::: lean alg:univ-subsingleton
:::

Step 3 is the loop of `LargeElim`. An argument counts as a proof when the head of its type is in `props`: a parameter whose type ends in `Prop`, the type being declared, `True`, `False` or `Eq`.

```go file=examples/F7/univ/subsingleton.go region=univ-subsingleton
args, res := d.Args(d.Ctors[0])
idx := res.Args[len(d.Params):]
for _, a := range args {
    if _, r := indt.Spine(a.Ty); props[r.Head] {
        continue // a proof: its type is a proposition
    }
    if !occursIn(a.Name, idx) {
        return false, fmt.Sprintf("the argument %s : %s is data, not an index", a.Name, a.Ty)
    }
}
return true, "one constructor, every argument a proof or an index"
```

`univ -sub` prints

```text
True      every sort  one constructor, every argument a proof or an index
False     every sort  no constructor
Eq        every sort  one constructor, every argument a proof or an index
And       every sort  one constructor, every argument a proof or an index
Acc       every sort  one constructor, every argument a proof or an index
Or        Prop only   2 constructors
Exists    Prop only   the argument w : α is data, not an index
Nonempty  Prop only   the argument val : α is data, not an index
Ev        Prop only   2 constructors
```

and Lean agrees on each line: the motives of `True.rec`, `False.rec`, `Eq.rec`, `And.rec` and `Acc.rec` land in `Sort u_1`, and those of the other four in `Prop`.

## Exists is truncated

::: proposition prop:univ-exists-truncated (Exists hides its witness)
Let `α : Sort u`, `p : α → Prop` and `β : Sort v`. Every `f : (∃ x, p x) → β` satisfies `f h₁ ≡ f h₂` for all `h₁ h₂ : ∃ x, p x`. So if `p a` and `p b` hold with `a ≠ b`, no function `w : (∃ x, p x) → α` has `w ⟨x, h⟩ = x` for each `x` and `h : p x`.
:::

::: proof
The type `∃ x, p x` is a proposition, so `h₁ ≡ h₂` by irrelevance, and `f h₁ ≡ f h₂` by congruence. If `w` existed, then `a = w ⟨a, h_a⟩` and `w ⟨a, h_a⟩ ≡ w ⟨b, h_b⟩` and `w ⟨b, h_b⟩ = b`, so `a = b`.
:::

::: lean prop:univ-exists-truncated
:::

So `∃ x, p x` records that a witness exists, and no term of Lean reads the witness back. It is the truncation of the subtype `{x // p x}` to a proposition, and `Nonempty α` is the truncation of `α`. The axiom `Classical.choice : Nonempty α → α` of Chapter 12 is the one way back.

::: check chk:univ-irrelevance
1. Does `Nonempty α` allow subsingleton elimination? What does this say about a function from `Nonempty α` to `α`?
2. Let `f : (∃ n : ℕ, n > 3) → ℕ`, with `h₄ : 4 > 3` and `h₅ : 5 > 3`. What does @prop:univ-exists-truncated say about `f ⟨4, h₄⟩` and `f ⟨5, h₅⟩`?
:::
