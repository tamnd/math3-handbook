---
title: Independence, product measures and Kolmogorov's 0-1 law
---

Toss a fair coin $n$ times and let $L_n$ be the longest run of heads. In the first $64$ tosses of the sequence that the figure program draws with seed $6$ the longest run has $5$ heads, and in the first $2^{14} = 16384$ tosses it has $13$. @fig:indep-opening draws all the runs of this sequence against $\log_2 n$. The longest run follows the line $\log_2 n$ closely, and no run comes near the line $2 \log_2 n$. Each new seed gives another sequence and the same picture.

::: figure fig:indep-opening {fig=p3-indep-opening width=1.0 panels=2}
The runs of heads in fair tosses with seed $6$. (a) The first $64$ tosses, where a filled cell is a head, with the longest run framed. (b) The $2^{14}$ tosses against $\log_2 n$: each run of heads that ends at toss $n$ is a dot at the height of its length, and the staircase is the longest run $L_n$. The solid line is $\log_2 n$ and the dashed line is $2 \log_2 n$.
:::

So the ratio $L_n / \log_2 n$ seems to tend to $1$ for each sequence. This is a statement with the probability $1$, and the chapter proves it (@prop:indep-longest-run). The proof uses the two lemmas of Borel and Cantelli of P1. The second lemma needs independence, and the events "a long run starts here" overlap, so the chapter first makes independence precise for σ-algebras and proves a second lemma with less independence.

Many events of this kind have the probability $0$ or $1$ for a simple reason. They do not change when the first few tosses change. Kolmogorov's 0-1 law says that such a tail event of an independent sequence has the probability $0$ or $1$. The Hewitt-Savage law says the same for events that do not change when finitely many terms of an i.i.d. sequence are permuted, such as "the random walk visits $0$ infinitely often". These laws do not say which of the two values is right, but they reduce the question to a yes or no. A bound, a lemma or a simulation then often decides it.

The chapter also builds the tools under these results. Independence is checked on a π-system, by the π-λ theorem of N6. Disjoint blocks of an independent family are independent. The joint law of independent variables is a product measure, so Fubini's theorem gives $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$. Pairwise independence is weaker than mutual independence, and it is enough for variances and for derandomized algorithms. A Go package computes each example with fixed seeds. The figure programs use the generator of Python, so their sequences differ from those of the Go examples.

## Goals

After this chapter you can:

- define independent σ-algebras, and check independence on a π-system of generators;
- use the grouping lemma to show that functions of disjoint blocks of an independent family are independent;
- identify independence with a product law, and compute means of products with Fubini's theorem;
- build $2^k - 1$ pairwise independent bits from $k$ fair bits, and use them to derandomize an algorithm;
- prove the second lemma of Borel and Cantelli from a bound on a variance, and prove that the longest run of heads grows like $\log_2 n$;
- recognize tail events and exchangeable events, and prove the 0-1 laws of Kolmogorov and of Hewitt and Savage;
- use a 0-1 law with a bound to compute the radius of a random power series and to decide when a random walk comes back infinitely often.

## Prerequisites

From P1 you need independent events and random variables, and the two lemmas of Borel and Cantelli (Chapter 2). You also need covariance and the variance of a sum (Chapter 7), Chebyshev's inequality (Chapter 4), the laws of large numbers (Chapter 10), and the random walk of Chapter 12. From N6 you need the π-λ theorem (Chapter 2) and product measures with the theorems of Tonelli and Fubini (Chapter 7). From Chapters 1 and 2 you need the σ-algebra of a random variable, the uniqueness of a law on a π-system, the coin tosses as binary digits and the convergence theorems.
