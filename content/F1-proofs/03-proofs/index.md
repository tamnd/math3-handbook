---
title: Proofs
---

Add two odd numbers: $1 + 3 = 4$, $3 + 5 = 8$, $7 + 5 = 12$, $9 + 11 = 20$. Each time the sum is even. A computer can check a million pairs in a second, and it finds the same thing. Does that show that the sum of two odd numbers is always even? It does not. There are infinitely many pairs, and a million checks leave all the others open. @sec:counterexamples shows a formula that gives a prime for each of the first forty numbers and then fails.

Now draw each number as dots in pairs, as in @fig:pf-even-odd. An even number is a row of pairs. An odd number is a row of pairs with one dot left over. Put two odd numbers together, and the two spare dots make one more pair. So the sum is a row of pairs, with no dot left over: it is even.

::: figure fig:pf-even-odd {fig=f1-even-odd-dots width=0.9}
Even and odd numbers as dots in pairs. (a) An even number is pairs of dots, and an odd number has one dot left over. (b) The sum of two odd numbers: the two spare dots make a pair, so the sum is even.
:::

The picture does not use the numbers 7 and 5. It works the same for any two odd numbers, so it covers all the infinitely many cases at once. This is what a proof does. A proof is a chain of reasons that shows a statement for every case that the statement speaks about, and not only for the cases that you have checked.

This chapter teaches you to write such chains. It starts with what a proof is and what it may use. Then it shows four shapes of proof: the direct proof, the proof by contrapositive, the proof by contradiction and the proof by cases. With them you prove that no fraction has the square 2, a fact that surprised the Greeks. Then you learn how to show that a statement is false, with one counterexample. At the end you see the same proofs in Lean, where each step of a proof is a command.

## Goals

After this chapter you can:

- say what a proof may use: definitions, axioms and theorems that are proved before;
- write a direct proof with even and odd integers, from the definitions;
- prove a statement by its contrapositive, and say when this shape helps;
- prove by contradiction that $\sqrt2$ is irrational;
- split a proof into cases, and check that the cases cover all the possibilities;
- disprove a statement with a counterexample;
- read short Lean proofs with `intro`, `exact`, `apply`, `rcases` and `by_contra`, and change one line of them.

## Prerequisites

You need Chapters 1 and 2: the connectives, the contrapositive, the quantifiers and their negation. From school you need the integers $\mathbb{Z}$, the fractions, the rules of algebra and the theorem of Pythagoras. You also need division with remainder: for each integer $n$ there are integers $q$ and $r$ with $n = 2q + r$ and $r$ equal to 0 or 1. Chapter 8 proves this.
