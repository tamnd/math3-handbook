---
title: Interactive proofs and IP = PSPACE
---

A stranger tells you that two networks with $1000$ nodes have different shapes: no change of names turns one into the other. A list that showed this for each change of names would have $1000!$ entries. You do not want a list. You want to ask questions and to be convinced, even if the stranger may lie. @fig:ipsp-graphs shows two small networks and a third one that you can use for a question.

::: figure fig:ipsp-graphs {fig=d14-ipsp-graphs width=1}
Two graphs with four vertices, and a copy of one of them with new names. The person who drew the copy knows from which graph it comes.
:::

A certificate for a set in $\mathrm{NP}$ is a proof that is written down once. This chapter lets the reader of a proof toss coins and ask back. If the coins stay secret, two short messages show that two graphs are different. If the coins are public, a constant number of messages takes us not far above $\mathrm{NP}$. But with a polynomial number of messages, coins and questions reach each set in $\mathrm{PSPACE}$.

## Goals

After this chapter you can:

- define a protocol with its completeness and its soundness, and compute the value of the best prover;
- prove to a verifier that two graphs are not isomorphic;
- exchange the order of messages in protocols with public coins;
- show with a random linear map that a set is large;
- turn a formula into a polynomial and check a sum of $2^n$ values with $n$ short messages;
- prove $\mathrm{IP} = \mathrm{PSPACE}$, and say how the proof behaves with an oracle.

## Prerequisites

You need quantified formulas and $\mathrm{PSPACE}$ (@sec:spcx-tqbf), the polynomial hierarchy and its oracles (@sec:phie-levels), classes with coins (@sec:bppr-classes), small circuits (@sec:ckts-advice), and from Chapter 7 the class $\mathrm{\#P}$ (@sec:shrp-class) and random equations (@sec:shrp-unique). From P1 and P3 you need independent events, the expectation, and the inequality of Hoeffding.
