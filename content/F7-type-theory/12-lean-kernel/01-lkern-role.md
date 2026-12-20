---
title: "What the kernel is for"
---

F4 put the trust of Lean in one place, the [[proof-kernel|kernel]] (@def:tac-proof-kernel), and in three axioms (@def:tac-standard-axioms).

## The de Bruijn criterion

A proof assistant meets the [[de-bruijn-criterion|de Bruijn criterion]] when a small program, independent of the rest of the system, checks each proof that the system accepts (@rem:tac-de-bruijn). Automath met it first [@debruijn1970]. Lean meets it with its kernel. The tactics, the elaborator and the automation build a term, and the kernel checks the term. So a bug in a tactic can make a proof fail, but it cannot make a false statement a theorem.

The criterion is a statement about sizes. At the tag `v4.36.0` of Lean, the directory `src/kernel` holds 7,556 lines of C++. The Lean sources of the same release, in the libraries `Init`, `Std` and `Lean`, hold about 700,000 lines. So the kernel is about one percent of the code, and it is the only part that a proof must pass.

## What the elaborator may do

The interface between the two parts is a value of the type `Lean.Declaration`, with seven constructors: `axiomDecl`, `defnDecl`, `thmDecl`, `opaqueDecl`, `quotDecl`, `mutualDefnDecl` and `inductDecl`. The function `addDecl` of the elaborator hands a declaration to the kernel. The kernel checks it and returns a new environment, or an error that names the rule that failed (@fig:lkern-opening).

Before this point, the elaborator may do anything to find a term: solve metavariables by unification, search for instances, run tactics and `simp`, and run compiled code. None of this needs to be right, since the kernel rejects a term that does not have the stated type.

The elaborator may not put a declaration into the environment without the kernel. Two paths break this rule. The option `debug.skipKernelTC` turns the check off, and its description in Lean warns that this "may compromise soundness". A metaprogram can also call the functions of the environment that skip the kernel. The tactic `native_decide` keeps the rule but moves the trust: the elaborator runs compiled code, and the kernel accepts its answer as a new axiom (@sec:lkern-trust).

## What the kernel knows

The kernel has no notation, no implicit arguments, no type classes, no coercions and no tactics. It knows the expressions and the environment of @sec:lkern-expressions and the rules for inductive types of Chapter 9. It also knows the four constants of quotients (@sec:lkern-quotients) and a few accelerations for numbers and strings (@sec:lkern-checking). It does not know which axioms are standard: `propext`, `Quot.sound` and `Classical.choice` are ordinary axioms declared in `Init`.

So the kernel answers one question: is each declaration well typed in the environment before it? Whether the statement means what you think, and which axioms it uses, are other questions. The command `#print axioms` answers the second (@sec:lkern-print-axioms).

::: check chk:lkern-role
1. A tactic of Mathlib has a bug and returns a term of the wrong type. Which part of @fig:lkern-opening finds the error?
2. Why does the size of the kernel matter more than the size of the elaborator?
:::
