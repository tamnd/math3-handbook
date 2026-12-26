---
title: "Counting: #P, the permanent and Toda's theorem"
---

Three people apply for three jobs. Each person can do some of the jobs, and each job needs one person. Is there a way to fill all jobs? An algorithm for matchings answers this in polynomial time. How many ways are there? For three people we count by hand (@fig:shrp-matchings). For a hundred people the same algorithm does not help, and the known formulas have about $2^{100}$ terms.

::: figure fig:shrp-matchings {fig=d14-shrp-matchings width=1}
A bipartite graph with three people and three jobs, its matrix, and its three perfect matchings. Each matching selects three entries $1$, one in each row and one in each column.
:::

This chapter studies the question "how many?" for certificates of all kinds. Counting turns out to be hard also where finding is easy. One count, taken once, contains the answers to all questions of the polynomial hierarchy. An approximate count costs much less.

## Goals

After this chapter you can:

- compute permanents and read them as numbers of matchings and of cycle covers;
- show that a counting problem is #P-complete;
- turn a formula into a matrix whose permanent counts its satisfying assignments;
- use a random line to find a permanent from the permanents of random matrices;
- reduce a set of unknown size to one element with random linear equations;
- prove that a single question to a counting oracle decides each set of the polynomial hierarchy;
- find a count approximately, with an oracle in $\mathrm{NP}$ or with random samples.

## Prerequisites

You need the reduction from machines to formulas (@sec:npcr-short), the polynomial hierarchy with its oracles (@sec:phie-levels) and error reduction for machines with coins (@sec:bppr-amplify). From A1 you need the determinant as a sum over permutations (@thm:det-formula), and from P1 and P3 the inequalities of Markov, Chebyshev and Hoeffding.
