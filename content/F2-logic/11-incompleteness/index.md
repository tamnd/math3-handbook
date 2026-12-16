---
title: A statement of the incompleteness theorems, with the road to F5
---

Chapter 10 showed that $\mathsf{PA}$ proves the laws of arithmetic, and it stated two true sentences that $\mathsf{PA}$ does not prove. This chapter explains why no listable set of axioms proves all the true sentences of arithmetic. The method has three steps. Formulas and derivations become numbers. Statements about formulas and derivations then become statements about numbers, which formulas of $\mathcal{L}_A$ can express. Last, a formula can be made to speak about its own number, and the sentence that says "I am not provable" cannot be decided.

::: figure fig:inc-opening {fig=f2-inc-opening width=0.95}
Coding by numbers. A formula is a string of symbols. Each symbol has a code, and the formula gets the number $2^{a_1 + 1} 3^{a_2 + 1} 5^{a_3 + 1} \cdots$ built from the codes $a_1, a_2, a_3, \dots$ of its symbols. A derivation is a tree of formulas, and it gets a number built in the same way from the numbers of its formulas: a code of codes.
:::

@fig:inc-opening shows the coding. @sec:inc-numbering gives each formula and each derivation a number, and shows that a program checks derivations through their numbers. @sec:inc-beta shows that a formula with $+$ and $\cdot$ can speak about finite sequences of numbers. @sec:inc-representable defines when a formula represents a function in $\mathsf{Q}$, and states that each computable function is represented. @sec:inc-diagonal proves the diagonal lemma, which gives sentences that speak about themselves. @sec:inc-tarski proves that truth in $\mathfrak{N}$ is not definable in $\mathfrak{N}$. @sec:inc-statements proves the two incompleteness theorems from two stated results. @sec:inc-road lists what the theorems do not say, proves that provability is not decidable, and lists what the volume F5 Computability proves.

Some results of this chapter are stated without proof, because their proofs need an exact definition of a program. Each such result is marked "stated". The proofs that use them are complete once they are proved.

## Goals

After this chapter you can:

- compute the Gödel number of a short formula, and decode a number into a formula;
- use Gödel's $\beta$ function to code a finite sequence by two numbers;
- say what it means for a function or a set to be representable in $\mathsf{Q}$;
- prove the diagonal lemma from the representability of substitution;
- prove Tarski's theorem that truth in $\mathfrak{N}$ is not definable;
- prove the first incompleteness theorem from the representability theorem, and state Rosser's form and the second theorem;
- say what the incompleteness theorems do not claim.

## Prerequisites

You need Chapter 10: the axioms of $\mathsf{Q}$ (@def:pa-robinson), numerals (@def:pa-numeral), @prop:pa-numerals and the fact after @prop:pa-delta-zero-absolute that $\mathsf{Q}$ proves each true $\Sigma_1$ sentence. From Chapter 5 you need the official strings of formulas (@def:fol-formula) and unique readability (@prop:fol-formula-readability). From Chapter 6 you need derivations (@def:fnd-derivable) and the checker (@alg:fnd-eigenvariable), and from Chapter 7 the completeness theorem (@thm:henk-completeness). From F1 you need prime factorization (@thm:fundamental-theorem-arithmetic), the Chinese remainder theorem (@thm:chinese-remainder) and the diagonal argument (@thm:cantor-diagonal).
