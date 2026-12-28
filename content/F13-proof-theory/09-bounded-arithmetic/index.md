---
title: Bounded arithmetic and polynomial time
---

Take a number with five digits, say 99999, and multiply it by itself with a pencil. This takes some minutes, and the result, 9999800001, has ten digits. Now a friend asks for $2^{99999}$. This number has 30103 digits and fills about ten pages.

A program is in the same position as you. It gets the digits of $x$ and has to write down the digits of an answer. If the answer is much longer than the question, then no cleverness helps: the program cannot be fast, because the writing takes too long.

@fig:barm-opening shows the lengths of four numbers made from one $x$. The first three can be written down. The last one is out of reach for large $x$.

::: figure fig:barm-opening {fig=f13-barm-opening width=0.9}
How many binary digits do four numbers have, if $x$ has the value 99? The bar of $x \cdot x$ is twice as long as the bar of $x$. The bar of $x \mathbin{\#} x$ is as long as the square of the length of $x$, plus one. The bar of $2^x$ is as long as $x$ itself, plus one.
:::

In Chapter 8 a proof with induction became a program. The program was primitive recursive, and such a program can run longer than any computer exists. In this chapter we look for a theory whose proofs give *fast* programs. Fast has a precise meaning in the theory of computation: the number of steps is at most a polynomial in the number of digits of the input.

So we must keep two things small, the numbers and the inductions. An induction from 0 to $x$ has $x$ steps, and this is far too many. An induction that adds one digit in each step has only as many steps as $x$ has digits. S. Buss found that this one change is enough. From a proof with the short induction, of a statement of the right form, one can read a program that runs in polynomial time. And each such program comes from a proof.

This connects proofs with the question of whether P equals NP. The chapter does not answer the question. It shows what one kind of proof would give.

@sec:barm-parikh shows that a theory whose signs make only short numbers cannot prove that $2^x$ exists. @sec:barm-smash adds one sign that gives numbers of the right length, and @sec:barm-cobham describes the fast functions without machines. @sec:barm-formulas and @sec:barm-theories set up the formulas and the theories. @sec:barm-witnessing proves the main theorem, and @sec:barm-complexity compares the theories with P and NP.

## Goals

After this chapter you can:

- estimate how long the value of a term can be, and use this to show that a theory does not prove a function total;
- define a function by recursion on the digits with a bound, and count its steps;
- write a condition with a short witness as a formula with one bounded quantifier, and find the set in NP that it defines;
- turn an ordinary induction into a polynomial induction, and say what this costs;
- read a fast program from a proof with polynomial induction;
- say what is known and what is open about the theories of Buss and the polynomial hierarchy.

## Prerequisites

From F2 you need bounded formulas and the theorem of compactness (@def:pa-delta-zero, @thm:lsk-compactness). From F5 you need the time of a machine and the classes P and NP (@def:pnp-time, @def:pnp-time-class, @def:pnp-np). From Chapter 8 you need the theory $\mathsf{I}\Sigma_0$ (@def:frag-sigma-induction), and for @sec:barm-witnessing also @thm:frag-free-cut and the proof of @lem:frag-witnessing.

If you want the main theorem soon, read Sections 9.3 to 9.7. Their proofs do not use Section 9.2.
