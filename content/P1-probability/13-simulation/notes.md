---
title: Notes
---

## History

Georges-Louis Leclerc, Comte de Buffon, asked in 1777 for the probability that a needle thrown on a floor of parallel boards crosses a line [@buffon1777]. Later writers threw needles to estimate $\pi$, the first Monte Carlo estimates. The method got its name at Los Alamos after the war. Stanislaw Ulam played solitaire while he was ill in 1946, and asked for the probability of a win. He saw that random games on the new electronic computers could answer such questions, and John von Neumann made the idea into programs for the diffusion of neutrons. Nicholas Metropolis and Ulam published the first paper on the method in 1949 [@metropolis1949].

The computers needed random numbers. In 1955 the RAND Corporation printed a book of a million random digits, made with an electronic roulette wheel. Von Neumann proposed the middle-square method, which squares a number and keeps its middle digits, and he also gave the rejection method [@vonneumann1951]. He warned that anyone who uses arithmetic to produce random digits is in a state of sin. Derrick Lehmer proposed the multiplicative congruential generator in 1949 [@lehmer1951]. Linear congruential generators were the standard for forty years. George Marsaglia showed in 1968 that their tuples lie on planes [@marsaglia1968], and RANDU became the warning example. Makoto Matsumoto and Takuji Nishimura published the Mersenne Twister in 1998 [@matsumoto1998]. Melissa O'Neill published the PCG family in 2014 [@oneill2014]. Go 1.22 made PCG and ChaCha8 its generators in 2024.

George Box and Mervin Muller published their transform in 1958 [@box1958], and Marsaglia and Thomas Bray the polar method in 1964 [@marsaglia1964]. Alastair Walker found the alias method in 1974 and published it in 1977 [@walker1977]. Michael Vose gave the construction in linear time in 1991 [@vose1991]. Marsaglia and Wai Wan Tsang published the ziggurat method in 2000 [@marsaglia2000].

The Metropolis algorithm appeared in 1953, in a paper by Nicholas Metropolis, Arianna Rosenbluth, Marshall Rosenbluth, Augusta Teller and Edward Teller on the hard disk gas [@metropolis1953]. It ran on the MANIAC computer at Los Alamos. Keith Hastings extended it to proposals that are not symmetric in 1970 [@hastings1970]. Statisticians took up the method around 1990, when computers became fast enough for Bayesian models with many parameters. Karl Pearson introduced the chi-squared test in 1900 [@pearson1900], and Andrey Kolmogorov found the law of the largest distance in 1933 [@kolmogorov1933b]. Pierre L'Ecuyer and Richard Simard collected the modern tests of generators in TestU01 [@lecuyer2007].

## Where it goes

Monte Carlo methods are a tool of every science that computes. Physics simulates particles, finance prices options as expected payoffs, and engineering estimates the probability of a failure. The error $\sigma / \sqrt n$ does not depend on the dimension, and so Monte Carlo methods win over grids for integrals in many dimensions. Quasi-Monte Carlo methods replace the random points by sequences that fill the space more evenly, with errors near $1/n$ for smooth integrands.

Markov chain Monte Carlo is the main computational tool of Bayesian statistics. The Gibbs sampler updates one coordinate at a time from its conditional law, and Hamiltonian Monte Carlo uses the gradient of the log density to make long moves. The theory asks how fast a chain mixes, and the mixing times of Chapter 12 measure it [@levin2017]. Importance sampling (@exr:sim-importance) and splitting methods estimate the probabilities of rare events. Simulation of random processes in continuous time, such as Brownian motion and stochastic differential equations, builds on the samplers of this chapter and comes in P3.

## Further reading

Luc Devroye (1986) is the standard work on sampling from a given law, and it is free online [@devroye1986]. Donald Knuth (1997), Chapter 3, treats the uniform generators, the spectral test and the statistical tests in depth [@knuth1997]. Art Owen (2013) is a free modern book on Monte Carlo methods, with variance reduction and importance sampling [@owen2013]. Christian Robert and George Casella (2004) treat Monte Carlo methods for statistics, with the proofs for Markov chain Monte Carlo [@robert2004]. For chains on general state spaces, see Sean Meyn and Richard Tweedie (2009) [@meyn2009].

## Lean

Mathlib does not model pseudorandom generators or samplers, since a program with a fixed seed is a function and not a random variable. The theorems behind the samplers are statements about laws, and Mathlib can state them. The Lebesgue measure on $\mathbb{R}$ is `MeasureTheory.volume`, and `Real.volume_Ioc` gives the length of an interval, the fact behind @thm:inverse-transform that @exr:sim-lean proves. The law of a random variable is the pushforward `MeasureTheory.Measure.map`, and `ProbabilityTheory.cdf` is the distribution function of a law on $\mathbb{R}$. `MeasureTheory.pdf.IsUniform` says that a variable is uniform on a set. `ProbabilityTheory.gaussianReal` is the normal law on $\mathbb{R}$. Discrete laws are `PMF`, with `PMF.bind` for the composition of two random steps, as in the alias method. Mathlib has no quantile function, no Box-Muller theorem and no Metropolis algorithm; they are targets of the book's module.
