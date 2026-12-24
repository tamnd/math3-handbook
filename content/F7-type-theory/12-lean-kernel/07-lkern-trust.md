---
title: "What can still go wrong"
---

The de Bruijn criterion moves the trust from all of Lean to the kernel and the three axioms, but it does not remove it.

## Bugs in the kernel

Two bugs found in the kernel of Lean 4 in July 2026 show what a bug of the kernel looks like. Each was fixed within a day of its report, and Lean 4.36.0 has both fixes.

In issue 14484 of the repository of Lean 4, Hulin showed that the kernel did not check the value of an `opaque` declaration for free variables, as it did for definitions and theorems. A metaprogram could first make the kernel record a type for a free variable in its cache, and then add an opaque constant of type `False` whose value was that free variable. The fix, pull request 14498, makes the kernel check opaque values too. It notes that the export format cannot express a free variable, so the independent checkers of @sec:lkern-print-axioms were not affected.

In issue 14576, a proof of `False` with no axioms was found while a claimed proof of the Collatz conjecture in Lean was checked. The kernel accepted a projection whose structure did not match the value it projected, after a nested inductive type with ill-typed parameters had been accepted. The fix, pull request 14577, makes the kernel check the parameters of each nested occurrence, which the translation of nested types (@def:indt-declaration) had dropped. Carneiro reports a third bug, found while he wrote `lean4lean` [@carneiro2024].

## Paths around the kernel

The attribute `implemented_by` tells the compiler to run one function in place of another. The kernel sees the definition, and the compiled code runs the other function, which the kernel never compares with it. This matters for a proof only when it runs compiled code, as `native_decide` does.

::: proposition prop:lkern-native-decide (`native_decide` adds an axiom) {lean="none: the statement is about the axioms that a tactic adds, which a statement in Lean cannot express"}
In Lean 4.36.0, let `c` be a theorem whose statement $p$ has a `Decidable` instance and is proved by `native_decide`. The tactic compiles `decide p`, runs it, and if the result is `true`, adds the axiom `c._native.native_decide.ax_1_1 : decide p = true` and proves $p$ by `of_decide_eq_true` applied to it. So `#print axioms c` lists this axiom.
:::

::: proof
We checked this in Lean 4.36.0. For `theorem nd : (12345 : Nat) * 6789 = 83810205 := by native_decide`, `#print axioms nd` gives `[nd._native.native_decide.ax_1_1]`, the axiom has the type `decide (12345 * 6789 = 83810205) = true`, and the value of `nd` is `of_decide_eq_true` applied to the axiom.
:::

With `implemented_by`, the axiom can be false, and Lean 4.36.0 then accepts a proof of `False` (@exr:lkern-native-decide). Its `#print axioms` shows the new axiom, and `checkaxioms` of math3-lean refuses it (@prop:m3l-axioms-check). The reference manual says that these axioms track the proofs that depend on the whole compiler and not only on the kernel [@leanreference2026].

The axiom `sorryAx : (α : Sort u) → Bool → α` gives an element of each type. The elaborator puts it where a proof is missing, after the word `sorry` or after an error. Lean warns that the declaration uses `sorry`, and `#print axioms` lists `sorryAx`. It is an axiom that proves everything, and a finished proof must not use it.

Some paths leave no axiom: the option `debug.skipKernelTC` of @sec:lkern-role, the function `addDeclWithoutChecking`, which adds a declaration with no check, and a metaprogram that changes the environment in memory. They are the reason for `leanchecker` and the external checkers of @sec:lkern-print-axioms, which check the result again in a new process or from the export.

## The compiler and the machine

The kernel of Lean is C++ code, compiled by a C++ compiler, with the arithmetic of @prop:lkern-nat-literals done by the GMP library. A bug in the compiler, in GMP or in the hardware could make the kernel accept a wrong term. The independent checkers reduce this trust as they reduce the trust in the code: `nanoda` and `con-ron` are written in Rust, so they run through a different compiler. `con-leche` and `lean4lean` are written in Lean, and share the compiler of Lean. @fig:lkern-trust shows the layers.

::: figure fig:lkern-trust {fig=f7-lkern-trust width=1.0}
The layers of trust in a proof checked by Lean, from the hardware at the bottom to the statement at the top. The kernel and the three axioms, shaded, are the part that the de Bruijn criterion asks us to trust; below them are the C++ compiler, GMP, the operating system and the hardware. The independent checkers form a second column beside the kernel, with their own compilers. Both columns implement the type theory of Lean, the layer above them.
:::

## The type theory

Last, the rules may be wrong: a kernel with no bug could still accept a proof of `False` if the type theory proves it. Carneiro set out the type theory of Lean 3 in full and proved the following [@carneiro2019].

::: theorem thm:lkern-carneiro (The type theory of Lean, after Carneiro) {lean="none: the statement needs the set model of Lean and the undecidability of its definitional equality, which are long"}
For the type theory of Lean 3, with the three axioms:

1. Lean is consistent if ZFC with $n$ inaccessible cardinals is consistent for each $n$ (Corollary 6.8);
2. a term has one type up to definitional equality (Theorem 4.1);
3. definitional equality, and so type checking, is undecidable;
4. the check that the kernel runs is a decidable test that implies definitional equality, but the relation it decides is not transitive, and for this relation, reduction does not keep types.
:::

Part 1 is proved with a model in sets, the model of @thm:lkern-quot-sound, in which each universe is a set $V_\kappa$ for an inaccessible cardinal $\kappa$ (@sec:univ-sizes).

The theorem is about Lean 3. Lean 4 added to the kernel η for structures, literals with their arithmetic, and nested inductive types. For Lean 4, `lean4lean` proves parts of the correctness of the kernel in Lean [@carneiro2024], and `con-leche` states a theorem that no environment it accepts proves `False` (@sec:lkern-print-axioms).

::: check chk:lkern-trust
1. Why does `#print axioms` show a proof by `native_decide` but not a proof added with `debug.skipKernelTC`?
2. Which part of @thm:lkern-carneiro says that the kernel can refuse a well-typed term?
:::
