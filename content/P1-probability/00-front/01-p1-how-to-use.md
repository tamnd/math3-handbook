---
title: How to use this book
---

A poll asks people, chosen at random, whether they support a plan. How many people must it ask so that the fraction in the sample is within 3 points of the true fraction, with a probability of at least 95 percent? Chebyshev's inequality answers 5556 (Section 10.2), and Hoeffding's inequality answers 2050 (Section 10.3). The central limit theorem brings the number down to about 1068, the size of real polls, but its answer is a limit and not a bound (Section 11.7). From 1875 to 1894 the Prussian army counted the soldiers killed by the kick of a horse. Of 200 corps-years, 109 had no death and 65 had one, and the Poisson law with the mean 0.61 predicts 108.67 and 66.29 (Section 5.5). Add the numbers on $n$ dice, and scale the sum to the mean 0 and the spread 1. The largest gap between its bar chart and the normal curve is 0.148 for one die, 0.033 for two, 0.0125 for five and 0.0032 for twenty (Chapter 11). This book explains each of these numbers. Its milestone is the central limit theorem. Section 11.5 proves it for variables whose moment generating function is finite near 0 (@thm:clt-mgf), and Section 11.6 states it for every law with a finite variance (@thm:clt). @fig:p1-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:p1-chapter-graph {fig=p1-front-chapter-graph width=0.95}
The thirteen chapters of this book in four parts, with short titles. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. An arrow that follows from a chain of arrows is not drawn, so Part III also uses Part I, and Part IV also uses Parts I and II. Part I, shaded, is the base of every reading path.
:::

## Why read it

In D1 Discrete Mathematics, probability is counting: the chance of an event is the number of its outcomes divided by the number of all outcomes. Many questions do not fit this frame. A coin is tossed until the first head, and the number of tosses has no upper bound. A point is chosen at random in $[0, 1]$, and each single point has the chance 0. This book builds one frame for all of them. It is the frame of Kolmogorov, from 1933: a set of outcomes, a family of events that is closed under countable unions, and a probability that adds up over countably many disjoint events. Chapter 1 sets up the frame, and the rest of the book computes in it.

The book does not build measure theory, which N6 Measure does. Section 1.8 shows why the family of events cannot always be the family of all subsets: on $[0, 1)$ there is a set that no fair probability can measure. After that the book computes with two kinds of laws. Discrete laws use sums, with the series of N1 Calculus. Laws with a density use integrals, with the improper Riemann integrals of N1. Some theorems hold for all random variables, such as the linearity of expectation, the strong law of large numbers and the existence of a conditional expectation. The book states each of them in general, proves it in special cases, and says where the general proof waits for N6. The special cases are the two kinds of laws, or, for the strong law, variables with a fourth moment.

The book also computes on a machine. Each chapter has programs in the language Go that simulate its models, from Buffon's needle to a Markov chain. A simulation shows a theorem at work, and a theorem tells you how far to trust a simulation.

When you finish the book, you can:

- describe a random experiment by a probability space, and prove the rules for complements, unions and limits of events from the axioms;
- compute conditional probabilities with the law of total probability and Bayes's rule, decide whether events are independent, and use the lemmas of Borel and Cantelli;
- find the distribution function, the mass function or the density of a random variable and of a function of it, and sample a law from its quantile function;
- compute expectations, variances and moments, and bound tails with the inequalities of Markov, Chebyshev and Jensen;
- recognize the binomial, geometric, hypergeometric and Poisson laws, and the uniform, exponential, normal, gamma and beta laws, and compute with each of them;
- work with joint laws, marginals, covariance and correlation, the law of a sum and the bivariate normal law;
- compute a conditional expectation and use the tower rule, the formula for the conditional variance and Wald's identity;
- use probability and moment generating functions to find the law of a sum and the probability that a branching family dies out;
- prove the weak law of large numbers, use the bounds of Chernoff and Hoeffding, and state and use the strong law;
- prove the central limit theorem for variables with a moment generating function, and use the normal approximation with a bound on its error;
- find the classes, the period and the stationary law of a Markov chain, and compute hitting probabilities and mean hitting times;
- write a simulation, sample common laws by inversion, rejection and the method of Box and Muller, and give the error of a Monte Carlo estimate.

## Who this book is for

The book is for students in the first year of university who have read N1 Calculus and D1 Discrete Mathematics. It is also for engineers, scientists and programmers who use probability and want the proofs behind the rules. Readers who know the first ideas of S21 Counting and Probability will meet them again here, with proofs. P2 Statistics, P3 Probability Theory and D12 Algorithms start from this book, and so will P5 Information Theory, C9 Cryptography and T20 Arithmetic Statistics when they are written.

You need N1 and D1. From D1 you need counting with binomial coefficients and the finite probability space of Chapter 15, which Chapter 1 recalls and Chapter 2 takes further. Chapter 12 uses the walks, degrees and bipartite graphs of D1, Chapters 9 and 10, and the linear recurrences of D1, Chapter 6. From N1 you need series and absolute convergence, for expectations of discrete laws, and improper integrals, for laws with a density. You also need power series for generating functions, and Taylor's theorem, Stirling's formula and the limit $(1 + x/n)^n \to e^x$ for the limit theorems. Some chapters also use the fundamental theorem of calculus, convex functions, the mean value theorem and uniform continuity. The book also uses the language of F1 Proofs, which N1 and D1 use as well. Chapter 1 uses sets, De Morgan's laws and, in Section 1.8, equivalence relations. Chapter 3 uses images and preimages, and Chapter 12 uses equivalence relations and Bézout's theorem.

Each chapter starts with a section "Prerequisites" that names the chapters and the statements it uses. Chapter 7 uses double integrals over simple regions from N2 Multivariable Calculus, and it says each time what it uses. Section 7.6 states the change of variables in the plane from N2, Chapter 11, and Section 13.5 uses it again. If you have not read N2, take these formulas on trust. Section 8.5 and Section 12.2 have short links to A1 Linear Algebra, on orthogonal projections and on matrices. No later chapter needs these links. Take the test @sec:p1-are-you-ready first. It takes about 40 minutes. Each answer names the section of N1, D1 or F1 that teaches the skill, so a wrong answer tells you what to read before you start.

Many readers learn this subject with others. Twelve chapters end their exercises with a part called "Talk about it". It has questions to discuss with a partner or a group. Why are the heights of adults close to a normal law, while their incomes are not? A test for a disease is 95 percent accurate, and a doctor reads a positive result as the disease with probability 95 percent: what did the doctor confuse?

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves, such as the horse kick data or the long run of a random walk.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and worked examples with numbers. A theorem that the book states without proof says so, and names the book that proves it. A box with the name "Pitfall" names an error that is easy to make, such as reading a density as a probability.
5. Algorithms. Twelve algorithms are written in pseudocode, from Buffon's needle in Chapter 1 to the generator RANDU in Chapter 13. The programs are in the folder `examples/P1` of the source of the book, in the module `github.com/tamnd/math3-handbook/examples`. There are fourteen packages, one for each chapter and two for Chapter 13, from `buffon` to `randu`. Each package has tests that check its simulations against exact values or against the bounds of the theorems. The simulations use a fixed seed, so a run prints the same numbers each time. The programs use only the standard library of Go.
6. Boxes with the name "In Lean". Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, and most sections have such a box. Lean's library states probability in the language of measure theory, so its theorems hold for all random variables. The box gives the name of the theorem in Lean and its statement. You can skip these boxes. F1 teaches how to read them, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas and other books.
9. A summary, with a table of the symbols of the chapter and the section where each one is defined.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, most of them from classic papers, such as the secretary problem. Exercises marked (Compute) ask you to write or run a simulation and compare it with the theory. Exercises marked (Lean) ask you to complete a short proof in Lean from a theorem of its library.

## How to read

Simulate before you prove. Before you read the proof that the chance of a crossing in Buffon's needle is $\frac{2\ell}{\pi d}$, drop a needle on a floor of boards a hundred times, or run the program `buffon`. Before you read Chapter 11, add the numbers on ten dice a thousand times and draw the bar chart of the sums. A simulation suggests what is true, but a few hundred runs cannot tell 0.37 from 0.38. The theorems of Chapters 10 and 11 tell you how many runs you need.

Write the sample space. Most errors in probability come from a model that is not written down. Before you compute a conditional probability, write the outcomes and their probabilities, or draw a tree. The puzzles of Section 2.6 surprise most people until the model is written. For a continuous model, say what is uniform, and over which set. Bertrand's paradox in Section 7.6 gives three answers to one question, because it hides three models.

Do the small case by hand. A theorem about $n$ independent trials is a theorem about two trials first. Before you read the proof of the weak law, compute the mean and the variance of the number of heads in four tosses.

Test each theorem with a law where it fails. The law of large numbers needs a mean, and the mean of a Cauchy variable does not exist. The central limit theorem needs a finite variance. The Markov chain convergence theorem needs an aperiodic chain, and a walk on a cycle of four states has period 2. Each hypothesis is there because some law breaks the theorem without it.

## Notation

A probability space is $(\Omega, \mathcal{F}, \mathbb{P})$: a set of outcomes, a σ-algebra of events and a probability. $A^c$ is the complement of an event $A$, $\mathbf{1}_A$ its indicator, and $\mathbb{P}(A \mid B)$ the probability of $A$ given $B$. For a random variable $X$, $F_X(x) = \mathbb{P}(X \le x)$ is its distribution function and $F_X^{-1}$ its quantile function. $p_X(x) = \mathbb{P}(X = x)$ is its mass function when $X$ is discrete, and $f_X$ is its density when it has one. $\mathbb{E}[X]$ is the expectation, $\operatorname{Var}(X)$ the variance, $\operatorname{Cov}(X, Y)$ the covariance and $\rho(X, Y)$ the correlation. $\mathbb{E}[X \mid Y]$ is the conditional expectation of $X$ given $Y$, which is a random variable.

$X \sim \operatorname{Bin}(n, p)$ says that $X$ has the binomial law. The other laws are $\operatorname{Ber}(p)$, $\operatorname{Geom}(p)$ on $\{1, 2, \ldots\}$, $\operatorname{NegBin}(r, p)$, $\operatorname{Hyp}(N, K, n)$ and $\operatorname{Poisson}(\lambda)$, and $\operatorname{Unif}(a, b)$, $\operatorname{Exp}(\lambda)$ with the rate $\lambda$, $\mathcal{N}(\mu, \sigma^2)$, $\operatorname{Gamma}(\alpha, \lambda)$, $\operatorname{Beta}(a, b)$ and $\operatorname{Cauchy}$. $\varphi$ and $\Phi$ are the density and the distribution function of $\mathcal{N}(0, 1)$. $G_X(s) = \mathbb{E}[s^X]$ is the probability generating function and $M_X(t) = \mathbb{E}[e^{tX}]$ the moment generating function. For a sequence $X_1, X_2, \ldots$, $S_n = X_1 + \cdots + X_n$ and $\overline{X}_n = S_n / n$, and "i.i.d." means independent and identically distributed. $X_n \xrightarrow{\text{a.s.}} X$, $X_n \xrightarrow{\mathbb{P}} X$ and $X_n \xrightarrow{d} X$ are convergence almost surely, in probability and in distribution.

For a Markov chain, $P(i, j)$ is the probability of a step from $i$ to $j$, $P^n(i, j)$ that of $n$ steps, and $\pi$ a stationary law, with $\pi P = \pi$. $\mathbb{P}_i$ and $\mathbb{E}_i$ are the probability and the expectation for the chain started at $i$. $H_A$ is the hitting time of a set $A$, $T_i$ the return time to $i$ and $d(i)$ the period of $i$. A reference such as "N1, Section 12.6" points to a section of N1.

## The four parts

Part I, Chapters 1 to 4, gives probability spaces and random variables. Chapter 1 states the axioms, proves the continuity of probability, and defines the uniform probability on an interval, with Buffon's needle and the Vitali set. Chapter 2 treats conditional probability, Bayes's rule, independence and the lemmas of Borel and Cantelli. Chapter 3 defines random variables, their laws, distribution functions, mass functions and densities, and the quantile function. Chapter 4 defines the expectation, first for discrete laws and laws with a density and then in general. It proves linearity and the inequalities of Markov, Chebyshev and Jensen.

Part II, Chapters 5 to 9, gives distributions. Chapter 5 treats the classic discrete laws, with the Poisson law as the law of rare events. Chapter 6 treats the uniform, exponential, normal, gamma and beta laws, the laws derived from the normal law, and how to draw samples from them. Chapter 7 treats joint laws, sums, covariance, Bertrand's paradox and the bivariate normal law. Chapter 8 treats conditional laws and the conditional expectation, with the tower rule, the best predictor and Wald's identity. Chapter 9 treats probability and moment generating functions, the extinction of a branching family, and the theorem that a moment generating function fixes the law.

Part III, Chapters 10 and 11, gives the limit theorems. Chapter 10 defines three kinds of convergence. It proves the weak law of large numbers and the bounds of Chernoff and Hoeffding, and it proves the strong law for variables with a fourth moment. It ends with Monte Carlo integration and with Bernstein's proof of the Weierstrass theorem by coin tosses. Chapter 11 proves the theorem of de Moivre and Laplace. It proves the central limit theorem, the milestone, for variables with a moment generating function, from a continuity theorem that P3 proves. It states the theorem for every law with a finite variance. It applies the theorem to polls and confidence intervals, and it bounds the error with the theorem of Berry and Esseen, which it states without proof.

Part IV, Chapters 12 and 13, gives processes and simulation. Chapter 12 treats Markov chains: classes and periods, hitting times, recurrence and Pólya's theorem on random walks, stationary laws, convergence and PageRank. Chapter 13 builds simulations: generators of random numbers, sampling by inversion and by rejection, Monte Carlo errors, the Metropolis algorithm, and tests that catch a bad generator such as RANDU.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a later book or to a goal.

- The core, for every reader: Part I, Chapters 1 to 4. Section 1.8 on the Vitali set can be left for later, and no later section needs it.
- The shortest path to the milestone: Chapters 1 to 7, Sections 9.1, 9.2, 9.4 and 9.5, Sections 10.1 and 10.2, and then Sections 11.1 to 11.5. With Sections 10.3 to 10.5, 11.6 and 11.7 added, this is also a course of one semester.
- The path to D12 Algorithms: Chapters 1 to 5. D12 uses the expectation of Chapter 4 and its linearity, for the running time of randomized algorithms, and its test asks for the geometric law of Section 5.2.
- The path to P2 Statistics: Chapters 1 to 11, then Chapter 13 without Section 13.7. P2 cites sections of every chapter but Chapter 12, and it does not use Markov chains.
- Markov chains early: Chapters 1 to 5, then Sections 12.1 to 12.7. Section 12.8 uses the strong law of Section 10.4.
- The path to P3 Probability Theory: the whole book. P3 cites sections of all four parts, and it proves in full the theorems that this book states in general and proves in special cases.

Chapter 9 can come before Chapter 8, with one exception. Sections 9.2 and 9.3 use Wald's identity from Section 8.7, for the mean of a sum with a random number of terms. If you read Chapter 9 first, take the identity on trust and check its proof when you reach Chapter 8.
