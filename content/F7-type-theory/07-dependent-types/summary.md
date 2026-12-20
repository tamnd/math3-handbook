---
title: Summary
---

- A Π-type $\Pi x{:}A.B$ is the type of functions whose result type names the argument (@def:dept-pi). The arrow and $\forall$ are cases of it (@prop:dept-arrow, @prop:dept-forall-rules).
- A Σ-type $\Sigma x{:}A.B$ holds pairs whose second type depends on the first part (@def:dept-sigma). `Exists` eliminates only into propositions, so it has no first projection (@prop:dept-exists).
- A pure type system (@def:dept-pts) has subject reduction (@thm:dept-subject-reduction). The λ-cube has eight of them (@thm:dept-cube), and System F is $\lambda 2$ (@prop:dept-system-f).
- The calculus of constructions $\lambda C$ has all four rules (@def:dept-coc), encodes higher-order logic, and is strongly normalizing (@thm:dept-coc-sn).
- Conversion compares normal forms (@thm:dept-decidable), computed by normalization by evaluation (@prop:dept-nbe). Bidirectional checking uses it only at the change of mode (@thm:dept-bidirectional).
- In Lean the elaborator fills in implicit arguments, and the kernel checks the full term (@fig:dept-elaboration).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Pi x{:}A.B$ | the Π-type of the functions that send each $a : A$ to a term of $B[x := a]$ | @sec:dept-pi |
| $\Sigma x{:}A.B$ | the Σ-type of the pairs of $a : A$ and $b : B[x := a]$ | @sec:dept-sigma |
| $\mathrm{fst}$ | the first projection of a pair | @sec:dept-sigma |
| $\mathrm{snd}$ | the second projection of a pair | @sec:dept-sigma |
| $*$ | the sort of the types in a pure type system | @sec:dept-cube |
| $\square$ | the sort of the kinds in a pure type system | @sec:dept-cube |
| $(s_1, s_2, s_3)$ | a rule of a pure type system | @sec:dept-cube |
| $\lambda C$ | the calculus of constructions, the corner of the λ-cube with all four rules | @sec:dept-coc |
| $A \equiv B$ | conversion | @sec:dept-checking |
| $\Gamma \vdash t \Rightarrow A$ | $t$ infers the type $A$ | @sec:dept-checking |
| $\Gamma \vdash t \Leftarrow A$ | $t$ checks against the type $A$ | @sec:dept-checking |
| $(c : A)$ | an annotation | @sec:dept-checking |
