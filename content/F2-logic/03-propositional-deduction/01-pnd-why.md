---
title: Why a proof system
---

A truth table decides whether a formula is a tautology, and Chapter 2 made the decision faster in many cases. So why do we want proofs at all? This section gives three reasons, and then it states what a proof system must provide.

## Three limits of the table

The first limit is size. A formula in $n$ variables has a table with $2^n$ rows (@alg:plf-truth-table). Let $\varphi$ be any formula in 40 variables. The table of $\varphi \to \varphi$ has $2^{40}$ rows, about $10^{12}$, but the reason why it is a tautology fits in one line: if $\varphi$ is true, then $\varphi$ is true. A proof can use the form of the formula, and the table cannot.

The second limit is the quantifiers. Chapter 5 adds formulas such as $\forall x\, (P(x) \to P(x))$, whose variable $x$ ranges over a set that can be infinite. Such a formula has no finite table. But the argument "take any $x$; if $P(x)$, then $P(x)$" is still a short proof. Methods that only compute do not reach first-order logic, and methods that prove do. Chapter 6 extends the rules of this chapter to the quantifiers.

The third limit is trust. A table answers "tautology" or "not a tautology", and it gives no reason that a reader can follow. A proof is a chain of steps, and each step can be checked on its own. F1 defined a proof as a sequence of statements in which each statement is an assumption, a known fact, or follows from earlier statements by a rule of logic (@def:proof). That definition leaves open what "a rule of logic" is. A reader of F1 accepted modus ponens, proof by cases and proof by contradiction because they agree with the truth tables of F1, Chapter 1. This chapter makes the list of rules explicit and finite.

## What a proof system provides

A proof system for propositional logic fixes a set of objects, the proofs, and says for each proof which formula it proves and from which assumptions. We ask four things of it.

1. Each proof is a finite object, built from formulas by a fixed list of rules.
2. Whether an object is a proof of $\varphi$ from given assumptions can be checked by an algorithm, in a time that grows slowly with the size of the object.
3. The system is sound: each formula that it proves from $\Gamma$ is a semantic consequence of $\Gamma$ (@def:plf-consequence).
4. The system is complete: each semantic consequence of $\Gamma$ has a proof from $\Gamma$.

Natural deduction, which @sec:pnd-trees defines, has all four. @sec:pnd-checking gives the algorithm for property 2, and Chapter 4 proves properties 3 and 4. Property 2 is what a proof assistant such as Lean needs: F4 states theorems of mathematics in Lean, and Lean checks each proof by a program of this kind.

Properties 1 and 2 say nothing about how to find a proof. A derivation of a tautology can be much shorter than its table, as for $\varphi \to \varphi$ above. But no method is known that finds a short proof for each tautology, and the questions of Chapter 2 about SAT come back here in a new form. This book does not treat them further.

## Two languages

A derivation is a mathematical object, a tree of formulas, and we prove theorems about derivations. So there are two languages at work, as in @fig:plf-object-meta. The formulas of the derivation are in the object language. The claims about derivations, such as "this tree is a derivation of $\varphi$ from $\Gamma$" or "each derivation has finitely many assumptions", are in the metalanguage, which is the English and the mathematics of F1. The symbol $\vdash$ of @sec:pnd-trees belongs to the metalanguage, like $\models$ of Chapter 1. The connective $\to$ belongs to the object language. A large part of this chapter relates the two: the rule ${\to}\mathrm{I}$ of @sec:pnd-and-implies turns a derivation of $\psi$ from $\varphi$, a fact of the metalanguage, into a derivation of the formula $\varphi \to \psi$.

::: check chk:pnd-why
1. How many rows has the table of $(p_1 \wedge \dots \wedge p_{30}) \to p_1$? Give a one-line reason why it is a tautology.
2. Which of these are in the object language: $p \to q$, "$p \to q$ is a tautology", $\{p\} \models q$?
3. A system proves every formula. Which of the four properties fail?
:::
