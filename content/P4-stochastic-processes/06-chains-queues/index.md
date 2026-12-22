---
title: Continuous-time Markov chains and queues
---

A telephone line gets $40$ calls an hour, a call takes $3$ minutes on average, and three agents answer. Each agent is busy for two thirds of the time. How often does a caller hear that all agents are busy? The answer of this chapter is $\frac49$. The number of callers is a Markov chain that changes at random moments of a continuous time, and $\frac49$ comes from its stationary law.

P3 built such chains for finite sets of states, from a jump chain and exponential clocks, and it used the queue with one server as an example. This chapter works on countable sets. Then a new effect appears: the chain can make infinitely many jumps in a finite time. The first half of the chapter studies this explosion, the differential equations for the transition probabilities, and the stationary laws. The second half applies the theory to queues with many servers and to networks of queues.

The Go examples name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples. All data of this chapter are simulated.

## Goals

After this chapter you can:

- build a chain on a countable set from its rates, and decide whether it can explode;
- write the backward and the forward equation of a chain, and say when they have one solution;
- compute transition probabilities by uniformization;
- find the stationary law, the mean return times and the long run fractions of time of a chain;
- compute how many agents a call centre needs, by Erlang's formula;
- reverse a stationary chain in time, and use this for the departures of a queue and for networks.

## Prerequisites

From P3, Chapter 12, you need the [[q-matrix|Q-matrix]], the [[jump-chain|jump chain]] and the [[holding-time|holding times]], the [[poisson-process|Poisson process]] and the [[mm1-queue|M/M/1 queue]]. From P1 you need the [[exponential-distribution|exponential law]] and its lack of memory. From Chapter 2 of this volume you need [[positive-recurrent-state|positive recurrence]], the excursion measure, and the convergence theorem for chains in discrete time. Two exercises use that nonnegative [[supermartingale|supermartingales]] converge (P3, Chapter 11).
