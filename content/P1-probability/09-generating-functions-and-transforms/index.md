---
title: Generating functions and transforms
---

In 1873 Francis Galton asked a question about family names [@watson1875]. A man has a random number of sons, and each son passes on the name. The sons have sons of their own, with the same law and independently of each other. What is the chance that the name dies out? @fig:gf-branching-tree shows five generations of one such family. Some lines stop after one or two generations, and the name survives only if at least one line goes on forever.

::: figure fig:gf-branching-tree {fig=p1-branching-tree width=1}
A family tree of a branching process with the law $p_0 = \frac14$, $p_1 = \frac14$, $p_2 = \frac12$ for the number of sons. Each dot is a man, and the edges join a man to his sons. The generations $Z_0, Z_1, \ldots, Z_5$ have the sizes 1, 2, 3, 3, 4 and 6. The lines that stop are grey; the lines that reach generation 5 are in the accent colour.
:::

The size of a generation is a sum of a random number of random terms, and its law is hard to write down. Henry William Watson found a better tool. He stored the law of the number of sons in one function, $G(s) = p_0 + p_1 s + p_2 s^2 + \cdots$. Then the law of generation $n$ is stored in the $n$-th iterate $G(G(\cdots G(s)))$, and the chance of extinction is a fixed point of $G$. This chapter proves both facts and gives the full answer. The name dies out with probability 1 exactly when a man has at most one son on average, except when each man has exactly one son.

Such a function is a generating function. It turns a law into a power series, sums of independent variables into products, and moments into derivatives. For variables with values in $\{0, 1, 2, \ldots\}$ we use the probability generating function $\mathbb{E}[s^X]$. For all real variables we use the moment generating function $\mathbb{E}[e^{tX}]$. When it is finite near 0, it fixes the law, and this gives the shortest proofs that sums of independent normal variables are normal and that sums of independent Poisson variables are Poisson.

## Goals

After this chapter you can:

- compute the probability generating functions of the classic discrete laws, and get the probabilities, the mean and the variance from them;
- find the law of a sum of independent variables, and of a sum with a random number of terms, with products and compositions of generating functions;
- define a branching process, and find its probability of extinction as the smallest fixed point of a generating function;
- compute moment generating functions, and get the moments from their derivatives at 0;
- use the uniqueness of the moment generating function to identify the law of a sum, and recognize the laws for which the moment generating function is infinite.

## Prerequisites

From Chapter 1 you need the continuity of probability (@thm:continuity-of-probability). From Chapters 3 and 4 you need probability mass functions, densities, the expectation, the moments and the variance (@def:pmf, @def:density, @def:expectation-general, @def:moment, @prop:variance-formula). From Chapter 5 you need the classic discrete laws (@sec:dl-table). From Chapter 6 you need the exponential, normal and gamma laws, and from Chapter 7 you need independent random variables and the expectation of a product (@def:independent-random-variables, @thm:expectation-product-independent). From Chapter 8 you need Wald's identity (@thm:wald-identity). From the calculus course you need power series, their radius of convergence and their derivatives (@def:power-series, @def:radius-of-convergence, @thm:power-series-differentiable), the product of power series (@prop:ps-product), the intermediate value theorem (@thm:intermediate-value) and the mean value theorem (@thm:mean-value).
