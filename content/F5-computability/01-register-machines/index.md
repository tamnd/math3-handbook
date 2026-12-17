---
title: "What an algorithm is: register machines"
---

Euclid's method finds the greatest common divisor of any two numbers, and the truth tables of F2 decide whether any formula of propositional logic is a tautology. In 1928 Hilbert asked for a method of the same kind for all of first-order logic: a method that takes a formula and decides, in finitely many steps, whether it is valid. Church and Turing answered in 1936 that there is none. But "there is no method" is a statement about all methods, and to prove it one needs an exact definition of a method. What should that definition be? @fig:rgm-opening shows the answer of this chapter at work: a machine with a few registers that hold numbers, and a program of seven instructions that adds the numbers $3$ and $2$.

::: figure fig:rgm-opening {fig=f5-rgm-opening width=1.0}
The program Add of @prop:rgm-add, and its run on the input $3, 2$. Each row is a configuration: the step $t$, the number $\ell$ of the next instruction and the registers $R_0$, $R_1$, $R_2$. A shaded cell is a register that the last step changed. After $17$ steps the machine reaches the instruction halt, with $5 = 3 + 2$ in $R_0$.
:::

This chapter builds the first model of computation of the volume, the register machine. A program is a numbered list of three kinds of instructions: add $1$ to a register, subtract $1$ from a register or jump if it holds $0$, and halt. A program computes a partial function, a function that may be undefined where the program runs for ever. With macros for copying and for calling other programs, the machine computes the sums, products, quotients and remainders of school. With codes for pairs, finite sequences and strings, numbers are all the data it needs. A set is decidable when a program computes its indicator function. The last section counts: there are countably many programs and uncountably many functions, so most functions are not computable, and a diagonal argument names one. The Go package `examples/F5/regm` runs every program of the chapter and prints its traces, so that each number in the text can be checked on your own.

## Goals

After this chapter you can:

- explain what an exact definition of an algorithm must give, and why it is needed to prove that a problem has no algorithm;
- run a register program by hand, write its configurations as a trace, and say when a run halts or repeats;
- say when a program computes a partial function, and write programs for addition, multiplication, truncated subtraction and division with remainder, with their numbers of steps;
- use the macros goto, clear, copy and call, and expand them into plain instructions;
- code pairs, finite sequences and strings by numbers, and compute the codes and their parts with programs;
- prove that the decidable sets are closed under complement, union and intersection;
- number the programs, and prove by counting and by a diagonal argument that some functions are not computable.

## Prerequisites

From F1 you need functions, sequences and induction, the countable sets and the pairing $\pi(m, n) = T(m + n) + n$ (@prop:card-pairing), the finite sequences of a countable set (@prop:card-finite-sequences) and Cantor's diagonal argument (@thm:cantor-diagonal). From F2 you need the truth tables of propositional logic (@alg:plf-truth-table), the Gödel numbers of strings (@def:inc-godel-number), and the informal words "decidable" and "listable" of the end of Chapter 11, with Church's theorem (@cor:inc-church). Nothing else from F2 is used in this chapter.
