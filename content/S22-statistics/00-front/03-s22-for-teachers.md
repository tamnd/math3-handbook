---
title: A note for teachers and parents
---

This book is for students in the eleventh and twelfth years of school, at about age 16 to 18. It follows S21. The students can compute probabilities with the multiplication rule and with conditional probability, and they know the binomial distribution. From S13 they can describe data with graphs, the mean, the median and the quartiles. They have not yet met the idea that a number computed from a sample is itself random.

## What the book teaches

The book builds statistical reasoning in three steps: how the data was produced, how a sample varies, and how large an effect must be before chance cannot explain it. Chapter 1 is about the design of a study, because no computation can repair data from a biased sample or a study without a control group. Chapters 2 to 5 describe one variable: its shape, its centre, its spread, and the normal curve as a model for many distributions. Chapters 6 and 7 describe two variables with the correlation coefficient and the least-squares line. Chapters 8 to 10 are the centre of the book: the sampling distribution, the confidence interval and the test of significance. Chapter 11 collects the usual mistakes.

At the end of the book, the student can compute and explain a confidence interval for a proportion or a mean, test a simple hypothesis, and fit and judge a least-squares line.

## Proofs at this level

The statements of the book have complete proofs, with the algebra of sums from S20 and the probability of S21. Examples are the facts that the deviations from the mean add up to 0, that the correlation coefficient lies between $-1$ and 1, and that the least-squares line passes through the point of the means. The least-squares line is found by completing the square, with no calculus. The formula for the standard error of a sample proportion comes from the binomial distribution.

Three facts are used without proof, and the text says so each time: the formula of the normal curve, the value 1 of the area under it, and the central limit theorem. Chapter 9 also uses the t distribution for small samples without proof. Their proofs need calculus and the probability of P1. The book checks them with tables and simulations, so that students see that they hold before they use them.

## Four usual difficulties

### Correlation read as cause

Students see a strong correlation and conclude that one variable causes the other. Chapter 1 gives the reason why a randomized experiment is the most reliable way to show cause, and Chapter 6 comes back to it with confounding variables. Ask "what else could explain this?" each time a correlation appears, and ask the students to name a third variable.

### The p-value read as the probability that the hypothesis is true

A p-value of 0.03 does not say that the null hypothesis has a 3% chance to be true. It says that, if the null hypothesis were true, a result at least as extreme as the data would come up about 3 times in 100. Chapter 10 states the correct reading in one sentence and asks the students to repeat it in their own words. The confusion is the same as the confusion of $P(A \mid B)$ with $P(B \mid A)$ in S21, and Chapter 11 shows this link with the medical test.

### A biased sample

Students trust a large sample. But a large sample with a bias gives the wrong answer with great precision. Chapter 1 shows this with a famous poll of more than two million people. The formulas of Chapters 9 and 10 hold only for random samples, and the "Check yourself" questions often ask first how the data was collected.

### The two standard deviations

Calculators show two buttons for the standard deviation, with the divisors $n$ and $n - 1$. Chapter 3 defines the standard deviation of a list with the divisor $n$, and the sample standard deviation $s$ with the divisor $n - 1$ for the estimate of a population. Tell the students that for large samples the two numbers are close, and that the choice matters for small samples.

## How to use the book in a class

Each chapter has five or six sections, which fit two or three lessons each. The "Check yourself" questions at the end of each section make a short start for the next lesson. The exercises with one and two stars are practice for everybody. Those with three stars suit a group that works together. The "Talk about it" questions at the end of each chapter are for a discussion in pairs or in the class. Each chapter ends with a small project with real data, which students can show to others.

Statistics is best learned with data that the students collect. A class can measure its heights and arm spans for Chapters 2 to 7, toss coins for Chapter 8, and run a small poll of the school for Chapters 9 and 10. A spreadsheet makes the computations fast, and its random numbers make simulations easy.
