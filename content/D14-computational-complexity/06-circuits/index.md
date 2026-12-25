---
title: Boolean circuits, P/poly and the Karp-Lipton theorem
---

Three people vote, and the majority decides. How many gates does a circuit need that reads the three votes and gives the result? If each gate may compute any function of two bits, then four gates are enough (@fig:ckts-majority), and three are not. A circuit has a fixed number of inputs. So a set of words needs one circuit for each length, and nothing says how the circuits for different lengths belong together. This chapter compares such families of circuits with machines.

::: figure fig:ckts-majority {fig=d14-ckts-majority width=0.85}
A circuit with four gates for the majority of three bits. The gate $\oplus$ is $1$ if its two inputs are different, and $\wedge$ is $1$ if both are $1$.
:::

## Goals

After this chapter you can:

- turn a machine that runs in time $T$ into circuits with $O(T \log T)$ gates;
- show that the value of a circuit is a P-complete problem;
- prove with a count that most functions of $n$ variables need more than $2^n/(2n)$ gates;
- remove coins with a word of advice or with a generator;
- prove that $\mathrm{SAT}$ has no small circuits if the polynomial hierarchy does not stop at level $2$;
- place $\mathrm{L}$ and $\mathrm{NL}$ between two classes of circuits with small depth;
- compute with a circuit of small depth in only five states.

## Prerequisites

You need the simulation with a timetable (@sec:npcr-short), logarithmic space (@sec:spcx-log-space), the polynomial hierarchy (@sec:phie-levels) and error reduction (@sec:bppr-amplify). From F5 you need the machine with one tape and the class $\mathrm{P}$ (@def:pnp-time-class). The section on Barrington's theorem uses permutations and their cycles (@def:cycle-decomposition).
