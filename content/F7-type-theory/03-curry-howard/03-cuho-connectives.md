---
title: Conjunction, disjunction and falsity
---

This section adds the other connectives to the correspondence. Each rule of F2 for $\wedge$, $\vee$ and $\bot$ becomes a term former of Chapter 2, with $\bot$ as a type that has no constructor, and the proof of @thm:cuho-curry-howard goes through with one case for each of them. Lean writes the same terms with the names that F4 used.

## The rules as term formers

The rules of F2 (@def:pnd-rule) are those of @fig:pnd-rule-chart, and the typing rules of products and sums are those of @sec:stlc-rules. If we write $A \wedge B$ for $A \times B$ and $A \vee B$ for $A + B$, then each rule of logic is a typing rule with the terms erased:

| Rule of F2 | Term of the conclusion | The premises give |
| --- | --- | --- |
| assumption $A$ with the label $n$ | $x_n$ | |
| ${\to}\mathrm{I}^{n}$ | $\lambda x_n{:}A.M$ | $M : B$ |
| ${\to}\mathrm{E}$ | $M N$ | $M : A \to B$, $N : A$ |
| ${\wedge}\mathrm{I}$ | $\langle M, N \rangle$ | $M : A$, $N : B$ |
| ${\wedge}\mathrm{E}$, left | $\operatorname{fst} M$ | $M : A \wedge B$ |
| ${\wedge}\mathrm{E}$, right | $\operatorname{snd} M$ | $M : A \wedge B$ |
| ${\vee}\mathrm{I}$, left | $\operatorname{inl}_B M$ | $M : A$ |
| ${\vee}\mathrm{I}$, right | $\operatorname{inr}_A M$ | $M : B$ |
| ${\vee}\mathrm{E}^{m,n}$ | $\operatorname{case} M \operatorname{of} \operatorname{inl} x_m \Rightarrow N_1 \mid \operatorname{inr} x_n \Rightarrow N_2$ | $M : A \vee B$, $N_1 : C$, $N_2 : C$ |
| ${\bot}\mathrm{E}$ | $\operatorname{abort}_A M$ | $M : \bot$ |
| RAA | none | |

The rule ${\vee}\mathrm{E}$ discharges two sets of assumptions: those of $A$ with the label $m$ in the derivation of the first $C$, and those of $B$ with the label $n$ in the derivation of the second. The case term binds two variables in the same way, $x_m$ in $N_1$ and $x_n$ in $N_2$. This is the BHK reading of a proof of $A \vee B$ at work: a case term looks at which side the proof $M$ gives, and goes on with the branch for that side.

The type $\bot$ has no term former of its own and no reduction that produces it. It is the empty type. The term $\operatorname{abort}_A M$ says that a proof $M$ of $\bot$ can be made into a proof of any formula $A$; since $\bot$ has no closed terms, as @sec:cuho-normalization proves, this never happens in an empty context. A negation $\neg A$ is the type $A \to \bot$ of functions into the empty type: a proof of $\neg A$ turns each proof of $A$ into a proof of $\bot$, and so shows that there is no proof of $A$.

RAA has no term former. No term of the simply typed calculus has the type $\neg\neg p \to p$, and @sec:cuho-inhabitation and @sec:cuho-kripke prove this in two ways. @sec:cuho-classical says what a term for RAA would have to do.

## The cases of the proof

The proof of @prop:cuho-proof-to-term in @sec:cuho-correspondence gave the cases of implication. The new cases follow the table, and we give two of them.

If $D$ ends with ${\vee}\mathrm{E}^{m,n}$, its premise derivations $D_0$ of $A \vee B$, $D_1$ of $C$ and $D_2$ of $C$ give the terms $M$, $N_1$ and $N_2$ by the induction hypothesis. The open assumptions of $D_1$ with the label $m$ have the formula $A$, so $N_1$ is typed in the context $\Delta, x_m : A$, and $N_2$ in the same way in $\Delta, x_n : B$. Weakening and the typing rule for case give $\Delta \vdash \operatorname{case} M \operatorname{of} \operatorname{inl} x_m \Rightarrow N_1 \mid \operatorname{inr} x_n \Rightarrow N_2 : C$. In the other direction, a case term becomes the rule ${\vee}\mathrm{E}$ with the labels of its two bound variables.

If $D$ ends with ${\bot}\mathrm{E}$ with the conclusion $A$, the premise derivation of $\bot$ gives $\Delta \vdash M : \bot$, and the rule ${\bot}\mathrm{E}$ for terms gives $\Delta \vdash \operatorname{abort}_A M : A$. The cases of ${\wedge}\mathrm{I}$, ${\wedge}\mathrm{E}$ and ${\vee}\mathrm{I}$ have no discharge and go as the case of ${\to}\mathrm{E}$. So @prop:cuho-proof-to-term and @thm:cuho-curry-howard hold for all the connectives: $\Gamma \vdash_{\mathrm{i}} A$ if and only if $A$ has a proof term in a context of the formulas of $\Gamma$.

## Three extractions

The F2 package writes the rules as `andI`, `andE1`, `andE2`, `orI1`, `orI2`, `orE` and `botE`, and `Extract` has a case for each of them. Here are three derivations in that format and the terms that `Extract` gives:

```text
(impI 1 {(p ∨ q) → (q ∨ p)} (orE 2 3 {q ∨ p} (hyp 1 {p ∨ q})
  (orI2 {q ∨ p} (hyp 2 {p})) (orI1 {q ∨ p} (hyp 3 {q}))))
λx1:p ∨ q.case x1 of inl x2 ⇒ inr[q] x2 | inr x3 ⇒ inl[p] x3 : p ∨ q → q ∨ p

(impI 1 {((p → q) ∧ (q → r)) → (p → r)} (impI 2 {p → r} (impE {r}
  (andE2 {q → r} (hyp 1 {(p → q) ∧ (q → r)}))
  (impE {q} (andE1 {p → q} (hyp 1 {(p → q) ∧ (q → r)})) (hyp 2 {p})))))
λx1:(p → q) ∧ (q → r).λx2:p.snd x1 (fst x1 x2) : (p → q) ∧ (q → r) → p → r

(impI 1 {p → (¬p → q)} (impI 2 {¬p → q} (botE {q} (impE {⊥} (hyp 2 {¬p}) (hyp 1 {p})))))
λx1:p.λx2:¬p.abort[q] (x2 x1) : p → ¬p → q
```

The first is the swap of Chapter 2 on a sum, with the labels $2$ and $3$ of ${\vee}\mathrm{E}$ as the names of the bound variables. The second reads: given a pair $x_1$ of a proof of $p \to q$ and a proof of $q \to r$, and a proof $x_2$ of $p$, apply the first half to $x_2$, and the second half to the result. The third is the rule ex falso quodlibet of F2 as a term: $x_2$ applied to $x_1$ is a proof of $\bot$, and abort makes it a proof of $q$.

## The same terms in Lean

F4 read propositions as types (@def:typ-propositions-as-types) and stored each proof as a term (@def:tac-proof-term). The terms are those of the table, under other names. In Lean, `A ∧ B` is the structure `And A B` with the constructor `And.intro` and the projections `And.left` and `And.right`, written `h.1` and `h.2`; `A ∨ B` is `Or A B` with the constructors `Or.inl` and `Or.inr` and the eliminator `Or.elim`; `False` has no constructor and has the eliminator `False.elim`; and `¬A` is defined as `A → False`. The commands

```lean
#check @And.intro
#check @Or.elim
#check @False.elim
#check @absurd
```

print the types of these term formers:

```text
@And.intro : ∀ {a b : Prop}, a → b → a ∧ b
@Or.elim : ∀ {a b c : Prop}, a ∨ b → (a → c) → (b → c) → c
@False.elim : {C : Sort u_1} → False → C
@absurd : {a : Prop} → {b : Sort u_1} → a → ¬a → b
```

`Or.elim h f g` is the case term with the two branches given as functions, and `absurd a na` is the term $\operatorname{abort}_B(na\,a)$ of the third extraction. The three terms above, and the term of $\neg\neg(A \vee \neg A)$ from @sec:cuho-bhk, are Lean terms with these names:

```lean
variable (A B C : Prop)
example : A ∨ B → B ∨ A := fun h => h.elim (fun a => Or.inr a) (fun b => Or.inl b)
example : (A → B) ∧ (B → C) → A → C := fun h a => h.2 (h.1 a)
example : A → ¬A → B := fun a na => absurd a na
example : ¬¬(A ∨ ¬A) := fun k => k (Or.inr (fun a => k (Or.inl a)))
```

Lean checks each of them. Lean does not need the types on the binders, since it takes them from the type after the colon, and it does not need the types on `Or.inl` and `Or.inr`, since it takes the missing half of the sum from the expected type. Checked as `(fun h a => h.2 (h.1 a) : ∀ {A B C : Prop}, (A → B) ∧ (B → C) → A → C)`, the second term prints as `fun {A B C} h a => h.right (h.left a)`: Lean adds the three propositions as arguments, and writes the projections by their names.

The types `And`, `Or` and `False` are not built into Lean. They are inductive types, defined in the library by the means of Chapter 8, and their eliminators are the recursors of that chapter. So in Lean the table is not a correspondence between two systems: the logic is a part of the type theory, as F4 said. A theorem stores its term, and `#print` shows it. For `theorem syl : (A → B) → (B → C) → A → C := fun f g a => g (f a)`, `#print syl` gives `fun A B C f g a => g (f a)`, and `#print axioms syl` says that it does not depend on any axioms.

::: check chk:cuho-connectives
1. Give the proof term of the derivation `(impI 1 {(p ∧ q) → p} (andE1 {p} (hyp 1 {p ∧ q})))`.
2. Give a closed term of the type $(p \vee q \to r) \to (p \to r) \wedge (q \to r)$.
3. In Lean, which of `h.1`, `Or.inl`, `False.elim` would you use for the left ${\vee}\mathrm{I}$, and which for ${\bot}\mathrm{E}$?
:::
