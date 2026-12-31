---
title: "Markov chain Monte Carlo: the Metropolis rule and Glauber dynamics"
---

How do we draw a proper colouring of a large graph, with the same chance for each one? We cannot list the colourings, since there are too many. Instead we run a Markov chain whose stationary law is the uniform law on the colourings, and we stop it after some steps. Two questions come up. Is the stationary law the right one? And how many steps make the law of the state close to it?

::: figure fig:mcmc-c5 {fig=d15-mcmc-c5 width=0.9}
The $30$ proper colourings of $C_5$ with $3$ colours, as the points of two rings: (a) the class of $ababc$, with winding number $1$; (b) the class of $acbac$, with winding number $-1$. Two points are joined if one step of the local rule of @sec:mcmc-opening moves between them. Each colouring has two such neighbours, so each class of $15$ is a cycle. The marked edge is the step from $ababc$ to $abcbc$ of @ex:mcmc-c5.
:::

This chapter gives two general rules that answer the first question: the Metropolis rule and Glauber dynamics. For the second question it gives three tools. Path coupling proves that a chain is fast, and it needs a coupling only for states that differ a little. A bottleneck proves that a chain is slow. Coupling from the past removes the question, since it gives samples with exactly the stationary law. The examples are colourings, the hardcore model of independent sets and the Ising model of magnets.

## Goals

After this chapter you can:

- build the Metropolis chain and Glauber dynamics for a given law, and prove that the law is stationary;
- find the closed classes of Glauber dynamics for colourings, and prove irreducibility with $\Delta + 2$ colours;
- prove the theorem of path coupling, and use it for colourings with more than $2\Delta$ colours and for the hardcore model with a small activity;
- prove that a chain is slow with a bottleneck, as for the hardcore model on $K_{n, n}$;
- run coupling from the past, prove that its output has the stationary law, and use monotone chains such as the Ising model;
- state the uniqueness threshold of the hardcore model and the known results near it, as of 2026-12-31.

## Prerequisites

From P4 Chapter 4 you need the [[total-variation-distance|total variation distance]], the [[mixing-time|mixing time]] (@def:mixt-mixing-time, @prop:mixt-submultiplicative), the coupling bound (@thm:mixt-coupling-bound), the walk on the hypercube (@prop:mixt-hypercube), [[chain-conductance|conductance]] with the bottleneck bound (@def:mixt-conductance, @prop:mixt-bottleneck), and [[strong-stationary-time|strong stationary times]] (@def:mixt-sst, @thm:mixt-sst-bound). From P1 Chapter 12 you need [[stationary-distribution|stationary laws]], [[closed-class|closed classes]], [[irreducible-chain|irreducible]] and [[aperiodic-chain|aperiodic]] chains (@thm:markov-convergence), [[detailed-balance|detailed balance]] (@prop:detailed-balance-stationary) and the [[coupling|coupling]] inequality (@lem:coupling-inequality). P1 Chapter 13 gives the Metropolis algorithm (@thm:metropolis-stationary). From D1 Chapter 13 you need [[coloring|proper colourings]] and [[independent-set|independent sets]]. D12 gives [[np-hard|NP-hard]] problems. From Chapter 1 you need [[las-vegas-algorithm|Las Vegas]] and [[monte-carlo-algorithm|Monte Carlo]] algorithms, and Chapter 8 gave a first way to draw exact samples.
