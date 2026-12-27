---
title: How to use this book
---

A scale has a small error $\theta$ that nobody knows. You leave the scale empty and read it 100 times. The readings are independent, and each is normal with mean $\theta$ and variance 1. The natural estimate of $\theta$ is the mean of the $n = 100$ readings, and its mean squared error is $\frac1n$ for each $\theta$. Joseph Hodges changed this estimate a little. If the mean is smaller than $n^{-1/4}$ in size, which is $0.316$ here, he says that $\theta$ is 0. If not, he keeps the mean.

This looks like a gain without a price. If the scale is right, the new estimate says so almost always, and its mean squared error is only 2 percent of $\frac1n$. If $\theta$ is another fixed number and $n$ is large, the rule almost never changes the mean, so nothing is lost. In the limit the new estimate is nowhere worse than the mean and much better at one point. But let $\theta$ be $0.3$. Then, for 100 readings, the mean squared error is $5.6$ times as large as that of the mean. For 10,000 readings the worst factor is 69, and for a million readings it is 858. The bad place moves to 0 as $n$ grows, so a limit at one fixed $\theta$ never sees it.

What must a theorem say so that the mean is best again? It must look at all parameters near a point together, at distances of the order $\frac{1}{\sqrt n}$. Two theorems do this, and they are the milestone of the book. The convolution theorem of Hájek and Le Cam is about estimators whose limit law does not change when the parameter makes such a small move. The limit law of each of them is the best normal law with an independent error added. The local asymptotic minimax theorem is about all estimators. In the limit none of them has a smaller worst risk near a point than the best normal law. Both theorems hold for each smooth model with finitely many parameters and an invertible information matrix. Under the conditions of Chapter 5, a consistent maximum likelihood estimator has the best limit law. It also reaches the second bound for each bounded continuous loss of the theorem.

Mathematical statistics asks how much the data can tell, and which method takes all of it. P2 has the methods. This book asks which of them are best, in which sense, and what no method can do. @fig:p7-chapter-graph shows the way.

::: figure fig:p7-chapter-graph {fig=p7-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 10 and 12 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, the shortest path to the milestone has 18 sections, and only one of them is in Chapter 3 and one in Chapter 4.
:::

## Why read it

A method of statistics is used by many people who never see why it works. A theorem of this book says when it works and what it costs. Some of these theorems are surprises. To estimate three unrelated means with a small total error, you should not use the three sample means. A test can be the best one for each single alternative on one side, and no test is the best one for both sides. Suppose that you test 10,000 hypotheses on independent data. You can choose a list of discoveries so that the mean share of false ones is at most 5 percent. For this you need not know how many hypotheses are true.

A lower bound also saves work. If you know that no estimate of a curve with one derivative has an error of a smaller order than $n^{-1/3}$, you stop looking for one. You then ask which further fact about the curve would help.

When you finish the book, you can:

- prove that a summary of the data loses nothing, and find the shortest such summary;
- compare decision rules by their risk, and prove that a rule is minimax or admissible;
- prove that the sample mean is not admissible in three dimensions;
- find the best unbiased estimator, and compute how much information an unknown second parameter costs;
- build the best unbiased test in an exponential family that has further unknown parameters;
- prove that an estimator defined by an equation is consistent and asymptotically normal, also when the model is wrong;
- derive limit laws with the delta method, with projections and with the likelihood ratio, and say when the bootstrap works;
- prove a central limit theorem that holds uniformly over a class of functions, and derive the law of the Kolmogorov-Smirnov statistic from it;
- prove the rate of a curve estimate, and prove that no method has a better rate;
- control the share of false discoveries among many tests;
- move a limit law from one parameter to a near one, and prove that a posterior law is close to a normal law;
- prove the convolution theorem and the local asymptotic minimax theorem, and say in which sense the maximum likelihood estimator is best.

## Who this book is for

The book is for students in the first year of a graduate program who have finished P2 Statistics, P3 Probability Theory and P8 High-Dimensional Probability. It is also for adults who learn on their own. Four later volumes use it directly. They are P15 on models with many parameters, P16 on causes and effects, P17 on priors for functions, and P18 on methods that assume no model.

You do not need stochastic processes, information theory or functional analysis beyond one theorem on convex sets. You need these parts of earlier books.

- From P2: Chapters 2, 3, 4 and 6 on sampling laws, estimators, likelihood and tests. Also Sections 1.2, 1.5 and 1.6 on the median, the empirical distribution function and kernel estimates, and Section 5.8 on several intervals at once. Then Sections 7.1 to 7.5 and 7.9 on Bayes, and Sections 8.3, 8.4, 8.7 and 8.8 on tests that need no normal data. Then Sections 9.5 and 9.7 on the bootstrap and the jackknife, Section 10.6 on hat values and Section 11.3 on mean squares. Last, Sections 12.1, 12.3 and 12.5 to 12.9 on the normal linear model.
- From P3: Chapter 5 on weak convergence and Sections 9.2 to 9.7 on conditional expectations and conditional laws. These two are used most. Also Sections 1.6 and 3.2 on the existence of random variables, Sections 2.4 and 2.5 on limits of means, and Section 2.7 on a change of the probability. Then Section 4.5 on the strong law, Sections 6.2, 6.5, 6.6 and 6.8 on characteristic functions, and Sections 7.3 and 7.5 on central limit theorems. Last, Sections 8.4 and 8.6 on tilting and relative entropy, Section 10.5 on optional stopping, and Section 13.3 for the tail of the normal law.
- From P8: Section 5.4 on relative entropy. Also Sections 6.2, 9.2 to 9.7, 10.2, 10.3 and 10.5 on covering numbers, symmetrization, VC classes and chaining. Except for Section 5.4, only Chapter 7 uses them.
- From P1: Section 1.4 on unions of events, Section 2.5 on the lemma of Borel and Cantelli, Section 7.5 on covariance and Section 10.3 on Hoeffding's inequality.
- From N6: Chapters 6 and 7 on limits and on products of measures, Sections 8.2, 8.4, 8.5 and 8.7 on the spaces $L_p$, and Section 9.5 on densities. Sections 3.8 and 10.6 are used once or twice.
- From N2: Section 2.3 on compact sets, Section 6.4 on Taylor's formula, and Sections 8.3 and 8.5 on inverse and implicit functions.
- From A1: Section 10.4 on projections, Sections 12.2 and 12.4 on symmetric and positive definite matrices, and Section 14.2 on covariance matrices.
- From N1, N3, N7 and D1: Sections 6.1 and 15.3 of N1 on intermediate values and on power series, and Section 8.1 of N3 on the fixed point theorem of Banach. Also Section 4.6 of N7 on convex sets, and Sections 3.2 and 3.5 of D1 on sums of binomial coefficients and on paths. Each is used once or twice.

The closure of this book also holds A2, F1, F3 and G1, and school volumes. Take the test @sec:p7-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, on data or on an experiment that you can do with a coin, a table or a small program.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the exact test for a table with two rows, the procedure of Benjamini and Hochberg, and the exact risk of the estimate of Hodges. The programs are in the folder `examples/P7` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has conditional laws, the posterior law, Bayes risk and minimax risk, the central limit theorem and relative entropy. We found no sufficient statistics in it, no tests, no Fisher information and no contiguity. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs are long and no proof of this book needs them. Two of them are the theorem of Hunt and Stein on tests with symmetry and the constant of Pinsker for curve estimates. The text says each time that the theorem is only stated, and it names a source.

A limit theorem in this book names its conditions each time. Three sets of conditions come back and have names. They are the information conditions of Section 3.4, the classical conditions of Section 5.4, and the condition of a derivative in quadratic mean of Section 10.5. The two theorems of the milestone need only the last one. When the text says that a question is open, it gives a date.

The last section of Chapters 1, 2 and 7 shows where the chapter meets another volume. No later section of this book uses such a section.

## How to read

Most errors in statistics come from a sentence that does not say what is random. For each statement ask three questions.

1. What is random, and what is held fixed? In a confidence interval the ends are random and the parameter is fixed. In a posterior law the parameter is random and the data are fixed.
2. Does the statement hold for each parameter, or uniformly over many? The estimate of Hodges is good for each fixed $\theta$ and bad uniformly.
3. Which index goes to infinity, and how good is the limit for the $n$ that you have? The figures of limit laws in this book show the exact law for one finite sample next to the limit.

Some objects come back in many chapters. Test each new definition on them.

- A coin with an unknown chance of heads, tossed $n$ times.
- A sample from a normal law with an unknown mean. In Part IV every smooth model looks like this one in the limit.
- A sample from the uniform law on $(0, \theta)$. Its density has a jump that moves with $\theta$, so the usual rate $\frac{1}{\sqrt n}$ fails, and so do many theorems.
- An exponential family. Nearly everything can be computed there.
- The ten counts of Section 1.1. They show what a sum keeps and what it forgets.

## Notation

The data are $X$, or $X_1, \ldots, X_n$ for a sample of size $n$. A model is a family of laws $P_\theta$ with $\theta$ in a set $\Theta$, and $k$ is the dimension of $\Theta$ if it lies in $\mathbb{R}^k$. The density of $P_\theta$ is $p_\theta$, and a mean under $P_\theta$ is $E_\theta$. The law of a sample of size $n$ is $P_\theta^n$. A hat marks an estimator, as in $\hat\theta$. All logarithms are natural. A vector is a column.

The score $s_\theta$ is the gradient of $\ln p_\theta$ in $\theta$, and $I(\theta)$ or $I_\theta$ is the Fisher information of one observation. Since the letter $I$ is in use, the identity matrix with $k$ rows is $\mathbf{1}_k$. The letter $\phi$ stands for a test, a function with values in $[0, 1]$. The density of the standard normal law is $\varphi_0$, and its distribution function is $\Phi$. The loss is $L(\theta, a)$, the risk is $R(\theta, \delta)$, and the Bayes risk for the prior $\pi$ is $r(\pi, \delta)$.

The mean of a function $f$ over the sample is $P_n f$, and $G_n f = \sqrt{n}\,(P_n f - P f)$. The arrow $\Rightarrow$ is convergence in distribution, as in P3. The symbol $o_P(1)$ stands for a term that goes to 0 in probability, and $O_P(1)$ for one that is bounded in probability. The total variation distance $d_{TV}$ is the largest difference of the chances of one event, so it is at most 1.

In Chapters 10 to 12 the letter $h$ is the local parameter, with $\theta = \theta_0 + \frac{h}{\sqrt n}$. In Chapter 8 it is the bandwidth of a kernel. In Chapter 9 the letter $m$ counts tests, and in Section 5.2 a function $m_\theta$ defines an estimator. A reference such as "P3, Section 9.6" points to a section of P3.

## The four parts

Part I, Chapters 1 to 4, is exact theory. Its theorems hold for each sample size. Chapter 1 asks which summary of the data keeps everything that the data say about the parameter. Chapter 2 turns an estimate into a decision with a cost, and it proves that a shorter vector than the sample mean is better in three dimensions. Chapter 3 finds the best unbiased estimators, and it proves lower bounds for the error of every estimator. Chapter 4 does the same for tests, and its last theorems measure how well two laws can be told apart.

Part II, Chapters 5 to 7, is on large samples. Chapter 5 studies an estimator that is defined by an equation or by a maximum. Chapter 6 moves limit laws through smooth functions, and it proves Wilks's theorem for several parameters. Chapter 7 proves the central limit theorem for a whole class of functions at once.

Part III, Chapters 8 and 9, is on rates and on many tests. Chapter 8 estimates a curve instead of a number, and it proves that no method has a better rate. Chapter 9 tests thousands of hypotheses together and controls the share of errors in the list of discoveries.

Part IV, Chapters 10 to 12, looks at a model through a lens of the width $\frac{1}{\sqrt n}$. In Chapter 10 each smooth model becomes a normal model with an unknown mean. In Chapter 11 the posterior law becomes normal, and the limit is the same for each prior with a positive continuous density near the truth. Chapter 12 proves the two theorems of the milestone, and it ends the story of the estimate of Hodges.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:p7-chapter-graph checks this section by section. Some sections also state a result from outside the path, or name one to compare. The statement is enough there.

- The milestone: Sections 1.2, 1.3, 1.5, 2.2, 2.3, 3.4, 4.9, 10.2 to 10.6 and 12.1 to 12.6.
- Exact tests: Sections 1.2 to 1.8, 4.2 to 4.6 and 4.8.
- Exact estimates: Sections 1.2 to 1.6, 2.2 to 2.4, 2.6 and 3.2 to 3.9.
- Large samples: Sections 1.2, 1.3, 1.5, 2.2, 3.4, 5.2 to 5.11, 6.2, 6.3 and 6.6 to 6.11.
- Empirical processes: Sections 5.2, 5.3 and 7.2 to 7.9.
- Rates for curves: Sections 1.2, 1.3, 2.2 to 2.4, 4.9 and 8.2 to 8.10.
- Many tests: Sections 4.2 and 9.2 to 9.10.
- Posterior laws: Sections 1.2, 1.3, 1.5, 2.2, 2.3, 3.4, 4.9, 5.2 to 5.4 and 10.2 to 10.6. Then read Sections 11.2 to 11.5, 11.7 and 11.8.
- The path to P15 High-Dimensional Statistics: Sections 1.2, 1.3, 1.5, 2.2 to 2.4, 2.6, 3.4 and 4.9. Then read Sections 5.2 to 5.7, 5.10, 7.2 to 7.4, 7.7, 7.8 and 8.2 to 8.10.
- The path to P16 Causal Inference: Sections 1.2, 1.3, 1.5, 2.2, 2.3, 3.4, 3.5, 4.9, 5.2 to 5.6 and 6.2. Then read Sections 10.2 to 10.6, 11.2 to 11.5, 12.1 to 12.7 and 12.10.
- The path to P17 Bayesian Nonparametrics: Sections 1.2, 1.3, 1.5, 2.2 to 2.4, 3.4, 4.9 and 5.2 to 5.5. Then read Sections 8.2 to 8.8, 10.2 to 10.6 and 11.2 to 11.8.
- The path to P18 Distribution-Free Inference: Sections 1.2 to 1.6, 1.8, 4.2 to 4.5, 4.8 and 9.2 to 9.6.
- A course of one semester: Sections 1.2 to 1.6, 2.2 to 2.4, 2.6, 3.2, 3.4 and 3.5. Then read Sections 4.2 to 4.4, 4.9 and 5.2 to 5.5. The last part is Sections 6.2, 6.3, 6.6, 10.2 to 10.6 and 12.1 to 12.6.
