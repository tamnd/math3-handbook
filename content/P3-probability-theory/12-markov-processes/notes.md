---
title: Notes
---

## History

Andrei Markov introduced chains in 1906, to show that the law of large numbers does not need independence [@markov1906]. Agner Krarup Erlang found in 1909 that the calls at a telephone exchange arrive as a Poisson stream, and his later work on waiting times began queueing theory [@erlang1909]. Andrey Kolmogorov set up Markov processes in continuous time in 1931 by their transition functions, and derived the forward and backward equations [@kolmogorov1931b]. Cassius Ionescu Tulcea proved in 1949 that consistent kernels define a law on the product space, with no condition on the spaces [@ionescutulcea1949]. Daniel Gillespie made the jump chain construction a standard method of simulation for chemical reactions in 1977 [@gillespie1977].

## Where it goes

Chapter 13 builds Brownian motion, a Markov process in continuous time with continuous paths, and proves its Markov property at fixed times. P4 proves its strong Markov property. P4 also studies chains in continuous time on infinite sets, explosion, renewal processes and networks of queues, and P6 studies diffusions. N16 proves the ergodic theorem, which gives the time averages of a stationary chain.

## Further reading

James Norris (1997) treats chains in discrete and continuous time with the jump chain construction of this chapter, and with many applications [@norris1997, Chapters 1 to 3]. John Kingman (1993) is a short book on Poisson processes in general spaces, with the colouring theorem [@kingman1993]. David Levin, Yuval Peres and Elizabeth Wilmer (2017) study how fast finite chains converge [@levin2017]. Rick Durrett (2019) gives general Markov chains and their strong Markov property [@durrett2019, Chapter 5].

## Lean

Mathlib has kernels as `ProbabilityTheory.Kernel`, with the class `ProbabilityTheory.IsMarkovKernel` for @def:mkv-kernel. Composition is `ProbabilityTheory.Kernel.comp`, and the instance `IsMarkovKernel.comp` gives @prop:mkv-kernel-compose. The Ionescu-Tulcea theorem is `ProbabilityTheory.Kernel.traj`, which builds the law of the whole path from a sequence of kernels. The Poisson law is `ProbabilityTheory.poissonMeasure`, with `poissonMeasure_conv_poissonMeasure` and `IndepFun.hasLaw_add_poissonMeasure` for sums, which @exr:mkv-lean-poisson-sum uses. Mathlib has no structure for Markov chains, and no Poisson process, Q-matrix or strong Markov property.
