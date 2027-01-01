---
title: Notes
---

## History

N. Metropolis, A. Rosenbluth, M. Rosenbluth, A. Teller and E. Teller computed equations of state with a symmetric random walk and the acceptance $\min(1, \pi(y)/\pi(x))$ [@metropolis1953]. W. K. Hastings allowed proposals that are not symmetric [@hastings1970], and P. H. Peskun compared acceptance rules on finite sets [@peskun1973]. S. Geman and D. Geman named the Gibbs sampler and used it to restore images [@geman1984]. A. Gelfand and A. Smith brought it, with data augmentation, to Bayesian statistics [@gelfand1990c]. L. Tierney put the theory on general spaces [@tierney1994] and extended Peskun's order [@tierney1998]. G. Roberts, A. Gelman and W. Gilks found the rate $0.234$ [@roberts1997], and R. Neal gave the practical slice sampler [@neal2003].

## Where it goes

Chapter 8 measures how fast these chains converge, with drift conditions, and proves the central limit theorem for chains on general spaces. Chapter 9 uses gradients of $\log \pi$ in the proposal.

## Other books

The lecture notes [@sanzalonso2024] treat Markov chain Monte Carlo at the level of this chapter. Tierney's paper [@tierney1994] is still a short and clear account of the general theory.

On 2026-12-31, Mathlib has reversible kernels as `ProbabilityTheory.Kernel.IsReversible`, the step `ProbabilityTheory.Kernel.IsReversible.invariant`, the composition `MeasureTheory.Measure.bind`, and matrices as `Matrix` [@mathlib2026]. It has no Metropolis-Hastings kernel, no Gibbs sampler and no Peskun order.
