---
title: How to use this book
---

In 1908 a chemist at a brewery in Dublin published a study of ten patients who had tried two sleeping drugs. Under one drug the patients slept 1.58 hours more on average than under the other, and the ten differences had a sample standard deviation of 1.23 hours. Was the difference real, or was it chance? With ten numbers the normal approximation of P1 is not good enough. The chemist, W. S. Gosset, found the law that the question needs. Probability starts from a model and computes what the data will look like. Statistics goes the other way: it starts from the data and asks what the model can be. This book gives the theorems that make that step honest, and the methods that follow from them. @fig:p2-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:p2-chapter-graph {fig=p2-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II is used by Parts III and IV, and Part III is used by Part IV.
:::

## Why read it

Every science that measures something uses statistics. A clinical trial, a survey before an election, a test of a new part in a factory and the training of a model in machine learning all ask the same questions. What is a good guess for an unknown number? How far from the truth can the guess be? Do the data agree with a claim, or do they speak against it? This book answers these questions with proofs, and it shows how each answer is computed on real data.

When you finish the book, you can:

- describe a sample by its order statistics, quantiles, empirical distribution function and kernel density estimate, and prove the Glivenko-Cantelli theorem;
- derive the chi-squared, $t$ and $F$ laws, and prove that the mean and the variance of a normal sample are independent;
- use Slutsky's theorem and the delta method for statistics of large samples;
- judge an estimator by its bias, its variance, its mean squared error and its consistency, and improve it with a sufficient statistic;
- compute maximum likelihood estimators, prove the Cramér-Rao bound, and use the normal approximation of the maximum likelihood estimator;
- build confidence intervals from pivots, from the likelihood and for a proportion, and say what their coverage means;
- design tests, prove the Neyman-Pearson lemma, compute p-values and power, and say what a p-value does not mean;
- update a conjugate prior to a posterior, and compute posterior means, credible intervals and predictive laws;
- use rank tests, permutation tests and the bootstrap when you do not trust a parametric model, and know when the bootstrap fails;
- fit a linear model by least squares, check it with residuals and the hat matrix, and run the analysis of variance;
- prove the Gauss-Markov theorem and Cochran's theorem, and get from them the exact $F$ test of a linear hypothesis.

## Who this book is for

The book is for students in the second year of university who have finished P1 Probability, N2 Multivariable Calculus and A2 Advanced Linear Algebra. It is also for adults who learn on their own and want to know why the methods of statistics work. Readers who know the first ideas of S22 Statistics will meet them again here, with proofs. P7 Mathematical Statistics starts from this book, and so do the later books on statistics and on learning from data.

You need Chapters 3 to 11 of P1: random variables, expectation and variance, the classic laws, joint laws, conditional expectation, generating functions, the laws of large numbers and the central limit theorem. You need Chapters 10 to 12 of A1: projections, least squares, the spectral theorem and positive definite matrices. From A2 you need the positive operators and their square roots in Chapter 9. From N2 you need the Hessian, the critical points of Chapter 7 and the change of variables in a multiple integral of Chapter 11. Take the test @sec:p2-are-you-ready first. It takes about 45 minutes. Each answer names the section of P1, A1, A2, N1 or N2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a data set or a picture, and then gives definitions, theorems with full proofs, and examples with numbers. A box with the name "Pitfall" names an error that is easy to make, and many of these errors are made in published work.
5. Algorithms. Many sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/P2` of the source of the book, with tests that check them. They compute the $t$, chi-squared and $F$ laws, fit models by maximum likelihood and by least squares, and run rank tests, permutation tests and the bootstrap.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter. Each chapter also has one exercise marked (Compute), which asks for a program.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. F1 teaches how to read Lean, from Section 1.6 on.

## How to read

Proofs are half of this book, and data are the other half. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Test each method on small data sets by hand. A sample of three or four numbers shows most of the ideas: you can list all its resamples, all its permutations and all its ranks. Then run the method on a large sample with a program, and compare the answer with the theorem. A simulation does not prove a theorem, but it finds a wrong one fast.

The data sets of the book are of two kinds. Real data, such as Gosset's sleep data and the counts of soldiers killed by horse kicks, are copied from the named source. Simulated data come from a program with a fixed seed, so you can make them again. The text says which kind each data set is.

## Notation

$X_1, \dots, X_n$ is a sample: independent random variables with a common law. The small letters $x_1, \dots, x_n$ are the observed values. Capital letters are random and small letters are data, and the book keeps to this rule. $\bar X_n$ is the sample mean and $S_n^2 = \frac{1}{n-1} \sum_i (X_i - \bar X_n)^2$ is the sample variance. $X_{(1)} \le \dots \le X_{(n)}$ are the order statistics, and $F_n$ is the empirical distribution function.

A statistical model is a family $\{P_\theta : \theta \in \Theta\}$ of laws, and $E_\theta$ and $\operatorname{Var}_\theta$ are the mean and the variance under $P_\theta$. An estimator of $\theta$ is written $\hat\theta$ or $\hat\theta_n$. $L_n(\theta)$ is the likelihood, $\ell_n(\theta) = \ln L_n(\theta)$, and $I(\theta)$ is the Fisher information of one observation. $z_\alpha$ is the upper $\alpha$ point of the standard normal law, so $\Phi(z_\alpha) = 1 - \alpha$. In the same way $t_{k,\alpha}$, $\chi^2_{k,\alpha}$ and $F_{m,n,\alpha}$ are the upper $\alpha$ points of the $t$, chi-squared and $F$ laws. $N_p(\mu, \Sigma)$ is the normal law on $\mathbb{R}^p$ with mean $\mu$ and covariance matrix $\Sigma$.

In a linear model, $X$ is the $n \times p$ design matrix, $\beta$ is the vector of coefficients and $H = X(X^\top X)^{-1} X^\top$ is the hat matrix. $\hat Y = HY$ are the fitted values, $e = Y - \hat Y$ the residuals, $\mathrm{RSS} = \|e\|^2$, and $s^2 = \mathrm{RSS}/(n - p)$. In Chapter 7, $\pi(\theta)$ is a prior and $\pi(\theta \mid x)$ a posterior. A reference such as "P1, Section 11.7" points to a section of P1.

## The four parts

Part I, Chapters 1 and 2, is about samples. Chapter 1 describes a sample with numbers and pictures, and proves that the empirical distribution function converges to the true one. Chapter 2 finds the laws of the statistics of a normal sample, the chi-squared, $t$ and $F$ laws, and gives the tools for large samples. Part II, Chapters 3 to 5, is about estimation: what makes an estimator good, the method of maximum likelihood, and confidence intervals. Part III, Chapters 6 to 9, is about inference: tests and p-values, Bayesian inference, rank and permutation tests, and the bootstrap. Part IV, Chapters 10 to 12, is about linear models: least squares regression, the analysis of variance, and the normal linear model with the theorems of Gauss-Markov and Cochran.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1 to 6 and Chapter 10.
- The data analysis path: Chapters 1, 2, 3, 5, 6, 9 and 10. Sections 5.5 and 5.6 use Chapter 4, so skip them on this path.
- The Bayesian path: Chapters 1 to 4 and Chapter 7.
- The distribution-free path: Chapter 1, Sections 6.1 and 6.2, and Chapters 8 and 9.
- The linear models path: Chapter 2 and Chapters 10 to 12.
- The path to P7 Mathematical Statistics: Chapters 2 to 7 and Chapter 12.
