---
title: Summary
---

- One type of all types makes a type theory inconsistent, so Lean builds a tower of universes, with `Prop : Type`, `Type : Type 1` and so on (@sec:univ-why, @fig:univ-opening).
- Cumulative universes put each type of a universe into the next one (@def:univ-cumulative, @fig:univ-cumulative). Lean lifts types with `ULift` and `PLift` in place of this rule (@prop:univ-ulift).
- A Π-type lives in the $\mathrm{imax}$ of the levels of its parts, so a Π-type into `Prop` is a proposition (@def:univ-level, @def:univ-imax, @fig:univ-imax, @prop:univ-imax-prop).
- The relation $l \le m$ between levels is decided by a split into $2^n$ cases (@alg:univ-levels, @thm:univ-level-decidable, @fig:univ-constraints). A declaration with level variables has an instance at each level (@prop:univ-polymorphism).
- `Prop` is impredicative (@prop:univ-prop-impredicative, @fig:univ-prop), which brings back the encodings of System F. The cost is that `Or` and most other propositions have no large elimination (@thm:univ-no-large-or).
- With `Type : Type`, Hurkens's term proves $\bot$ (@thm:univ-hurkens, @fig:univ-hurkens). Every system with $s : s$ and $(s, s)$ is inconsistent, and the term has no normal form (@thm:univ-girard, @alg:univ-hurkens, @fig:univ-loop).
- Any two proofs of a proposition are definitionally equal in Lean (@prop:univ-irrelevance). Only a proposition with no constructor, or with one constructor whose arguments are proofs or indices, eliminates into every sort (@def:univ-subsingleton-elim, @thm:univ-subsingleton, @alg:univ-subsingleton, @fig:univ-elimination). So `∃` hides its witness (@prop:univ-exists-truncated).
- In the set model, `Prop` is the set of two truth values and `Type u` is a stage $V_\kappa$ at an inaccessible cardinal (@fig:univ-sizes).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $*$, $\square$, $\triangle$ | the sorts of the system $\lambda U^-$ of Hurkens | @sec:univ-girard-paradox |
| $\mathrm{El}$ | the decoding of a universe à la Tarski | @sec:univ-hierarchy |
| $\mathrm{imax}\,l\,m$ | the level that is 0 if $m$ is 0, and the maximum of $l$ and $m$ otherwise | @sec:univ-levels |
| $[\![l]\!]_\rho$ | the value of a level expression at a valuation $\rho$ | @sec:univ-levels |
| $l \le m$, $l \equiv m$ | inequality and equivalence of levels for every valuation | @sec:univ-levels |
| $\bot$, $\neg A$ | $\Pi q{:}*.\,q$ and $A \to \bot$ | @sec:univ-girard-paradox |
| $\mathcal{P}X$ | the predicates $X \to *$ on $X$ | @sec:univ-girard-paradox |
