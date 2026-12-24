---
title: "Two ways to prove consistency"
---

A type theory with an empty type $\bot$ is consistent when no closed term has the type $\bot$. Through the Curry-Howard correspondence, such a term is a proof of falsity. This section gives the two methods that prove consistency, and why each needs a stronger theory.

## Relative consistency

Gödel's second theorem limits every proof of consistency. For a theory $T$ with a decidable set of axioms, F2 wrote $\mathrm{Con}_T$ for the sentence of arithmetic that says that $T$ does not derive $0 = 1$.

A theory $T$ is **relatively consistent** to a theory $S$, or consistent relative to $S$, when Peano arithmetic proves $\mathrm{Con}_S \to \mathrm{Con}_T$. Then a contradiction in $T$ would give, by a computation, a contradiction in $S$. The **consistency strength** of a theory orders theories by this relation. $S$ is at least as strong as $T$ when $T$ is consistent relative to $S$, and the two are equiconsistent when each is consistent relative to the other. $S$ is stronger than $T$ when $S$ proves $\mathrm{Con}_T$.

::: proposition prop:tstr-second-incompleteness (A proof of consistency needs more) {lean="none: Mathlib does not have the second incompleteness theorem"}
Let $T$ be a consistent theory with a decidable set of axioms that interprets Peano arithmetic. If a theory $S$ proves $\mathrm{Con}_T$, then $T$ does not prove all the sentences of arithmetic that $S$ proves. In particular $T$ does not prove $\mathrm{Con}_T$.
:::

::: proof
If $T$ proved all the sentences of arithmetic that $S$ proves, then $T$ would prove $\mathrm{Con}_T$. This contradicts @thm:inc-second. As for $\mathsf{PA}_2$ in Chapter 6, the theorem applies to $T$ through its interpretation of arithmetic, since the derivability conditions hold for every such $T$.
:::

## Normalization and models

@fig:tstr-two-ways shows the two methods.

::: figure fig:tstr-two-ways {fig=f7-tstr-two-ways width=1.0}
Two ways to prove that no closed term has the type $\bot$. Left, by normalization: a closed term would reduce to a closed normal term of the type $\bot$, and the shape of closed normal terms excludes it. Right, by a model: the term would have a value in the set that interprets $\bot$, and this set is empty. Below each method is an example and the theory in which its proof is written.
:::

The first method uses normal forms. Chapter 3 proved that the simply typed calculus has no closed term of the type $\bot$ (@prop:cuho-consistency), and Chapter 6 proved the same for System F (@thm:girsn-consistency). The next theorem is the common form of these proofs.

::: theorem thm:tstr-normalization-consistency (Consistency from normalization)
Let $T$ be a type theory with an inductive type $\bot$ that has no constructors. Assume that:

1. every closed term that has a type reduces to a normal form;
2. reduction keeps types (subject reduction);
3. a closed normal term whose type is an inductive type has a constructor at its head.

Then no closed term has the type $\bot$.
:::

::: proof
Let $t$ be a closed term of type $\bot$. By condition 1, $t$ reduces to a normal form $t'$, and $t'$ is closed, since reduction adds no free variable. By condition 2, $t'$ has the type $\bot$. By condition 3, the head of $t'$ is a constructor of $\bot$. There is no such constructor, so there is no such $t$.
:::

::: lean thm:tstr-normalization-consistency
:::

The second method uses a model. It interprets each type as a set and each closed term as a member of the set of its type, so that the rules hold. It interprets $\bot$ as the empty set. Then a closed term of the type $\bot$ would be a member of $\emptyset$. @sec:tstr-set-model builds such models.

## What each method costs

By @prop:tstr-second-incompleteness, each method needs a theory $S$ that proves more than $T$. For normalization, the cost is in condition 1. Peano arithmetic does not prove that all terms of System T normalize, since System T defines exactly its provably total functions (@thm:indt-system-t-pa). Second-order arithmetic does not prove that all terms of System F normalize (@thm:girsn-unprovable). For a model, the cost is in the sets that the universes need. @sec:tstr-strength shows that the set model of Lean needs inaccessible cardinals, which ZFC cannot prove to exist.

::: check chk:tstr-ways
1. Why can the type theory $T$ not be the theory $S$ in which the proof of @thm:tstr-normalization-consistency is written?
2. A theory $S$ proves $\mathrm{Con}_T$. Must $T$ be consistent relative to $S$?
:::
