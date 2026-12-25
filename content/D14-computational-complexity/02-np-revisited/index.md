---
title: P, NP and NP-completeness revisited
---

Is there a number $d$ with $1 < d \leq 100$ that divides $10\,403$? You can try all of them. But a short proof of the answer no exists: $10\,403 = 101 \cdot 103$, and both factors are primes. For a number with $600$ digits and a bound $d$ with $290$ digits, such a proof is still short, although nobody knows a fast way to find it. So this question has short proofs for both answers. For the satisfiability of formulas, short proofs are known only for the answer yes. @fig:npcr-between shows where such questions lie.

::: figure fig:npcr-between {fig=d14-npcr-between width=0.8}
The class $\mathrm{NP}$, drawn under the assumption $\mathrm{NP} \neq \mathrm{coNP}$. Factoring and graph isomorphism are not known to be in $\mathrm{P}$ or NP-complete, and for graph isomorphism no short proofs of the answer no are known.
:::

This chapter asks what else can be in $\mathrm{NP}$. If $\mathrm{P} \neq \mathrm{NP}$, what lies between the two parts? Are the NP-complete sets all alike? Can one of them have few words? And how short is the formula that says that a machine accepts?

## Goals

After this chapter you can:

- write a run of $T$ steps as a formula with $O(T \log T)$ clauses, with one satisfying assignment for each accepting path;
- compare tally sets in $\mathrm{NP}$ with exponential time;
- build a set in $\mathrm{NP}$ that is neither in $\mathrm{P}$ nor NP-complete, if $\mathrm{P} \neq \mathrm{NP}$;
- show that paddable NP-complete sets are the same up to a renaming of the words;
- prove that no sparse set is NP-hard, if $\mathrm{P} \neq \mathrm{NP}$;
- describe one program that solves satisfiable formulas almost as fast as any other;
- certify a prime, and say why a search problem that always has a solution is probably not NP-hard.

## Prerequisites

From Chapter 1 you need the machines with several tapes (@sec:tihi-machines), clocks (@sec:tihi-clocks), the simulation with zones (@sec:tihi-universal) and nondeterministic time (@sec:tihi-ntime). From D12 you need Chapters 11 and 12, and from F1 the Schröder-Bernstein theorem (Chapter 10) and arithmetic modulo a prime (Chapter 9).
