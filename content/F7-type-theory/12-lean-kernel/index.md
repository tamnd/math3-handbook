---
title: "The kernel of Lean and its three axioms"
---

F4 trusted Lean through a small kernel and three axioms, and Chapter 9 built a kernel for the calculus of inductive constructions. This chapter reads the kernel of Lean 4 itself: its expressions, its check of definitional equality and its quotients. It then reads the three axioms, proves Diaconescu's theorem and the meaning of `#print axioms`, and lists what a proof checked by Lean still asks us to trust. @fig:lkern-opening shows the path of a declaration through Lean.

::: figure fig:lkern-opening {fig=f7-lkern-opening width=1.0}
The path of a declaration from the source text to the environment. The parser and the elaborator, with the tactics and the type classes, build a declaration with no metavariables, and the kernel, shaded, checks it. The independent checkers check its export again. Only the shaded part must be trusted.
:::

The Go package `examples/F7/lkern` reads the export format of Lean 4, computes `#print axioms`, and checks a fragment of an export with the kernel of Chapter 9. Each claim about Lean in this chapter was checked with Lean 4.36.0, and the claims about Mathlib with the version that math3-lean uses.

## Goals

After this chapter you can:

- name the constructors of a kernel expression and the kinds of constants of Lean;
- follow the definitional equality check of Lean, with lazy unfolding by height;
- state η for structures and proof irrelevance as rules of the kernel, and say what literals stand for;
- give the four constants of quotients, and trace function extensionality in the kernel;
- prove Diaconescu's theorem, and read `Classical.em` line by line;
- say what `#print axioms` computes, and prove that its list of axioms is enough;
- read the export format, and say what a proof checked by Lean still asks us to trust.

## Prerequisites

From F4 you need the kernel and the elaborator (@def:tac-proof-kernel, @def:tac-elaboration), the standard axioms (@def:tac-standard-axioms), and quotients with function extensionality (@def:sfq-quotient-type, @prop:sfq-funext-from-quot). From Chapter 1 you need de Bruijn indices (@def:ulc-de-bruijn), and from Chapter 8 recursors (@def:indt-recursor). From Chapter 9 you need the global environment (@def:cic-environment) and the kernel with its weak head normal form and conversion (@alg:cic-kernel, @alg:cic-whnf, @alg:cic-defeq). From Chapter 10 you need proof irrelevance (@prop:univ-irrelevance), and from Chapter 11 the reason that Lean has unique identity proofs (@prop:idty-lean-uip).
