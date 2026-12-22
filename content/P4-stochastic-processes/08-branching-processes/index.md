---
title: Branching processes
---

A man has sons, the sons have sons, and one day nobody carries the name any more. An infected person infects others, and one day nobody is ill any more. In both cases each individual leaves a random number of new ones, by the same law and independently of the others. P1 defines this process and finds its extinction probability. This chapter follows the process in time: how fast a line dies, how large it becomes if it lives, and how many members it has in all.

One number decides most of it, the mean number $m$ of children. For $m < 1$ a line dies fast, for $m = 1$ it dies slowly, and for $m > 1$ it can live forever (@fig:brp-map). The proofs use three tools: iterates of a generating function, a martingale and a random walk. In the last part the individuals have several types, or they are the infected people of an epidemic.

::: figure fig:brp-map {fig=p4-brp-map width=1.0}
The chapter in one diagram. The top row has the three cases of the mean $m$, each with a formula for the survival or for the size. The bottom row has the three parts of the chapter that treat all cases together.
:::

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy.

## Goals

After this chapter you can:

- decide from the offspring distribution whether a line dies out for certain, and compute the extinction probability with an error bound;
- say how fast a critical line dies, and how large it is if it is still alive;
- explain when a supercritical line grows like $W m^n$ with a positive random $W$, and when it grows more slowly;
- find the law of the total number of members of a line;
- find the threshold of a process with several types from its mean matrix;
- estimate the probability of a large outbreak of an epidemic, and bound the error of this estimate.

## Prerequisites

From P1 you need [[probability-generating-function|generating functions]] and the [[extinction-probability|extinction probability]] (Chapter 9), Poisson laws (Chapter 5), the [[total-variation-distance|total variation distance]] and [[coupling|couplings]] (Chapter 12). From P3 you need the convergence of nonnegative [[supermartingale|supermartingales]] (Chapter 11) and the lemmas of Borel and Cantelli. From Chapter 2 of this volume you need transient states and the Markov property.
