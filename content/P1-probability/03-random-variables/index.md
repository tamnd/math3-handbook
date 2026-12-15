---
title: Random variables and distributions
---

Toss a coin three times. The sample space has eight outcomes, from TTT to HHH, and each has the probability $\frac18$. Often you do not care which of the eight outcomes came. You care about one number, for example the number of heads. This number depends on the outcome: HHT gives 2 and TTT gives 0. So it is a function on the sample space, with values in $\mathbb{R}$. @fig:rv-map draws this function as arrows from the outcomes to the points 0, 1, 2 and 3 of the line.

::: figure fig:rv-map {fig=p1-random-variable-map width=0.8}
Three tosses of a coin and the number $X$ of heads. Each outcome on the left goes to its number of heads on the line. The set $B = [2, \infty)$ of the line comes back as the event $X^{-1}(B)$ "at least two heads", which has four outcomes and the probability $\frac12$.
:::

A function from the outcomes to the numbers is a random variable, and it is the main object of probability from this chapter on. The question "what is the chance that $X$ is at least 2?" becomes a question about a set of outcomes: the set of the $\omega$ with $X(\omega) \ge 2$. In @fig:rv-map this set is shaded. It is the preimage of $[2, \infty)$ under $X$, and its probability is $\frac48 = \frac12$.

In a finite model every set of outcomes is an event, so this always works. In the models of Chapter 1 with infinitely many outcomes, not every set is an event. So a random variable must be a function whose preimages are events. This condition is measurability, and @sec:rv-random-variables explains it with care. After that, the outcomes go into the background. The numbers $\mathbb{P}(X \in B)$ form a probability on the line, the distribution of $X$, and one function of one variable, $F_X(x) = \mathbb{P}(X \le x)$, holds all of it.

Most random variables of this course are either discrete, described by a list of probabilities, or have a density, described by an integral. At the end the quantile function turns one uniform number into a random variable with any given distribution, and a short Go program tests it.

## Goals

After this chapter you can:

- explain why a random variable must be a measurable function, and check measurability with half-lines;
- find the distribution of a random variable and tell it apart from the random variable;
- state and prove the properties of a distribution function, and compute probabilities of intervals from it;
- work with probability mass functions and with densities, and tell which one, if any, a random variable has;
- find the distribution function and the density of a function of a random variable;
- compute quantiles and medians, and simulate a random variable from a uniform number.

## Prerequisites

You need Chapter 1: probability spaces, the σ-algebra $\mathcal{B}(\mathbb{R})$ of the Borel sets, the continuity of probability and the uniform probability on an interval. Chapter 2 gives the independent events that some examples and exercises use. From N1 you need series of nonnegative terms (Chapter 4), the derivative (Chapter 7) and the Riemann integral (Chapter 10). You also need the fundamental theorem of calculus (Chapter 11), and the substitution rule and improper integrals over half-lines (Chapter 12). From F1 you need images and preimages of sets under a function.
