---
title: "The strength of Lean"
---

The set model of Lean needs a set for each universe. This section shows why these sets need inaccessible cardinals, and compares Lean with set theory.

## Universes need inaccessibles

A universe of the set model must be a set $U$ closed under the rules of Lean. If $A \in U$ and $B(a) \in U$ for each $a \in A$, then $\prod_{a \in A} B(a) \in U$. Also $U$ holds $\mathbb{N}$ and the W-types over its members. Carneiro notes that such a set is a Grothendieck universe, and that a stage $V_\lambda$ of the cumulative hierarchy has these properties when $\lambda$ is an inaccessible cardinal [@carneiro2019]. @fig:tstr-universes shows the stages.

::: figure fig:tstr-universes {fig=f7-tstr-universes width=1.0}
The universes of Lean as stages of the cumulative hierarchy. `Prop` is the set of two truth values. `Type 0` is $V_{\kappa_0}$ and `Type 1` is $V_{\kappa_1}$, at inaccessible cardinals $\kappa_0 < \kappa_1$. A product of fewer than $\kappa_0$ members of $V_{\kappa_0}$ stays in $V_{\kappa_0}$, so `Type 0` is closed under Π. The stage $V_\omega$ of the finite sets is not enough, since it does not hold $\mathbb{N}$.
:::

The inaccessibles cannot be avoided. Lean proves $\mathrm{Con}_{\mathsf{ZFC}}$, as @prop:tstr-lean-zfc states below. If ZFC proved that Lean has a sound set model, it would prove that each sentence of arithmetic that Lean proves is true. So it would prove $\mathrm{Con}_{\mathsf{ZFC}}$, which contradicts @thm:inc-second if ZFC is consistent. So a set model of Lean needs an axiom beyond ZFC.

## Werner's theorem

Write $\mathsf{ZFC}_n$ for ZFC with the axiom that there are $n$ inaccessible cardinals. Werner numbers the universes from $\mathrm{Type}_1$, with $\mathrm{Prop} : \mathrm{Type}_1$, so his $\mathrm{Type}_1$ is `Type 0` of Lean. Write $\mathrm{CIC}_n$ for the calculus of inductive constructions with the $n$ universes $\mathrm{Type}_1, \ldots, \mathrm{Type}_n$. Werner compared the two hierarchies in both directions, with the excluded middle and two type-theoretic axioms, of description (TTDA) and of choice (TTCA) [@werner1997].

::: theorem thm:tstr-werner (Sets in types, types in sets, after Werner) {lean="none: the statement needs models of CIC in ZFC with inaccessible cardinals, which are not defined in Lean"}
1. If $\mathsf{ZFC}_{n-1}$ is consistent, then so is $\mathrm{CIC}_n$ with the excluded middle, TTDA and TTCA, for $n \ge 1$.
2. ZFC can be encoded in $\mathrm{CIC}_3$ with the excluded middle, TTDA and TTCA.
:::

The theorem is stated without proof. Part 1 is a set model, as in @sec:tstr-set-model, with the universes read as stages $V_{\kappa}$ at inaccessible cardinals (Theorem 16 of Werner). Part 2 encodes a set as a well-founded tree, by Aczel's method (@sec:tstr-weak), and Werner checked it in Coq (Theorem 19). Werner remarks that the encoding uses only two universes, so $\mathrm{CIC}_2$ with these axioms is enough for ZFC. For $n$ inaccessibles, Werner copies the encoding into a lower universe and states that $\mathsf{ZFC}_n$ can be encoded in $\mathrm{CIC}_{n+2}$ with the excluded middle and TTDA (Theorem 20). This result is anticipated: the proof that the copy gives an inaccessible was not finished in Coq. @fig:tstr-werner shows the two directions.

::: figure fig:tstr-werner {fig=f7-tstr-werner width=1.0}
The two directions of @thm:tstr-werner. Left, the set theories $\mathsf{ZFC}_0, \mathsf{ZFC}_1, \mathsf{ZFC}_2$, and right, the type theories $\mathrm{CIC}_1$ to $\mathrm{CIC}_4$. An arrow from $\mathsf{ZFC}_n$ to $\mathrm{CIC}_{n+1}$ is a set model. An arrow from $\mathrm{CIC}_{n+2}$ to $\mathsf{ZFC}_n$ is an encoding, which Werner anticipates for $n \ge 1$. If these anticipated arrows hold, the two ladders interleave, so their unions are equiconsistent.
:::

## Carneiro's model of Lean

Carneiro wrote out the type theory of Lean 3 and built its set model [@carneiro2019].

::: theorem thm:tstr-carneiro (The set model of Lean, after Carneiro) {lean="none: the set model of Lean with strong limit cardinals is not defined in Lean"}
Let $\kappa_0 < \kappa_1 < \cdots$ be strong limit cardinals, enough of them inaccessible. Reading `Prop` as $\{\emptyset, \{\emptyset\}\}$ and `Type u` as $V_{\kappa_u}$ gives a sound model of each derivation in the type theory of Lean 3 with its three axioms. So Lean is consistent if ZFC with the axioms that there are $n$ inaccessible cardinals, for each $n$, is consistent (Corollary 6.8).
:::

The theorem is stated without proof, and it is part 1 of @thm:lkern-carneiro. A proof of $\bot$ uses finitely many universes, so finitely many inaccessibles are enough for it. Carneiro does not fix the exact number of inaccessibles.

::: proposition prop:tstr-lean-zfc (Lean is stronger than ZFC) {lean="none: this library has only the facts on an inaccessible cardinal, not the statement that ZFC is consistent"}
Lean proves the consistency of ZFC. More exactly, Lean with $n + 2$ universes proves $\mathrm{Con}_{\mathsf{ZFC}_n}$.
:::

The proposition is stated without proof. Carneiro claims it because Werner's encoding of set theory has been replicated in Lean with minor changes [@carneiro2019]. With @thm:tstr-carneiro, it places Lean on the ladder of @fig:tstr-opening.

## Mathlib

Mathlib builds the model of sets inside Lean. The type `PSet.{u}` is a structure with the constructor `PSet.mk`, which takes a type `α : Type u` and a function `α → PSet.{u}`. It is a W-type of trees, and `ZFSet.{u}` is its quotient by extensional equality. The theorem `Cardinal.IsInaccessible.univ` states that the cardinal `Cardinal.univ.{u, v}` is inaccessible. This cardinal is the number of the cardinals of `Type u`, seen from a higher universe. In the set model, it is the inaccessible $\kappa_u$. @exr:tstr-lean-zfset reads the two names with their universe levels.

::: check chk:tstr-strength
1. Why does `ZFSet.{0}` live in `Type 1` and not in `Type 0`?
2. By @thm:tstr-werner, which inaccessibles does a set model of $\mathrm{CIC}_3$ use?
:::
