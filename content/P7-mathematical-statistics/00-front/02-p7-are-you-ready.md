---
title: Are you ready?
---

This test checks the skills that this book uses from P2 Statistics, P3 Probability Theory, P8 High-Dimensional Probability, N2 Multivariable Calculus and A1 Linear Algebra. It has 15 questions. Do them with a pencil and a table of the normal law. Most people need about 60 minutes. The answers are at the back of the book, in @sec:p7-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 2, 7 and 15 are needed for Chapter 1, and Question 5 for Chapter 2. Questions 1, 3 and 14 are needed for Chapter 3, and Questions 4 and 13 for Chapter 4. Questions 8 and 10 are needed from Chapter 5 on, Question 6 for Chapter 6, and Question 12 for Chapter 7. Questions 9 and 11 are needed for Chapter 10.

## Estimates and tests

1. Let $X_1, \ldots, X_{16}$ be independent and normal with mean $\mu$ and variance $\sigma^2$. Give the joint law of the mean $\bar X$ and the sample variance $S^2$. Which law does $\frac{4(\bar X - \mu)}{S}$ have? For which of these statements do you need that the data are normal?
2. A coin shows heads with an unknown probability $p$. You toss it $n = 10$ times and get $T$ heads. Let $X_i = 1$ if toss $i$ shows heads, and $X_i = 0$ if not. Show that $T$ is sufficient. The product $X_1 X_2$ of the first two tosses has the mean $p^2$. Compute $E(X_1 X_2 \mid T)$, and give its value for $T = 7$. Why is no unbiased estimate of $p^2$ with a smaller variance possible?
3. The lifetimes $X_1, \ldots, X_n$ of lamps are independent with the density $\lambda e^{-\lambda x}$ for $x > 0$. Find the maximum likelihood estimate of $\lambda$ and the Fisher information of one lifetime. What is the limit law of $\sqrt{n}\,(\hat\lambda - \lambda)$? For $n = 100$ and $\hat\lambda = 2$ give an interval for $\lambda$ with a level of about 95 percent.
4. You have 9 independent normal values with mean $\mu$ and variance 1. Find the most powerful test of $\mu = 0$ against $\mu = 1$ at the level $0.05$, and its power. Why is the same test the best one against each $\mu > 0$? Why is there no such test against all $\mu \ne 0$?
5. The probability $p$ of a coin has the prior law $\operatorname{Beta}(2, 2)$, and you see 7 heads in 10 tosses. Give the posterior law. Which estimate of $p$ has the smallest posterior mean of $(a - p)^2$? Which one has the smallest posterior mean of $\lvert a - p \rvert$?
6. The vector $Z$ has 12 independent standard normal coordinates, and $M$ is the matrix of the orthogonal projection onto a subspace of dimension 2. Give the joint law of $\lVert M Z \rVert^2$ and $\lVert Z - M Z \rVert^2$. Divide the first by the second. Which multiple of this quotient has an $F$ law?

## Laws and limits

7. The pair $(X, Y)$ is jointly normal. Both means are 0, both variances are 1, and the covariance is $\rho$. Find the conditional law of $Y$ given $X = x$. Which function $g$ makes $E(Y - g(X))^2$ as small as possible, and what is the smallest value?
8. Let $X_n \Rightarrow X$, and let $Y_n$ go to a constant $c$ in probability. What are the limits in law of $X_n + Y_n$ and $X_n Y_n$? Now let $X_n = \frac1n$ be constant. Does $P(X_n \le 0)$ go to $P(X \le 0)$? For which sets $B$ does $X_n \Rightarrow X$ give $P(X_n \in B) \to P(X \in B)$?
9. Let $X_n = n$ with probability $\frac1n$ and $X_n = 0$ otherwise. Does $X_n$ go to 0 in probability? Do the means go to 0? Name the property that is missing here. Show that a sequence with $E X_n^2 \le 5$ for each $n$ has this property.
10. In $n$ independent trials the outcomes 1, 2, 3 have the probabilities $p_1$, $p_2$, $p_3$ and the counts $N_1$, $N_2$, $N_3$. What is the limit law of the vector with the coordinates $\frac{N_i - n p_i}{\sqrt n}$? Is its covariance matrix invertible?
11. Under the law $P$ the variable $Z$ is standard normal. Let $h$ be a real number, and let $dQ = e^{hZ - h^2/2} \, dP$. Show that $Q$ is a probability. Which law has $Z$ under $Q$?

## Classes, entropy and distance

12. Take the class of all half-lines $(-\infty, t]$. What is its VC dimension? Into how many different subsets can it cut $n$ points of the line? Let $F$ be a continuous distribution function. Show that about $\frac{1}{\varepsilon^2}$ of the half-lines are enough to come within $\varepsilon$ of each indicator function of a half-line in $L_2(F)$. Is the integral $\int_0^1 \sqrt{\ln \frac{1}{\varepsilon^2}} \, d\varepsilon$ finite?
13. Compute the relative entropy of the normal law with mean $h$ and variance 1 with respect to the standard normal law. What is it for samples of size $n$? Use Pinsker's inequality to bound the total variation distance of the two sample laws for $h = \frac{1}{\sqrt n}$. Compare the bound with the exact distance.

## Matrices and derivatives

14. Let $\Sigma = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Find its eigenvalues and its inverse. Is it positive definite? Compare the entry $\Sigma_{11}$ with $\frac{1}{(\Sigma^{-1})_{11}}$. Let $X$ be a normal vector with mean 0 and covariance matrix $\Sigma$. Which law has $X^{\mathsf T} \Sigma^{-1} X$?
15. Let $f(x, y) = \ln(1 + e^x + e^y)$. Find the gradient and the matrix of the second derivatives of $f$ at $(0, 0)$. Use Taylor's formula of order two to estimate $f(0.1, 0.1)$.
