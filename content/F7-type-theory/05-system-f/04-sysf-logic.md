---
title: "Second-order logic as types"
---

Chapter 3 read the simple types as formulas and the terms as proofs. The same reading of System F gives a logic in which a type variable $X$ is a variable for propositions and $\forall X.A$ says that $A$ holds for every proposition $X$.

## The logic

**Second-order propositional logic** has the formulas of @def:sysf-types, with $X, Y, \dots$ read as propositional variables. Its rules in natural deduction are those for $\to$ of Chapter 3 and two for $\forall$. From $A$, with $X$ not free in any open assumption, infer $\forall X.A$, and from $\forall X.A$ infer $A[X := B]$ for any formula $B$. These are the typing rules of System F with the terms erased. The side condition of ${\forall}\mathrm{I}$ is the eigenvariable condition of F2 (@def:fnd-eigenvariable), for a variable that ranges over propositions. The proof of @thm:cuho-curry-howard goes through with the two new rules: a formula $A$ is derivable from assumptions $B_1, \dots, B_k$ exactly when there is a term $M$ with $x_1 : B_1, \dots, x_k : B_k \vdash M : A$.

The instance $B$ in ${\forall}\mathrm{E}$ may be any formula, even one that contains $\forall X.A$ itself (@sec:sysf-impredicative).

## The connectives

The logic has only $\to$ and $\forall$. The other connectives are the types of @def:sysf-encoding, read as formulas: $A \wedge B$ is the product, $A \vee B$ the sum and $\bot$ the empty type. The existential quantifier is one more:
$$ \exists Y.A = \forall X.(\forall Y.A \to X) \to X, \qquad X \text{ not free in } A. $$
Each definition says what the connective is good for. A proof of $A \vee B$ is a way to prove any $X$ from a proof of $X$ from $A$ and a proof of $X$ from $B$. A proof of $\exists Y.A$ proves any $X$ that follows from $A$ for an arbitrary $Y$.

::: proposition prop:sysf-connectives (Defined connectives)
With these definitions, the introduction and elimination rules of $\wedge$, $\vee$, $\bot$ and $\exists$ are derivable in System F. In terms:

1. If $\Gamma \vdash M : A$ and $\Gamma \vdash N : B$, then $\Gamma \vdash \Lambda X.\lambda k{:}A \to B \to X.k\,M\,N : A \wedge B$. If $\Gamma \vdash P : A \wedge B$, then $\Gamma \vdash P\,[A]\,(\lambda a{:}A.\lambda b{:}B.a) : A$, and $B$ in the same way.
2. If $\Gamma \vdash M : A$, then $\Gamma \vdash \Lambda X.\lambda f{:}A \to X.\lambda g{:}B \to X.f\,M : A \vee B$, and $B$ in the same way. If $\Gamma \vdash P : A \vee B$, $\Gamma, x : A \vdash N_1 : C$ and $\Gamma, y : B \vdash N_2 : C$, then $\Gamma \vdash P\,[C]\,(\lambda x{:}A.N_1)\,(\lambda y{:}B.N_2) : C$.
3. If $\Gamma \vdash P : \bot$, then $\Gamma \vdash P\,[C] : C$.
4. If $\Gamma \vdash M : A[Y := B]$, then $\Gamma \vdash \Lambda X.\lambda k{:}(\forall Y.A \to X).k\,[B]\,M : \exists Y.A$. If $\Gamma \vdash P : \exists Y.A$ and $\Gamma, y : A \vdash N : C$ with $Y$ not free in $\Gamma$ or $C$, then $\Gamma \vdash P\,[C]\,(\Lambda Y.\lambda y{:}A.N) : C$.

The detours of Chapter 3 reduce by $\beta$ and $\beta\forall$; for $\exists$, the elimination of an introduction reduces to $N[Y := B][y := M]$.
:::

::: proof
Choose the bound $X$ not free in $\Gamma$, $A$, $B$, $C$, $M$ and $N$. In part 1, $k\,M\,N : X$ in the context $\Gamma, k : A \to B \to X$; then ${\to}\mathrm{I}$ and ${\forall}\mathrm{I}$ give $A \wedge B$, since $X \notin \operatorname{FTV}(\Gamma)$. The instance $P\,[A]$ has the type $(A \to B \to A) \to A$. Part 2 is the same with $A \to X$ and $B \to X$, and the instance $P\,[C]$ of type $(A \to C) \to (B \to C) \to C$. Part 3 is one ${\forall}\mathrm{E}$. In part 4, $k\,[B] : A[Y := B] \to X$, so $k\,[B]\,M : X$. For the elimination, $\Gamma \vdash \lambda y{:}A.N : A \to C$, and ${\forall}\mathrm{I}$ applies, since $Y$ is not free in $\Gamma$, which gives $\Lambda Y.\lambda y{:}A.N : \forall Y.A \to C$, as $Y$ is not free in $C$. The instance $P\,[C]$ has the type $(\forall Y.A \to C) \to C$.

For the reductions of $\wedge$ and $\vee$, see @sec:sysf-encodings. For $\exists$, the term $(\Lambda X.\lambda k.k\,[B]\,M)\,[C]\,(\Lambda Y.\lambda y{:}A.N)$ takes a $\beta\forall$-step and a $\beta$-step to $(\Lambda Y.\lambda y{:}A.N)\,[B]\,M$, then a $\beta\forall$-step and a $\beta$-step to $N[Y := B][y := M]$.
:::

::: lean prop:sysf-connectives
:::

The definitions give the rules and their detour reductions, but not every equation that a product type could have. For a variable $p$ of the type $A \wedge B$, the pair of $\mathrm{fst}\,p$ and $\mathrm{snd}\,p$ has the normal form $\Lambda X.\lambda k.k\,(p\,[A]\,(\lambda a.\lambda b.a))\,(p\,[B]\,(\lambda a.\lambda b.b))$, with the types of $k$, $a$ and $b$ left out. This is not $p$, so by @thm:sysf-church-rosser it is not $\beta$-equal to $p$.

The formula $\bot = \forall X.X$ says that every proposition holds. A closed normal term of it would be $\Lambda X.N$ with $\vdash N : X$ and $N$ closed and normal, so $N$ would be a $\lambda$ or a $\Lambda$, and neither has the type $X$. So $\bot$ has no closed normal term. Once Chapter 6 shows that every term has a normal form, this gives the consistency of second-order propositional logic, as @prop:cuho-consistency did for the logic of Chapter 3.

## The same definitions in Lean

In Lean a proposition may quantify over all propositions (@sec:sysf-impredicative). So we can write the definitions in Lean and prove them equivalent to the connectives of Lean without axioms:

```lean
def ImpAnd (A B : Prop) : Prop := ∀ C : Prop, (A → B → C) → C
def ImpFalse : Prop := ∀ C : Prop, C

theorem impAnd_iff (A B : Prop) : ImpAnd A B ↔ A ∧ B :=
  Iff.intro (fun h => h (A ∧ B) (fun a b => ⟨a, b⟩))
    (fun ⟨a, b⟩ _ k => k a b)

theorem impFalse_iff : ImpFalse ↔ False :=
  Iff.intro (fun h => h False) (fun h => h.elim)

#print axioms impAnd_iff  -- does not depend on any axioms
```

The first direction of `impAnd_iff` is the instance at $C = A \wedge B$, with the pair as the argument.

::: check chk:sysf-logic
1. Write the term of the type $A \wedge B \to B \wedge A$ with the definitions above.
2. Give a closed term of the type $\exists Y.Y$, and say why this formula holds.
3. Why must $Y$ not be free in $C$ in the elimination of $\exists$?
:::
