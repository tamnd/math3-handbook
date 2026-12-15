---
title: Notes
---

## History

Georges-Louis Leclerc, Comte de Buffon, asked in 1777 for the probability that a needle thrown on a floor of parallel boards crosses a line [@buffon1777]. The Monte Carlo method got its name at Los Alamos after the war, where Stanislaw Ulam and John von Neumann used random games on the new computers for the diffusion of neutrons. Nicholas Metropolis and Ulam published the first paper on the method in 1949 [@metropolis1949].

The computers needed random numbers. Von Neumann proposed the middle-square method and the rejection method [@vonneumann1951], and Derrick Lehmer the multiplicative congruential generator in 1949 [@lehmer1951]. Linear congruential generators were the standard for forty years, until George Marsaglia showed in 1968 that their tuples lie on planes [@marsaglia1968]. Makoto Matsumoto and Takuji Nishimura published the Mersenne Twister in 1998 [@matsumoto1998], and Melissa O'Neill the PCG family in 2014 [@oneill2014].

George Box and Mervin Muller published their transform in 1958 [@box1958], and Marsaglia and Thomas Bray the polar method in 1964 [@marsaglia1964]. Alastair Walker found the alias method in 1974 and published it in 1977 [@walker1977]. Michael Vose gave the construction in linear time in 1991 [@vose1991]. Marsaglia and Wai Wan Tsang published the ziggurat method in 2000 [@marsaglia2000].

The Metropolis algorithm appeared in 1953 [@metropolis1953], and Keith Hastings extended it to proposals that are not symmetric in 1970 [@hastings1970]. Karl Pearson introduced the chi-squared test in 1900 [@pearson1900], and Andrey Kolmogorov found the law of the largest distance in 1933 [@kolmogorov1933b]. Pierre L'Ecuyer and Richard Simard collected the modern tests of generators in TestU01 [@lecuyer2007].

## Where it goes

Monte Carlo methods are a tool of every science that computes. Their error $\sigma / \sqrt n$ does not depend on the dimension, so they win over grids for integrals in many dimensions. Quasi-Monte Carlo methods replace the random points by sequences that fill the space more evenly.

Markov chain Monte Carlo is the main computational tool of Bayesian statistics, and the mixing times of Chapter 12 measure how fast a chain mixes [@levin2017]. Importance sampling (@exr:sim-importance) estimates the probabilities of rare events. Simulation of processes in continuous time, such as Brownian motion, comes in P3.

## Further reading

Luc Devroye (1986) is the standard work on sampling from a given law, and it is free online [@devroye1986]. Donald Knuth (1997), Chapter 3, treats the uniform generators, the spectral test and the statistical tests in depth [@knuth1997]. Art Owen (2013) is a free modern book on Monte Carlo methods, with variance reduction and importance sampling [@owen2013]. Christian Robert and George Casella (2004) treat Monte Carlo methods for statistics, with the proofs for Markov chain Monte Carlo [@robert2004]. For chains on general state spaces, see Sean Meyn and Richard Tweedie (2009) [@meyn2009].

## Lean

Mathlib does not model pseudorandom generators, since a program with a fixed seed is a function and not a random variable. It can state the theorems behind the samplers. The Lebesgue measure is `MeasureTheory.volume`, and `Real.volume_Ioc` gives the length of an interval, the fact behind @thm:inverse-transform that @exr:sim-lean proves. `ProbabilityTheory.cdf` is the distribution function of a law on $\mathbb{R}$, and discrete laws are `PMF`. Mathlib has no quantile function, no Box-Muller theorem and no Metropolis algorithm.
