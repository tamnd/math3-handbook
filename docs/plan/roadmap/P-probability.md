# Shelf P: Probability and statistics

Shelf P holds probability theory and stochastic processes (MSC 60), statistics (MSC 62), and information and coding theory (MSC 94). It starts with P1 in the first year, builds measure-theoretic probability, stochastic processes and the first statistics in the undergraduate years, reaches four graduate volumes (information theory, stochastic calculus, mathematical statistics and high-dimensional probability), and ends with eleven research volumes, each on one active field. Codes P1 to P11 come from the first roadmap; P12 to P19 are new. Inside each level the volumes are in code order; the level is always read from the block, never from the code.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages |
| --- | --- | --- | --- | --- | --- |
| P1 | Probability | undergraduate | 1 | N1, D1 | 450 |
| P2 | Statistics | undergraduate | 2 | P1, N2, A2 | 450 |
| P3 | Probability Theory | undergraduate | 3 | P1, N6 | 557 |
| P4 | Stochastic Processes | undergraduate | 4 | P3 | 455 |
| P5 | Information Theory | graduate | | P1, N3 | 475 |
| P6 | Stochastic Calculus | graduate | | P4, N7 | 415 |
| P7 | Mathematical Statistics | graduate | | P2, P8 | 452 |
| P8 | High-Dimensional Probability | graduate | | P3, N7 | 400 |
| P9 | Random Matrices | research | | P8, N5 | 400 |
| P10 | Percolation and Lattice Models | research | | P4, N5 | 400 |
| P11 | Stochastic PDE | research | | P6, N11 | 400 |
| P12 | Schramm-Loewner Evolution and Liouville Quantum Gravity | research | | P6, P10 | 400 |
| P13 | Interacting Particles and KPZ Universality | research | | P4, P9 | 400 |
| P14 | Mixing Times | research | | P4, D3 | 350 |
| P15 | High-Dimensional Statistics | research | | P7 | 450 |
| P16 | Causal Inference | research | | P7 | 400 |
| P17 | Bayesian Nonparametrics | research | | P4, P7 | 400 |
| P18 | Distribution-Free Inference | research | | P7 | 350 |
| P19 | Modern Coding Theory | research | | P5, D5 | 400 |

Totals: 19 volumes, 8,004 pages; by level: undergraduate 4 volumes and 1,912 pages (year 1: 1 volume, 450 pages; year 2: 1 volume, 450 pages; year 3: 1 volume, 557 pages; year 4: 1 volume, 455 pages), graduate 4 volumes and 1,742 pages, research 11 volumes and 4,350 pages.

## Undergraduate

### P1 Probability

```yaml
code: P1
title: Probability
slug: probability
level: undergraduate
year: 1
prereqs: [N1, D1]
pages: 450
msc: [60A, 60E, 60F, 60J]
status: released
```

**Why read it.** Probability is the mathematics of uncertainty, and every science uses it. This volume teaches you to build a probability model, to compute with random variables, their distributions and expectations, and to prove the two laws that make averages predictable: the law of large numbers and the central limit theorem. It also gives you Markov chains and simulation, so that you can test each answer on a computer.

**Milestone.** The central limit theorem for independent identically distributed variables with a moment generating function finite near 0, proved by Taylor expansion of the moment generating function (05_year_one.md, chapter 11).

**Chapters.** See 05_year_one.md.

**Sources.** Grimmett and Welsh, Probability: An Introduction (2nd ed., 2014); Ross, A First Course in Probability (10th ed., 2019); Blitzstein and Hwang, Introduction to Probability (2nd ed., 2019).

**Mathlib.** `Mathlib/Probability` (`ProbabilityMassFunction`, `Distributions`, `Moments`, `Independence`, `StrongLaw.lean`, `CentralLimitTheorem.lean`, `BorelCantelli.lean`, `CDF.lean`); finite Markov chains have little support.

### P2 Statistics

```yaml
code: P2
title: Statistics
slug: statistics
level: undergraduate
year: 2
prereqs: [P1, N2, A2]
pages: 450
msc: [62F, 62J, 62G]
status: released
```

**Why read it.** Statistics turns data into conclusions and says how far they can be trusted. This volume teaches the main methods (estimation, confidence intervals, tests, regression, Bayesian updating, the bootstrap) with the theorems that justify them, so that you know what a p-value or a confidence interval does and does not say.

**Milestone.** The normal linear model: the Gauss-Markov theorem and Cochran's theorem, which give the exact distribution of the F statistic in regression and the analysis of variance.

**Chapters.** 1 Data and descriptive statistics; 2 Sampling distributions: chi-square, t and F; 3 Point estimation: bias, variance and consistency; 4 Maximum likelihood; 5 Confidence intervals; 6 Hypothesis tests and p-values; 7 Bayesian inference with conjugate priors; 8 Rank and permutation tests; 9 The bootstrap; 10 Least squares regression; 11 The analysis of variance; 12 The normal linear model: Gauss-Markov and Cochran.

**Sources.** Casella and Berger, Statistical Inference (2nd ed., 2002); Rice, Mathematical Statistics and Data Analysis (3rd ed., 2007); Wasserman, All of Statistics (2004).

**Mathlib.** `Mathlib/Probability/Distributions` (`Gaussian`, `Gamma.lean`, `Beta.lean`), `Mathlib/Probability/Decision` (`Risk`, `BayesEstimator.lean`); statistical procedures have little support.

### P3 Probability Theory

```yaml
code: P3
title: Probability Theory
slug: probability-theory
level: undergraduate
year: 3
prereqs: [P1, N6]
pages: 557
msc: [60A, 60F, 60G]
status: released
```

**Why read it.** P1 stated several theorems in general but proved them in two cases. With the Lebesgue integral of N6, this volume proves them all, and it adds the tools that the rest of probability rests on: weak convergence, characteristic functions, conditional expectation and martingales.

**Milestone.** Doob's martingale convergence theorem, with uniform integrability and its first uses: Lévy's upward theorem and a martingale proof of Kolmogorov's 0-1 law.

**Chapters.** 1 Probability spaces, random variables and laws on measure-theoretic ground; 2 Expectation as an integral and the convergence theorems; 3 Independence, product measures and Kolmogorov's 0-1 law; 4 The strong law in general: Kolmogorov's three series theorem and Etemadi's proof; 5 Weak convergence, tightness and Prokhorov's theorem; 6 Characteristic functions and Lévy's continuity theorem; 7 The Lindeberg-Feller central limit theorem; 8 Large deviations and Cramér's theorem; 9 Conditional expectation by the Radon-Nikodym theorem; 10 Discrete-time martingales and optional stopping; 11 Martingale convergence.

**Sources.** Durrett, Probability: Theory and Examples (5th ed., 2019); Williams, Probability with Martingales (1991); Billingsley, Probability and Measure (anniversary ed., 2012).

**Mathlib.** `Mathlib/Probability` (`StrongLaw.lean`, `Independence/ZeroOne.lean`, `ConditionalExpectation.lean`, `Martingale` with `Convergence.lean`, `OptionalStopping.lean` and `Upcrossing.lean`, `CentralLimitTheorem.lean`, `Moments/Tilted.lean`), `Mathlib/MeasureTheory/Measure/CharacteristicFunction`, `Mathlib/MeasureTheory/Measure/Portmanteau.lean`, `Mathlib/MeasureTheory/Measure/LevyProkhorovMetric.lean`; Cramér's theorem has little support.

### P4 Stochastic Processes

```yaml
code: P4
title: Stochastic Processes
slug: stochastic-processes
level: undergraduate
year: 4
prereqs: [P3]
pages: 455
msc: [60J, 60G, 60K]
status: released
```

**Why read it.** A stochastic process is a random quantity that changes in time: a queue, a population, a stock price, a particle in water. This volume builds the main processes (Markov chains in discrete and continuous time, Poisson and renewal processes, branching and Gaussian processes) and Brownian motion, the process that all random walks look like from far away.

**Milestone.** Donsker's invariance principle: a random walk with finite variance, rescaled in space and time, converges in law to Brownian motion in the space of continuous functions.

**Chapters.** 1 The Kolmogorov extension theorem; 2 Markov chains on countable spaces: positive recurrence and the ergodic theorem proved; 3 Harmonic functions, martingales and Foster-Lyapunov criteria; 4 Mixing: total variation, coupling, spectral gap and conductance, a first look; 5 Poisson processes; 6 Continuous-time Markov chains and queues; 7 Renewal theory; 8 Branching processes; 9 Gaussian processes; 10 The construction of Brownian motion; 11 Path properties of Brownian motion; 12 Continuous-time martingales, the strong Markov property and the reflection principle; 13 Donsker's invariance principle.

**Sources.** Norris, Markov Chains (1997); Durrett, Essentials of Stochastic Processes (3rd ed., 2016); Mörters and Peres, Brownian Motion (2010).

**Mathlib.** `Mathlib/Probability/Kernel/IonescuTulcea`, `Mathlib/Probability/Process` (`Kolmogorov.lean`, `Filtration.lean`, `Stopping.lean`, `HittingTime.lean`), `Mathlib/Probability/BrownianMotion`, `Mathlib/Probability/Distributions/Gaussian/IsGaussianProcess`, `Mathlib/Probability/Distributions/Poisson`; Markov chains, renewal theory and Donsker's theorem have little support.

## Graduate

### P5 Information Theory

```yaml
code: P5
title: Information Theory
slug: information-theory
level: graduate
prereqs: [P1, N3]
pages: 475
msc: [94A, 62B]
status: released
```

**Why read it.** Entropy measures how much a message can be compressed, and capacity measures how fast it can be sent through noise. Shannon proved in 1948 that both limits can be reached, and the proof (random codes, typical sets, Fano's inequality) is a method that statistics, combinatorics and learning theory now use. This volume is also the home of entropy for the rest of the library.

**Milestone.** Shannon's channel coding theorem: every rate below capacity is achievable with error probability tending to 0 (by random coding and joint typicality), and no rate above it is (by Fano's inequality), with the source-channel separation theorem as a corollary.

**Chapters.** 1 Entropy and its chain rule; 2 Relative entropy, mutual information and data processing; 3 Information inequalities: Han, Shearer and entropy in combinatorics; 4 The asymptotic equipartition property; 5 Lossless source coding: Kraft's inequality, Huffman and arithmetic codes; 6 Universal coding and the Lempel-Ziv algorithms; 7 Channel capacity; 8 Fano's inequality and the converse; 9 Shannon's channel coding theorem and source-channel separation; 10 Differential entropy and the Gaussian channel; 11 Rate distortion theory; 12 Multiple access and broadcast channels.

**Recent research.** Arıkan (2009) built polar codes, the first explicit codes with efficient decoding proved to reach capacity on binary symmetric memoryless channels, and they were chosen for 5G control channels in 2016. Polyanskiy, Poor and Verdú (2010) found the exact second-order rate at finite blocklength. Reed-Muller codes were shown to reach capacity on the erasure channel (Kudekar and others, 2017) and on all binary symmetric memoryless channels (Abbe and Sandon, 2023). Entropy gave short proofs in combinatorics: Gilmer's union-closed bound (2022) and the polynomial Freiman-Ruzsa theorem (2023, D8). As of December 2026 no refereed proof is known of the Courtade-Kumar conjecture on the most informative Boolean function; a preprint of OpenAI of September 2026 claims one.

**Sources.** Cover and Thomas, Elements of Information Theory (2nd ed., 2006); Csiszár and Körner, Information Theory: Coding Theorems for Discrete Memoryless Systems (2nd ed., 2011); Polyanskiy and Wu, Information Theory: From Coding to Learning (2025).

**Mathlib.** `Mathlib/InformationTheory/KullbackLeibler` (`Basic.lean`, `ChainRule.lean`, `DataProcessing.lean`), `Mathlib/InformationTheory/Coding` (`Kraft.lean`, `KraftMcMillan.lean`), `Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean`; Shannon entropy of a general random variable and channel coding have little support.

### P6 Stochastic Calculus

```yaml
code: P6
title: Stochastic Calculus
slug: stochastic-calculus
level: graduate
prereqs: [P4, N7]
pages: 415
msc: [60H, 60J]
status: writing
```

**Why read it.** Brownian paths have no derivative, so ordinary calculus fails on them. Itô's calculus replaces it, and with it you can solve stochastic differential equations, change the probability measure, price an option and write the solution of a parabolic PDE as an expectation.

**Milestone.** The Feynman-Kac formula: the solution of a parabolic equation with a potential is an expectation over the paths of the diffusion with the corresponding generator.

**Chapters.** 1 Quadratic variation and continuous semimartingales; 2 The Itô integral; 3 Itô's formula; 4 Lévy's characterization and the Burkholder-Davis-Gundy inequalities; 5 Strong solutions of stochastic differential equations; 6 Weak solutions and the martingale problem; 7 Girsanov's theorem; 8 Martingale representation; 9 Local time and Tanaka's formula; 10 Stochastic control and the Hamilton-Jacobi-Bellman equation; 11 The Black-Scholes model; 12 Diffusions, generators and the Feynman-Kac formula.

**Recent research.** Lyons's rough paths (1998) and Hairer's regularity structures (2014; Fields Medal 2014) extend stochastic calculus to equations that Itô's theory cannot treat (P11). Gatheral, Jaisson and Rosenbaum (2018) found that volatility in markets is rough, which started the study of models driven by fractional Brownian motion with small Hurst index. Mean field games, introduced by Lasry and Lions (2007) and by Huang, Malhamé and Caines, are studied by the master equation of Cardaliaguet, Delarue, Lasry and Lions (2019). Score-based diffusion models for generating images (2021) rest on the time reversal of diffusions (Anderson, 1982), and their convergence is an active field.

**Sources.** Karatzas and Shreve, Brownian Motion and Stochastic Calculus (2nd ed., 1991); Revuz and Yor, Continuous Martingales and Brownian Motion (3rd ed., 1999); Le Gall, Brownian Motion, Martingales, and Stochastic Calculus (2016).

**Mathlib.** `Mathlib/Probability/BrownianMotion`, `Mathlib/Probability/Process` (`Predictable.lean`, `Stopping.lean`, `LocalProperty.lean`), `Mathlib/Probability/Martingale`; the Itô integral has little support.

### P7 Mathematical Statistics

```yaml
code: P7
title: Mathematical Statistics
slug: mathematical-statistics
level: graduate
prereqs: [P2, P8]
pages: 452
msc: [62F, 62C, 62G, 62E]
status: released
```

**Why read it.** Which estimator is best, and best in what sense? Mathematical statistics answers with decision theory and asymptotics: it gives lower bounds that no method can beat and shows which methods reach them. This volume is the base of every research volume on statistics in this shelf.

**Milestone.** The Hájek-Le Cam convolution theorem and the local asymptotic minimax theorem for locally asymptotically normal models: no regular estimator beats the efficient one, and the maximum likelihood estimator reaches the bound.

**Chapters.** 1 Statistical models, sufficiency and exponential families; 2 Decision theory: risk, admissibility, Bayes and minimax rules; 3 Unbiased estimation and the Cramér-Rao bound; 4 Tests: the Neyman-Pearson lemma and uniformly most powerful tests; 5 M-estimators and Z-estimators; 6 The delta method and the Wilks theorem; 7 Empirical processes and Glivenko-Cantelli and Donsker classes; 8 Nonparametric estimation and minimax lower bounds by Le Cam, Fano and Assouad; 9 Multiple testing and the Benjamini-Hochberg procedure; 10 Contiguity and local asymptotic normality; 11 The Bernstein-von Mises theorem; 12 The convolution theorem and local asymptotic minimax.

**Recent research.** Lugosi and Mendelson (2019) built mean estimators with sub-Gaussian error under only a second moment, and Diakonikolas, Kamath, Kane, Li, Moitra and Stewart (2016) and Lai, Rao and Vempala (2016) gave the first efficient robust estimators in high dimension. Duchi, Jordan and Wainwright (2018) found the minimax rates under local differential privacy. Barber and Candès (2015) controlled the false discovery rate with knockoffs (P18). The Bernstein-von Mises theorem for semiparametric and nonparametric models is still an active field (P17).

**Sources.** van der Vaart, Asymptotic Statistics (1998); Lehmann and Casella, Theory of Point Estimation (2nd ed., 1998); Lehmann and Romano, Testing Statistical Hypotheses (4th ed., 2022).

**Mathlib.** `Mathlib/Probability/Decision` (`Risk`, `BayesEstimator.lean`), `Mathlib/Probability/Kernel`; most of statistics has little support.

### P8 High-Dimensional Probability

```yaml
code: P8
title: High-Dimensional Probability
slug: high-dimensional-probability
level: graduate
prereqs: [P3, N7]
pages: 400
msc: [60E, 60B, 60G]
status: released
```

**Why read it.** In high dimension, random objects are more predictable than in low dimension: a Lipschitz function of many independent variables is almost constant, and a random matrix has a predictable norm. This volume gives the tools that make such statements exact, and modern statistics, learning theory and random matrix theory use them all.

**Milestone.** Talagrand's majorizing measure theorem: the expected supremum of a Gaussian process is equal, up to universal constants, to the gamma_2 functional of its index set, by generic chaining.

**Chapters.** 1 Sub-Gaussian and sub-exponential variables and Bernstein's inequality; 2 Random vectors in high dimensions; 3 Concentration of measure on the sphere and in Gauss space; 4 Talagrand's convex distance inequality; 5 Log-Sobolev inequalities and the entropy method of Herbst; 6 Random matrices and epsilon-nets; 7 Matrix concentration inequalities; 8 Gaussian comparison: Slepian, Sudakov-Fernique and Gordon; 9 VC dimension and uniform laws; 10 Chaining and Dudley's inequality; 11 Applications: covariance estimation and sparse recovery; 12 Generic chaining and the majorizing measure theorem.

**Recent research.** Talagrand received the Abel Prize in 2024, in part for this theory. Chen (2021) proved that the Kannan-Lovász-Simonovits constant grows more slowly than any power of the dimension, Klartag (2023) improved the bound to a power of log n, and Klartag and Lehec (2024), building on work of Guan, proved Bourgain's slicing conjecture. Bandeira, Boedihardjo and van Handel (2023) found sharp matrix concentration inequalities through intrinsic freeness. Park and Pham (2022) proved Talagrand's selector process conjecture. The Kannan-Lovász-Simonovits conjecture itself is open.

**Sources.** Vershynin, High-Dimensional Probability (2018); Boucheron, Lugosi and Massart, Concentration Inequalities (2013); Talagrand, Upper and Lower Bounds for Stochastic Processes (2nd ed., 2021).

**Mathlib.** `Mathlib/Probability/Moments/SubGaussian.lean`, `Mathlib/Probability/Distributions/Gaussian` (including `Fernique.lean`), `Mathlib/Probability/Moments/MGFAnalytic.lean`; chaining and matrix concentration have little support.

## Research

### P9 Random Matrices

```yaml
code: P9
title: Random Matrices
slug: random-matrices
level: research
prereqs: [P8, N5]
pages: 400
msc: [60B, 15B, 46L]
status: planned
```

**Why read it.** The eigenvalues of a large random matrix follow laws that do not depend on the law of the entries, and the same laws appear in nuclear physics, in the zeros of the zeta function and in growth models. This volume proves the global laws and brings you to the central result of the field since 2010: local universality.

**Milestone.** Bulk universality for Wigner matrices (Erdős, Schlein and Yau; Tao and Vu; around 2011): the local eigenvalue statistics in the bulk of the spectrum are those of the Gaussian ensembles, by the local semicircle law and Dyson Brownian motion.

**Chapters.** 1 The Wigner semicircle law by moments; 2 The Stieltjes transform; 3 The Marchenko-Pastur law; 4 Gaussian ensembles and their determinantal structure; 5 Orthogonal polynomials and the sine kernel; 6 The Tracy-Widom distribution; 7 Free probability; 8 The circular law; 9 The local semicircle law; 10 Dyson Brownian motion; 11 Bulk universality.

**Recent research.** Tao and Vu (2010) proved the circular law under a second moment. Tikhomirov (2020) proved that a random n by n sign matrix is singular with probability (1/2 + o(1))^n. Bordenave and Collins (2019) proved strong convergence for random permutation matrices, and Hide and Magee (2023) used strong convergence to show that random covers of hyperbolic surfaces have near-optimal spectral gap. Cipolloni, Erdős and Schröder proved eigenstate thermalization for Wigner matrices (2021). Delocalization of eigenvectors of random band matrices in the expected range of band widths was proved in work of 2024 and 2025.

**Sources.** Anderson, Guionnet and Zeitouni, An Introduction to Random Matrices (2010); Erdős and Yau, A Dynamical Approach to Random Matrix Theory (2017); Tao, Topics in Random Matrix Theory (2012).

**Mathlib.** `Mathlib/LinearAlgebra/Matrix/Hermitian.lean`, `Mathlib/Analysis/Matrix/Spectrum.lean`; random matrices have little support.

### P10 Percolation and Lattice Models

```yaml
code: P10
title: Percolation and Lattice Models
slug: percolation-and-lattice-models
level: research
prereqs: [P4, N5]
pages: 400
msc: [60K, 82B]
status: planned
```

**Why read it.** Percolation and the Ising model are the simplest models of a phase transition: a small change in one parameter changes the global behaviour of the system. This volume proves where the transitions are and how sharp they are, and ends with the theorem that critical planar percolation is conformally invariant.

**Milestone.** Smirnov's theorem (2001): crossing probabilities of critical site percolation on the triangular lattice converge to Cardy's formula, and the scaling limit is conformally invariant.

**Chapters.** 1 Bond percolation and the phase transition; 2 Correlation inequalities and the BK inequality; 3 Russo's formula and sharp thresholds; 4 The Harris-Kesten theorem: p_c = 1/2 on Z^2; 5 Sharpness of the phase transition; 6 Uniqueness of the infinite cluster; 7 The Ising model and Peierls's argument; 8 The random cluster model; 9 Parafermionic observables and the connective constant of the hexagonal lattice; 10 Uniform spanning trees and Wilson's algorithm; 11 Cardy's formula and conformal invariance.

**Recent research.** Duminil-Copin and Smirnov (2012) proved that the connective constant of the hexagonal lattice is sqrt(2 + sqrt 2). Duminil-Copin and Tassion (2016) gave a short proof of sharpness, and Duminil-Copin, Raoufi and Tassion (2019) proved sharpness for random cluster and Potts models with the OSSS inequality. Aizenman, Duminil-Copin and Sidoravicius (2015) proved that the 3D Ising phase transition is continuous, and Aizenman and Duminil-Copin (2021) proved marginal triviality of the 4D Ising and phi^4 models. Duminil-Copin, Kozlowski, Krachun, Manolescu and Oulamara (2020) proved rotational invariance of critical planar random cluster models. Duminil-Copin, Goswami, Raoufi, Severo and Yadin (2020) proved p_c < 1 on transitive graphs of superlinear growth, and Easo and Hutchcroft (2023) proved Schramm's locality conjecture. Duminil-Copin received the Fields Medal in 2022. As of December 2026 no refereed proof is known that the phase transition of 3D percolation is continuous; a preprint of OpenAI of September 2026 claims one on the cubic lattice.

**Sources.** Grimmett, Percolation (2nd ed., 1999); Bollobás and Riordan, Percolation (2006); Friedli and Velenik, Statistical Mechanics of Lattice Systems (2017).

**Mathlib.** Little support.

### P11 Stochastic PDE

```yaml
code: P11
title: Stochastic PDE
slug: stochastic-pde
level: research
prereqs: [P6, N11]
pages: 400
msc: [60H, 35R]
status: planned
```

**Why read it.** Many models of physics are PDEs driven by noise so rough that their nonlinear terms have no meaning as written. Since 2013 two theories, regularity structures and paracontrolled distributions, give them meaning by renormalization. This volume builds the theory from white noise to the construction of the dynamical Phi^4_3 model.

**Milestone.** The local well-posedness of the dynamical Phi^4_3 model by regularity structures and renormalization (Hairer, 2014), with global existence from Mourrat and Weber (2017).

**Chapters.** 1 White noise and Gaussian fields; 2 Linear stochastic PDE and mild solutions; 3 The stochastic heat equation; 4 Wick products and Gaussian chaos; 5 Rough paths; 6 Controlled rough paths and rough differential equations; 7 The KPZ equation through the Cole-Hopf transform; 8 Paracontrolled distributions; 9 Regularity structures: models and modelled distributions; 10 Renormalization and the BPHZ theorem; 11 The dynamical Phi^4_3 model.

**Recent research.** Hairer (2013) solved the KPZ equation by rough paths and built the theory of regularity structures (2014). Gubinelli, Imkeller and Perkowski (2015) introduced paracontrolled distributions. Gubinelli and Perkowski (2018) proved uniqueness of energy solutions of KPZ. Mourrat and Weber (2017) proved that Phi^4_3 comes down from infinity. Bruned, Hairer and Zambotti (2019) built the algebraic renormalization of regularity structures, and Chandra, Chevyrev, Hairer and Shen (2022) built the Langevin dynamics of 2D Yang-Mills theory.

**Sources.** Friz and Hairer, A Course on Rough Paths (2nd ed., 2020); Da Prato and Zabczyk, Stochastic Equations in Infinite Dimensions (2nd ed., 2014); Hairer, A theory of regularity structures (Invent. Math., 2014).

**Mathlib.** Little support.

### P12 Schramm-Loewner Evolution and Liouville Quantum Gravity

```yaml
code: P12
title: Schramm-Loewner Evolution and Liouville Quantum Gravity
slug: sle-and-lqg
level: research
prereqs: [P6, P10]
pages: 400
msc: [60J, 60D, 82B, 30C]
status: planned
```

**Why read it.** The scaling limits of critical planar models are random curves and random surfaces with conformal symmetry. Schramm-Loewner evolution describes the curves, and Liouville quantum gravity describes the surfaces. This volume builds both and shows that one random surface, the Brownian map, comes out of two different constructions.

**Milestone.** The equivalence of Liouville quantum gravity with gamma = sqrt(8/3) and the Brownian map (Miller and Sheffield, 2020 and 2021), with the LQG metric of Gwynne and Miller for all gamma in (0, 2).

**Chapters.** 1 Conformal maps and the Loewner equation; 2 SLE_kappa: definition and phases; 3 Locality and restriction; 4 SLE_6 and the interfaces of percolation; 5 Loop-erased random walk, uniform spanning trees and SLE_2 and SLE_8; 6 The Gaussian free field; 7 Level lines of the free field and imaginary geometry; 8 Liouville quantum gravity measures; 9 Random planar maps and the Brownian map; 10 Mating of trees; 11 The LQG metric; 12 LQG with gamma = sqrt(8/3) is the Brownian map.

**Recent research.** Le Gall (2013) and Miermont (2013) proved that random quadrangulations converge to the Brownian map. Duplantier, Miller and Sheffield (2021) built the mating of trees bijection. Kupiainen, Rhodes and Vargas (2020) proved the DOZZ formula for Liouville conformal field theory, and Guillarmou, Kupiainen, Rhodes and Vargas proved the conformal bootstrap for it. Ding, Dubédat, Dunlap and Falconet (2020) proved tightness of Liouville first passage percolation, and Gwynne and Miller (2021) proved existence and uniqueness of the LQG metric. As of December 2026 no refereed proof is known that most natural random planar map models converge to LQG under conformal embedding. Preprints of OpenAI of September 2026 claim it for critical Fortuin-Kasteleyn maps with q at most 4.

**Sources.** Lawler, Conformally Invariant Processes in the Plane (2005); Berestycki and Powell, Gaussian Free Field and Liouville Quantum Gravity (2025); Le Gall and Miermont, Scaling limits of random trees and planar maps (Clay Math. Proc., 2012).

**Mathlib.** Little support.

### P13 Interacting Particles and KPZ Universality

```yaml
code: P13
title: Interacting Particles and KPZ Universality
slug: kpz-universality
level: research
prereqs: [P4, P9]
pages: 400
msc: [60K, 82C, 60B]
status: planned
```

**Why read it.** Growing interfaces, traffic and random polymers share one law of fluctuations, with exponents 1/3 and 2/3 and limits from random matrix theory. This volume goes from particle systems to the exact formulas of integrable probability and to the universal limit objects found between 2016 and 2023.

**Milestone.** The KPZ fixed point (Matetski, Quastel and Remenik, 2021) and the directed landscape (Dauvergne, Ortmann and Virág, 2022): the universal scaling limits of models in the KPZ class, with the convergence of TASEP to the KPZ fixed point.

**Chapters.** 1 Interacting particle systems and their graphical construction; 2 The exclusion process and its invariant measures; 3 Hydrodynamic limits and the Burgers equation; 4 The contact process; 5 Last passage percolation and exact formulas; 6 Johansson's theorem: Tracy-Widom fluctuations in TASEP; 7 Determinantal point processes and the Airy kernel; 8 The KPZ equation and the 1:2:3 scaling; 9 Integrable models: q-TASEP and the stochastic six-vertex model; 10 Airy processes; 11 The directed landscape; 12 The KPZ fixed point.

**Recent research.** Borodin and Corwin (2014) built Macdonald processes, and Borodin, Corwin and Gorin (2016) found the stochastic six-vertex model. Matetski, Quastel and Remenik (2021) built the KPZ fixed point, and Dauvergne, Ortmann and Virág (2022) built the directed landscape. Quastel and Sarkar (2023) and Virág proved that the KPZ equation converges to the KPZ fixed point. Universality of the KPZ fixed point for non-integrable models is open.

**Sources.** Liggett, Interacting Particle Systems (1985); Romik, The Surprising Mathematics of Longest Increasing Subsequences (2015); Corwin, The Kardar-Parisi-Zhang equation and universality class (Random Matrices Theory Appl., 2012).

**Mathlib.** Little support.

### P14 Mixing Times

```yaml
code: P14
title: Mixing Times
slug: mixing-times
level: research
prereqs: [P4, D3]
pages: 350
msc: [60J, 05C, 68W]
status: planned
```

**Why read it.** How many shuffles mix a deck of cards? How long must a sampler run before its output is close to the target law? This volume gives the methods that answer such questions, and it ends with the cutoff phenomenon: many chains go from unmixed to mixed in a window much shorter than the mixing time.

**Milestone.** Cutoff for the random walk on random regular graphs (Lubetzky and Sly, 2010), after cutoff for the riffle shuffle at (3/2) log_2 n shuffles (Bayer and Diaconis, 1992).

**Chapters.** 1 Total variation, coupling and strong stationary times; 2 Spectral gap and relaxation time; 3 Conductance and bottlenecks; 4 Comparison of Dirichlet forms; 5 Log-Sobolev and modified log-Sobolev inequalities; 6 Glauber dynamics for the Ising model at high temperature; 7 Path coupling and colourings; 8 Spectral independence and local-to-global arguments; 9 Lower bounds: Wilson's method; 10 Cutoff for the hypercube and the riffle shuffle; 11 Cutoff on random regular graphs.

**Recent research.** Lubetzky and Sly proved cutoff on random regular graphs (2010) and for the Ising model on the lattice at high temperature (2013). Anari, Liu and Oveis Gharan (2020) introduced spectral independence, and Chen, Liu and Vigoda (2021) proved optimal mixing of Glauber dynamics up to the uniqueness threshold. Salez proved cutoff for non-negatively curved Markov chains (2024). Whether Glauber dynamics for proper q-colourings mixes fast for all q at least Delta + 2 is open. Carlson and Vigoda (preprint, 2024) proved it for q at least 1.809 Delta when Delta is at least 125, below the older bound 11 Delta / 6.

**Sources.** Levin and Peres, Markov Chains and Mixing Times (2nd ed., 2017); Aldous and Fill, Reversible Markov Chains and Random Walks on Graphs (book draft, 2002); Montenegro and Tetali, Mathematical aspects of mixing times in Markov chains (Found. Trends Theor. Comput. Sci., 2006).

**Mathlib.** `Mathlib/Probability/Kernel/Irreducible.lean`; mixing times have little support.

### P15 High-Dimensional Statistics

```yaml
code: P15
title: High-Dimensional Statistics
slug: high-dimensional-statistics
level: research
prereqs: [P7]
pages: 450
msc: [62H, 62J, 62C]
status: planned
```

**Why read it.** Modern data often have more variables than observations, and classical asymptotics then break. This volume shows what can still be estimated when the truth is sparse or of low rank, with matching lower bounds, and it ends at a new kind of question: when is a statistically possible task impossible for efficient algorithms?

**Milestone.** The statistical and computational gap for sparse principal components (Berthet and Rigollet, 2013): the detection threshold that an efficient algorithm can reach is worse than the information-theoretic one, unless planted clique is easy.

**Chapters.** 1 Linear models when p exceeds n; 2 The lasso and basis pursuit; 3 Restricted eigenvalues and oracle inequalities; 4 Minimax lower bounds in high dimension; 5 Sparse covariance estimation and the graphical lasso; 6 Low-rank matrix estimation and matrix completion; 7 The debiased lasso and inference; 8 Nonparametric least squares and local complexity; 9 Approximate message passing; 10 Interpolation and benign overfitting; 11 The low-degree method and computational lower bounds; 12 Sparse principal components and the statistical and computational gap.

**Recent research.** Candès and Recht (2009) and Candès and Tao (2010) proved that matrix completion by convex optimization reaches near-optimal sample size. Bayati and Montanari (2011) proved the state evolution of approximate message passing, which gives the exact asymptotic risk of the lasso. Javanmard and Montanari, van de Geer and others, and Zhang and Zhang (2014) built confidence intervals from the debiased lasso. Bartlett, Long, Lugosi and Tsigler (2020) found when interpolating least squares generalizes. Hopkins (2018) and others developed the low-degree method for computational lower bounds. Buhai, Hsieh, Jain and Kothari (preprint, 2025) proved that the quasi-polynomial form of the low-degree conjecture is false. For which problems the low-degree prediction is correct is open.

**Sources.** Wainwright, High-Dimensional Statistics (2019); Bühlmann and van de Geer, Statistics for High-Dimensional Data (2011); Giraud, Introduction to High-Dimensional Statistics (2nd ed., 2021).

**Mathlib.** Little support.

### P16 Causal Inference

```yaml
code: P16
title: Causal Inference
slug: causal-inference
level: research
prereqs: [P7]
pages: 400
msc: [62D, 62H, 62G]
status: planned
```

**Why read it.** Correlation does not give causation, but under stated assumptions data can. This volume gives the two languages of causal inference (potential outcomes and causal graphs), the conditions under which an effect can be identified, and the modern estimators that are efficient even when nuisance functions are learned by flexible methods.

**Milestone.** Semiparametric efficiency for the average treatment effect, and double machine learning (Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey and Robins, 2018): with Neyman-orthogonal scores and cross-fitting, the estimator is root-n consistent and efficient.

**Chapters.** 1 Potential outcomes; 2 Randomized experiments and Fisher's exact tests; 3 Neyman's design-based inference; 4 Observational studies: ignorability and propensity scores; 5 Causal graphs and structural models; 6 d-separation and the backdoor criterion; 7 The do-calculus and identification; 8 Instrumental variables; 9 Difference in differences and synthetic control; 10 Regression discontinuity; 11 Sensitivity analysis; 12 Semiparametric efficiency, double robustness and double machine learning.

**Recent research.** Chernozhukov and coauthors (2018) introduced double machine learning, and Wager and Athey (2018) built causal forests for heterogeneous effects. Goodman-Bacon (2021) and Callaway and Sant'Anna (2021) showed the problems of two-way fixed effects under staggered adoption and gave estimators that avoid them. Peters, Bühlmann and Meinshausen (2016) introduced invariant causal prediction. VanderWeele and Ding (2017) introduced the E-value for sensitivity analysis. Card, Angrist and Imbens received the 2021 Nobel Memorial Prize in Economic Sciences, the last two for the analysis of causal relationships.

**Sources.** Imbens and Rubin, Causal Inference for Statistics, Social, and Biomedical Sciences (2015); Pearl, Causality (2nd ed., 2009); Hernán and Robins, Causal Inference: What If (2020).

**Mathlib.** Little support.

### P17 Bayesian Nonparametrics

```yaml
code: P17
title: Bayesian Nonparametrics
slug: bayesian-nonparametrics
level: research
prereqs: [P4, P7]
pages: 400
msc: [62G, 62F, 60G]
status: planned
```

**Why read it.** A Bayesian with an infinite-dimensional model puts a prior on functions or on distributions. This volume builds such priors (Dirichlet and Gaussian processes) and asks the frequentist question: does the posterior concentrate on the truth, how fast, and can its credible sets be trusted as confidence sets?

**Milestone.** Posterior contraction rates (Ghosal, Ghosh and van der Vaart, 2000) and the frequentist coverage of adaptive credible sets under self-similarity (Szabó, van der Vaart and van Zanten, 2015).

**Chapters.** 1 Priors on function spaces; 2 The Dirichlet process; 3 Stick breaking and the Chinese restaurant process; 4 Mixture models and clustering; 5 Gaussian process priors; 6 Posterior consistency: the theorems of Doob and Schwartz; 7 Inconsistency: the examples of Diaconis and Freedman; 8 Contraction rates; 9 Adaptation; 10 Nonparametric Bernstein-von Mises theorems; 11 Bayesian inverse problems; 12 Credible sets as confidence sets.

**Recent research.** van der Vaart and van Zanten (2008) found contraction rates of Gaussian process priors through their reproducing kernel Hilbert spaces. Castillo and Nickl (2013, 2014) proved nonparametric Bernstein-von Mises theorems in weak topologies. Szabó, van der Vaart and van Zanten (2015) proved coverage of adaptive credible sets under self-similarity. Stuart (2010) set Bayesian inverse problems on function space, and Nickl (2023) proved frequentist guarantees for nonlinear inverse problems with PDE constraints. Guarantees for variational approximations of the posterior are an active field.

**Sources.** Ghosal and van der Vaart, Fundamentals of Nonparametric Bayesian Inference (2017); Giné and Nickl, Mathematical Foundations of Infinite-Dimensional Statistical Models (2016); Nickl, Bayesian Non-linear Statistical Inverse Problems (2023).

**Mathlib.** Little support.

### P18 Distribution-Free Inference

```yaml
code: P18
title: Distribution-Free Inference
slug: distribution-free-inference
level: research
prereqs: [P7]
pages: 350
msc: [62G, 62J, 62L]
status: planned
```

**Why read it.** A prediction from a neural network comes with no error bar. Conformal prediction adds one that is valid in finite samples under exchangeability only, whatever the model. This volume teaches that method, its relatives for variable selection (knockoffs), and the new theory of e-values and test martingales, which gives inference that stays valid when you look at the data as it arrives.

**Milestone.** Anytime-valid inference: Ville's inequality for test supermartingales, and universal inference (Wasserman, Ramdas and Balakrishnan, 2020), which gives valid tests and confidence sets in any model with a likelihood.

**Chapters.** 1 Exchangeability; 2 Permutation tests revisited; 3 Conformal prediction: full and split; 4 Conditional coverage and why it cannot be had for free; 5 The jackknife+ and cross-conformal methods; 6 Conformal prediction under distribution shift; 7 The false discovery rate and knockoffs; 8 Model-X knockoffs; 9 E-values; 10 Test martingales and Ville's inequality; 11 Anytime-valid inference and universal inference.

**Recent research.** Lei, G'Sell, Rinaldo, Tibshirani and Wasserman (2018) set out split conformal prediction for regression, and Barber, Candès, Ramdas and Tibshirani (2021) introduced the jackknife+. Barber and Candès (2015) introduced knockoffs, and Candès, Fan, Janson and Lv (2018) model-X knockoffs. Vovk and Wang (2021) set out the theory of e-values, and Wang and Ramdas (2022) the e-BH procedure. Ramdas, Grünwald, Vovk and Shafer (2023) surveyed game-theoretic statistics and safe anytime-valid inference.

**Sources.** Vovk, Gammerman and Shafer, Algorithmic Learning in a Random World (2nd ed., 2022); Angelopoulos and Bates, Conformal prediction: a gentle introduction (Found. Trends Mach. Learn., 2023); Ramdas, Grünwald, Vovk and Shafer, Game-theoretic statistics and safe anytime-valid inference (Statist. Sci., 2023).

**Mathlib.** `Mathlib/Probability/Martingale`; conformal prediction has little support.

### P19 Modern Coding Theory

```yaml
code: P19
title: Modern Coding Theory
slug: modern-coding-theory
level: research
prereqs: [P5, D5]
pages: 400
msc: [94A, 94B, 81P]
status: planned
```

**Why read it.** Shannon proved that capacity is reachable but gave no practical code. This volume shows the codes that close the gap (LDPC codes with belief propagation, spatially coupled codes and polar codes), the codes that can be read or tested from a few symbols, and the quantum codes found in 2022.

**Milestone.** Polar codes achieve capacity (Arıkan, 2009): channel polarization turns n uses of a binary symmetric memoryless channel into channels that are almost perfect or almost useless, which gives capacity-achieving codes with encoding and decoding in O(n log n) time.

**Chapters.** 1 Capacity revisited and the gap to practical codes; 2 Factor graphs and belief propagation; 3 LDPC codes on the erasure channel and density evolution; 4 Thresholds and EXIT charts; 5 Spatial coupling and threshold saturation; 6 Finite blocklength and the normal approximation; 7 List decoding to capacity: folded Reed-Solomon codes; 8 Locally decodable and locally testable codes; 9 Quantum error correction and good quantum LDPC codes; 10 Reed-Muller codes and symmetry; 11 Channel polarization; 12 Polar codes achieve capacity.

**Recent research.** Kudekar, Richardson and Urbanke (2013) proved that spatially coupled LDPC codes reach capacity under belief propagation. Guruswami and Rudra (2008) list decoded folded Reed-Solomon codes to capacity, and Brakensiek, Gopi and Makam (2023) proved that generic Reed-Solomon codes do so too. Reed-Muller codes reach capacity on binary symmetric memoryless channels (Abbe and Sandon, 2023). Panteleev and Kalachev (2022) built good quantum LDPC codes, with later constructions by Leverrier and Zémor. Alrabiah, Guruswami, Kothari and Manohar (2023) proved a near-cubic lower bound for 3-query locally decodable codes. The right length of locally decodable codes with a constant number of queries is open.

**Sources.** Richardson and Urbanke, Modern Coding Theory (2008); Guruswami, Rudra and Sudan, Essential Coding Theory (book draft, 2023); Arıkan, Channel polarization (IEEE Trans. Inform. Theory, 2009).

**Mathlib.** `Mathlib/InformationTheory/Hamming.lean`; modern codes have little support.

## Coverage

| MSC2020 class | Graduate volumes | Research volumes |
| --- | --- | --- |
| 60 Probability theory and stochastic processes | P6 (60H, 60J), P8 (60E, 60B, 60G) | P9 (60B), P10 (60K), P11 (60H), P12 (60J, 60D), P13 (60K), P14 (60J), P17 (60G) |
| 62 Statistics | P5 (62B), P7 (62F, 62C, 62G, 62E) | P15 (62H, 62J), P16 (62D), P17 (62G), P18 (62G, 62L) |
| 94 Information and communication theory, circuits | P5 (94A) | P19 (94A, 94B) |

Shelf D adds 94B at graduate level (D16) and at research level (D25), and 94C at research level (D24). Cryptography (94A60) stays on shelf C (C9).

## Changes from the first roadmap

- **Re-levelled.** P1 stays undergraduate year 1. P2 (old level 2) becomes undergraduate year 2. P3 (old level 3) becomes undergraduate year 3, which assumes that shelf N places N6 Measure Theory in year 3 or before. P4 (old level 3) becomes undergraduate year 4, after P3. P5 Information Theory (old level 3) becomes graduate and grows from 350 to 400 pages, so that MSC 94 has a graduate home with Shannon's theorem proved and a chapter on entropy in combinatorics; it becomes the home of entropy for the library (D4 loses its entropy chapter, and D8 now lists P5). P6, P7 and P8 (old level 4) become graduate. P9, P10 and P11 (old level 5) stay research.
- **P1 is the home of Markov chains at first-year level** (05_year_one.md, chapter 12, with the convergence theorem by coupling and Pólya's theorem). So the chapter on Markov chains of P3 leaves P3, and P4 starts from P1's chains and proves the ergodic theorem on countable spaces; P3 now ends with martingale convergence.
- **P2 Statistics.** Gains a closing chapter on the normal linear model, which is its milestone.
- **P4 Stochastic Processes.** Gains chapters on harmonic functions and Foster-Lyapunov criteria and on Donsker's theorem (the milestone); its chapter on mixing is now a first look, with the full theory in the new research volume P14. P4 is the home of conductance for chains, which D15 and P14 recall.
- **P7 Mathematical Statistics.** The chapter on high-dimensional regression and the lasso moves to the new P15. P7 ends with the convolution theorem. The plan of P7 (docs/plan/79_p7.md) takes P8 as a prerequisite in place of P3, which P8 implies, because its chapter on empirical processes rests on symmetrization, VC classes and chaining. So P15 lists only P7.
- **P8 High-Dimensional Probability.** Gains chapters on Talagrand's inequality and log-Sobolev inequalities; generic chaining moves to the end as the milestone.
- **P9 Random Matrices.** The chapter on the zeros of the zeta function is dropped (it is a pointer in chapter 5); the chapters on the local law and Dyson Brownian motion grow so that the volume ends with bulk universality.
- **P10 Percolation and Lattice Models.** The chapter on Schramm-Loewner evolution moves to the new P12; P10 ends with Cardy's formula.
- **P11 Stochastic PDE.** The integrable side of KPZ moves to the new P13; P11 keeps the KPZ equation as a singular SPDE.
- **New research volumes.** P12 Schramm-Loewner Evolution and Liouville Quantum Gravity, P13 Interacting Particles and KPZ Universality, P14 Mixing Times, P15 High-Dimensional Statistics, P16 Causal Inference, P17 Bayesian Nonparametrics, P18 Distribution-Free Inference and P19 Modern Coding Theory. P15 to P18 give MSC 62 research volumes, and P19 gives MSC 94 one; quantum codes are a chapter of P19, not a volume.
- **Budget.** The shelf grows from 11 volumes and 4,650 pages to 19 volumes and 7,850 pages at that time.
- **Budgets from the written volumes (2026-12-25).** The budget here is now the budget in `volume.yaml`: P3 557 (was 450, 2026-12-30), P4 455 (was 450), P5 475 (was 400), P7 452 (was 450, 2026-12-27).
