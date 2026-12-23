---
title: "The calculus of constructions"
---

The top corner of the cube has all three forms of dependence. Coquand and Huet introduced it as one system for programs, propositions and proofs [@coquand1988], and Lean's logic descends from it.

::: definition def:dept-coc (Calculus of constructions)
The **calculus of constructions** $\lambda C$ is the pure type system with the sorts $*$ and $\square$, the axiom $* : \square$, and the four rules $(*, *)$, $(\square, *)$, $(*, \square)$ and $(\square, \square)$.
:::

::: lean def:dept-coc
:::

In $\lambda C$ the sort $*$ plays the part of `Prop`, and data types such as $\mathrm{Nat}$ live in $*$ too. The rule $(\square, *)$ makes $*$ impredicative (@sec:sysf-impredicative): $\Pi P{:}*.\,P \to P$ quantifies over all propositions, itself included, and is again a proposition. Lean's `Prop` is impredicative by the rule $(s, \mathrm{Prop}, \mathrm{Prop})$ of @fig:dept-pts, and its universes `Type u` are predicative. The sorts `LeanSorts` of `examples/F7/dept` show the difference:

```text
Π(P : Prop). P → P : Prop
Π(A : Type0). A → A : Type1
Π(A : Type0). Prop : Type1
```

System F lives inside $\lambda C$ (@prop:dept-system-f), and so does higher-order logic. A predicate on $A$ is a term $P : A \to *$, by $(*, \square)$, a predicate on predicates has the kind $(A \to *) \to *$, by $(\square, \square)$, and a quantifier over predicates uses $(\square, *)$. The connectives have the encodings of System F (@sec:sysf-logic):
$$ \begin{gathered} \bot := \Pi C{:}*.\,C, \qquad A \wedge B := \Pi C{:}*.\,(A \to B \to C) \to C, \\ \exists x{:}A.\,P\,x := \Pi C{:}*.\,(\Pi x{:}A.\,P\,x \to C) \to C. \end{gathered} $$ {#eq:dept-hol}

Leibniz called two things equal when every property of one is a property of the other. In $\lambda C$ this is a definition:
$$ \mathrm{Eq} := \lambda A{:}*.\,\lambda x{:}A.\,\lambda y{:}A.\,\Pi P{:}A \to *.\,P\,x \to P\,y, \qquad \mathrm{refl} := \lambda A{:}*.\,\lambda x{:}A.\,\lambda P{:}A \to *.\,\lambda h{:}P\,x.\,h. $$ {#eq:dept-leibniz}
The checker types both, with their corners:

```text
λ(A : *). λ(x : A). λ(y : A). Π(P : A → *). P x → P y
  : Π(A : *). A → A → *
  in λC
λ(A : *). λ(x : A). λ(P : A → *). λ(h : P x). h
  : Π(A : *). Π(x : A). Π(P : A → *). P x → P x
  in λP2, λC
```

The equality needs all four rules: $A \to *$ uses $(*, \square)$, the quantifier over $P$ uses $(\square, *)$, and the kind $\Pi A{:}*.\,A \to A \to *$ uses $(\square, \square)$. Reflexivity is a proof, so it needs no $(\square, \square)$. In Lean, with `Prop` for $*$:

```lean
namespace Dept
def Leibniz {A : Type} (x y : A) : Prop := ∀ P : A → Prop, P x → P y
theorem Leibniz.refl {A : Type} (x : A) : Leibniz x x := fun _ h => h
theorem Leibniz.trans {A : Type} {x y z : A} (h : Leibniz x y) (k : Leibniz y z) :
    Leibniz x z :=
  fun P px => k P (h P px)
end Dept
```

Symmetry needs a property chosen for the purpose (@exr:dept-leibniz).

::: theorem thm:dept-coc-sn (Strong normalization of the calculus of constructions) {lean="none: the proof of strong normalization for the calculus of constructions is long"}
Every term that has a type in $\lambda C$ is strongly normalizing.
:::

We state the theorem without proof. The proof of Coquand and Huet extends the reducibility candidates of Chapter 6 (@thm:girsn-girard) [@coquand1988]. By part 1 of @thm:dept-cube, the theorem covers all eight corners. It makes $\lambda C$ consistent, since no closed normal term has the type $\bot$ (@exr:dept-coquand1988), and it makes conversion decidable (@sec:dept-checking).

::: check chk:dept-coc
1. Is $\Pi P{:}*.\,P$ a term of sort $*$ or of sort $\square$ in $\lambda C$?
2. Write $A \vee B$ in the style of @eq:dept-hol.
3. Which rule of $\lambda C$ is used for the kind of $\mathrm{Eq}\,A$?
:::
