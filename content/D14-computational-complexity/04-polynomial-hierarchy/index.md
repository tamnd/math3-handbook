---
title: The polynomial hierarchy and oracles
---

The 5-cycle has an independent set with $2$ vertices, and the set $\{1, 3\}$ proves it. It has no independent set with $3$ vertices. A proof of this second statement must speak about all sets of $3$ vertices. So the sentence "the largest independent set of the 5-cycle has exactly $2$ vertices" joins a statement with "there is" and a statement with "for all" (@fig:phie-exact). Other questions put one quantifier after the other. This chapter sorts problems by the quantifiers that they need.

::: figure fig:phie-exact {fig=d14-phie-exact width=0.8}
The 5-cycle with its largest independent set $\{1, 3\}$ filled. Statement 1, "some set of $2$ vertices is independent", has the set as its proof. Statement 2, "no set of $3$ vertices is independent", is about all $10$ sets of $3$ vertices: each of them contains two neighbors, and the figure marks one such pair for the set $\{1, 3, 4\}$.
:::

How far can a short proof and a check in polynomial time take us, if the proof may contain answers of a player who disagrees? What do the levels have in common with machines that may ask a question to an oracle? And which proof methods cannot decide if $\mathrm{P} = \mathrm{NP}$?

## Goals

After this chapter you can:

- read the level of a problem in the polynomial hierarchy from its quantifiers, and prove that the hierarchy stops if two levels are equal;
- prove that satisfiability with $k$ blocks of quantifiers is complete for its level;
- describe the levels with machines that ask an oracle, and count the blocks of quantifiers in such a description;
- show that a few questions to an oracle in $\mathrm{NP}$ decide the problems with exact numbers, such as the independence number;
- compare alternating machines with deterministic machines in time and in space;
- prove that no machine decides satisfiability both in time $n^{1.2}$ and in space $n^{0.2}$;
- build oracles $A$ and $B$ with $\mathrm{P}^A = \mathrm{NP}^A$ and $\mathrm{P}^B \neq \mathrm{NP}^B$.

## Prerequisites

From Chapter 1 you need the machines (@sec:tihi-machines), clocks (@sec:tihi-clocks) and nondeterministic time (@sec:tihi-ntime). From Chapter 2 you need the short formula (@sec:npcr-short). From Chapter 3 you need space, Savitch's theorem and the set $\mathrm{TQBF}$ (@sec:spcx-classes, @sec:spcx-savitch, @sec:spcx-tqbf). From F5 you need the arithmetical hierarchy and oracle machines (Sections 10.1 to 10.5) and Section 14.6, and from D12 Chapters 11 and 12.
