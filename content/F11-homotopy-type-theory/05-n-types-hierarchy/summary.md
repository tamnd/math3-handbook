---
title: Summary
---

- A proposition has any two elements equal, and a set has propositions as path types. A proposition with an element is contractible, and every proposition is a set (@prop:ntyp-prop-characterization). Being a proposition or a set is a proposition (@lem:ntyp-isprop-prop).
- Two propositions with maps both ways are equivalent, and with univalence they are equal (@prop:ntyp-prop-extensionality).
- In a $\Sigma$-type over a family of propositions, a path is a path of first components (@prop:ntyp-subtype-paths). An embedding makes every $\mathrm{ap}_f$ an equivalence, and this is stronger than injective (@def:ntyp-embedding).
- A reflexive relation of propositions that implies equality makes a type a set (@thm:ntyp-relation-set). A type with decidable equality is a set (@thm:ntyp-hedberg). The proof by a constant map uses no function extensionality.
- The levels start at $-2$: contractible types are $(-2)$-types, and $A$ is an $(n+1)$-type when its path types are $n$-types (@def:ntyp-n-type). Level $n$ here is h-level $n + 2$ in F7.
- Each level is in the next one (@prop:ntyp-cumulative) and is closed under retracts, equivalences, $\Sigma$ and $\Pi$. $\mathrm{isTrunc}_n(A)$ is a proposition (@thm:ntyp-closure).
- With univalence, the $n$-types of $\mathcal{U}_i$ form an $(n+1)$-type $\mathcal{U}_i^{\leq n}$ of $\mathcal{U}_{i+1}$, and for $n = -2$ it is contractible (@thm:ntyp-type-of-types). For $n \ge -1$ a map is $n$-truncated when its maps on paths are $(n-1)$-truncated (@prop:ntyp-truncated-maps). So a map is an embedding exactly when its fibers are propositions (@cor:ntyp-embedding-fibres).
- For $n \ge -1$, a type is an $n$-type exactly when its loop spaces of dimension $n + 1$ are contractible at every point (@prop:ntyp-loop-criterion).
- No function gives $\neg\neg A \to A$ for all types of a universe, and so no function gives $A + \neg A$ for all of them (@thm:ntyp-no-naive-negation, @cor:ntyp-no-naive-lem).
- Excluded middle for propositions and propositional resizing are named hypotheses $\mathrm{LEM}_i$ and $\mathrm{PR}_i$ at exact universe levels (@def:ntyp-lem, @def:ntyp-resizing).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{N}_{-2}$ | the type of levels, with the bottom level $-2$ and a successor | @sec:ntyp-hierarchy |
| $\mathrm{isTrunc}_n(A)$ | the type that says that $A$ is an $n$-type | @sec:ntyp-hierarchy |
| $\mathcal{U}_i^{\leq n}$ | the type of $n$-types of $\mathcal{U}_i$, a type of $\mathcal{U}_{i+1}$ | @sec:ntyp-universe |
| $\mathrm{hProp}_{\mathcal{U}_i}$ | the type of propositions of $\mathcal{U}_i$ | @sec:ntyp-propositions |
| $\mathrm{isEmb}(f)$ | the type that says that each $\mathrm{ap}_f$ is an equivalence | @sec:ntyp-subtypes |
| $\mathrm{inj}(f)$ | the type of maps from $f(x) = f(y)$ to $x = y$ for all $x, y$ | @sec:ntyp-subtypes |
| $\mathrm{LEM}_i$ | excluded middle for the propositions of $\mathcal{U}_i$ | @sec:ntyp-logic |
| $\mathrm{PR}_i$ | propositional resizing from $\mathcal{U}_{i+1}$ to $\mathcal{U}_i$ | @sec:ntyp-logic |
