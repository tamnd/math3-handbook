---
title: Where to go next
---

You can now look at a function of many bits in a new way. Its Fourier expansion shows which bits decide and how the function reacts to noise. The hypercontractive inequality turns this into theorems about each function, and the invariance principle carries questions on bits to Gaussian space. Several other books use these tools.

## D24 Circuit and Proof Complexity

Section 5.7 stated that a small circuit of constant depth has nearly all its Fourier weight on low degrees, and proved this for DNF formulas of small width. D24 proves the switching lemma behind the general theorem. It shows that such circuits cannot compute the parity, and it studies the length of proofs with similar tools. You need Chapters 1, 3 and 5 of this book for it.

## D25 Probabilistically Checkable Proofs

The three queries of Chapter 5 and the test for a maximum cut in Section 10.7 are the inner parts of a larger machine. D25 joins such tests with games of two players and proves that some problems have no good approximation, unless P = NP. Its goal is the theorem on 2-to-2 games, which Section 10.8 only stated. You need Chapters 4 to 7 and Section 10.7. D14 Computational Complexity proves the PCP theorem, and it is a good book to read before D25.

## D8 Additive Combinatorics

Chapter 1 used the group of binary words. D8 does Fourier analysis on each finite abelian group, and studies sets $A$ for which the set of sums $A + A$ is small. The linearity test of Chapter 5 returns there: a function that respects a fixed share of all sums agrees with a homomorphism on a fixed share of the points. The milestone of D8 is the polynomial Freiman-Ruzsa theorem, which gives this statement with good bounds. Chapters 1 and 5 of this book prepare you for it.

## D16 Pseudorandomness

A test with uniform random points needs many random bits. A set of small bias is a small set of points that no parity can tell from the whole cube, and it saves most of these bits. D16 constructs such sets, and also expander graphs and generators of numbers that look random. Chapter 1 and Sections 5.2 and 5.3 of this book are enough for a start.

## P8 High-Dimensional Probability and P10 Percolation and Lattice Models

P8 has the inequality of Efron and Stein, the logarithmic Sobolev inequalities and the concentration of measure in many dimensions. A logarithmic Sobolev inequality is another form of the hypercontractive inequality of Chapter 6. P10 colors the cells of a grid at random and asks if a path crosses it. The formula of Margulis and Russo from Chapter 8 helps to find the width of the critical window there, and Section 7.4 is the start of the theory of noise in percolation.

## D18 Random Graphs

Chapter 8 measured how fast a property appears when $p$ grows. D18 studies what the random graph looks like at this moment: its small subgraphs, its giant component and its Hamilton cycles. It also goes further with random formulas and their sharp thresholds. You need Chapter 8 and the random graphs of D4.

## C12 Mathematics of Machine Learning

In Chapter 5 the examples come from the uniform law on the cube, and the function is known to have a good Fourier expansion. C12 learns from examples of an unknown law. It asks which classes of functions can be learned at all, and how many examples this takes. Read Sections 5.5 and 5.6 again when you compare the two theories.

## C34 Mechanism Design

Arrow's theorem of Section 4.5 is one of the first theorems of social choice. C34 goes on with voters who lie when a lie helps them, and with the rules of auctions. It comes after C21 Game Theory. There the methods are orders and prices, and the Fourier expansion does not return.

## Other books

Two books cover much of the ground of this one.

- R. O'Donnell, *Analysis of Boolean Functions*, is the standard book of the field. It treats almost every subject of this book and many more, with several hundred exercises. Our notes name the places in it where you find a result again.
- C. Garban and J. E. Steif, *Noise Sensitivity of Boolean Functions and Percolation*, goes from the expansion on the cube to percolation. Read it after Chapters 4 and 7.

Before you go on, take one function that you like, such as the majority of 5 bits or the property that a graph on 4 vertices is connected. Write on one page what each chapter says about it: its expansion, its influences, its sensitivity, its stability, and the best function of 2 bits that approximates it. If a line stays empty, you know which chapter to read again.
