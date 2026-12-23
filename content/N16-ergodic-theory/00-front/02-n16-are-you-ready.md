---
title: Are you ready?
---

This test checks the skills that this book uses from N6 Measure and Integration, N7 Functional Analysis, N10 Dynamical Systems and P3 Probability Theory. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:n16-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 2, 4, 7, 10, 12 and 14 are needed from Chapter 1 on. Question 15 is needed for Chapter 2, and Questions 1, 3, 5, 6 and 13 for Chapter 3. Question 9 is needed for Chapter 4, Question 8 for Chapter 5, and Question 11 for Chapter 8.

## Measure and integration

Here $m$ is Lebesgue measure on $[0, 1)$.

1. Let $A_1, A_2, \ldots$ be measurable subsets of $[0, 1)$ with $\sum m(A_n) < \infty$. How many of the sets contain a typical point $x$? Give sets $A_n$ with $m(A_n) = 1/n$ such that every point of $[0, 1)$ is in infinitely many of them.
2. Let $T(x) = 2x \bmod 1$ on $[0, 1)$. Find the image of $m$ under $T$. You can do this with the measures of intervals only. Which theorem says that intervals are enough?
3. Let $f_n = n\,1_{(0, 1/n)}$ on $[0, 1)$. Find $\lim_n f_n(x)$ for each $x$, and find $\lim_n \int f_n \, dm$. Which hypothesis of the dominated convergence theorem fails? What does Fatou's lemma say here?
4. Let $\nu$ be the measure on $[0, 1)$ with the density $\frac{1}{(1 + x)\log 2}$ with respect to $m$. Show that $\nu$ is a probability measure with the same null sets as $m$. Find the density of $m$ with respect to $\nu$.
5. Let $f(x, y) = x + y^2$ on the unit square with Lebesgue measure. Find the conditional expectation of $f$ given the first coordinate. What is the conditional expectation of a function given a partition of the square into finitely many sets of positive measure?

## Functional analysis

6. Let $P$ be the orthogonal projection of a Hilbert space onto a closed subspace $M$. Show that $\langle Pf, g \rangle = \langle f, Pg \rangle$ for all $f$ and $g$. In $L^2$ of a probability measure $\mu$, what is $Pf$ if $M$ is the space of the constant functions?
7. Let $f \in L^2[0, 1)$ with $f(x + \frac{1}{3} \bmod 1) = f(x)$ for almost every $x$. Which Fourier coefficients of $f$ can be different from 0? What follows for $f$ if the number $\frac{1}{3}$ is replaced by an irrational number?
8. Let $\mu_n = \frac{1}{n}\sum_{k = 0}^{n - 1} \delta_{k/n}$, where $\delta_a$ is the point mass at $a$. To which measure on $[0, 1]$ does $\mu_n$ converge in the weak-star topology? Which theorem gives a convergent subsequence for every sequence of probability measures on $[0, 1]$?
9. Let $Kf(x) = \int_0^1 \cos(2\pi(x - y))\,f(y) \, dy$ on $L^2[0, 1)$. Find all eigenvalues of $K$ that are not 0, with their eigenspaces. Why does an eigenvalue $\lambda \ne 0$ of a compact operator have an eigenspace of finite dimension?

## Probability

10. Throw a fair coin again and again. Which of these two events is a tail event: "the symbol 1 comes infinitely often", or "the first 1 comes at an odd place"? Find the probability of each. What does Kolmogorov's 0-1 law say?
11. Let $f \in L^1[0, 1)$, and let $f_n(x)$ be the mean of $f$ over the dyadic interval of length $2^{-n}$ that contains $x$. In which two senses does $f_n$ converge to $f$? Let $f$ be the indicator function of a set $A$ of positive measure. What does this say about the share of $A$ in small dyadic intervals?
12. A Markov chain on the states 0 and 1 has the matrix with the rows $(0.7, 0.3)$ and $(0.6, 0.4)$. Each row belongs to the state from which the chain starts a step. Find its stationary law. If the chain starts with this law, what is the probability of the path $0, 1, 0$?

## Dynamical systems

13. Let $\alpha$ be irrational and $f(x) = \cos 2\pi x$. Show that
$$ \left| \frac{1}{N}\sum_{n = 0}^{N - 1} f(x + n\alpha) \right| \le \frac{1}{N\,|\sin \pi\alpha|} $$
for each $x$. What does this say about the averages of $f$ along the orbits of the rotation by $\alpha$?
14. Let $\sigma$ be the shift on the two-sided sequences of the symbols 0 and 1. How many points satisfy $\sigma^n x = x$? Describe a point with a dense orbit. How many words of length 1, 2, 3, 4 and 5 have no two symbols 1 side by side, and what is the topological entropy of the shift on the sequences with this property?
15. Let $T(x) = 2x \bmod 1$ on the circle. Which of the points $0$, $\frac{1}{4}$ and $\frac{1}{3}$ are recurrent? Give a minimal set of $T$ with exactly two points.
