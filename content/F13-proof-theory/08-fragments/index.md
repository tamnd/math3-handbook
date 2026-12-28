---
title: Fragments of arithmetic
---

Ask a friend what induction is, and you will soon hear about dominoes. The first one falls, each one knocks over the next one, so all of them fall. The picture is good, but it hides one thing: each domino carries a statement, and the picture does not say what is written on it.

Sometimes the statement is a small calculation, such as $0 + 7 = 7$. You can check it in a second. Sometimes it says that some number exists, such as a number $y$ with $y = 2^{70}$. To check this you need a search. And sometimes it speaks about infinitely many numbers at the same time. Then no finite check is enough. Peano arithmetic allows all these statements on its dominoes. In this chapter we ask what is left when only the simpler ones are allowed.

@fig:frag-opening shows four theorems with the statement that a proof by induction puts on the domino with the number $x$ or $y$. The quantifiers are marked, because they are what we count.

::: figure fig:frag-opening {fig=f13-frag-opening width=1.0}
Four theorems and their induction formulas. The marked signs are the quantifiers. From the top to the bottom there are none, two with bounds, one without a bound, and "for all" before "there is". In the second row $y$ is not 0.
:::

The answer is a ladder of theories. On the step with the number $n$, induction is allowed for formulas with $n$ alternating quantifiers. The ladder has a precise shape. @sec:frag-principles sets up the steps and compares three principles: induction, the least number principle and collection. @sec:frag-isigma-one shows that the first step already contains all of primitive recursive arithmetic. @sec:frag-free-cut finds a normal form for proofs in which induction is a rule, and @sec:frag-parsons reads programs from it. So the first step proves exactly the primitive recursive functions total.

Then we climb. In @sec:frag-consistency each step proves that the step below is consistent, and in @sec:frag-functions we compute how fast the functions of each step can grow. @sec:frag-outlook asks what the ladder means for Hilbert's program, and @sec:frag-computing has the programs.

## Goals

After this chapter you can:

- find the class of a formula in the arithmetical hierarchy, and say what a bounded quantifier costs;
- turn an induction into a use of the least number principle and back, without a formula of a higher class;
- define a function by recursion in a theory that has only $+$ and $\cdot$;
- say which cuts one can remove when induction is a rule, and which ones have to stay;
- read a primitive recursive function from a proof with $\Sigma_1$ induction;
- prove that each fragment proves the consistency of the fragment below, and that $\mathsf{PA}$ has no finite list of axioms;
- find the first fragment that proves a given fast-growing function total.

## Prerequisites

From F2 you need Peano arithmetic and bounded formulas (@def:pa-peano-arithmetic, @def:pa-delta-zero), the $\beta$ function (@thm:inc-beta) and the second incompleteness theorem. From F5 you need primitive recursive functions and the function of Ackermann (@def:prec-ackermann). From this volume you need $\mathsf{PRA}$ and what it knows about proofs (@def:hilp-pra, @def:hilp-contains-pra), and the sequent calculus with cut elimination (@def:focl-calculus, @thm:focl-cut-elimination). Section 8.5 also uses the definition of a provably total function (@def:ptot-provably-total). Only @sec:frag-functions needs the infinite calculus of Chapter 4 and the bounds of Chapter 5.

If you want the theorem of Parsons, Mints and Takeuti as soon as possible, read Sections 8.1 to 8.5. You can skip the proof of @thm:frag-pra-in-isigma at first reading.
