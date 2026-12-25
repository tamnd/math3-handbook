---
title: The polynomial hierarchy and oracles
---

The 5-cycle has an independent set with $2$ vertices, and the set $\{1, 3\}$ proves it. It has no independent set with $3$ vertices. A proof of this second statement must speak about all sets of $3$ vertices. So the sentence "the largest independent set of the 5-cycle has exactly $2$ vertices" joins a statement with "there is" and a statement with "for all" (@fig:phie-exact). Other questions put one quantifier after the other. This chapter sorts problems by the quantifiers that they need.

::: figure fig:phie-exact {fig=d14-phie-exact width=0.8}
The 5-cycle with its largest independent set $\{1, 3\}$ filled. It proves Statement 1, "some set of $2$ vertices is independent". Statement 2, "no set of $3$ vertices is independent", is about all $10$ sets of $3$ vertices. Each contains two neighbors, and the figure marks such a pair for the set $\{1, 3, 4\}$.
:::

Which problems need two quantifiers, and which need more? What do the levels have in common with machines that may ask questions to an oracle? And which proof methods cannot decide if $\mathrm{P} = \mathrm{NP}$?

## Goals

After this chapter you can:

- read the level of a problem in the polynomial hierarchy from its quantifiers, and prove that the hierarchy stops if two levels are equal;
- prove that satisfiability with $k$ blocks of quantifiers is complete for its level;
- describe the levels with machines that ask an oracle;
- decide problems with exact numbers by a few questions to $\mathrm{NP}$;
- compare alternating machines with deterministic machines in time and in space;
- prove that no machine decides satisfiability both in time $n^{1.2}$ and in space $n^{0.2}$;
- build oracles $A$ and $B$ with $\mathrm{P}^A = \mathrm{NP}^A$ and $\mathrm{P}^B \neq \mathrm{NP}^B$.

## Prerequisites

You need machines (@sec:tihi-machines), clocks (@sec:tihi-clocks), nondeterministic time (@sec:tihi-ntime) and the short formula (@sec:npcr-short). From Chapter 3 you need space, Savitch's theorem and the set $\mathrm{TQBF}$ (@sec:spcx-classes, @sec:spcx-savitch, @sec:spcx-tqbf). You also need Sections 10.1 to 10.5 and 14.6 of F5, and Chapters 11 and 12 of D12.
