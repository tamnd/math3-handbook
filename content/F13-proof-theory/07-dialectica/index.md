---
title: The Dialectica interpretation and realizability
---

A teacher proves in class that some number with a certain property exists. A student raises a hand: "Which number?" Sometimes the teacher can point to a line of the proof. Sometimes the proof is by contradiction, and there is no such line. Does the proof then say nothing about the number?

It says a lot. In the years from 1941 to 1978 logicians found several ways to read a proof as a program. They work for each proof in Peano arithmetic, also for proofs by contradiction. If the theorem says "for all $x$ there is a $y$" and a computer can check the pair, then the proof contains a program that computes $y$ from $x$. This chapter shows how to take it out.

The first example is small. For each function $f$ on the numbers there is a place $i$ with $f(i) \le f(i + 1)$. One proof takes a place where $f$ has its smallest value. Another proof walks from the left until it meets such a place. @fig:dial-opening shows how different the two answers can be. At the end of the chapter a program turns the first proof into the second.

::: figure fig:dial-opening {fig=f13-dial-opening width=0.95}
A function with the values 5, 3, 2, 2 at the start and the value 0 much later. The second proof walks from the left and stops at $i = 2$. The first proof points to the place of the smallest value, which can be as far away as you like.
:::

Sections 7.1 to 7.4 clear away classical logic. @sec:dial-heyting translates $\mathsf{PA}$ into Heyting arithmetic, the arithmetic without proofs by contradiction. @sec:dial-realizability reads each of its proofs as a computer program. @sec:dial-friedman shows that no theorem of the form "for all $x$ there is a $y$" is lost. Sections 7.5 to 7.7 replace programs by terms with types, and they come to the interpretation of Gödel, with one list of terms for the witnesses and one for the counterexamples. Sections 7.8 and 7.9 draw the profit. We find out which functions System T can compute, and we read a bound for sequences from a proof that does not mention any bound.

## Goals

After this chapter you can:

- translate a proof in Peano arithmetic into one in Heyting arithmetic, and say what is lost;
- write down a program that realizes a sentence, and show with programs that $\mathsf{HA}$ does not prove certain sentences;
- remove a proof by contradiction with the translation of Friedman;
- compute $A^D$ for a given formula $A$, and explain the clause for the implication;
- follow a derivation rule by rule and write down its terms;
- prove that System T computes exactly the functions that $\mathsf{PA}$ proves total;
- find a bound for the place at which a bounded monotone sequence is calm for a given time.

## Prerequisites

From F2 you need natural deduction (@def:pnd-intuitionistic, @def:fnd-forall-rules, @def:fnd-exists-rules). From F5 you need the numbers of programs with the s-m-n theorem (@thm:halt-smn) and the halting problem (@thm:halt-halting). From F7 you need the negative translation for propositional logic (@def:cuho-negative, @prop:cuho-double-negation) and System T (@def:indt-system-t, @thm:indt-system-t-sn). From Chapter 1 you need the language of $\mathsf{PRA}$ (@def:hilp-pra, @lem:hilp-indicator). Only @sec:dial-system-t needs Chapter 5 (@def:ptot-provably-total, @lem:ptot-search, @thm:ptot-classification).

If you want the interpretation of Gödel as soon as possible, read Sections 7.1, 7.2, 7.6 and 7.7, and take the first half of @sec:dial-modified for the types.
