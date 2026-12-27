---
title: Quantum computation and BQP
---

Toss a fair coin twice. The second toss does not undo the first: heads and tails are again equally likely. A quantum machine has a gate that also makes $0$ and $1$ equally likely if we look after one step. But if we apply it twice and look only at the end, we always see the $0$ with which we started (@fig:bqpc-paths). How can a second coin toss remove the randomness of the first?

::: figure fig:bqpc-paths {fig=d14-bqpc-paths width=1}
Two steps from $0$. Left, a fair coin is tossed twice, and each path has the probability $\frac14$. Right, the quantum coin: the number at a path is its amplitude. The two paths to $1$ cancel.
:::

The answer is that this machine adds numbers with signs along its paths, and it squares only at the end. In this chapter we define circuits that work in this way and the class $\mathrm{BQP}$ of the problems that they solve in polynomial time. We prove an upper bound for $\mathrm{BQP}$ by counting paths. With oracles we show what the signs can do, and what they cannot do.

## Goals

After this chapter you can:

- compute with states of several qubits, and find the probabilities of a measurement;
- turn a Boolean circuit into a circuit of Toffoli gates that leaves no garbage;
- say exactly when a set is in $\mathrm{BQP}$, and prove $\mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{PP}$;
- find a hidden word with Simon's algorithm, and show that machines with coins need exponentially many questions;
- prove that a quantum search among $N$ places needs at least $\frac{1}{12} \sqrt{N}$ questions;
- build oracles that separate $\mathrm{BQP}$ from $\mathrm{BPP}$ and from $\mathrm{NP}$.

## Prerequisites

You need the classes $\mathrm{BPP}$ and $\mathrm{PP}$ (@sec:bppr-classes), the majority vote (@sec:bppr-amplify), machines with an oracle (@sec:phie-oracles) and the class $\mathrm{\#P}$ (@sec:shrp-class). From A1 you need orthogonal matrices (@def:orthogonal-matrix). No knowledge of physics is necessary.
