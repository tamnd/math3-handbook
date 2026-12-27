---
title: Hilbert's program and what remains of it
---

Can mathematics prove that it is free of contradictions? In the 1920s Hilbert thought so. He wanted to write mathematics as strings of signs with exact rules, and then to prove by finite means that the rules never lead to $0 = 1$. A few years later Gödel showed that this cannot work in the way that Hilbert had planned.

This chapter tells both parts of the story with exact definitions and full proofs. It then asks what remains. The answer is a list of questions that one can put to any theory, and proof theory studies these questions. The rest of this book does so for arithmetic.

@fig:hilp-opening shows a system of this kind that is so small that one can understand it completely.

::: figure fig:hilp-opening {fig=f13-hilp-opening width=1.0}
The derivation of $SS0 + SS0 = SSSS0$ as a tree. The conclusion stands at the bottom. Over each horizontal line are the equations that a rule uses, and the name of the rule is on the right. The three leaves are the instances of the two rules for sums.
:::

@sec:hilp-opening starts with a calculus of eight rules, in which one can see everything: the derivation of $2 + 2 = 4$ and a proof that $0 = S0$ has none. @sec:hilp-program explains what Hilbert wanted and why it would be enough. @sec:hilp-pra gives a precise version of "finite means", the theory $\mathsf{PRA}$. @sec:hilp-arithmetization turns proofs into numbers and shows that $\mathsf{PRA}$ can follow its own computations. @sec:hilp-second proves the second incompleteness theorem for all theories that contain $\mathsf{PRA}$, and it shows how much depends on the formula for "is a proof". @sec:hilp-relative has the good news: $\mathsf{PRA}$ can often prove that one theory is consistent if another one is. @sec:hilp-speedup shows that a stronger theory has much shorter proofs, even for sentences that the weaker theory proves. @sec:hilp-questions lists the questions of the book, and @sec:hilp-computing has a program that checks proofs.

The first two sections need little preparation. The centre of the chapter is @thm:hilp-provable-completeness with its corollary, and Chapters 4 and 8 use both.

## Goals

After this chapter you can:

- say what Hilbert's program asked for, and which part of it Gödel's theorem rules out;
- carry out proofs in $\mathsf{PRA}$ by induction for formulas without quantifiers;
- prove the three derivability conditions in $\mathsf{PRA}$, and derive the second incompleteness theorem from them;
- explain why a consistency statement depends on the formula that says "is a proof";
- turn an interpretation of a theory into a proof of relative consistency in $\mathsf{PRA}$;
- prove that one new axiom can shorten proofs by more than any computable function;
- name the five questions of proof theory and the answers for $\mathsf{PA}$.

## Prerequisites

From F2 you need natural deduction (@def:fnd-derivable), the axioms of $\mathsf{Q}$ and $\mathsf{PA}$ (@def:pa-robinson, @def:pa-peano-arithmetic) and the coding of formulas and derivations (@def:inc-godel-number). You also need the statements of the incompleteness theorems (@thm:inc-first, @thm:inc-second). From F5 you need the primitive recursive functions with their closure properties (@def:prec-primitive-recursive, @thm:prec-closure, @prop:prec-course-of-values). You also need the normal form theorem of Kleene (@thm:murec-normal-form), $\Sigma_1$ formulas (@def:ginc-sigma-one) and the theorem of Löb (@thm:ginc-lob). From F7 it helps to know how theories are compared by strength (@sec:tstr-ways).
