---
title: Sub-Gaussian and sub-exponential variables and Bernstein's inequality
---

A sum of many independent variables is usually close to its mean. This book needs that sentence with numbers: how probable is a deviation of size $t$, for this $n$ and this $t$? The central limit theorem gives a limit for $n \to \infty$ and no bound for a fixed $n$. This chapter gives the bounds.

The answer depends on the tails of the terms. Some tails fall like $e^{-t^2}$, as for a Gaussian variable or a random sign. Others fall only like $e^{-t}$, as for the square of a Gaussian. For each of the two kinds there is a norm that measures the size of the tail. The norms of independent variables add almost as lengths do in the theorem of Pythagoras, and the tail of the sum follows from its norm.

The two norms and the inequalities of Hoeffding, Khinchin, Bernstein and Bennett are used in every later chapter. A reader who follows the shortest path to the milestone of this book needs Sections 1.1 to 1.4 and Section 1.8 now, and can read the others later.

The programs are in `examples/P8/tails/`.

## Goals

After this chapter you can:

- find the sub-Gaussian norm of a variable, and pass between tails, moments and the moment generating function with explicit constants;
- bound the tail and the moments of a sum of independent sub-Gaussian variables;
- bound a sum of sub-exponential variables with Bernstein's inequality;
- choose between the bounds of Hoeffding, Bernstein and Bennett, and compare each with the exact tail;
- bound the mean of the largest of $N$ variables without any independence;
- compute exact binomial and Poisson tails and the norm of a finite law with a program.

## Prerequisites

From P1 you need Markov's and Chebyshev's inequalities (@thm:markov-inequality, @thm:chebyshev-inequality), the union bound (@thm:union-bound), the [[moment-generating-function|moment generating function]] (@def:mgf, @prop:mgf-normal, @thm:mgf-sum-independent), and the inequalities of Chernoff and Hoeffding (@thm:chernoff-bound, @thm:hoeffding). From P3 you need the [[cumulant-generating-function|cumulant generating function]] (@def:ldev-cumulant). From N6 you need the convergence theorems (@thm:mct-monotone, @thm:mct-dominated), Tonelli's theorem (@thm:fub-tonelli) and the inequalities of Hölder and Jensen (@thm:lsp-holder, @prop:lsp-jensen). From N1 you need Stirling's formula (@thm:stirling).
