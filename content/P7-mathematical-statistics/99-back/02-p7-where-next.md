---
title: Where to go next
---

You can now say in which sense a method is best, prove it, and prove what no method can do. You have seen a smooth model turn into a normal one near a point, and you have a proof of the convolution theorem and of the local asymptotic minimax theorem. These skills open several roads.

## P15 High-Dimensional Statistics

In this book the number of parameters stays fixed while the sample grows. In P15 there can be more parameters than data, and then the maximum likelihood estimator can fail completely. The way out is structure, for example a vector of which only a few entries are not 0. In three dimensions Section 2.6 shows the first sign of trouble: there the maximum likelihood estimator is not admissible. The methods of Chapter 8 give the lower bounds. The milestone of P15 is a theorem of Berthet and Rigollet (2013) on sparse principal components. It says that a signal can be strong enough for a slow search and too weak for each fast algorithm, if a certain problem on graphs is hard.

## P16 Causal Inference

A model of this book describes the data as they are. P16 asks what would happen if somebody changed one of the causes. Its first part says which assumptions make this question one about the law of the data. Then the question is again one of efficient estimation, now with an unknown function beside the number that you want. Section 12.10 shows the simplest case. The milestone is the efficient estimation of the mean effect of a treatment when the other parts are learned by any good method (Chernozhukov and others, 2018).

## P17 Bayesian Nonparametrics

Chapter 11 proves for smooth models with finitely many parameters that the prior loses its influence as the sample grows. If the parameter is a function or a whole law, this can fail, and Section 11.8 has the first examples. P17 builds priors on functions and on laws. It asks how fast the posterior law comes close to the truth, and when a credible set is also a confidence set. Its milestones are the theorem on rates of Ghosal, Ghosh and van der Vaart (2000) and the theorem on credible sets of Szabó, van der Vaart and van Zanten (2015). P17 needs P4 as well.

## P18 Distribution-Free Inference

Chapter 9 needs only that a p-value is not small too often under its hypothesis. For the false discovery rate the procedure of Benjamini and Hochberg also needs p-values that are independent or that depend on each other in a positive way. P18 goes further with weak assumptions of this kind. It has prediction sets that are valid for each law of the data, and a control of false discoveries with artificial variables. It also has tests that stay valid if you look at the data after each new observation. The milestone rests on an inequality of Ville and gives a valid test in each model with a likelihood (Wasserman, Ramdas and Balakrishnan, 2020).

## P4 Stochastic Processes

The Brownian bridge of Section 7.4 is a random function, and P4 has the theory of such functions. It proves that a random walk, seen from far away, looks like Brownian motion. It also has Markov chains and Poisson processes, which are models for data that are not independent. P4 does not need this book.

## P5 Information Theory

Relative entropy measures here how well a test can tell two laws apart. In P5 it measures how short a message can be and how much a noisy line can carry. The inequality of Fano, of which Section 8.5 proves one form, has its home there. P5 does not need this book.

## C5 Data Analysis and C4 Optimization

C5 fits models to real data sets and tests them on data that the fit has not seen. It has many methods whose limit laws Chapters 5 and 6 prove. C4 has the algorithms that find the maximum of a likelihood or the minimum of a penalized sum, with proofs of their speed. Neither of the two needs this book.

## Other books

Five books cover much of the ground of this one, each with its own order and taste.

- A. van der Vaart, *Asymptotic Statistics*, is the closest to Parts II and IV of this book. It goes further in efficiency for models with an unknown function.
- E. Lehmann and G. Casella, *Theory of Point Estimation*, has unbiased, equivariant, Bayes and minimax estimators in detail, with many problems.
- E. Lehmann and J. Romano, *Testing Statistical Hypotheses*, is the standard book for Chapters 4 and 9.
- A. Tsybakov, *Introduction to Nonparametric Estimation*, has the rates and the lower bounds of Chapter 8 in a short and clear form.
- A. van der Vaart and J. Wellner, *Weak Convergence and Empirical Processes*, has the full theory behind Chapter 7.

Reread your own notes with one question in mind. For each theorem, does it hold for each parameter, or uniformly over a set of them? The estimate of Hodges on the first page is good in the first sense and bad in the second. A reader who asks this question of each limit theorem will not be misled by such an example.
