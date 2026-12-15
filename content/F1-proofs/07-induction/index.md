---
title: Induction and recursion
---

Stand nine dominoes in a row, close enough that each one, when it falls, knocks over the next. Push the first one. You do not need to watch the whole row to know what happens: the first domino falls because you push it, and each domino that falls brings down the one after it. So every domino falls. @fig:dominoes shows the row at the moment when the third domino starts to fall.

::: figure fig:dominoes {fig=f1-dominoes width=0.8}
A row of dominoes. The push brings down domino 0, and each falling domino brings down the next one. Domino $n$ stands for a statement $P(n)$: the push is the proof of $P(0)$, and the rule "if domino $k$ falls, then domino $k + 1$ falls" is the proof that $P(k)$ implies $P(k + 1)$.
:::

This chapter turns the dominoes into a method of proof. A statement about each natural number $n$, such as "$1 + 2 + \dots + n = n(n + 1)/2$", is an infinite list of statements, one for each $n$. You cannot check them one by one. Induction proves all of them with two finite pieces of work: a proof of the first statement, and a proof that each statement gives the next one. The same idea also defines things. A recursive definition gives a first value and a rule that computes each value from the ones before, as $0! = 1$ and $(n + 1)! = (n + 1) \cdot n!$. Induction and recursion go together: we define by recursion, and we prove facts about what we defined by induction. The last section shows how Lean does both, and why its proofs by induction have exactly two goals.

## Goals

After this chapter you can:

- write a proof by induction with a clear base case, induction hypothesis and inductive step, and find the flaw in a wrong one;
- prove formulas for sums, inequalities and divisibility facts by induction;
- decide when a proof needs strong induction or the least element of a set, and write such proofs;
- define sequences by recursion and compute with sum and product notation, factorials and Fibonacci numbers;
- compute binomial coefficients with Pascal's rule and expand $(a + b)^n$ with the binomial theorem;
- read a short Lean proof by induction and name its two goals.

## Prerequisites

You need the logic of Chapters 1 to 3: implications (@def:implication), "for all" and "there exists", direct proofs and proofs by contradiction. From Chapter 4 you need sets and subsets (@def:subset), and from Chapter 5 functions (@def:function) and sequences (@def:sequence). From school you need the algebra of powers and fractions, and the meaning of "$a$ divides $b$": $b = ak$ for an integer $k$. Chapter 8 makes divisibility precise.
