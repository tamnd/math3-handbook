---
title: Continuous-time martingales, the strong Markov property and the reflection principle
---

How long does a random path stay between two levels, and which level does it reach first? How high does it climb in an hour, and when is it at zero for the last time? Each question is about a random time. This chapter builds the tools for such times: martingales in continuous time, optional stopping and the strong Markov property. @fig:ctm-map shows the plan.

Most of the theory passes from P3 to continuous time by a limit over dyadic grids. The new work is in the conditions. The paths must be right-continuous, and we must decide whether the instant after $t$ belongs to the past at $t$.

::: figure fig:ctm-map {fig=p4-ctm-map width=1.0}
The plan of the chapter. The upper row has the tools and the lower row the results on Brownian motion. An arrow means "is used for". The strong Markov property needs from the other tools only the stopping times of @sec:ctm-filtrations. The proof that Brownian motion tends to infinity for $d \ge 3$ in @sec:ctm-dynkin also uses the strong Markov property.
:::

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy.

## Goals

After this chapter you can:

- decide whether a random time is a stopping time, and for which filtration;
- say when a martingale has a càdlàg modification, and use Doob's inequalities and optional stopping for it;
- compute the exit probability and the mean exit time of a Brownian motion with drift;
- restart a Brownian motion at a stopping time, and reflect it there;
- find the laws of the maximum, of the passage times and of the last zero before a fixed time;
- use Dynkin's formula to decide whether Brownian motion returns in each dimension.

## Prerequisites

From P3 you need martingales in discrete time with [[optional-stopping-theorem|optional stopping]] (Chapter 10), uniform integrability and upcrossings (Chapter 11), and [[brownian-motion|Brownian motion]] (Chapter 13). From this volume you need the Q-matrix of Chapter 6 for a comparison, Brownian motion in several dimensions (@def:bmc-brownian-rd), and Blumenthal's law from Chapter 11. The proofs also use Vitali's theorem and the derivative under the integral (N6, Chapter 6) and the Brownian bridge (Chapter 9). The opening uses the gambler's ruin of P1, and one corollary uses a result on perfect sets from N3. One exercise uses Lévy processes (Chapter 5). Only the last section needs harmonic functions (N5, Chapter 8).
