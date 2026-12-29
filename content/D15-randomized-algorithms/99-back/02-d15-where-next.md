---
title: Where to go next
---

You can now design an algorithm in which the coins are the main idea, and you can prove what it does. You can bound the probability of an error, the mean running time, and the time a Markov chain needs to forget its start. The last part of the book used these tools to count objects that are too many to list. Several other books go on from here. Some of them do not exist yet in this series, and this page names them in words.

## D16 Pseudorandomness

This book uses random bits freely. D16 asks how few of them an algorithm needs. It builds expander graphs, on which a short random walk acts almost like a sequence of independent points, and it builds extractors and generators of bits that look random to a given class of tests. One goal is to run algorithms in small space without coins. You need Chapters 1 to 5 of this book, above all the walks of Chapter 5 and the limited independence of Chapter 3.

## D14 Computational Complexity

Chapter 1 defined Las Vegas and Monte Carlo algorithms, and Chapter 4 tested polynomial identities with random points. D14 turns these words into classes of problems, RP, BPP and ZPP, and compares them with P and NP. It also studies the link between hardness and randomness: a function that is hard to compute gives bits that look random, and Section 4.8 of this book stated one theorem of this kind. D14 also has the class #P of counting problems. You need Chapters 1 and 4, and Chapter 10 for #P.

## P14 Mixing Times

Chapters 9 to 12 bounded mixing times by coupling, by path coupling and by canonical paths. P14 has the full theory: comparison of Dirichlet forms, logarithmic Sobolev inequalities, the cutoff phenomenon, the Ising model at high temperature, and spectral independence. Sections 9.8 and 11.9 of this book stated some of its results. You need Chapters 9 and 11.

## D22 Spectral Graph Theory and Expanders

Chapter 5 computed hitting times from the effective resistance of a network. D22 studies the eigenvalues of the Laplacian matrix of a graph. It samples the edges of a graph with probabilities from their effective resistances, and gets a sparse graph with almost the same quadratic form. It also solves linear systems in the Laplacian fast, and builds Ramanujan graphs. You need Chapter 5, and the minimum cuts of Chapter 1 help as a first case of sampling.

## D26 Fine-Grained Complexity

Chapter 1 found a minimum cut in time $O(n^2 \log^3 n)$ with a small error. D26 asks for the exact exponent of the running time of such problems, and proves lower bounds from a few conjectures. It also has the algorithms for maximum flow in almost linear time. You need Chapter 1 and Chapter 4.

## D20 Linear Extensions and Order Dimension

A partial order has many linear extensions. Brightwell and Winkler proved in 1991 that the exact count of them is #P-complete. A Markov chain on the extensions mixes fast, and Chapter 10 turns such a chain into a count. D20 uses this, together with the geometry of orders. You need Chapters 9 and 10.

## C5 Data Analysis and C26 Randomized Numerical Linear Algebra

Chapter 6 kept a small sketch of a vector of frequencies, and Chapter 7 mapped points into few dimensions. C5 and C26 sketch matrices: they multiply a large matrix by a small random matrix and solve least squares problems and find low rank approximations from the sketch. You need Chapters 6 and 7.

## Other books

Five books cover much of the ground of this one.

- R. Motwani and P. Raghavan, *Randomized Algorithms* (1995), is the first textbook of the field. It has minimum cuts, hashing, fingerprints, random walks and approximate counting.
- M. Mitzenmacher and E. Upfal, *Probability and Computing*, second edition (2017), goes from the Chernoff bounds and balls in bins to hashing, streams and Markov chains. Our notes name the places in it where you find a result again.
- M. Jerrum, *Counting, Sampling and Integrating: Algorithms and Complexity* (2003), is a short book on the path from sampling to counting. Read it with Part IV.
- D. A. Levin and Y. Peres, *Markov Chains and Mixing Times*, second edition (2017), is the standard book on mixing times. Read it with Part III.
- R. Lyons and Y. Peres, *Probability on Trees and Networks* (2016), treats electrical networks, uniform spanning trees and walks on infinite graphs. Read it after Chapter 5.

Before you go on, take one graph that you like, such as $K_4$ or the cycle $C_6$. Write on one page what each chapter says about it. Write its minimum cuts, the hitting and cover times of the walk on it, the mixing time of Glauber dynamics for its colourings, and the number of its matchings. If a line stays empty, you know which chapter to read again.
