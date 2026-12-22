---
title: Markov chains on countable spaces
---

A walk on $\{0, 1, 2, \ldots\}$ steps up with the probability $0.4$ and down with the probability $0.6$, and it stays at $0$ when it cannot step down. Over $10^6$ steps from $0$, the Go function `Simulate` with seed $3$ gives the mean position $1.980$. This chapter proves that the mean tends to $2$ with probability $1$, from every start. The walk with the probability $\frac12$ of a step up also comes back to $0$ again and again. But the fraction of time that it spends at $0$ tends to $0$.

P1, Chapter 12 answered such questions for chains on a finite set. There each irreducible chain has one stationary law, and the averages along the path tend to its means. On an infinite set the chain can drift away, or it can come back so slowly that no stationary law exists. This chapter sorts the chains on a countable set into transient, null recurrent and positive recurrent ones, with one tool: the excursions of the chain from a state. The excursions are independent, so the strong law of large numbers applies to them. It gives the stationary law, the ergodic theorem for chains and, with a coupling, the convergence of the law of $X_n$ (@fig:cmc-map).

::: figure fig:cmc-map {fig=p4-cmc-map width=1.0}
The chapter in one diagram. An irreducible chain on a countable set is transient or recurrent, and a recurrent chain is null recurrent or positive recurrent. A positive recurrent chain has a stationary law and obeys the ergodic theorem. If it is also aperiodic, the law of $X_n$ converges to the stationary law. The note at each box names the condition or the tool that leads to it.
:::

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- fit a chain with two states to daily data, and predict the long-run fraction of wet days and the mean length of a dry spell;
- use hitting times, first return times and the strong Markov property on a countable set;
- cut a path into its excursions from a state, and use their independence;
- find the invariant measures of a chain, and decide from them whether it is positive recurrent;
- prove the ergodic theorem for chains, and use it to estimate means by simulation;
- prove by coupling that the law of an aperiodic positive recurrent chain converges, and describe the periodic case.

## Prerequisites

From P1 you need Chapter 12: [[irreducible-chain|irreducible chains]], the [[period]] of a state, [[recurrent-state|recurrent]] and [[transient-state|transient states]], [[positive-recurrent-state|positive recurrence]], [[stationary-distribution|stationary laws]], the [[total-variation-distance|total variation distance]] and [[coupling|couplings]]. From P3 you need [[kolmogorov-strong-law|Kolmogorov's strong law]] with its form for infinite means (Chapter 4), [[stopping-time|stopping times]] (Chapter 10), and the [[canonical-markov-chain|canonical chain]] with the [[strong-markov-property|strong Markov property]] (Chapter 12). @thm:kext-ionescu-tulcea builds the law of a chain from time $0$ on the space of paths, for a Polish state space. Here P3, Chapter 12 is enough, since the state space is countable.
