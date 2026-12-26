---
title: Where to go next
---

You can now build a process from its finite-dimensional laws and decide whether a chain on a countable set is recurrent, and how fast it mixes. You can compute with Poisson point processes, chains in continuous time, renewal processes and branching processes. You can build Brownian motion, prove its path properties, compute the laws of its maxima and passage times, and prove Donsker's invariance principle. These skills open several roads.

## P6 Stochastic Calculus

A Brownian path has no derivative, so the calculus of N1 fails on it. P6 builds the stochastic integral against continuous semimartingales, proves Itô's formula, and solves stochastic differential equations, whose solutions are the diffusions. It starts from the martingales in continuous time, the strong Markov property and the reflection principle of Chapters 10 to 12, and its first chapter starts from the quadratic variation of Section 11.8. Dynkin's formula of Section 12.7 is its first example of a generator, and the Ornstein-Uhlenbeck process of Chapter 9 is its first diffusion. It goes on to Girsanov's theorem, local time, stochastic control and the formula of Black and Scholes. Its milestone is the formula of Feynman and Kac, which writes the solution of a parabolic equation as a mean over paths. It needs N7 Functional Analysis as well.

## P14 Mixing Times

Chapter 4 showed how many riffle shuffles mix a deck of 52 cards. Seven shuffles bring the total variation distance to a uniform order below 1/2, and eight bring it below 1/4. P14 asks the same question for many chains, with the comparison of chains and the mixing of spin systems. It shows the cutoff phenomenon: many chains go from unmixed to mixed in a window much shorter than the mixing time. It uses the coupling, the strong stationary times, the spectral gap and the conductance of Chapter 4. Its milestone is cutoff for the random walk on random regular graphs. It needs D3 Graph Theory as well.

## P10, P13 and P17

P10 Percolation and Lattice Models opens the edges of a lattice at random and asks when an infinite cluster appears. P13 Interacting Particles and KPZ Universality lets many particles jump on a lattice and studies the growth of random surfaces. Both build their models from the chains in continuous time of Chapter 6 and the Poisson clocks of Chapter 5. P17 Bayesian Nonparametrics puts a prior law on a space of functions or of laws. It uses the Gaussian processes of Chapter 9 and the Poisson point processes of Chapter 5, and it builds the Dirichlet process.

## C13, C23 and C24

C13 Monte Carlo Methods runs Markov chain Monte Carlo on general state spaces. It extends the ergodic theorem of Chapter 2, the Foster-Lyapunov criterion of Chapter 3 and the central limit theorem for chains of Section 7.8. C23 Mathematical Biology treats epidemics and structured populations. It uses the branching processes and the basic reproduction number of Chapter 8, and the renewal equation of Chapter 7. C24 Control Theory uses the Gaussian conditioning of Chapter 9 for the Kalman filter, and Brownian motion as the noise of its systems.

## D15 and D18

D15 Randomized Algorithms uses chains to sample and to count. It bounds the time of a sampler by the coupling and the conductance of Chapter 4, and it studies random walks on graphs with the harmonic functions of Chapter 3. D18 Random Graphs explores a random graph from one vertex, and the exploration is a branching process. It finds the giant component with the total progeny of Chapter 8.

## Books

Norris, Markov Chains, covers Chapters 2, 3 and 6 with many examples [@norris1997]. Durrett, Essentials of Stochastic Processes, treats chains, Poisson processes, renewal theory and queues at a lighter level [@durrett2016]. His Probability: Theory and Examples covers most of this book with full proofs [@durrett2019]. Levin, Peres and Wilmer, Markov Chains and Mixing Times, continues Chapter 4 [@levin2017]. Kingman, Poisson Processes, continues Chapter 5 [@kingman1993]. Mörters and Peres, Brownian Motion, continues Chapters 10 to 12 [@morters2010]. Billingsley, Convergence of Probability Measures, continues Chapter 13 to spaces of paths with jumps [@billingsley1999].
