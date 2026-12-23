---
title: Summary
---

- $\operatorname{Def}(A)$ is the set of the subsets of $A$ that a formula defines over $(A, \in)$ with parameters (@def:cstr-def). For finite $A$ these are all subsets. If $A$ is also transitive, no parameter is needed (@prop:cstr-def-finite).
- The definable power set is absolute for transitive models of ZF without the power set axiom (@prop:cstr-def-absolute).
- The stages $L_\alpha$ start with $\emptyset$, take $\operatorname{Def}$ at successors and unions at limits (@def:cstr-l). They are transitive, they satisfy $L_\alpha \cap \mathbf{Ord} = \alpha$, and $|L_\alpha| = |\alpha|$ for infinite $\alpha$, without the axiom of choice (@prop:cstr-levels).
- The subsets of $\omega$ in $L_{\omega + 1}$ are the arithmetical ones. The set of the true sentences of arithmetic appears in $L_{\omega + 2}$ (@prop:cstr-arithmetical).
- Each axiom of ZF is true in $\mathbf{L}$ (@thm:cstr-zf). Separation uses a stage that reflects a formula (@lem:cstr-reflection).
- $\mathbf{L}$ satisfies $\mathbf{V} = \mathbf{L}$, and it is contained in each inner model (@thm:cstr-minimal). So $\mathbf{V} = \mathbf{L}$ and the axiom of choice are consistent relative to ZF (@cor:cstr-v-equals-l).
- A transitive set in which the sentence $\sigma$ is true is a stage $L_\delta$ with a limit ordinal $\delta > \omega$ (@thm:cstr-recognition). The sentence is true in $L_\kappa$ for each regular uncountable $\kappa$ (@prop:cstr-l-kappa).
- $\mathbf{L}[A]$ uses $A$ as a question and satisfies ZFC. $\mathbf{L}(A)$ has $A$ as an element and satisfies ZF (@thm:cstr-l-of-a).
- $\mathbf{HOD}$ consists of the sets that can be named by ordinals, with all sets below them (@def:cstr-od). ZF proves that it is an inner model with the axiom of choice (@thm:cstr-hod).
- The definable subsets of a finite set come from cells of tuples that are cut again and again (@alg:cstr-def). For a transitive set, pairs are enough.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Def}(A)$ | the definable subsets of $A$ | @sec:cstr-definable |
| $L_\alpha$ | the stage $\alpha$ of the constructible hierarchy | @sec:cstr-levels |
| $\mathbf{L}$ | the class of the constructible sets | @sec:cstr-levels |
| $\mathrm{Tr}$ | the Gödel numbers of the true sentences of arithmetic | @sec:cstr-levels |
| $\mathbf{V} = \mathbf{L}$ | the axiom of constructibility | @sec:cstr-minimal |
| $\sigma$ | the sentence that recognizes the stages | @sec:cstr-recognition |
| $\mathbf{L}[A]$ | the smallest inner model $N$ with $A \cap N \in N$; $A$ is a predicate | @sec:cstr-relative |
| $\mathbf{L}(A)$ | the smallest inner model $N$ with $A \in N$ | @sec:cstr-relative |
| $\mathrm{OD}$ | the class of the ordinal definable sets | @sec:cstr-hod |
| $\mathbf{HOD}$ | the class of the hereditarily ordinal definable sets | @sec:cstr-hod |
