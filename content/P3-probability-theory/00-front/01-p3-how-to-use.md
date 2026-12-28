---
title: How to use this book
---

An urn holds one red ball and one black ball. Draw a ball at random, put it back, and add one more ball of the same colour. Do this again and again. After a hundred draws the fraction of red balls in the urn hardly moves any more: it has settled. Run the urn again, and it settles again, but at another value. The fraction converges on every run, and its limit is random, with the uniform law on $[0, 1]$. P1 Probability could state this, but it could not prove it, because the fraction of red balls is not a sum of independent terms, and the laws of large numbers of P1 do not apply. This book gives the tool that proves it: the martingale, a process whose next value has, given the past, a mean equal to its present value. Doob's martingale convergence theorem, the milestone of the book, says that such a process settles when it stays bounded in mean. @fig:p3-chapter-graph shows the four parts of the book, the chapters in each, and how the parts depend on each other.

::: figure fig:p3-chapter-graph {fig=p3-front-chapter-graph width=0.95}
The four parts of this book and the chapters in each. An arrow from one part to another says that the second part uses the first. An arrow that follows from a chain of other arrows is not drawn. Parts I and III, shaded, are the core. Parts II and III both use Part I, and they do not use each other, so you can read either of them first.
:::

## Why read it

P1 built probability on a σ-algebra and stated the great limit theorems: the strong law of large numbers, the central limit theorem and the convergence of Markov chains. It proved them in special cases, with a fourth moment or with a moment generating function. N6 Measure built the measure and the integral that probability needs. This book joins the two. It proves the limit theorems of P1 in full. It also adds the ideas on which most of modern probability stands. These are independence of σ-algebras and the zero-one laws, weak convergence of laws, characteristic functions, large deviations, conditional expectation given a σ-algebra, and martingales.

The book asks three questions. When does a sum of independent random variables settle, and how fast? When do laws converge, and to what? What can we predict from partial information, and when does a prediction that improves with time converge? The answers are Kolmogorov's three series theorem and the strong law, Lévy's continuity theorem and the central limit theorem of Lindeberg and Feller with Cramér's theorem on rare events, and the martingale theory of Doob. The last two chapters take a first look at two processes that use all of this: the Poisson process and Brownian motion.

When you finish the book, you can:

- set up a probability model on measure ground, compute the law of a random variable, and use the π-λ theorem to show that two laws agree;
- compute expectations as integrals, and exchange limits and expectations by the monotone, dominated and Vitali convergence theorems;
- prove σ-algebras independent through generators, and use the zero-one laws of Kolmogorov and of Hewitt and Savage and the lemmas of Borel and Cantelli;
- prove the strong law with Kolmogorov's maximal inequality and the three series theorem, and decide whether a random series converges;
- work with weak convergence, tightness and Prokhorov's theorem, and use the portmanteau theorem, Skorokhod's representation and Slutsky's lemma;
- compute characteristic functions, invert them, and prove convergence in law with Lévy's continuity theorem;
- prove the central limit theorem under Lindeberg's condition and for random vectors, and bound its error with the theorem of Berry and Esseen;
- compute the rate function of Cramér's theorem, and use exponential tilting to simulate rare events;
- compute conditional expectations given a σ-algebra, and use their properties and regular conditional laws;
- use martingales, stopping times, the optional stopping theorem, Doob's inequalities and the martingale convergence theorems;
- simulate a Poisson process and a Markov chain in continuous time, and compute with their generators;
- build Brownian motion by Lévy's method, simulate it, and prove its first properties.

## Who this book is for

The book is for students in the third year of university who have finished P1 Probability and N6 Measure. It is also for adults who want probability with full proofs and many simulations and pictures. P4 Stochastic Processes, P7 Mathematical Statistics, P8 High-Dimensional Probability and N16 Ergodic Theory start from this book, and so do many later books in analysis, statistics and computing.

You need all of P1. That is probability spaces, random variables and their laws, expectation and variance, the common laws and generating functions. It is also conditional expectation given a random variable, the weak and strong laws with their proofs in special cases, the central limit theorem, and Markov chains on a countable set. From N6 you need σ-algebras and the π-λ theorem, Lebesgue measure and the measures of distribution functions, and measurable functions. You also need the integral and its limit theorems, product measures with the theorems of Fubini and Tonelli, the spaces $L^p$, and the theorem of Radon and Nikodym. From N1 Calculus you need Taylor's theorem with a remainder, convex functions and Stirling's formula. From N3 Real Analysis you need metric spaces and compact sets, uniform convergence and the function of Weierstrass. From A1 Linear Algebra you need inner products, orthogonal projections, symmetric and positive definite matrices, and the exponential of a matrix. From D1 Discrete Mathematics you need the cycles of a permutation, the Stirling numbers of the first kind and the reflection principle for lattice paths. Take the test @sec:p3-are-you-ready first. It takes about 45 minutes. Each answer names the section of P1 or N6 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section opens with a simulation or a worked example on a small case, such as a die, a coin tossed a few times or a random walk of ten steps. Then it gives the definitions, the theorems with full proofs, and more examples. A proof longer than half a page starts with its plan in a few numbered steps. A theorem that the book states without proof says so, and names a source. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are sampling by the quantile transform, the longest run of heads in a sequence of tosses and the numerical inversion of a characteristic function. Others are the Legendre transform of a convex function, the expected waiting time for a word, Pólya's urn and Lévy's construction of Brownian motion. The programs are in the folder `examples/P3` of the source of the book. Each program uses a fixed seed, so it prints the same numbers each time, and its tests check those numbers against exact values. Most figures of the book are drawn from the output of such a program.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has a large part of probability theory, from independence and the strong law to conditional expectation and martingales. Boxes with the name "In Lean" stand after some statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Run the simulation first. Each idea of the book first appears in a simulation. A tail event is a run of heads that keeps coming back. A martingale is the fortune of a player in a fair game. A large deviation is a probability that falls on a straight line on a log scale. Run the program, or look at its figure, and guess the theorem before you read it.

Do the small case by hand. Before you read a definition about σ-algebras, filtrations or conditional expectations, take a die or three tosses of a coin and write everything down. On a finite space a σ-algebra is a partition, and a conditional expectation is an average on each cell of the partition. A martingale is a tree of numbers in which each number is the mean of the numbers below it.

Ask what fails without each hypothesis. The limit theorems of probability have short statements with careful conditions: the variables are independent, the variances are summable, the family is uniformly integrable, the stopping time is bounded. For each condition the book gives an example where the theorem fails without it. Find the example before you read it.

## Notation

A probability space is $(\Omega, \mathcal{F}, \mathbb{P})$, and $\mathbb{E}$ is the expectation, as in P1. The σ-algebra generated by a random variable $X$ is $\sigma(X)$, and the law of $X$ is $\mu_X$, the image of $\mathbb{P}$ under $X$. Convergence almost surely, in probability and in law are written $X_n \xrightarrow{\text{a.s.}} X$, $X_n \xrightarrow{\mathbb{P}} X$ and $X_n \xrightarrow{d} X$, as in P1, and convergence in $L^p$ is written $X_n \to X$ in $L^p$. Weak convergence of probability measures is written $\mu_n \Rightarrow \mu$. The characteristic function of $X$ is $\varphi_X(t) = \mathbb{E}[e^{itX}]$, its cumulant generating function is $\Lambda(\theta) = \log \mathbb{E}[e^{\theta X}]$, and the rate function of Cramér's theorem is $I$. The conditional expectation of $X$ given a σ-algebra $\mathcal{G}$ is $\mathbb{E}[X \mid \mathcal{G}]$. A filtration is $(\mathcal{F}_n)$, a stopping time is $\tau$, the process stopped at $\tau$ is $X^\tau$, and the σ-algebra of the past at $\tau$ is $\mathcal{F}_\tau$. The Q-matrix of a chain in continuous time is $Q$, the counting process of a Poisson process is $N_t$, and Brownian motion is $B_t$. The normal law with mean $m$ and variance $\sigma^2$ is $N(m, \sigma^2)$, and the distribution function of $N(0, 1)$ is $\Phi$. A reference such as "P1, Theorem 10.4" or "N6, Theorem 6.3" points to a numbered statement in P1 or N6.

## The four parts

Part I, Chapters 1 to 4, puts probability on the ground of N6 and proves the strong law in general. Chapter 1 builds probability spaces, random variables and their laws, and the σ-algebra of a random variable. Chapter 2 makes expectation an integral, with the limit theorems of N6, uniform integrability and the modes of convergence. Chapter 3 defines independence of σ-algebras and proves the zero-one laws of Kolmogorov and of Hewitt and Savage. Chapter 4 proves Kolmogorov's maximal inequality, the three series theorem and the strong law with its converse. Part II, Chapters 5 to 8, studies limits in law. Its topics are weak convergence and Prokhorov's theorem, and characteristic functions with Lévy's continuity theorem. Then come the central limit theorem of Lindeberg and Feller with the theorem of Berry and Esseen, and the large deviations of Cramér and Sanov. Part III, Chapters 9 to 11, studies conditioning and martingales: conditional expectation given a σ-algebra, martingales and optional stopping, and Doob's convergence theorems, the milestone of the book. Part IV, Chapters 12 and 13, takes a first look at processes: Markov kernels, the Poisson process and Markov chains in continuous time, and then Brownian motion. P4 Stochastic Processes continues from there.

## Reading paths

You can read the book in order. Parts I and III are the core, and every path starts with them. The paths below add chapters for the book that you read next.

- To P4 Stochastic Processes: the core, then Chapters 5, 6 and 7, then Part IV.
- To P7 Mathematical Statistics: the core, then Part II, with its Link sections.
- To P8 High-Dimensional Probability: the core, then Chapters 5, 6 and 8.
- To N16 Ergodic Theory: the core, then Chapter 12.
- A course of one semester: Chapters 1 to 7 and 9 to 11, with Sections 3.6, 5.6, 7.7, 9.6 and 11.8 left out. Two later proofs use a result of a section that this path leaves out. Section 6.6 uses @prop:wconv-ui-means of Section 5.6, and part 2 of @prop:cexp-gaussian uses the regular conditional laws of Section 9.6. Read those statements when you reach them.

Some sections end a chapter with the word "Link" in their heading. They connect the chapter to P2 Statistics, a book that is not a prerequisite of this one. There the book shows how a theorem of the chapter is used in statistics, for example the theorems of Slutsky and of Glivenko and Cantelli. You can skip them, and no later chapter needs them.
