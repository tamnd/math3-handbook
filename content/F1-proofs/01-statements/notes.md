---
title: Notes
---

## History

Logic as a calculation with symbols starts in the nineteenth century. In 1847 Augustus De Morgan published a book on formal logic, which states the rules for the negation of compound terms that now carry his name [@demorgan1847]. In 1854 George Boole wrote logic as an algebra [@boole1854]. His symbols stood for classes of things, with $xy$ for the things in both $x$ and $y$, 1 for everything and 0 for nothing. The laws of @prop:stmt-laws are the laws of his algebra, and the name "Boolean" for true and false values in programming comes from him.

Gottlob Frege gave in 1879 the first formal language that can write all of the statements of mathematics [@frege1879]. It has symbols for "not", "if ... then" and "for all", and rules that say which steps a proof may take. His notation was two-dimensional and hard to print, and nobody uses it now, but his idea of a proof as a list of formulas, each one checked by a rule, is the idea behind Lean.

The truth table as a method came later. Emil Post used tables of truth values in 1921 [@post1921], and he proved that the formulas that are true in every row are exactly the formulas that a certain system of axioms proves. Ludwig Wittgenstein used the same tables in 1922, and he gave the names tautology and contradiction to the two extreme cases [@wittgenstein1922, 4.46]. Henry Sheffer showed in 1913 that one connective is enough to build all the others [@sheffer1913]. @exr:stmt-nand asks you to prove this.

In 1938 Claude Shannon showed, in a paper from his master's thesis, that circuits of switches compute formulas of logic: switches in series give "and", and switches in parallel give "or" [@shannon1938]. This is the idea of @fig:stmt-switches, and it is the reason that each computer chip is a large formula of logic in silicon.

The card puzzle of the opening comes from Peter Wason [@wason1968]. In 1982 Richard Griggs and James Cox found that most people solve the puzzle when the rule is about the drinking age, as in the fourth question of @chk:stmt-tautologies [@griggs1982]. The logic is the same.

## Where it goes

Chapter 2 adds the words "for all" and "there is", which the formulas of this chapter cannot express. Chapter 3 uses the equivalences of @sec:equivalence as methods of proof. The contrapositive becomes the proof by contrapositive, @prop:stmt-iff-two-implications becomes the proof of an "if and only if" in two directions, and the excluded middle becomes the proof by cases. Chapter 4 on sets uses the laws of logic again in the form of laws for unions and intersections, and the Venn diagrams of @fig:stmt-venn-connectives are the pictures for both. A course in logic proves that each tautology can be derived from a short list of axioms by modus ponens. This is the completeness theorem for statements, which Post proved first.

## Other books

[@velleman2019, Chapter 1] treats the same connectives with many exercises on the translation of English sentences. [@hammack2018, Chapter 2] is a free text with a short and clear chapter on logic. [@macbeth2023] teaches proofs with Lean from the first page, and it shows the proofs of this chapter in the style of @sec:lean. Smullyan's puzzle books, starting with [@smullyan1978], train the use of truth tables with knights who always tell the truth and knaves who always lie.
