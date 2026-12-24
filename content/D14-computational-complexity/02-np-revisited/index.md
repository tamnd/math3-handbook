---
title: P, NP and NP-completeness revisited
---

Is there a number $d$ with $1 < d \leq 100$ that divides $10\,403$? You can try all of them. But a short proof of the answer no exists: $10\,403 = 101 \cdot 103$, and both factors are primes. For a number with $600$ digits, such a proof still fits on one page, and nobody knows a fast way to find it. So this question has short proofs for both answers. The satisfiability of formulas has short proofs for the answer yes, and none are known for the answer no. @fig:npcr-between shows where such questions lie.

::: figure fig:npcr-between {fig=d14-npcr-between width=0.8}
The class $\mathrm{NP}$, drawn under the assumption $\mathrm{NP} \neq \mathrm{coNP}$. Most natural problems in $\mathrm{NP}$ are known to be in $\mathrm{P}$ or among the NP-complete problems. Factoring and graph isomorphism are known in neither part.
:::

D12 introduced $\mathrm{P}$, $\mathrm{NP}$ and the NP-complete problems. This chapter asks what else can be in $\mathrm{NP}$. If $\mathrm{P} \neq \mathrm{NP}$, how do the sets between the two parts look? Are the NP-complete sets all alike? Can one of them have few words? And how short is the formula that says that a machine accepts?

## Goals

After this chapter you can:

- write a run of $T$ steps as a formula with $O(T \log T)$ clauses, with one satisfying assignment for each accepting path;
- compare sets with few words in $\mathrm{NP}$ with exponential time;
- build a set in $\mathrm{NP}$ that is neither in $\mathrm{P}$ nor NP-complete, if $\mathrm{P} \neq \mathrm{NP}$;
- show that two sets with a padding function are the same set up to a renaming of the words;
- prove that no sparse set is NP-hard, if $\mathrm{P} \neq \mathrm{NP}$;
- describe one program that solves satisfiable formulas as fast as any other program, up to a constant and a logarithm;
- prove a prime with a certificate, and say why a search problem that always has a solution is not NP-hard, if $\mathrm{NP} \neq \mathrm{coNP}$.

## Prerequisites

From Chapter 1 you need the machines with several tapes (@sec:tihi-machines), clocks (@sec:tihi-clocks), the simulation with zones (@sec:tihi-universal) and nondeterministic time (@sec:tihi-ntime). From D12 you need reductions, certificates and the first NP-complete problems (Chapters 11 and 12). From F1 you need the Schröder-Bernstein theorem (Chapter 10) and arithmetic modulo a prime (Chapter 9).
