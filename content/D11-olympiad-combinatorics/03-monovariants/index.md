---
title: Monovariants
---

Five integers stand at the corners of a pentagon, and their sum is positive. While one of them, say $y$, is negative, we may add $y$ to its two neighbours and replace $y$ by $-y$. This is Problem 3 of the International Mathematical Olympiad of 1986, and it asks one question: must the process stop? @fig:mono-opening shows a run of four steps that ends with no negative number.

::: figure fig:mono-opening {fig=d11-mono-opening}
The pentagon process of IMO 1986, Problem 3, from $2, -3, 4, -1, 1$. Each step acts at the shaded negative number. Under each pentagon stands the value of a quantity $f$ that falls at every step: 42, 24, 18, 12 and 6.
:::

Trying a few starts proves nothing, since we cannot try them all. The numbers under the pentagons point to a proof. They come from a quantity $f$ that is a whole number, is never negative and falls at every step. A whole number that falls at every step cannot fall for ever, so the process stops. A quantity that changes in one direction only is a monovariant, and this chapter is about monovariants.

An invariant of Chapter 2 tells us where a process cannot go. A monovariant tells us that a process cannot go on for ever, and it can also tell us how long the process takes and where it ends. Section 1 gives the definition and a first example, a table of numbers whose signs we change. Section 2 proves that a whole number that falls must stop, and settles the pentagon. Section 3 uses a weight on the squares of a board, built from the golden ratio, to stop an army of soldiers. Section 4 lets the monovariant be a list of numbers, compared as in a dictionary. Sections 5 and 6 ask how many steps a process takes and where it ends, with two olympiad problems about coins, from 2019 and 2022.

## Goals

After this chapter you can:

- recognise a monovariant, and tell it from an invariant;
- prove that a process stops, with a monovariant whose values are natural numbers;
- build a weight on the positions of a game that no move can raise, as for Conway's soldiers;
- compare lists of numbers in the lexicographic order, and use a list as a monovariant;
- bound the number of steps of a process by the range of a monovariant, and find the average number of steps in the coin problem of IMO 2019;
- find the states in which a process ends, as in the coin problem of IMO 2022.

## Prerequisites

You need the [[well-ordering-principle|well-ordering principle]] and [[proof-by-induction|proof by induction]] from F1 Chapter 7, and [[total-order|total orders]] from F1 Chapter 6. From D1 you need the [[golden-ratio|golden ratio]] of Chapter 6 and, for one exercise, [[integer-partition|partitions of an integer]] from Chapter 7. From Chapter 2 of this book you need the [[state-graph|state graph]] of a process and the [[process-invariant|invariants of a process]], with the invariant test, @prop:ivt-unreachable.
