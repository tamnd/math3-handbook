---
title: Polynomial time, NP and reductions
---

A computer that makes $10^9$ steps per second runs an algorithm of $n^3$ steps on an input of size $n = 60$ in a fraction of a millisecond. An algorithm of $2^n$ steps needs more than 36 years for the same input, and one of $n!$ steps passes a year already at $n = 19$. @fig:npc-opening shows the three curves. The table of Chapter 8 for the travelling salesman problem takes about $2^n n^2$ steps, and no algorithm for that problem is known that takes polynomial time. The same holds for the largest clique of a graph and for subset sum. This chapter explains why these problems are believed to be hard, and what "hard" means.

::: figure fig:npc-opening {fig=d12-npc-opening width=0.85}
The time in seconds of $n^3$, $2^n$ and $n!$ steps at $10^9$ steps per second, on a logarithmic axis. The dotted lines mark one second and one year. The cubic stays below a millisecond for $n \le 60$.
:::

The chapter first makes the questions exact. A problem becomes a set of binary strings, and an algorithm becomes a Turing machine, whose steps can be counted without doubt. The class P holds the problems that a machine solves in polynomial time. The class NP holds the problems whose yes answers have short proofs that a machine can check in polynomial time. A reduction turns one problem into another, and the NP-complete problems are the hardest problems in NP under reductions. The chapter ends with coNP and with what is open, the question whether P equals NP.

Chapter 12 proves that the satisfiability of Boolean formulas is NP-complete, and from it derives that clique, subset sum and the Hamiltonian cycle problem are NP-complete. This chapter prepares the tools: the classes, the reductions and their rules.

The Go package `examples/D12/np` holds a Turing machine runner, the verifiers, the reductions and the search for a clique, with tests on all graphs with at most six vertices.

## Goals

After this chapter you can:

- state a problem as a decision problem on binary strings, and tell when two encodings of its instances are polynomially related;
- define a one-tape Turing machine, run it by hand, count its steps, and define the class P;
- write a verifier and a certificate for a problem, define the class NP, and prove that P is a subset of NP and NP a subset of EXP;
- build polynomial-time reductions, prove them correct in both directions, and use their transitivity;
- define the NP-hard and the NP-complete problems, and prove that one NP-complete problem in P gives P = NP;
- find a clique with a procedure that only answers yes or no;
- define coNP, and state what is known and what is open about P, NP and coNP.

## Prerequisites

From D1 you need [[clique|cliques]] and [[independent-set|independent sets]] (@def:col-clique-independent), the [[complement-graph|complement]] of a graph (@def:complement-graph), [[vertex-cover|vertex covers]] (@def:vertex-cover) and [[hamiltonian-cycle|Hamiltonian cycles]] (@def:hamiltonian-cycle). From this volume you need the word RAM (@def:amz-word-ram), the pseudo-polynomial table for subset sum (@def:dyp-pseudo-polynomial) and the algorithms of Chapters 6 to 9 as examples of polynomial time.
