---
title: The pigeonhole principle
---

Put five letters into four mailboxes. However you do it, some mailbox gets two letters. This is the pigeonhole principle, met in F1 Chapter 10 as the fact that no function from a larger finite set to a smaller one is injective. The statement is easy, but its uses are not. The principle proves that a thing exists without telling us where it is, and the hard part of each proof is to choose the boxes.

::: figure fig:pigeons {fig=d1-pigeons width=0.65}
Five objects sent into four boxes. Whatever the arrows, some box receives at least two objects; here it is box $C$, which receives the objects 3 and 4.
:::

@fig:pigeons shows the smallest interesting case. Section 1 restates the principle and proves it from the sum rule. Section 2 gives the general form: when $m$ objects go into $n$ boxes, some box gets at least $m/n$ of them, rounded up. Section 3 collects classic uses, from sums of integers to points in a square. Section 4 proves Dirichlet's approximation theorem, which says how well fractions with small denominators can approximate a real number. Section 5 proves the Erdős-Szekeres theorem: a long sequence of distinct numbers has a long increasing or a long decreasing subsequence. A card game called patience sorting finds the longest increasing subsequence. Section 6 moves to infinite sets, where the principle becomes a first step of Ramsey theory, the subject of Chapter 14.

## Goals

After this chapter you can:

- prove the pigeonhole principle and its general form with the ceiling $\lceil m/n \rceil$, and show that the bound is sharp;
- choose boxes for a problem: remainders, odd parts, small squares, intervals;
- prove Dirichlet's approximation theorem and find good fractions for a given real number;
- prove the Erdős-Szekeres theorem by pair labels and by patience sorting, and give the examples that show it is sharp;
- find a longest increasing subsequence in time $O(N \log N)$ with patience sorting;
- use the infinite pigeonhole principle to find infinite monotone subsequences.

## Prerequisites

You need the [[pigeonhole-principle|pigeonhole principle]] of F1 Chapter 10 and the [[sum-rule|sum rule]] of Chapter 1. From F1 you need [[injective]] functions, [[finite-set|finite]] and [[infinite-set|infinite sets]], and remainders on division from F1 Chapter 8. Section 4 uses the floor $\lfloor x \rfloor$, the largest integer at most $x$, as in F1 Chapter 5, and [[irrational-number|irrational numbers]]. Section 5 uses [[sequence|sequences]] and their subsequences, which it defines.
