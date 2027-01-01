---
title: Metropolis-Hastings and Gibbs sampling
---

Chapter 6 started from a kernel and asked for its invariant law. Here the law $\pi$ is given, often as a density known only up to a constant, and we build kernels that leave it invariant. The Metropolis-Hastings kernel proposes a move and accepts it with a probability that uses only ratios of $\pi$. The Gibbs sampler updates one block of coordinates at a time from its conditional law. Both are reversible, and this proves the invariance in a few lines. The harder questions are whether the chain reaches every set and which of two correct chains is better. Peskun's order answers the second question for reversible chains, and a computation in high dimension gives the acceptance rate $0.234$.

::: figure fig:mhgs-opening {fig=c13-mhgs-opening width=0.95 panels=3}
Random walk Metropolis on the banana density $\propto \exp(-x^2/2 - (y - x^2)^2/2)$, from $(0, 0)$, over $1000$ steps with the step sizes $h = 0.1$, $2$ and $30$. The closed curves hold $50$, $90$ and $99$ percent of the mass. (a) Short steps: almost all are accepted, and the path crawls. (b) Steps of a moderate size: the path covers the banana. (c) Long steps: no proposal is accepted in these $1000$ steps, and the chain stays at $(0, 0)$.
:::

## Goals

After this chapter you can:

- write the Metropolis-Hastings kernel for a proposal with a density, and prove that it is reversible;
- prove that random walk Metropolis is irreducible and aperiodic and that its compact sets are small;
- derive the acceptance probability of the independence sampler and tell when the chain sticks;
- build systematic and random scan Gibbs samplers and prove that they leave the target invariant;
- treat data augmentation and slice sampling as two-block Gibbs samplers, and prove that the marginal chain has a positive operator;
- compare two reversible chains on a finite space by Peskun's order, and prove that the Metropolis rule is the best acceptance rule;
- compute the acceptance rate of random walk Metropolis on a normal law in high dimension, and explain the rate $0.234$.

## Prerequisites

From Chapter 6 you need [[markov-kernel|Markov kernels]] on a general space and their [[invariant-measure-kernel|invariant measures]] (@sec:gssc-kernels), reversible kernels (@def:gssc-reversible-kernel, @prop:gssc-reversible-invariant), [[phi-irreducible-kernel|φ-irreducibility]] and [[small-set|small sets]] (@def:gssc-phi-irreducible, @def:gssc-small-set), and aperiodicity (@def:gssc-aperiodic). From P4 you need the [[markov-chain-clt|central limit theorem for Markov chains]] (@thm:renw-chain-clt) and the excursion measure (@eq:cmc-excursion-measure, @eq:cmc-kac), which Section 7.7 uses on a finite space. From P1 you need [[detailed-balance|detailed balance]] (@def:reversible-chain) and the [[conditional-density|conditional density]] of a pair. Measure theory enters through Tonelli's theorem only. Section 7.8 uses the normal distribution function $\Phi$ and the chi-squared law.
