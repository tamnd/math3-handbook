---
title: "The calculus of inductive constructions"
---

Chapter 7 ended with the calculus of constructions, and Chapter 8 added inductive types to Lean one declaration at a time. This chapter puts the two together into one system of rules, the theory that the kernels of Coq and Lean check. @fig:cic-opening shows each rule with the chapter where it first came up.

::: figure fig:cic-opening {fig=f7-cic-opening width=1.0}
The rules of the calculus of inductive constructions. The rules for variables, λ and application come from the simply typed calculus of Chapter 2, and the rule for Π and the conversion rule from Chapter 7. The sorts with their levels come from F4, and the rules for inductive types and their recursors from Chapter 8. The constants and the δ-steps are new in this chapter.
:::

The chapter states the rules, lists the conditions that the kernel checks on a declaration, compares recursors with the guarded fixpoints of Coq, and states the metatheory. The Go package `examples/F7/cic` is a small kernel that checks terms and prints each judgement and each step of conversion, and Lean 4.36.0 checks the same examples. The last section shows what the rules leave open in Lean.

## Goals

After this chapter you can:

- state the typing rules of the calculus, with its sorts, constants and the conversion rule;
- check the conditions on an inductive declaration, and reduce a mutual or nested type to a plain one;
- compare a recursor with a guarded fixpoint;
- state subject reduction, confluence, normalization and decidability, and say what each one needs;
- follow the trace of a kernel through β, δ, ι and η;
- say where definitional equality in Lean stops being transitive.

## Prerequisites

From Chapter 7 you need pure type systems (@def:dept-pts), conversion (@def:dept-conversion) and the calculus of constructions with its normalization (@thm:dept-coc-sn). From Chapter 8 you need inductive declarations (@def:indt-declaration), strict positivity (@def:indt-positive), recursors and ι-rules (@def:indt-recursor), and the compilation of recursive definitions (@prop:indt-compile). From F4 you need the universes of Lean (@sec:typ-universes).
