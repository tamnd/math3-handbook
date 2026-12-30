---
title: How to use this book
---

Throw a thousand random points into the unit square, and count the points that fall into the quarter disc. The fraction of hits estimates the area of the quarter disc, with an error that falls like $n^{-1/2}$ in the number $n$ of points. Do the same with the integral of a function of ten variables. The error still falls like $n^{-1/2}$, and a grid with the same number of points has a larger error. This is the Monte Carlo method: an integral is a mean, and an average of random values estimates the mean. This book proves when the method works, how large its error is, and how to make the error smaller. When independent values with the right law cannot be had, the book makes them with a Markov chain whose law converges to the target. The milestone of the book is in Chapter 8. Under a drift and a minorization condition, a Metropolis-Hastings chain converges at a geometric rate. Its averages then satisfy a central limit theorem. @fig:c13-chapter-graph shows the eleven chapters of the book and how they depend on each other.

::: figure fig:c13-chapter-graph {fig=c13-front-chapter-graph width=0.95}
The eleven chapters of this book in three parts, with short titles. Each box names its part, and the boxes of each part share a color. An arrow from one chapter to another says that a proof or a definition of the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, and an arrow that follows from such a path is not drawn. Chapter 8, the milestone, has a thick frame. The arrows are uses of proofs, not advice on reading: Chapters 2 and 11 are easier after Chapter 1, and Chapter 6 starts from P4.
:::

## Why read it

P1 Probability gave the crude Monte Carlo estimator and its error $\sigma/\sqrt{n}$, rejection sampling, and the Metropolis chain on a finite set. P4 Stochastic Processes proved the ergodic theorem for chains on a countable set, Foster's criterion, and the central limit theorem for chains by renewal. C1 Numerical Analysis gave quadrature rules whose error falls like a power of the step. This book joins the three, and it asks four questions. How large is the error of an average of random values, for large $n$ and for a fixed $n$? How do we make random values with a given law, and how do we make their variance smaller? When the values come from a chain on a general space, does the average converge, and how fast? What do gradients, particles and levels of accuracy add?

The answers are the theorems of the book. The central limit theorem, the bounds of Chebyshev and Hoeffding and the lower bound of Bakhvalov answer the first question. Inversion, rejection, the ratio of uniforms, variance reduction, importance sampling and quasi-Monte Carlo answer the second. The splitting of a chain at a small set, the ergodic theorem by regeneration, Harris's theorem and the central limit theorem for chains answer the third. Langevin and Hamiltonian samplers, particle filters and multilevel estimators answer the fourth.

When you finish the book, you can:

- estimate an integral with an interval of known coverage, and say how many samples a given error needs, in the limit and for a fixed $n$;
- prove that no deterministic rule beats the rate $n^{-1/d}$ on the Lipschitz functions of $[0, 1]^d$;
- write a sampler for a density by inversion, rejection, the ratio of uniforms, composition or a ziggurat, and prove that it is correct;
- choose among antithetic pairs, control variates, stratification, Latin hypercubes and conditioning, and prove the variance of each;
- design an importance sampler, judge it by its weights, and prove when it is efficient for a rare event;
- bound the error of a quasi-Monte Carlo rule by the discrepancy of its points, build Halton points and lattice rules, and say why $(\log n)^d/n$ is near the best order;
- split a chain on a general space at a small set, and prove the ergodic theorem by regeneration;
- write the Metropolis-Hastings and Gibbs kernels for a target, and prove that they leave it invariant;
- prove geometric ergodicity from a drift and a minorization condition, check both for a random walk Metropolis chain, and prove the central limit theorem for its averages;
- prove that the unadjusted Langevin algorithm contracts for a strongly log-concave target, and that Hamiltonian Monte Carlo leaves its target invariant;
- run a particle filter, prove that its estimate of the likelihood is unbiased, and bound its error;
- compute the cost of a multilevel estimator from three rates, and prove the complexity theorem of Giles.

## Who this book is for

The book is for graduate students who have finished P4 Stochastic Processes and C1 Numerical Analysis. It is also for adults who learn on their own. You may study with friends or a class, run the programs together and compare the results. A later volume on uncertainty quantification, C27, will start from this book.

From P4 you need the parts that its reading path to C13 names: Chapters 1 to 4, and Sections 7.1 to 7.3 and 7.8. They give chains on a countable set, invariant measures from excursions, the ergodic theorem, Foster's criterion, coupling, renewal processes and the central limit theorem for chains. Chapter 6 extends these results to general spaces, and Chapter 8 extends the central limit theorem.

From P3 Probability Theory you need the strong law of large numbers, and weak convergence with Slutsky's lemma and the portmanteau theorem. You also need the central limit theorem, the condition of Lindeberg and the bound of Berry and Esseen. Then come conditional expectation, martingales with optional stopping, the tilted laws of large deviations, and kernels on general spaces. From P1 you need the crude Monte Carlo estimator, the inequalities of Chebyshev and Hoeffding, inversion, rejection, the Metropolis chain, total variation and coupling. From C1 you need the quadrature rules of Chapter 6 and the one-step methods of Chapter 10. From N6 Measure you need the theorems of Fubini and Tonelli and the spaces $L^p$, and from A1 Linear Algebra the Cholesky factorization.

The closure of this book holds A1, A2, C1, D1, F1, F3, G1, N1, N2, N3, N6, P1, P3, P4 and the school volumes except S22. The book names some volumes outside the closure, in notes and in pointers that no proof uses. These are P2 Statistics, P6 Stochastic Calculus, P7 Mathematical Statistics, P8 High-Dimensional Probability, C8 Classical Mechanics and D15 Randomized Algorithms. When a result of such a volume is needed, this book proves it again or states it with a source. Take the test @sec:c13-are-you-ready first. It takes about an hour. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question, worked out on one example of the stock below.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives the definitions, the theorems with full proofs, and worked examples. A long proof starts with its plan. A theorem that the book states without proof is marked "stated", and it names a source.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/C13` of the source of the book, with tests that check its numbers. The figures of each chapter are drawn by programs in the folder `figs/C13`, with fixed seeds.
6. Notes on Lean. Lean is a computer program that checks every step of a proof, and F1 teaches how to read it. The source of each definition and theorem says whether the Lean library Mathlib has it, and under which name.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Sixteen exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers. One exercise, with the name "Compute", asks you to change a parameter of a program and predict the result before you run it. Another exercise, with the name "Lean", asks for a proof in Lean. Every exercise has a solution or a hint.

## How to read

Run the program first, and predict its outcome before you read the proof. The book keeps five rules.

- Each new idea starts with the smallest example, from a fixed stock. The stock is the integral of $e^x$ over $[0, 1]$, the area of the quarter disc, and the tail $\mathbb{P}(Z > 5)$ of a standard normal $Z$. It also has the integrands $\prod_{j \le d} (1 + (x_j - \frac12)/j)$ and $\prod_{j \le d} e^{x_j}/(e - 1)$ on $[0, 1]^d$, and the chain $X_{n+1} = \rho X_n + \sqrt{1 - \rho^2} \, \varepsilon_{n+1}$ with $\rho = 0.9$. The targets are the normal law, the Student law with three degrees of freedom, the Gaussian law $N(0, \mathrm{diag}(1, 100))$, and a bivariate Gaussian law with correlation $\rho$. The stock ends with a linear Gaussian state space model and a European call on geometric Brownian motion.
- A number in the text comes from a program in `examples/C13`. Every Monte Carlo number comes with its standard error and the seed of its run.
- A theorem marked "stated" is not proved in this book. The text says so at the place where it states it, and it names a source. No result with a full proof rests on a stated theorem.
- The word "open" has a date. When the text says that a question is open, it gives the year in which this was true, as in "open in 2026".
- A claim about cost names its model. It says what one step costs, such as one value of a density, of its gradient or of a path. It also names the distance that measures the error.

You can check some numbers of the book now. For the standard normal $Z$, $\mathbb{P}(Z > 5) = 2.86651572 \cdot 10^{-7}$. A crude estimate with a relative error of $0.1$ needs $3.49 \cdot 10^8$ draws. With $10^6$ draws, no draw hits the event with probability about $0.75$, and the estimate is then 0. Chapter 1 explains these numbers, and Chapter 4 repairs the estimate.

## Notation

The letter $\pi$ is the target law, and also its density with respect to a reference measure $\lambda$, which is Lebesgue measure unless a section says otherwise. The letter $\pi$ also stands for the number $3.14159\ldots$ in Section 1.1, in the constants of normal densities and in the exponentials of Chapter 5. At the first such use, each chapter says so. $f$ is the function to integrate, $\theta = \pi(f)$ is its integral, $\hat{\theta}_n$ is an estimator from $n$ samples, and $\sigma^2 = \operatorname{Var}_\pi f$ is the variance of one sample. $n$ and $d$ are the number of samples and the dimension. $U$ and $U_i$ are uniform variables in Chapters 1 to 5, 10 and 11. $Z$ is a standard normal variable or vector, and $\mathbb{P}$ and $\mathbb{E}$ are probability and mean.

$P$ is a Markov kernel, with $\mu P$, $Pf$ and $P^n$ as in P3 and P4, and $\mu$ is an initial law. $Q$ and $q(x, y)$ are a proposal kernel and its density, and $\alpha(x, y)$ is the acceptance probability. In Chapter 4, $q$ is the proposal density and $w = \pi/q$ is the importance weight. $C$, $\nu$ and $\varepsilon$ are a small set, a minorizing probability and the constant in $P(x, \cdot) \ge \varepsilon \nu$ on $C$. $V$ is a drift function with the constants $\gamma$ and $K$ in $PV \le \gamma V + K$. $d_{\mathrm{TV}}$ is the total variation distance of P1, the largest difference of the two laws on one set. In Chapter 8, $\rho_\beta$ is a weighted distance, with $\rho_0 = 2 d_{\mathrm{TV}}$. $g$ solves the Poisson equation $g - Pg = f - \pi(f)$, and $\sigma^2_\infty(f)$ is the asymptotic variance of a chain average.

In Chapter 5, $D^*_n$ and $D_2$ are the star and the $L^2$ discrepancy of $n$ points, and $V_{\mathrm{HK}}(f)$ is the variation of Hardy and Krause. In Chapter 9, $\pi \propto e^{-U}$ with a potential $U$, and $m$ and $L$ are the constants of convexity and smoothness. There $p$ is the momentum, and $W_2$ is the Wasserstein distance of order 2. In Chapter 10, $M_t$, $G_t$, $\gamma_t$, $\eta_t$ and $Z_t$ belong to a Feynman-Kac model, and $N$ is the number of particles. In Chapter 11, $\ell$ is a level, $L$ is the finest level, and $\alpha$, $\beta$ and $\gamma$ are the rates of Giles. $h$ is a step size throughout. A reference such as "P4, Section 2.6" points to a section of P4.

## The three parts

Part I, Chapters 1 to 5, uses independent points. Chapter 1 proves the error of the crude estimator, the interval from the central limit theorem, the bounds for a fixed $n$, and the lower bound for deterministic rules. Chapter 2 makes random variables from uniform numbers, by inversion, rejection, the ratio of uniforms, composition and the ziggurat. Chapter 3 makes the variance smaller with antithetic pairs, control variates, stratification, Latin hypercubes and conditioning. Chapter 4 changes the law of the samples by importance sampling, with rare events as the main use. Chapter 5 replaces random points by points that spread out, and bounds the error by the discrepancy.

Part II, Chapters 6 to 8, is Markov chain Monte Carlo. Chapter 6 studies chains on general spaces, splits them at a small set, and proves the ergodic theorem by regeneration. Chapter 7 builds the Metropolis-Hastings and Gibbs kernels and proves that they leave their target invariant. Chapter 8, the milestone, proves geometric ergodicity by Harris's theorem and the central limit theorem for chains.

Part III, Chapters 9 to 11, adds gradients, particles and levels. Chapter 9 studies Langevin and Hamiltonian samplers in high dimension. Chapter 10 builds particle filters and other sequential Monte Carlo methods. Chapter 11 builds multilevel estimators for quantities that need a discretization.

## Reading paths

You can read the book in order. The paths below take what one goal needs. Some paths take a few sections of a chapter, and those sections do not use the rest of their chapter.

- To the milestone: Sections 1.2 and 1.3, 6.2 to 6.4 and 6.8, 7.2 and 7.3, 8.2 and 8.3, and 8.5 to 8.8.
- The ergodic theorem by regeneration: Sections 6.2 to 6.7.
- Monte Carlo with independent points: Chapters 1 to 4.
- Quasi-Monte Carlo: Sections 1.2, 1.3, 1.6, 1.8, 3.4 and 3.5, and Chapter 5.
- Sampling in high dimension: Sections 6.2, 6.3, 7.2, 8.2 and 8.3, and Chapter 9.
- Filtering: Sections 1.2, 1.3, 4.2 to 4.5, 6.2 and 7.2, and Chapter 10.
- Computational finance: Chapters 1, 3, 4 and 11.
- From P4: read P4, Chapters 1 to 4 and Sections 7.1 to 7.3 and 7.8, before Chapter 6.
- A course of one semester: Chapters 1 to 4 without Sections 1.7, 2.8 and 4.8, then Chapters 6 to 8 without Sections 6.9, 7.8 and 8.9.

The program of @fig:c13-chapter-graph checks each path: every section that a path takes uses only sections that the path also takes.
