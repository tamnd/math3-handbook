---
title: Summary
---

- The kernel of Lean 4 is about one percent of the code of Lean, and each declaration must pass it (@fig:lkern-opening).
- Kernel expressions have twelve constructors, and a declaration may hold no metavariable and no free variable (@def:lkern-expression, @fig:lkern-expr). The environment holds eight kinds of constants, and a definition carries a hint with its height (@def:lkern-environment).
- Weak head normal form takes β-, ζ-, ι-, projection and δ-steps and arithmetic on literals (@def:lkern-whnf). The check of definitional equality has eleven steps (@def:lkern-defeq, @fig:lkern-defeq), among them η for structures and proof irrelevance (@prop:lkern-eta-structure, @prop:lkern-proof-irrelevance), and it unfolds by height (@fig:lkern-lazy).
- Literals of `Nat` and `String` stand for terms of constructors, and the kernel computes on them in binary (@prop:lkern-nat-literals).
- Quotients are four constants with a rule of computation, and `Quot.sound` is an axiom with no rule, sound in the model of sets (@def:lkern-quot, @fig:lkern-quot, @thm:lkern-quot-sound). Function extensionality follows from it (@thm:lkern-funext).
- Choice, `propext` and function extensionality give the excluded middle (@thm:lkern-diaconescu, @fig:lkern-diaconescu), and `Classical.em` is this proof (@prop:lkern-em-classical).
- `#print axioms` prints the axioms reached by chains of uses (@def:lkern-axiom-dependency, @prop:lkern-print-axioms), and they are enough for the declaration (@thm:lkern-axiom-closure, @fig:lkern-axioms). The Go programs read the export (@alg:lkern-export, @fig:lkern-export), compute the same lists (@alg:lkern-axioms) and check a fragment (@alg:lkern-check).
- Still trusted are the code of the kernel, `native_decide` with its axiom (@prop:lkern-native-decide), `sorryAx`, the paths around the kernel, the compiler and the hardware (@fig:lkern-trust), and the type theory (@thm:lkern-carneiro).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{bvar}\,i$ | the bound variable with de Bruijn index $i$ | @sec:lkern-expressions |
| $\mathrm{Sort}\,u$ | the sort of level $u$ | @sec:lkern-expressions |
| $\mathrm{proj}\,S\,i\,t$ | the field number $i$ of $t$, a term of the structure $S$ | @sec:lkern-expressions |
| $\mathrm{regular}\,h$ | the hint of a definition of height $h$ | @sec:lkern-expressions |
| $t \equiv s$ | $t$ and $s$ are definitionally equal | @sec:lkern-checking |
| $\mathrm{Quot}\,r$ | the quotient of a type by the relation $r$ | @sec:lkern-quotients |
| $\mathrm{Quot.mk}\,r\,a$ | the class of $a$ in $\mathrm{Quot}\,r$ | @sec:lkern-quotients |
| $\mathrm{choose}\,h$ | the element that choice gives for $h : \exists x,\ P\,x$ | @sec:lkern-axioms |
| $D(d)$ | the axioms of the declaration $d$ | @sec:lkern-print-axioms |
