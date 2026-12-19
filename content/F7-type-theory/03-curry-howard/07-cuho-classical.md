---
title: Classical logic and control
---

Intuitionistic logic is a part of classical logic: it has fewer theorems. This section shows that it can also be read the other way, as a logic that contains classical logic by a translation. It then says what a proof term for RAA would have to do, and what Lean does instead.

## The double negation translation

Classically $\neg\neg A$ and $A$ are equivalent, but intuitionistically $\neg\neg A$ is weaker: it says that $A$ cannot be refuted, not that there is a construction for $A$. The translation puts double negations into a formula at the places where classical reasoning needs them.

::: definition def:cuho-negative (Negative translation)
The **negative translation** $A^{\mathrm{N}}$ of a formula $A$ is defined by induction on $A$:
$$ p^{\mathrm{N}} = \neg\neg p, \qquad \bot^{\mathrm{N}} = \bot, \qquad (A \wedge B)^{\mathrm{N}} = A^{\mathrm{N}} \wedge B^{\mathrm{N}}, \qquad (A \to B)^{\mathrm{N}} = A^{\mathrm{N}} \to B^{\mathrm{N}}, \qquad (A \vee B)^{\mathrm{N}} = \neg(\neg A^{\mathrm{N}} \wedge \neg B^{\mathrm{N}}). $$
For a set $\Gamma$ of formulas, $\Gamma^{\mathrm{N}}$ is the set of the translations of its formulas.
:::

The translation keeps $\wedge$ and $\to$ and has no $\vee$ in its result. A disjunction becomes the statement that the two sides cannot both be refuted, which is the classical meaning of $\vee$ with no claim about which side holds. Since $\neg A$ is $A \to \bot$, $(\neg A)^{\mathrm{N}} = \neg A^{\mathrm{N}}$. Gödel and Gentzen found the translation independently in 1933, and Kolmogorov had given a translation of the same kind in 1925 [@sorensen2006]. The package computes it:

```go file=examples/F7/cuho/kripke.go region=cuho-negative
// Negative gives the double negation translation of Gödel and Gentzen: p becomes ¬¬p, ⊥ stays, ∧ and → are kept,
// and A ∨ B becomes ¬(¬A' ∧ ¬B'), where A' and B' are the translations of A and B.
func Negative(a *Prop) *Prop {
    switch a.Kind {
    case Atom:
        return Not(Not(a))
    case Bot:
        return a
    case Imp:
        return Im(Negative(a.A), Negative(a.B))
    case And:
        return Cj(Negative(a.A), Negative(a.B))
    }
    return Not(Cj(Not(Negative(a.A)), Not(Negative(a.B))))
}
```

The translation of the excluded middle $p \vee \neg p$ is $\neg(\neg\neg\neg p \wedge \neg\neg\neg\neg p)$, and the search of @sec:cuho-inhabitation finds the term
$$ \lambda x_1{:}\neg\neg\neg p \wedge \neg\neg\neg\neg p.\operatorname{fst} x_1 (\lambda x_2{:}\neg p.x_2(\operatorname{abort}_p(\operatorname{snd} x_1 (\lambda x_3{:}\neg\neg p.x_3(\lambda x_4{:}p.x_2 x_4))))). $$
The translation of $\neg\neg p \to p$ is $\neg\neg\neg\neg p \to \neg\neg p$, with the term $\lambda x_1{:}\neg\neg\neg\neg p.\lambda x_2{:}\neg p.x_2(\operatorname{abort}_p(x_1(\lambda x_3{:}\neg\neg p.x_3(\lambda x_4{:}p.x_2 x_4))))$, and `ExampleNegative` checks that the translation $((\neg\neg p \to \neg\neg q) \to \neg\neg p) \to \neg\neg p$ of Peirce's law is inhabited too.

The step that makes the translation work is a lemma about double negation. A formula $B$ is *stable* if $\vdash_{\mathrm{i}} \neg\neg B \to B$.

::: lemma lem:cuho-stable (Stability)
For every formula $A$, the translation $A^{\mathrm{N}}$ is stable.
:::

::: proof
By induction on $A$. We use three facts with short terms: $\vdash_{\mathrm{i}} \neg\neg\neg C \to \neg C$, by $\lambda k.\lambda c.k(\lambda j.j\,c)$; $\vdash_{\mathrm{i}} \neg\neg(C \wedge D) \to \neg\neg C$, and the same for $D$; and $\vdash_{\mathrm{i}} \neg\neg(C \to D) \to C \to \neg\neg D$.

For a variable, $p^{\mathrm{N}} = \neg\neg p$ is a negation, and every negation $\neg C$ is stable by the first fact, with $\neg\neg\neg\neg p \to \neg\neg p$ as the case $C = \neg p$. The translation of a disjunction is a negation too, so it is stable. For $\bot$, the term $\lambda k{:}\neg\neg\bot.k(\lambda x{:}\bot.x)$ has the type $\neg\neg\bot \to \bot$. For $A \wedge B$, from $\neg\neg(A^{\mathrm{N}} \wedge B^{\mathrm{N}})$ the second fact gives $\neg\neg A^{\mathrm{N}}$ and $\neg\neg B^{\mathrm{N}}$, and the induction hypothesis gives $A^{\mathrm{N}}$ and $B^{\mathrm{N}}$. For $A \to B$, from $\neg\neg(A^{\mathrm{N}} \to B^{\mathrm{N}})$ and $A^{\mathrm{N}}$ the third fact gives $\neg\neg B^{\mathrm{N}}$, and the induction hypothesis gives $B^{\mathrm{N}}$; then ${\to}\mathrm{I}$ gives the implication.
:::

::: proposition prop:cuho-double-negation (Double negation translation)
$\Gamma \vdash A$ in classical logic if and only if $\Gamma^{\mathrm{N}} \vdash_{\mathrm{i}} A^{\mathrm{N}}$.
:::

::: proof
If $\Gamma^{\mathrm{N}} \vdash_{\mathrm{i}} A^{\mathrm{N}}$, then $\Gamma^{\mathrm{N}} \vdash A^{\mathrm{N}}$ in classical logic. Classically each formula is equivalent to its translation, by induction on the formula, since $\neg\neg p$ is equivalent to $p$ and $\neg(\neg B \wedge \neg C)$ to $B \vee C$. So cut with $\Gamma \vdash B^{\mathrm{N}}$ for each $B \in \Gamma$ and with $A^{\mathrm{N}} \vdash A$ gives $\Gamma \vdash A$.

Conversely, we show by induction on a classical derivation of $A$ from $\Gamma$ that $\Gamma^{\mathrm{N}} \vdash_{\mathrm{i}} A^{\mathrm{N}}$. Each rule for $\wedge$ and $\to$ translates into the same rule, since the translation keeps these connectives. An assumption translates into an assumption. For ${\bot}\mathrm{E}$, ${\bot}\mathrm{E}$ gives $A^{\mathrm{N}}$ from $\bot^{\mathrm{N}} = \bot$. The other three rules need work.

${\vee}\mathrm{I}$: from $A^{\mathrm{N}}$, the term $\lambda k.\operatorname{fst} k\,a$, with $a$ the given proof of $A^{\mathrm{N}}$, proves $\neg(\neg A^{\mathrm{N}} \wedge \neg B^{\mathrm{N}})$. The right rule uses $\operatorname{snd}$.

${\vee}\mathrm{E}$: we have $\neg(\neg A^{\mathrm{N}} \wedge \neg B^{\mathrm{N}})$, and $C^{\mathrm{N}}$ from $\Gamma^{\mathrm{N}}$ with $A^{\mathrm{N}}$ and with $B^{\mathrm{N}}$. By @lem:cuho-stable it is enough to derive $\neg\neg C^{\mathrm{N}}$. Assume $\neg C^{\mathrm{N}}$. Then $\neg A^{\mathrm{N}}$, since from $A^{\mathrm{N}}$ we get $C^{\mathrm{N}}$ and so $\bot$; in the same way $\neg B^{\mathrm{N}}$; and the pair of the two contradicts the first premise. So ${\to}\mathrm{I}$ gives $\neg\neg C^{\mathrm{N}}$.

RAA: we have $\bot$ from $\Gamma$ with $\neg A$, so by the induction hypothesis $\bot$ from $\Gamma^{\mathrm{N}}$ with $(\neg A)^{\mathrm{N}} = \neg A^{\mathrm{N}}$. Then ${\to}\mathrm{I}$ gives $\neg\neg A^{\mathrm{N}}$, and @lem:cuho-stable gives $A^{\mathrm{N}}$.
:::

The proposition embeds classical logic into intuitionistic logic: a classical theorem $A$ becomes the intuitionistic theorem $A^{\mathrm{N}}$, and nothing is lost. In this sense intuitionistic logic makes more distinctions than classical logic: it can state both $A$ and $A^{\mathrm{N}}$, which classical logic cannot tell apart. One consequence: if classical logic proved $\bot$, then intuitionistic logic would prove $\bot^{\mathrm{N}} = \bot$, which @prop:cuho-consistency rules out. So the normalization theorem proves classical logic consistent too.

`TestNegative` checks the proposition on 300 random formulas with $\vee$: the translation has a term, by the search of @sec:cuho-inhabitation, exactly when the formula is a tautology. By the completeness theorem of F2 (@thm:psc-completeness), a tautology is a formula with a classical derivation.

## Classical proofs as control

A proof term of $\neg\neg A \to A$ would turn a function $k$ of the type $\neg A \to \bot$ into a proof of $A$. In the λ-calculus there is no such term. But programming languages have an operation of this kind. In Scheme, `call/cc f` calls $f$ with the current continuation, the rest of the computation, as an argument $k$; if $f$ calls $k$ with a value $a$, the computation jumps back and goes on as if `call/cc f` had returned $a$. Griffin observed that in a typed language with this operation the types of the control operators are the classical laws: `call/cc` has the type $((A \to B) \to A) \to A$ of Peirce's law, and Felleisen's operator $\mathcal{C}$ has the type $\neg\neg A \to A$ [@griffin1990].

Read through BHK, `call/cc` explains how a classical proof of $A \vee \neg A$ computes. It first answers "$\neg A$", with a function that, given a proof $a$ of $A$, jumps back in time and changes the answer to "$A$, by $a$". A program that uses the answer cannot tell that the answer was changed, since the jump undoes all that it did with the first answer. Under this reading classical proofs have computational content, though not the content of BHK: the disjunction property fails, since the first answer is not the final one. We do not develop this; the notes give the place to read more.

## What Lean does

Lean's logic is classical, but its type theory is not changed to give classical proofs a computation. The excluded middle is `Classical.em : ∀ (p : Prop), p ∨ ¬p`, a theorem that Lean proves from the axiom `Classical.choice` with `propext` and `Quot.sound`, by Diaconescu's argument (@prop:tac-em-from-choice); Chapter 12 gives the proof. The rule RAA is `Classical.byContradiction : (¬p → False) → p`, which Lean proves from the same axioms. These terms do not compute. An axiom is a constant with a type and no definition, and a term that uses it gets stuck when Lean reduces it: there is no step for `Classical.choice`, as there is no step for $\operatorname{abort}$ applied to a variable.

Lean keeps track of this. For the proof of Peirce's law by cases on `Classical.em`,

```lean
theorem peirce (A B : Prop) : ((A → B) → A) → A :=
  fun h => (Classical.em A).elim id (fun na => h (fun a => absurd a na))
#print axioms peirce
```

prints that `peirce` depends on the axioms `[propext, Classical.choice, Quot.sound]`, while the intuitionistic `syl` of @sec:cuho-connectives depends on none. For a proposition that a program can decide, Lean has a constructive excluded middle: `Decidable.em : ∀ (p : Prop) [Decidable p], p ∨ ¬p` uses the decision procedure as the proof, and `Decidable.em (n = 0)` for a natural number `n` depends on no axioms. So a Lean proof that uses `Classical.em` only for decidable statements can avoid it, and @prop:cuho-double-negation says in another way when the axiom can be avoided: a classical proof of $A$ gives an intuitionistic proof of $A^{\mathrm{N}}$.

::: check chk:cuho-classical
1. Compute $((p \to q) \vee r)^{\mathrm{N}}$.
2. Give a closed term of $\neg\neg\bot \to \bot$ and one of $\neg\neg\neg p \to \neg p$.
3. Does `theorem t (p : Prop) : ¬¬(p ∨ ¬p) := fun k => k (Or.inr (fun a => k (Or.inl a)))` depend on any axiom?
:::
