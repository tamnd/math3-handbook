---
title: Where to go next
---

You can now estimate an integral with an interval of known coverage, and say how many samples a given error needs. You can make random values with a given law, make their variance smaller, and judge an importance sampler by its weights. You can split a chain on a general space at a small set, prove that a Metropolis-Hastings chain converges at a geometric rate, and give an interval for its averages. You can run a particle filter and price an option with a multilevel estimator. These skills open several roads. The volumes below are not in the closure of this book, and some of them are not yet written.

## Uncertainty quantification

C27 Uncertainty Quantification, a later volume, will take C13 as a prerequisite. Its subject is equations whose coefficients are random, the surrogate models that replace an expensive solver, and Bayesian inverse problems, where the unknown is a function. For these problems the multilevel estimators of Chapter 11 and the randomized lattice rules of Chapter 5 give the means. The chains of Chapters 7 and 8 sample the laws of the unknowns, and the particle filters of Chapter 10 follow them in time. Sections 5.8 and 11.7 state results on equations with random coefficients, and C27 is their place.

## Diffusions

P6 Stochastic Calculus builds the stochastic integral, proves Itô's formula and solves stochastic differential equations. Chapter 9 of this book describes the Langevin diffusion in words, as the limit of its own algorithm. With the tools of P6, the diffusion itself can be studied: its generator, and the equation of Fokker and Planck for its law. Chapter 11 of this book treats only equations with additive noise. P6 gives the scheme of Euler and Maruyama for general noise, and the formula of Feynman and Kac in continuous time. Chapters 9 and 11 are the best preparation.

## Exact sampling and counting

D15 Randomized Algorithms studies chains on finite sets with a computer scientist's view. It has the Metropolis chain and Glauber dynamics on graphs, path coupling, and the samplers by coupling from the past, which output a value with the exact law. It uses fast samplers to count approximately, for example the colorings of a graph. D15 uses the median trick of Section 1.4, and its couplings go further than those of Section 8.9. Chapters 1, 7 and 8 help most.

## Concentration and functional inequalities

P8 High-Dimensional Probability proves concentration inequalities for functions of many independent variables. It has sub-Gaussian norms, the inequality of Bernstein, empirical measures and log-Sobolev inequalities. Section 9.4 of this book states the rates of the Langevin algorithm under a log-Sobolev inequality, and P8 gives the tools to prove them. The bounds of Hoeffding and of the median of means in Section 1.4 are its first examples. Chapters 1 and 9 help most.

## Optimal transport

N21, a later volume on optimal transport, will study the Wasserstein distances for their own sake. Chapter 9 of this book defines the distance $W_2$ by couplings and uses it only to measure the error of the Langevin algorithm. Optimal transport also views the Langevin diffusion as a gradient flow of the relative entropy, and this view leads to rates of the kind that Chapter 9 states.

## Symplectic integrators

C8 Classical Mechanics studies Hamilton's equations, phase space and the volume theorem of Liouville. It builds the method of Störmer and Verlet as a symplectic integrator. Section 9.6 of this book proves by hand the two facts that Hamiltonian Monte Carlo needs: the leapfrog map keeps volume, and it is reversible. C8 proves more: the map is symplectic. Chapter 9 is the link.

## Statistics of simulation output

P2 Statistics and P7 Mathematical Statistics study estimators, intervals and tests in general. The intervals of Chapter 1, the batch means of Section 8.9 and the effective sample size of Section 4.5 are special cases. P7 has the median of means as an estimator for heavy tails. P2 has the delta method, which gives another proof of the limit law of Section 4.3. Questions about MCMC output beyond the variance estimate, such as when to stop a chain and how to test its convergence, belong there. Chapters 1, 4 and 8 help most.

## Books

[@robert2004] covers sampling, Monte Carlo integration, variance reduction and Markov chain Monte Carlo for statisticians, with proofs of convergence. [@owen2013] is a free book on Monte Carlo methods, from uniform generators to variance reduction and importance sampling. [@meyn2009] is the research text on chains on general spaces, with drift conditions, Harris recurrence and the central limit theorem of Chapter 8 in full generality.

Six more works go further in one direction each. The book of Asmussen and Glynn, Stochastic Simulation (2007), treats simulation from the view of applied probability, with rare events and estimators of derivatives. Glasserman's Monte Carlo Methods in Financial Engineering (2003) is the reference for Chapters 3 and 4 in finance, and it treats the discretization of paths, where Chapter 11 starts. The book of Chopin and Papaspiliopoulos, An Introduction to Sequential Monte Carlo (2020), extends Chapter 10. The book of Douc, Moulines, Priouret and Soulier, Markov Chains (2018), proves the theory of Chapters 6 and 8 with full generality. The survey of Dick, Kuo and Sloan, High-dimensional integration: the quasi-Monte Carlo way (Acta Numerica, 2013), extends Chapter 5. The draft book of Sinho Chewi on the complexity of log-concave sampling extends Chapter 9, with the distances of optimal transport and the inequalities of P8.
