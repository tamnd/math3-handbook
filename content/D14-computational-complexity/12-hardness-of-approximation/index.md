---
title: Hardness of approximation
---

A company has to choose $30$ of $1000$ places for its shops. The best choice is $\mathrm{NP}$-hard to find. The company does not need the best one: a choice with $99$ percent of the best value is good enough, if somebody can promise it. For some $\mathrm{NP}$-hard problems a fast algorithm can give each such promise. For others it can give a promise only up to a certain number, and for some it can promise nothing, if $\mathrm{P} \neq \mathrm{NP}$. @fig:inap-scale shows examples of all three kinds.

::: figure fig:inap-scale {fig=d14-inap-scale width=1}
Eight problems and the part of the optimum. The dark bars show what an algorithm of this chapter or of an earlier book reaches. The hatched bars show what the results of this chapter exclude, if $\mathrm{P} \neq \mathrm{NP}$. For the last three problems each fixed part is excluded. MAX-3SAT stands for formulas with exactly three literals in each clause, and the limit for MAX-CUT is for graphs with parallel edges. An empty space means that this chapter excludes nothing there.
:::

In Chapter 11 the PCP theorem gave a gap for $3$-CNF formulas: all clauses can be satisfied, or a fixed part is always violated. This chapter turns the gap into limits for approximation algorithms, and it carries the gap to graphs, games, set systems and cuts. For each limit we also look for an algorithm from the other side.

## Goals

After this chapter you can:

- define approximation ratios and schemes, and give a scheme for the knapsack problem;
- turn a gap into a proof that a ratio is impossible, and carry gaps with reductions;
- prove that independent set, vertex cover and MAX-CUT have no scheme if $\mathrm{P} \neq \mathrm{NP}$;
- widen the gap for cliques to a power of the number of vertices, with walks on an expander;
- use label cover to exclude each constant ratio for set cover;
- derive the ratios $\frac78$, $\frac76$ and $\frac{16}{17}$ from Håstad's theorem;
- round the vectors of a semidefinite program with a random plane, and compute the ratio $0.878$;
- state the unique games conjecture and say what follows from it.

## Prerequisites

You need the gap of @cor:pcpg-max-three-sat, and for it the results of Chapter 11, but not their proofs. From Chapter 5 you need expanders: @cor:bppr-expander-every-size, @cor:bppr-edge-expansion and the eigenvalues in @sec:bppr-walks. From D12 Algorithms you need reductions (@def:npc-reduction), the knapsack table (@thm:dyp-knapsack) and the greedy rule for set cover (@sec:grd-failures). From linear algebra you need the quotient of Rayleigh (@thm:rayleigh), and from probability the inequality of Markov (@thm:markov-inequality) and the normal distribution (@thm:normal-density-integrates).
