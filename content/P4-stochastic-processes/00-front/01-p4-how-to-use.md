---
title: How to use this book
---

Take a fair coin and walk one step up for each head and one step down for each tail. After a million steps, shrink time by a factor of a million and space by a factor of a thousand. The path that you see looks like the path of particles from grains of pollen in water. Replace the coin by steps of any law with mean 0 and variance 1, and the limit has the same law. This limit is Brownian motion, and the theorem that says so is Donsker's invariance principle, the milestone of this book. A stochastic process is a random quantity that changes in time: the weather of each day, the number of customers in a queue, the size of a family line, or the position of a particle. This book builds the main processes, proves their long-run laws, and ends with Brownian motion, the process that all random walks with the mean 0 and a finite variance look like from far away. @fig:p4-chapter-graph shows the thirteen chapters of the book and how they depend on each other.

::: figure fig:p4-chapter-graph {fig=p4-front-chapter-graph width=0.95}
The thirteen chapters of this book in five parts, with short titles. Each box names its part, and the boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, and an arrow that follows from such a path is not drawn. A dashed arrow says that the second chapter uses only a part of the first. Chapter 10 uses only Sections 9.4 to 9.6 of Chapter 9, and Chapter 12 uses only Sections 11.2 and 11.7 of Chapter 11. Chapter 13 uses only Sections 11.4 and 11.7. Chapter 12 does not use Section 11.4, so the arrow from Chapter 11 to Chapter 13 is drawn, though a path through Chapter 12 also joins them.
:::

## Why read it

P3 Probability Theory proved the limit theorems for one sequence of random variables. It took a first look at three processes: Markov chains given by a kernel, the Poisson process and Brownian motion. This book makes the step from a sequence to a whole random path, and asks what the path does in the long run. It asks four questions. On which space does a process live, when its time runs through an infinite set? When does a chain settle into a stationary law, and how fast? What laws do the jumps of a queue, the renewals of a machine and the generations of a family follow? What does a Brownian path look like, and why do all random walks look like it?

The answers are the theorems of the book. Kolmogorov's extension theorem builds a process from its finite-dimensional laws. The ergodic theorem for chains on a countable set, the Foster-Lyapunov criteria, and the bounds on mixing times answer the second question. Poisson point processes, chains in continuous time, renewal theory and branching processes answer the third. The construction of Brownian motion, its path properties, the reflection principle and Donsker's theorem answer the fourth.

When you finish the book, you can:

- build a process from its finite-dimensional laws on any index set, and say which events its law can see;
- decide whether a chain on a countable set is transient, null recurrent or positive recurrent, by computation, by excursions and by test functions, and prove the ergodic theorem;
- bound the mixing time of a chain by coupling, by a strong stationary time, by the spectral gap and by the conductance;
- build Poisson point processes on general spaces, map and mark them, and compute with Campbell's theorem;
- construct a chain in continuous time from its Q-matrix on a countable set, decide whether it explodes, and find its long-run law, with queues and networks as examples;
- prove the renewal theorems and use them for the age of a process, renewal reward, Little's law and the M/G/1 queue;
- classify a branching process, compute its extinction probability and its total progeny, and approximate an epidemic by a branching process;
- build a Gaussian process from its covariance function, find its spectral measure and its Karhunen-Loève expansion, and predict with Gaussian process regression;
- construct Brownian motion in three ways, and prove the Kolmogorov-Chentsov theorem;
- prove Blumenthal's law, Lévy's modulus of continuity and the law of the iterated logarithm for Brownian motion;
- use optional stopping in continuous time, the strong Markov property and the reflection principle to compute the laws of maxima, passage times and last zeros;
- prove Donsker's invariance principle by tightness and again by the Skorokhod embedding, and use it to find limit laws of random walks.

## Who this book is for

The book is for students in the fourth year of university who have finished P3 Probability Theory. It is also for adults who learn on their own. You may study with friends or a class, run the simulations together and compare the results. P6 Stochastic Calculus, P10 Percolation and Lattice Models, P13 Interacting Particles and KPZ Universality, P14 Mixing Times and P17 Bayesian Nonparametrics start from this book. So do C13 Monte Carlo Methods, C23 Mathematical Biology, C24 Control Theory, D15 Randomized Algorithms and D18 Random Graphs.

From P3 you need the parts that its reading path to P4 names. These are the core, Chapters 1 to 4 and 9 to 11, then Chapters 5, 6 and 7, then Part IV, Chapters 12 and 13. They give laws and independence, the zero-one laws and the strong law, and weak convergence with Prokhorov's theorem. They also give characteristic functions and the central limit theorem, conditional expectation, and martingales with Doob's theorems. Last come Markov kernels, the Poisson process, chains in continuous time on a finite set and a first look at Brownian motion. Read all of P3, Chapter 9, even if you followed a shorter path there. Chapters 1 and 9 of this book use the kernels and the regular conditional laws of P3, Section 9.6, and Chapter 9 uses the Gaussian conditioning of P3, Section 9.7.

From P1 Probability you need Chapter 12 on Markov chains with a finite or countable set of states: recurrence, stationary laws, total variation and coupling. You also need the branching processes and their extinction probability of P1, Chapter 9, and the Metropolis chain of P1, Chapter 13. From N6 Measure you need Carathéodory's extension theorem, and from N3 Real Analysis the theorem of Arzelà and Ascoli. From G1 Topology you need Polish spaces, and from A1 Linear Algebra the spectral theorem for symmetric matrices. From D1 Discrete Mathematics you need the reflection principle for lattice paths, inclusion and exclusion, and the hypercube graph. From N2 Multivariable Calculus you need harmonic functions.

The closure of this book holds A1, D1, F1, F3, G1, N1, N2, N3, N6, P1, P3 and the school volumes except S22. P2 Statistics, D2 Combinatorics, C5 Data Analysis, N4 Ordinary Differential Equations, N5 Complex Analysis and N10 Dynamical Systems are not in the closure. Many readers have met them, and eight sections are links to them. Section 2.8 links to N10, Section 3.8 to N4, Section 4.8 to C5 and Section 5.8 to P2. Section 8.8 links to D2 and N4, Section 9.8 to C5, Section 12.8 to N5 and Section 13.8 to P2. You can skip these link sections, and no later section needs them. Take the test @sec:p4-are-you-ready first. It takes about 45 minutes. Each answer names the section of P3 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question about a real data set or a simulation, such as the fraction of wet days in a winter or the number of shuffles that mix a deck of cards.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section opens with data or a simulation, and then gives the definitions, the theorems with full proofs, and worked examples. A long proof starts with its plan in numbered steps. A theorem that the book states without proof says so and names a source.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/P4` of the source of the book, with tests that check its numbers. Each chapter also has 10 figures, each drawn by a program in the folder `figs/P4`.
6. Boxes with the name "In Lean". Lean is a computer program that checks every step of a proof, and F1, Chapter 12 teaches how to read it. The box gives the name of a theorem in Lean and its statement as Lean reads it. You can skip these boxes.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Eighteen exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers. One exercise, with the name "Compute", asks you to change a parameter of the program and predict the result before you run it. Another exercise, with the name "Lean", asks for a proof in Lean. Every exercise has a solution or a hint.

A few theorems are stated without proof, because their proofs need more than this book can hold. De Finetti's theorem in Chapter 1 and the theorem of Bayer and Diaconis on the riffle shuffle in Chapter 4 are among them. So are the formula of Lévy and Khintchine in Chapter 5, Blackwell's theorem for laws that are not arithmetic in Chapter 7, and the limit of the size of a large outbreak in Chapter 8. The text marks each of them, says where to find its proof, and checks it on an example or a simulation.

The Lean library Mathlib has Kolmogorov's extension theorem, the Ionescu-Tulcea theorem, and invariant, reversible and irreducible kernels. It has filtrations, stopping times and martingales in discrete time, total variation, Prokhorov's theorem in both directions, and Gaussian processes. It also has Brownian motion as a property of a process. It has no ergodic theorem for chains, no mixing times, no point processes, no renewal theory and no branching processes. It also has no existence theorem for Brownian motion and no Donsker theorem, so these results have no Lean proof yet.

## How to read

Run the simulation first, and predict its outcome before you read the proof. Each process meets a concrete example before it meets a theorem, and each theorem says what it predicts about its example. A program computes both sides, so you can compare them.

The book keeps four rules.

- Each process meets a concrete example before a theorem. The example is real public data with a cited source, or simulated data. @sec:p4-data lists the six real data sets and says how the simulations fix their seeds.
- Each theorem says what it predicts about its example, and a program computes both sides. Examples are the long-run fraction of wet days against the stationary law of a chain, and the extinction probability of family lines against the counts of a census.
- Every limit theorem is checked on a simulation before its proof. The program draws many paths and plots the quantity that the theorem says converges, and the text gives the number of paths and the seed.
- Each chapter has 10 figures, each drawn by a program in `figs/P4`, and a Go package in `examples/P4` whose numbers you can compute again.

You can check some numbers of the book now. Clarke counted the flying bombs that fell on 576 squares of south London. The 537 hits give the rate $0.9323$ a square. The squares with 0, 1, 2, 3, 4 and 5 or more hits number 229, 211, 93, 35, 7 and 1. The Poisson law with this rate predicts $226.7$, $211.4$, $98.5$, $30.6$, $7.1$ and $1.6$. In Lotka's table from the census of 1920, a white boy born in the United States has on average $1.1451$ sons. The probability that his male line dies out is $0.8797$. Chapters 5 and 8 explain these numbers.

## Notation

$S$ is a countable state space, and $P$ is a transition matrix or a kernel on it, with $P^n(x, y)$ as in P1. The law and the expectation of the chain that starts at $x$ are $\mathbb{P}_x$ and $\mathbb{E}_x$, as in P3. $\tau_A$ is the hitting time of a set $A$, $\tau_x^+$ is the first return time to $x$, and $m_x = \mathbb{E}_x \tau_x^+$ is the mean return time. In Chapter 4, $d(t)$ is the largest total variation distance from $\pi$ at the time $t$, and $s(t)$ is the separation distance. $t_{\mathrm{mix}}(\varepsilon)$ is the mixing time, $\gamma$ is the spectral gap, $\gamma_*$ is the absolute spectral gap, and $t_{\mathrm{rel}} = 1/\gamma_*$ is the relaxation time. $Q(A, B)$ is the flow from $A$ to $B$, and $\Phi_*$ is the conductance. In Chapter 5, $N(A)$ is the number of points in $A$, and $\Lambda$ is the intensity measure. In Chapter 6, $Q$ is a Q-matrix as in P3, $P_t$ is the transition matrix at the time $t$, and $\zeta$ is the explosion time. In Chapter 7, $U(t)$ is the renewal function, $A_t$ is the age as in P3, and $R_t$ is the residual life. In Chapter 8, $Z_n$ is the size of generation $n$, $f$ is the generating function of the offspring law, and $m$ is its mean. There $q$ is the extinction probability, and $W$ is the limit of $Z_n/m^n$. In Chapter 9, $K(s, t)$ is a covariance function. $B_t$ is a Brownian motion as in P3, $\mathcal{F}_{t+}$ is the right limit of a filtration, and $\mathcal{F}_{0+}$ is the germ σ-algebra as in P3. $T_a$ is the first passage time at $a$, and $M_t$ is the running maximum. In Chapter 13, $C[0, 1]$ is the space of continuous paths with the sup norm, $\omega(x, \delta)$ is the modulus of continuity of a path $x$, and $\widetilde{W}_n$ is the rescaled walk as in P3. A reference such as "P3, Theorem 12.2" points to a numbered statement in P3.

## The five parts

Part I, Chapter 1, builds the ground. It defines a process by its finite-dimensional laws and proves Kolmogorov's extension theorem for a Polish space and any index set. It also shows which events the product σ-algebra cannot see, such as the event that a path is continuous, and it gets the Ionescu-Tulcea theorem from the extension theorem.

Part II, Chapters 2 to 4, studies chains on a countable set. Chapter 2 cuts a path into excursions, builds invariant measures from them, and proves the ergodic theorem and the convergence in law. Chapter 3 decides recurrence and transience with harmonic and superharmonic functions, and proves Foster's criterion. Chapter 4 asks how fast a chain mixes, and answers with coupling, strong stationary times, the spectral gap and the conductance.

Part III, Chapters 5 to 8, studies jumps, queues and populations. Chapter 5 builds Poisson point processes on general spaces, with mapping, thinning, marking and Campbell's theorem. Chapter 6 builds chains in continuous time on a countable set from their Q-matrix, with explosion, the ergodic theorem, queues with many servers and networks. Chapter 7 proves the renewal theorems and uses them for queues and for the central limit theorem for chains. Chapter 8 studies branching processes, their criticality, their total progeny, several types and epidemics.

Part IV, Chapters 9 to 12, studies Gaussian processes and Brownian motion. Chapter 9 builds Gaussian processes from covariance functions, with the Ornstein-Uhlenbeck process, the Brownian bridge, the Karhunen-Loève expansion and Gaussian process regression. Chapter 10 constructs Brownian motion by the Kolmogorov-Chentsov theorem and by Wiener's series. Chapter 11 proves the path properties: Blumenthal's law, Lévy's modulus, the law of the iterated logarithm and the zero set. Chapter 12 proves optional stopping in continuous time, the strong Markov property, the reflection principle and Dynkin's formula.

Part V, Chapter 13, proves Donsker's invariance principle, the milestone of the book. It proves tightness in $C[0, 1]$, gives the uses of the principle, builds the Skorokhod embedding, and proves the law of the iterated logarithm for sums.

## Reading paths

You can read the book in order. Chapters 1, 2, 5, 9 and 10 are the core, for every reader. The paths below take what one goal needs. Some paths take a few sections of a chapter, and those sections do not use the rest of their chapter.

- To the milestone: Chapter 1, Sections 9.1 to 9.6, then Chapters 10, 11, 12 and 13.
- To P6 Stochastic Calculus: Chapters 1, 5, 9, 10, 11, 12 and 13.
- To P14 Mixing Times and D15 Randomized Algorithms: Chapters 1 to 4.
- To C13 Monte Carlo Methods: Chapters 1 to 4, and Sections 7.1 to 7.3 and 7.8.
- To queues and their uses: Chapters 1, 2, 3, 5, 6 and 7.
- To C23 Mathematical Biology: Chapters 1, 2, 5, 7 and 8.
- To D18 Random Graphs: Chapters 1, 2, 5 and 8.
- A course of one semester: Chapters 1, 2, 3, 5, 9 and 10, Sections 11.1, 11.2 and 11.7, and Sections 12.1 to 12.6.

The program of @fig:p4-chapter-graph checks each path: every chapter or section that a path takes uses only chapters and sections that the path also takes.
