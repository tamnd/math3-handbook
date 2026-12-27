---
title: Gentzen's consistency proof for Peano arithmetic
---

Can Peano arithmetic prove $0 = 1$? Nobody expects it, and a set theorist has a short argument. All axioms are true for the natural numbers, the rules of logic keep truth, and $0 = 1$ is false. The argument is correct. But it uses the truth of sentences with any number of quantifiers, and this is more than $\mathsf{PA}$ itself can speak about. If you doubt $\mathsf{PA}$, the argument does not help you.

G. Gentzen gave another proof in 1936. It works with finite objects and with one principle that is not in $\mathsf{PA}$: a sequence of codes below $\varepsilon_0$ does not go down for ever. The idea is to remove the cuts of Chapter 2 from a proof of $0 = 1$, and to give each stage of this work an ordinal that becomes smaller. @fig:gent-opening shows why the method of Chapter 2 is not enough. The rule of induction stops it.

::: figure fig:gent-opening {fig=f13-gent-opening width=1.0}
A cut below the rule of induction. The left premise $0 + z = z$ comes from the induction, and the right premise uses it for one step. The formula of the cut is a literal, and it is as small as a formula can be. But the cut cannot move up on the left, since the premises of the induction do not contain $0 + z = z$ for the variable $z$.
:::

The way out is a detour through infinite derivations. We replace the variable by all numbers, and one premise by infinitely many. In @sec:gent-omega-rule and @sec:gent-embedding each proof in $\mathsf{PA}$ becomes such a derivation, and in @sec:gent-elimination the cuts go away. The heights are ordinals now, and they stay below $\varepsilon_0$. The heights also tell us what $\mathsf{PA}$ cannot prove (@sec:gent-boundedness), and a construction of Gentzen shows that nothing is lost (@sec:gent-jump). In @sec:gent-names the infinite derivations get finite names, and the detour becomes a program. The result is a consistency proof in the weak theory $\mathsf{PRA}$ with one more principle, the descent principle of @sec:onot-arithmetic for one function.

## Goals

After this chapter you can:

- explain why the cut elimination of Chapter 2 stops at the rule of induction, and how the ω-rule removes the obstacle;
- turn a proof in Peano arithmetic into an infinite derivation, and give its height and its cut rank;
- follow the heights through the elimination of the cuts, and say why they stay below $\varepsilon_0$;
- prove that $\mathsf{PA}$ with a set variable does not prove transfinite induction up to $\varepsilon_0$;
- write a proof of transfinite induction up to a given code below $\varepsilon_0$ in $\mathsf{PA}$;
- compute with finite names of infinite derivations, and follow the ordinals that go down;
- say exactly which theory proves the consistency of $\mathsf{PA}$, and which principle it needs.

## Prerequisites

From Chapter 2 you need the calculus of @sec:focl-calculus and the proof of cut elimination (@thm:focl-cut-elimination). From Chapter 3 you need the codes (@def:onot-code), the natural sum (@prop:onot-natural-sum), the facts that $\mathsf{PRA}$ proves about codes (@prop:onot-arithmetization) and the two ways to say that the order is a well-order (@def:onot-ti-schema and @def:onot-descent). From Chapter 1 you need the theory $\mathsf{PRA}$, the translation into $\mathsf{PA}$ (@def:hilp-contains-pra) and the second incompleteness theorem (@thm:hilp-second). From F2 you need the axioms of $\mathsf{PA}$ (@def:pa-peano-arithmetic). From F3 you need recursion along the ordinals (@thm:tfr-recursion) and the laws of the power $2^\alpha$ (@prop:oar-exp-laws).

If you want only the consistency proof, read Sections 4.1 to 4.5 and then Section 4.8. Section 4.7 does not need Section 4.6 before its last corollary.
