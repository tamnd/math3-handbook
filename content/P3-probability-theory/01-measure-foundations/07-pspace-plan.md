---
title: What changes and what does not
---

Let $X_1, X_2, \ldots$ be independent, each with the density $2 x^{-3}$ on $[1, \infty)$. Then $\mathbb{E}[X_1] = \int_1^\infty 2 x^{-2} \, dx = 2$, but $\mathbb{E}[X_1^2] = \int_1^\infty 2 x^{-1} \, dx = \infty$. Do the running means $(X_1 + \cdots + X_n)/n$ converge to $2$? The strong law of P1 (@thm:strong-law-fourth-moment) needs a finite fourth moment, and the weak law of P1 needs a finite variance. So P1 gives no answer, although each $X_k$ has a finite mean. Chapter 4 proves that the answer is yes, with probability $1$. Its proof needs the tools of this chapter: an infinite sequence of independent variables on one probability space, and the events that the whole sequence decides.

This is the pattern of the volume. P1 proved many limit theorems under extra conditions, such as a finite fourth moment or a moment generating function, or it stated them and left the proofs for later. P3 removes the extra conditions and gives the missing proofs. The computations of P1 stay the same. A mean is a sum or an integral, the variance of a sum of independent variables is the sum of the variances, and a law is fixed by its distribution function. What changes is the ground under them. Events are the sets of a σ-algebra, expectations are the integrals of N6, and limits of random variables are random variables.

## The road

@fig:pspace-road and the table join the statements of P1 to the chapters of P3 that prove them in general.

::: figure fig:pspace-road {fig=p3-pspace-road width=1.0}
The road of the volume. Each row joins a statement of P1, in a special case or without proof, to the chapter of P3 that proves it in general.
:::

| Statement of P1 | What P1 assumed | Where P3 proves it in general |
| --- | --- | --- |
| Probability on a σ-algebra (@def:probability-space) | laws given by tables and densities | Chapter 1: random elements, σ(X), all laws on $\mathbb{R}$ |
| The second lemma of Borel and Cantelli (@thm:borel-cantelli-second) | independent events | Chapter 3: Kolmogorov's 0-1 law, the Hewitt-Savage law |
| The strong law (@thm:strong-law-fourth-moment) | a finite fourth moment | Chapter 4: a finite mean is enough |
| The continuity theorem (@thm:mgf-continuity) | moment generating functions, stated | Chapter 5: tightness, Helly's selection theorem |
| The uniqueness of the moment generating function (@thm:mgf-uniqueness) | stated without proof | Chapter 6: characteristic functions and inversion |
| The central limit theorem (@thm:clt) and the Berry-Esseen bound (@prop:berry-esseen) | identical laws, the bound stated | Chapter 7: Lindeberg's condition, the proof of the rate |
| Chernoff's bound (@thm:chernoff-bound) | an upper bound only | Chapter 8: Cramér's theorem, the exact exponential rate |
| Conditional expectation (@thm:conditional-expectation-exists) | given a variable, through N6 | Chapter 9: given a σ-algebra, regular conditional laws |
| Wald's identity (@thm:wald-identity) | a count $N$ independent of the summands | Chapters 10 and 11: optional stopping, martingale convergence |
| The convergence of chains (@thm:markov-convergence) | discrete time | Chapter 12: kernels, the Poisson process, chains in continuous time |
| Simulation of Brownian motion (P1, Chapter 13) | random walks with small steps | Chapter 13: Lévy's construction and the first properties |

Chapters 1 to 4 lay the ground and prove the strong law. Chapters 5 to 8 study limits in law: weak convergence, characteristic functions, the central limit theorem and large deviations. Chapters 9 to 11 study conditioning and martingales. Chapters 12 and 13 take a first look at processes in continuous time.

## What this chapter gave

The chapter turned four facts of P1 into tools that the rest of the volume uses without comment.

1. A model of a random experiment is a probability space, and many spaces model the same experiment (@prop:pspace-three-models). The questions are about laws, and a law on $\mathbb{R}$ is fixed on half-lines (@thm:pspace-law-unique).
2. A random element of any measurable space has a law, its image measure (@def:pspace-law). Random vectors, sequences and functions are all random elements.
3. The σ-algebra $\sigma(X)$ holds the events that $X$ decides, and a $\sigma(X)$-measurable variable is a function of $X$ (@thm:pspace-doob-dynkin).
4. Each law on $\mathbb{R}$ is a sum of a discrete, an absolutely continuous and a singular continuous part (@thm:pspace-lebesgue-decomposition-law). Each law, and each sequence of independent laws, can be made from one uniform variable (@prop:pspace-quantile-sample).

::: pitfall pit:pspace-which-space (Do not depend on the space)
A statement that depends on the choice of the space is usually not a statement of probability. "The variable $X$ is the identity on $[0, 1)$" depends on the space. "The variable $X$ is uniform on $[0, 1)$" does not. Two variables with the same law on different spaces have the same means, quantiles and tail probabilities. When a proof builds a convenient space, as in the proof of @prop:pspace-quantile-sample, the result must be stated in terms of laws.
:::

::: check chk:pspace-plan
1. For the variables of the opening example, does P1's weak law apply? Why or why not?
2. Which chapter of P3 proves the central limit theorem for a sum of independent variables with different laws?
3. Let $X$ be the identity on $[0, 1)$ and $Y(\omega) = 1 - \omega$ on the same space. Are $X$ and $Y$ equal? Are they equal in law?
:::
