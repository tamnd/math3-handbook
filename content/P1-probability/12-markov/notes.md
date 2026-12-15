---
title: Notes
---

## History

Andrei Markov introduced his chains in 1906 [@markov1906]. Pavel Nekrasov had claimed that the law of large numbers needs independence, and Markov answered with a sequence of dependent variables for which the law still holds. In 1913 he applied his chains to text: he counted the vowels and the consonants in the first 20000 letters of Pushkin's poem Eugene Onegin, and estimated the probability that a vowel follows a vowel. This was the first use of a Markov chain on real data.

Paul and Tatiana Ehrenfest proposed their urn model in 1907 [@ehrenfest1907]. Physicists of that time asked how the laws of mechanics, which can run backwards in time, can give the second law of thermodynamics, which cannot. The urn shows that a chain returns to each state, but that the mean return time to a state far from the balance is so large that nobody ever sees it. Mark Kac made this precise in 1947 with his formula for the mean return time [@kac1947].

George Pólya proved his theorem on random walks in 1921 [@polya1921]. He told that the question came to him on walks in a park near Zürich, where he met the same young couple again and again. The constant $0.3405$ for the return probability in three dimensions comes from the lattice integrals that George Neville Watson evaluated in 1939 [@watson1939]. Sydney Chapman wrote the equations of @thm:chapman-kolmogorov in 1928 for the motion of particles, and Andrey Kolmogorov built the general theory of Markov processes on them in 1931.

Wolfgang Doeblin found the coupling argument of @sec:markov-convergence in 1938, at the age of 23 [@doeblin1938]. He died in 1940 as a French soldier. Before his death he sent a sealed letter with new results on diffusion to the Academy of Sciences in Paris, and it was opened only in 2000. Sergey Brin and Lawrence Page described PageRank in 1998, as the stationary law of a random surfer [@brin1998]. Ideas of this kind were older: Leo Katz ranked people in social networks by walks in 1953, and bibliometrics ranked journals by citations.

## Where it goes

Chapter 13 turns the ergodic theorem around. To sample from a law $\pi$ that is hard to sample directly, build a chain whose stationary law is $\pi$, run it for a long time and use its states. The Metropolis algorithm builds such a chain from detailed balance (@prop:detailed-balance-stationary). This is Markov chain Monte Carlo, and it is the main tool of Bayesian statistics and of statistical physics. The speed of convergence then decides the cost of the simulation, and the study of mixing times begins there [@levin2017].

The central limit theorem for chains, stated in @sec:markov-ergodic, gives the error bars of such simulations. A proof for chains on general state spaces is in Sean Meyn and Richard Tweedie (2009) [@meyn2009]. Chains in continuous time, such as the Poisson process and queues, are the next step, and P3 treats them. Hidden Markov models, in which only a function of the state is visible, are a base of speech recognition and of the analysis of DNA. Random walks on graphs connect probability with the electrical networks and the eigenvalues of graphs.

## Further reading

James Norris (1997) is a short and careful first text, with first step analysis, recurrence and the ergodic theorem in full [@norris1997]. David Levin, Yuval Peres and Elizabeth Wilmer (2017) is the standard text on mixing times, with coupling, total variation and many examples [@levin2017]. Geoffrey Grimmett and David Stirzaker (2020) treat chains in discrete and continuous time [@grimmett2020]. William Feller (1968) has the classical treatment, with random walks and many problems [@feller1968]. Charles Grinstead and Laurie Snell (1997) give absorbing and ergodic chains with programs, in a free book [@grinstead1997].

## Lean

In Mathlib, `Matrix.rowStochastic R n` is the submonoid of the square matrices with nonnegative entries and row sums 1. These are the transition matrices of @def:transition-matrix on a finite set, and @exr:markov-lean uses them. `Matrix.mem_rowStochastic_iff_sum` states the definition with sums, and `Matrix.one_vecMul_of_mem_rowStochastic` says that such a matrix fixes the vector of ones, $P \mathbf{1} = \mathbf{1}$. `Matrix.isIrreducible_iff_exists_pow_pos` connects irreducibility with positive entries of powers. Irreducible and primitive nonnegative matrices are `Matrix.IsIrreducible` and `Matrix.IsPrimitive`, and the second is the case of @prop:markov-positive-power. For general state spaces, Mathlib has Markov kernels, `ProbabilityTheory.IsMarkovKernel`, with `ProbabilityTheory.Kernel.Invariant` for a stationary law and `ProbabilityTheory.Kernel.IsReversible` for detailed balance. The book's Lean module models a finite chain as `Math3.P1.FiniteChain S` with a transition function `P : S → S → ℝ`. Mathlib has no convergence theorem for Markov chains and no theorem of Pólya; the existence of the stationary law (@thm:stationary-exists-unique) and the convergence theorem (@thm:markov-convergence) are targets of the book's module.
