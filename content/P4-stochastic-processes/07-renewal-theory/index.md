---
title: Renewal theory
---

A lamp burns day and night, and each bulb is replaced when it fails. The bulbs live 2 thousand hours on average. @fig:renw-opening shows a simulated lamp. The bulb that you find on a day far from the start lives longer than that on average: $\mathbb{E}[X^2] / \mathbb{E}[X]$ thousand hours for the lifetime $X$, if $X$ has a density and a finite second moment.

::: figure fig:renw-opening {fig=p4-renw-opening width=1.0}
A simulated lamp up to the time $20$. Each bar is the life of one bulb, and the bars change their shade at each failure. The dashed line looks at the lamp at the time $14$. The bulb found there has a life of $5.67$, much longer than the mean.
:::

This chapter studies events that come back after i.i.d. gaps of any law. The visits of a Markov chain to a state and the times at which a queue becomes empty are other examples. The method cuts a random path into i.i.d. cycles and reads the long run off one cycle.

The first half finds the mean number of events, in $[0, t]$ and in a window far out, and with it the age of the bulb. The second half uses the cycles: for costs per unit of time, for the mean number of customers in a queue, and for the central limit theorem for Markov chains. At the end the theorem predicts how much the number of wet days in a winter at Los Angeles changes from year to year, and the record varies more than that.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy.

## Goals

After this chapter you can:

- compute the renewal function of a law, by a formula, by a renewal equation on a grid, or by its asymptotic line;
- write a mean as a solution of a renewal equation and find its limit with the key renewal theorem;
- find the limit laws of the age and the residual life, and explain the inspection paradox;
- compute a long-run cost or fraction of time from one cycle;
- use Little's law, and compute the mean length of an M/G/1 queue;
- give the variance in the central limit theorem for a Markov chain.

## Prerequisites

From P3 you need the strong law of large numbers and its version for renewal counts (Chapter 4), [[stopping-time|stopping times]] and Wald's identity (Chapter 10), Slutsky's theorem (Chapter 5) and the Poisson process (Chapter 12). From Chapter 2 of this volume you need the excursions of a chain, positive recurrence and the convergence theorem, and from Chapter 3 Foster's criterion for one proof. From P1 you need the gamma law and the central limit theorem.
