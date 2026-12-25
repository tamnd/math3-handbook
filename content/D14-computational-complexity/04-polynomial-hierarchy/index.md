---
title: The polynomial hierarchy and oracles
---

The 5-cycle has an independent set with $2$ vertices, and the set $\{1, 3\}$ proves it. It has no independent set with $3$ vertices, and a proof of this must speak about all sets of $3$ vertices. So the sentence "the largest independent set of the 5-cycle has exactly $2$ vertices" joins a statement with "there is" and a statement with "for all" (@fig:phie-exact). This chapter sorts problems by the quantifiers that they need.

::: figure fig:phie-exact {fig=d14-phie-exact width=0.8}
The 5-cycle with the independent set $\{1, 3\}$ and with the set $\{1, 3, 4\}$, which contains two neighbors.
:::

## Goals

After this chapter you can:

- read the level of a problem in the polynomial hierarchy from its quantifiers;
- prove that satisfiability with $k$ blocks of quantifiers is complete for its level;
- describe the levels with machines that ask an oracle;
- decide problems with exact numbers by a few questions to $\mathrm{NP}$;
- compare alternating with deterministic machines;
- prove that no machine decides satisfiability both in time $n^{1.2}$ and in space $n^{0.2}$;
- build oracles $A$ and $B$ with $\mathrm{P}^A = \mathrm{NP}^A$ and $\mathrm{P}^B \neq \mathrm{NP}^B$.

## Prerequisites

You need machines (@sec:tihi-machines), clocks (@sec:tihi-clocks), nondeterministic time (@sec:tihi-ntime) and the short formula (@sec:npcr-short). From Chapter 3 you need space, Savitch's theorem and the set $\mathrm{TQBF}$ (@sec:spcx-classes, @sec:spcx-savitch, @sec:spcx-tqbf). You also need Sections 10.1 to 10.5 and 14.6 of F5, and Chapters 11 and 12 of D12.
