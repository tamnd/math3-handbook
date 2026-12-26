---
title: Where to go next
---

You can now describe a random experiment by a probability space and compute with random variables, their laws, their expectations and their conditional expectations. You can bound tails with the inequalities of Markov, Chebyshev, Chernoff and Hoeffding. You can prove the weak law of large numbers and the central limit theorem for variables with a moment generating function. You can find the stationary law of a Markov chain, and you can write a simulation and give the error of its estimate. These skills open several roads. P2, P3 and D12 are written, and P5, C9 and T20 will be written later.

## P2 Statistics

This book starts from a model and computes what the data will look like. P2 goes the other way: it starts from data and asks which model produced them. It uses the laws of Chapters 5 and 6, with the chi-squared law of Section 6.5, the expectation and the inequalities of Chapter 4, and the conditional expectation of Chapter 8. Its confidence intervals come from the central limit theorem of Chapter 11, and its bootstrap uses the strong law of Section 10.4 and the bound of Berry and Esseen of Section 11.8. Its permutation tests use the Monte Carlo estimates of Section 13.6. Its milestone is the normal linear model, with the theorems of Gauss and Markov and of Cochran, which give the exact law of the F statistic. It needs N2 Multivariable Calculus and A2 Advanced Linear Algebra as well.

## P3 Probability Theory

This book proves its general theorems in special cases, such as discrete laws, laws with a density or variables with a fourth moment. It says where the general proof waits. P3 gives those proofs on the ground of measure theory. It proves the strong law for every law with a mean, and the central limit theorem under Lindeberg's condition with characteristic functions. It proves that the conditional expectation given a σ-algebra of Section 8.6 exists, and it builds martingales from it. Its milestone is Doob's martingale convergence theorem. P3 cites sections of all four parts of this book, from the Vitali set of Section 1.8 to the convergence of Markov chains of Section 12.7. It needs N6 Measure as well.

## D12 Algorithms

D12 asks how fast a problem can be solved, and it proves its answers. This book is its only prerequisite. The expected running time of a randomized algorithm, such as quicksort with a random pivot or a hash table, is an expectation, and D12 computes it with indicators and the linearity of Section 4.4. Its milestone is the theorem of Cook and Levin: the satisfiability of Boolean formulas is NP-complete. It also uses D1, most of all Chapters 9 to 13, 15 and 16, and this book assumes D1 too.

## P5 Information Theory

P5 will measure information by entropy. The entropy of a law is an expectation in the sense of Chapter 4, and the typical sets of a long message come from the weak law of Section 10.2. Its milestone will be Shannon's channel coding theorem: each rate below the capacity of a noisy channel can be reached with an error probability that tends to 0, and no rate above it can. It will need N3 Real Analysis as well.

## C9 Cryptography

C9 will state the security of a cipher as a theorem: to break the scheme is as hard as to solve a known hard problem. The probabilities of guessing and of telling two laws apart are the conditional probabilities of Chapter 2, and the noise in its lattice schemes has a law close to the normal law of Chapter 6. Its milestone will be Regev's encryption scheme from learning with errors, with its security from the worst-case hardness of problems on lattices. It will need T4 Elliptic Curves as well.

## T20 Arithmetic Statistics

T20 will ask questions of averages about numbers, such as the average rank of an elliptic curve and how often a class group is divisible by 3. Its milestone will be the theorem of Bhargava and Shankar: the average size of the 2-Selmer group of an elliptic curve over $\mathbb{Q}$ is 3, so the average rank is less than 1.5. It is a book at the level of research, and it will need T16 Arithmetic of Elliptic Curves as well.

## Beside this book

N6 Measure builds the Lebesgue integral, and it is written. Eleven of its sections are links to this book. They write the probabilities, random variables and expectations of this book in the language of measure. One of them, Section 7.8 of N6, proves the strong law for every law with a mean. A1 Linear Algebra continues Sections 8.5 and 12.2: a conditional expectation is an orthogonal projection, and a stationary law is an eigenvector of a matrix.

## Further on

Some books need this book through P2 or P3. D4 Probabilistic Method is written. It proves that an object exists by choosing one at random. It uses the first and second moments of Chapter 4, the lemmas of Borel and Cantelli of Section 2.5 and the bounds of Section 10.3. It needs D3 Graph Theory and P3. C5 Data Analysis is written, and it needs P2. P4 Stochastic Processes is written. It continues Chapter 12 after P3, up to Donsker's theorem, which says that a rescaled random walk converges in law to Brownian motion.

## Books

Grimmett and Stirzaker, Probability and Random Processes, covers this book and goes on to martingales and processes [@grimmett2020]. Blitzstein and Hwang, Introduction to Probability, has many more worked examples and stories [@blitzstein2019]. Feller's first volume is the classic text on discrete probability [@feller1968]. Grinstead and Snell, Introduction to Probability, has many simulations [@grinstead1997]. Norris, Markov Chains, continues Chapter 12 [@norris1997], and Levin, Peres and Wilmer, Markov Chains and Mixing Times, asks how fast a chain converges [@levin2017]. Billingsley, Probability and Measure, joins this book to N6 [@billingsley1995].
