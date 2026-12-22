---
title: Mixing, a first look
---

A new deck of 52 cards is in perfect order. One riffle shuffle leaves it far from random, and after a few hundred shuffles nobody can tell the deck from a random one. Somewhere between lies the number of shuffles that a card player needs. The convergence theorem of P1 says that the law of a finite chain tends to its stationary law, at a geometric rate, but it does not give this number. This chapter finds such numbers, for a deck of cards and for chains that programs run.

The chapter has two kinds of tools (@fig:mixt-map). A coupling or a strong stationary time is a random time that we build, and its tail bounds the distance to stationarity. The spectral gap and the conductance are numbers that we read off the transition matrix. They bound the mixing time from both sides, and a small conductance proves that a chain is slow.

::: figure fig:mixt-map {fig=p4-mixt-map width=1.0}
The chapter in one diagram. Each row has a tool, the bound that it gives, and the chains where the chapter uses it. The tools in blue are random times, and the tools in orange are numbers of the transition matrix. Cheeger's inequality ties the last two.
:::

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy.

## Goals

After this chapter you can:

- define the mixing time of a chain and compute it for a small chain;
- bound the mixing time by a coupling;
- prove that a random time is a strong stationary time, and bound the mixing time by its tail;
- say how many riffle shuffles mix a deck of 52 cards, and in which sense;
- find the relaxation time of a reversible chain and turn it into bounds on the mixing time;
- recognize a bottleneck and prove with it that a chain mixes slowly.

## Prerequisites

From P1 you need the [[total-variation-distance|total variation distance]], [[coupling|couplings]] and the coupling inequality (Chapter 13), and [[reversible-chain|reversible chains]] and the convergence theorem for finite chains (Chapter 12). From P3 you need [[filtration|filtrations]] and [[stopping-time|stopping times]] (Chapter 10). From A1 you need the spectral theorem for symmetric matrices and the [[rayleigh-quotient|Rayleigh quotient]] (Chapter 12). From Chapter 2 of this volume you need the laws $\mathbb{P}_x$ and the hitting times.
