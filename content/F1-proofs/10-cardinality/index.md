---
title: Cardinality
---

A hotel has one room for each natural number $1, 2, 3, \dots$, and each room has a guest. A new guest arrives. The hotel has no free room, but the manager asks the guest in room $n$ to move to room $n + 1$, for each $n$ at the same time. After the move, room 1 is free, each old guest has a room, and no two guests share a room. Then a bus arrives with one new guest for each natural number. The manager moves the guest in room $n$ to room $2n$, and gives the odd rooms to the passengers of the bus. @fig:hilbert-hotel shows both moves. In a hotel with finitely many rooms, both moves are impossible.

::: figure fig:hilbert-hotel {fig=f1-hilbert-hotel width=1.0}
Hilbert's hotel. (a) One new guest: the guest in room $n$ moves to room $n + 1$, and room 1 becomes free. (b) Infinitely many new guests: the guest in room $n$ moves to room $2n$, and the odd rooms become free for the passengers of the bus.
:::

The story is due to David Hilbert, and it shows that infinite sets do not behave like finite ones. A part of an infinite set can be as large as the whole set. To make "as large as" precise, this chapter uses the bijections of Chapter 5: two sets have the same size when there is a bijection between them. With this one definition we can compare infinite sets. The set of rational numbers has the same size as the set of natural numbers, although the rationals lie dense on the line. The set of sequences of 0s and 1s is larger, and so is the set of real numbers. And for each set there is a larger set, its power set, so there is no largest infinity. The proofs are short, and two of them, the diagonal argument and the proof of Cantor's theorem, are among the most famous proofs of mathematics. The last section shows how Lean states these results and proves Cantor's theorem.

## Goals

After this chapter you can:

- prove that two sets have the same size by finding a bijection, and prove that the relation "same size" is an equivalence relation;
- explain why the number of elements of a finite set is well defined, and use the pigeonhole principle;
- prove that a set is countable by listing its elements, by an injection into $\mathbb{N}$ or by a surjection from $\mathbb{N}$;
- prove that $\mathbb{N} \times \mathbb{N}$, $\mathbb{Z}$ and $\mathbb{Q}$ are countable, and compute the Cantor pairing and its inverse;
- prove that unions and products of countable sets are countable, and say where the axiom of choice enters;
- prove with the diagonal argument that a set is uncountable;
- prove Cantor's theorem on the power set and the Schröder-Bernstein theorem, and use them to compare sets;
- state the continuum hypothesis and say what is known about it;
- read short Lean proofs about bijections, countable sets and Cantor's theorem.

## Prerequisites

You need the functions of Chapter 5: injective, surjective and bijective functions (@def:injective, @def:surjective, @def:bijective), composites (@prop:comp-injective, @prop:comp-surjective) and inverse functions (@thm:bijective-iff-inverse). From Chapter 4 you need subsets, Cartesian products, power sets and indexed unions, and Russell's paradox (@thm:russell). From Chapter 6 you need equivalence relations (@def:equivalence-relation). From Chapter 7 you need proofs by induction (@thm:induction), definitions by recursion and the well-ordering principle (@thm:well-ordering), and @sec:unions-products uses the factorization into primes of Chapter 9 (@thm:fundamental-theorem-arithmetic). The examples with real numbers and intervals use only school algebra.
