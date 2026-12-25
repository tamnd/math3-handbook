---
title: Formulas and proofs as data
---

Write the axiom of pairing without letters for the variables. We number the quantifiers from the outside: the first one binds the variable $0$, the next one the variable $1$. Then
$$ \forall x\, \forall y\, \exists z\, \forall w\, (w \in z \leftrightarrow w = x \vee w = y) \quad \text{becomes} \quad \forall\, \forall\, \exists\, \forall\, (3 \in 2 \leftrightarrow 3 = 0 \vee 3 = 1) . $$
Nothing is lost. A formula is now a finite tree with numbers at the leaves, and a program can store it, compare it and count its signs.

## A formula is a term

There are two ways to tell Lean about pairing. In the first way we write a statement about the type of sets: for all $x$ and $y$ of the type `ZFSet` there is a $z$ with the property. This is a sentence of the program, with the quantifiers of the program. It can be proved, but the program cannot ask "how many quantifiers does it have?".

In the second way we define a *type of formulas*, and the axiom of pairing is one term of this type, as $2$ is a term of $\mathbb{N}$. This is a **deep embedding** of the logic. We need it, because "there is no proof of CH" speaks about formulas and proofs as objects.

Mathlib has a type of formulas for each first-order language. Here is the axiom of pairing in it.

```lean
open FirstOrder Language

inductive MemRel : ℕ → Type
  | mem : MemRel 2

def setLang : Language := ⟨fun _ => Empty, MemRel⟩

abbrev F (n : ℕ) := setLang.BoundedFormula Empty n

def v {n : ℕ} (i : Fin n) : setLang.Term (Empty ⊕ Fin n) := .var (.inr i)

def mem {n : ℕ} (i j : Fin n) : F n :=
  Relations.boundedFormula₂ (L := setLang) MemRel.mem (v i) (v j)

def pairing : setLang.Sentence :=
  ∀' ∀' ∃' ∀' (mem 3 2 ⇔ ((v 3 =' v 0) ⊔ (v 3 =' v 1)) : F 4)
```

The language `setLang` has no function signs and one relation sign, with two places. `F n` is the type of the formulas in which the variables $0, \dots, n-1$ can be free. The signs with a small stroke, like `∀'`, build formulas. They say nothing about truth.

Truth is a definition of its own. `M ⊨ φ` in Mathlib says that the structure `M` satisfies `φ`, by the recursion of @def:fol-satisfaction. With `ZFSet` as the structure and its membership as the relation, a proof of `ZFSet ⊨ pairing` has two parts: unfold the definition of truth, and use the theorem on pairs in `ZFSet`.

## A proof is a term too

What Mathlib does not have is a type of derivations. We searched its source, version 4.36.0, on 25 December 2026. There are formulas, truth, theories and the compactness theorem, and no calculus. So we write one. To keep it short we take only the signs $\bot$, $\in$, $=$, $\to$ and $\forall$. The others are abbreviations: $\neg \varphi$ is $\varphi \to \bot$, $\exists x\, \varphi$ is $\neg \forall x\, \neg \varphi$, and $\varphi \wedge \psi$ is $\neg(\varphi \to \neg \psi)$.

```lean
inductive Fml : ℕ → Type
  | fls {n} : Fml n
  | mem {n} (i j : Fin n) : Fml n
  | eq {n} (i j : Fin n) : Fml n
  | imp {n} (φ ψ : Fml n) : Fml n
  | all {n} (φ : Fml (n + 1)) : Fml n
```

Here we count the variables from the *inside*: behind a quantifier the new variable has the number $0$, and the old ones move up by one. For derivations this is easier, and the Lean 3 project counts in the same way.

A derivation from a set $\Gamma$ of formulas uses eight rules. We write $\Gamma \vdash \varphi$, and we write $\Gamma, \varphi$ for $\Gamma \cup \{\varphi\}$.

| rule | if | then |
|---|---|---|
| ax | $\varphi \in \Gamma$ | $\Gamma \vdash \varphi$ |
| impI | $\Gamma, \varphi \vdash \psi$ | $\Gamma \vdash \varphi \to \psi$ |
| impE | $\Gamma \vdash \varphi \to \psi$ and $\Gamma \vdash \varphi$ | $\Gamma \vdash \psi$ |
| raa | $\Gamma, \neg \varphi \vdash \bot$ | $\Gamma \vdash \varphi$ |
| allI | $\Gamma \vdash \varphi(x)$ for a new variable $x$ | $\Gamma \vdash \forall x\, \varphi(x)$ |
| allE | $\Gamma \vdash \forall x\, \varphi(x)$ | $\Gamma \vdash \varphi(y)$ |
| eqI | | $\Gamma \vdash x = x$ |
| eqE | $\Gamma \vdash x = y$ and $\Gamma \vdash \varphi(x)$ | $\Gamma \vdash \varphi(y)$ |

The language has no terms except variables, so allE puts a variable $y$ into $\varphi$. In Lean the table is one definition with eight lines. Here are the four lines with $\to$ and $\forall$; the full text is in the solutions, with the answer to the last question below.

```lean
  | impI {n} {Γ : Set (Fml n)} {φ ψ} : Prf (insert φ Γ) ψ → Prf Γ (imp φ ψ)
  | impE {n} {Γ : Set (Fml n)} {φ ψ} : Prf Γ (imp φ ψ) → Prf Γ φ → Prf Γ ψ
  | allI {n} {Γ : Set (Fml n)} {φ} : Prf (map Fin.succ '' Γ) φ → Prf Γ (all φ)
  | allE {n} {Γ : Set (Fml n)} {φ} (i) : Prf Γ (all φ) → Prf Γ (inst φ i)
```

In the line `allI` the set $\Gamma$ is moved up by one number, so the variable $0$ occurs in no formula of it. This is the condition "$x$ is new" of the books, @def:fnd-eigenvariable, written as arithmetic. The calculus of F2 has more rules, since it has more signs. For the abbreviations above, its other rules can be derived from the eight. There is one small difference: without a free variable our rules do not prove that something exists. The axioms of ZFC say it, so for ZFC nothing changes.

::: example ex:fpax-derivation (No set contains all sets)
Suppose that no set is an element of itself. Then no set contains all sets:
$$ \forall x\, \neg\, x \in x \ \vdash\ \forall x\, \neg \forall y\; y \in x . $$
@fig:fpax-syntax shows the derivation as a tree. Fix $x$, and suppose $\forall y\; y \in x$. Take $y = x$ in it, and get $x \in x$. The axiom gives $\neg\, x \in x$, a contradiction. In Lean the proof is one term, and it has the shape of the tree.

```lean
theorem no_universal_set :
    Prf (n := 0) {all (neg (mem 0 0))} (all (neg (all (mem 0 1)))) :=
  .allI (.impI (.impE
    (.allE (φ := neg (mem 0 0)) 0 (.ax (.inr ⟨_, rfl, rfl⟩)))
    (.allE (φ := mem 0 1) 0 (.ax (.inl rfl)))))
```
:::

::: figure fig:fpax-syntax {fig=f9-fpax-syntax width=0.9}
The derivation of @ex:fpax-derivation. The leaves stand at the top, and the result at the bottom. Each box has its rule on the right. The shaded formulas are the two that we use as hypotheses: the axiom and the one that impI removes.
:::

## The statement of independence

::: definition def:fpax-independence-statement (Independent sentence)
Let $T$ be a set of sentences and $\varphi$ a sentence. Then $\varphi$ is *independent* of $T$ if there is no derivation of $\varphi$ from $T$ and no derivation of $\neg \varphi$ from $T$.
:::

```lean
def Independent (T : Set (Fml 0)) (φ : Fml 0) : Prop :=
  ¬ Prf T φ ∧ ¬ Prf T (neg φ)
```

The theorem that the proof assistant must show is `Independent ZFC CH`. For a full statement two more definitions are needed: the set `ZFC : Set (Fml 0)` and the sentence `CH : Fml 0`. The set is infinite, but its definition is short. The schema of separation is a *function* that takes a formula and gives a sentence, and the set contains all its values. In Lean 3 the line reads `theorem independence_of_CH : independent ZFC CH_f`, and these two definitions are in the files `zfc.lean` and `zfc_expanded.lean`.

With the parts that Mathlib has, we could state another theorem: CH holds in some models of ZFC and fails in others. By the completeness theorem (@thm:henk-completeness) this says the same. But then a reader must believe one more theorem before the line says what we want.

How does one prove that there is no derivation? With soundness. If each rule leads from true formulas to true formulas, then a derivation from $T$ gives a formula that is true wherever $T$ is true (@thm:fnd-soundness). So one structure in which $T$ is true and $\varphi$ is false is enough (@cor:fnd-countermodel). Section 12.5 proves soundness again, with values in a Boolean algebra in place of "true" and "false".

::: check chk:fpax-syntax
1. Write $\exists x\, \forall y\, \neg\, y \in x$ with numbers, once counted from the outside and once from the inside.
2. Why can `Fml` not have a rule "a formula for each infinite list of formulas", if it shall describe the formulas of ZFC?
3. Suppose that rule allI forgets the condition that $x$ is new. Which formula can then be derived from $\{x \in x\}$, and why is this wrong?
4. Find in the solutions the full Lean text of the rules. Which line says that a formula can be derived from itself?
:::
