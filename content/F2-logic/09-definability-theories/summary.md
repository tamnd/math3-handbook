---
title: Summary
---

- A set is definable in a structure when a formula, with or without parameters, picks out its elements (@def:dfn-definable). Automorphisms that fix the parameters map definable sets onto themselves (@thm:dfn-automorphism), which proves that some sets are not definable.
- A theory is complete when it has a model and decides each sentence (@def:dfn-complete-theory). $\operatorname{Th}(\mathfrak{A})$ is complete, and a theory is complete exactly when its models are elementarily equivalent (@prop:dfn-complete-iff-equivalent).
- Any two countable dense linear orders without endpoints are isomorphic, by the back-and-forth method (@thm:dfn-cantor).
- A theory in a countable language with no finite models that is categorical in some infinite size is complete (@thm:dfn-vaught). So $\mathrm{DLO}$, $\mathrm{ACF}_0$ and $\mathrm{ACF}_p$ are complete.
- Duplicator wins the Ehrenfeucht-Fraïssé game of $n$ rounds exactly when the structures agree on the sentences of quantifier rank at most $n$, for a finite relational language (@thm:dfn-ef). Linear orders of sizes at least $2^n - 1$ agree up to rank $n$, so being of even size is not first-order (@prop:dfn-even-not-definable).
- $\mathrm{DLO}$ has quantifier elimination (@thm:dfn-dlo-qe), and a program removes the quantifiers one at a time (@alg:dfn-dlo-qe). The definable subsets of $(\mathbb{Q}, <)$ are the finite unions of points and intervals, and the definable subsets of $(\mathbb{N}, +)$ are the sets that are periodic from some point on.
- An interpretation defines a copy of one structure inside another (@def:dfn-interpretation) and translates sentences (@prop:dfn-interpretation-transfer), which carries decidability one way and undecidability the other way.
- Completeness of $\mathrm{ACF}_p$ and compactness give the Lefschetz principle (@lem:dfn-lefschetz). From it, an injective polynomial map of $\mathbb{C}^n$ is surjective, because the same holds over finite fields (@prop:dfn-ax-grothendieck).
