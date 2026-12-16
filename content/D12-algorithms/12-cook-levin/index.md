---
title: The Cook-Levin theorem and Karp's reductions
---

Chapter 11 defined the NP-complete problems, the hardest problems in NP, but it did not show that any exist. A reduction from a known NP-complete problem proves that a new problem is NP-complete, so the method needs a first problem that is proved NP-complete from the definition. This chapter proves that the satisfiability of Boolean formulas is such a problem. This is the Cook-Levin theorem. Its proof writes the run of a verifier, step by step, as a formula.

From satisfiability, reductions reach the problems of the earlier chapters. @fig:ckl-opening shows the tree of this chapter. Independent set, clique and vertex cover come from one reduction and the reductions of Chapter 11. Colouring with three colours, the Hamiltonian cycle and subset sum each need a new construction from small pieces, called gadgets. At the end, the travelling salesman problem of Chapter 8 and the knapsack problem are NP-hard. So their tables in exponential and pseudo-polynomial time are what one should expect, unless $\mathrm{P} = \mathrm{NP}$.

::: figure fig:ckl-opening {fig=d12-ckl-opening width=0.95}
The reductions of this chapter. An arrow from $A$ to $B$ is a reduction $A \le_p B$, so $B$ is NP-hard when $A$ is. The Cook-Levin theorem gives the first arrow, from every problem in NP to CNF-SAT.
:::

The Go package `examples/D12/sat` holds two solvers for satisfiability, the formula of the Cook-Levin theorem for a small machine, and the reductions of the chapter. Its tests check each reduction on random formulas against a solver that tries all assignments.

## Goals

After this chapter you can:

- write a formula in conjunctive normal form, decide it by trying all assignments or by backtracking, and prove that CNF-SAT is in NP;
- prove the Cook-Levin theorem: build the tableau of a run, write its formula, and prove that the formula is satisfiable exactly when the verifier accepts some certificate;
- reduce CNF-SAT to 3-SAT, and decide 2-SAT in polynomial time;
- reduce 3-SAT to independent set, colouring with three colours, the directed and undirected Hamiltonian cycle, and subset sum, and prove each reduction in both directions;
- derive that clique, vertex cover, the travelling salesman problem, knapsack and partition are NP-hard;
- name the main ways to deal with an NP-hard problem.

## Prerequisites

You need all of Chapter 11: Turing machines (@def:npc-turing-machine), verifiers (@def:npc-verifier), reductions (@def:npc-reduction) and the NP-complete problems (@def:npc-complete). From D1 you need [[coloring|colourings]] (@def:coloring), [[bipartite-graph|bipartite graphs]] (@def:bipartite-graph) and [[hamiltonian-cycle|Hamiltonian cycles]] (@def:hamiltonian-cycle). From this volume you need the strong components of Chapter 6 for @sec:ckl-three-sat, and the tables of Chapter 8 for subset sum (@def:dyp-pseudo-polynomial) and the travelling salesman problem (@thm:dyp-held-karp).
