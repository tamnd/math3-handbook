---
title: How to use this book
---

A friend chooses a polynomial $f(x) = a + bx$ over the field $\mathbb{F}_7$ and sends you its seven values $f(0), f(1), \dots, f(6)$. The channel is noisy, and you receive $2, 5, 0, 4, 0, 1, 6$. At most two of the seven values are wrong. Which polynomial did your friend choose? Two different polynomials of degree at most 1 agree at no more than one point. So a wrong polynomial agrees with at most one of the correct values and with at most two of the wrong ones. That makes three values at most, while the right polynomial agrees with at least five. A search through all 49 polynomials finds the answer, $f(x) = 2 + 3x$, which misses only the values at 2 and 5. The friend had two numbers to send and sent seven, and the five extra values paid for the correction of two errors. A disc or a QR code works in the same way, over a field with 256 elements. There a search is hopeless: 16 wrong places among 255 can be chosen in about $10^{25}$ ways. This book finds such errors by algebra. @fig:d5-chapter-graph shows its thirteen chapters and how they depend on each other.

::: figure fig:d5-chapter-graph {fig=d5-front-chapter-graph width=0.95}
The thirteen chapters of this book in four parts, with short titles. RS stands for Reed-Solomon. The boxes of each part share a color. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it. Chapters 4, 6, 7 and 9 take some examples from Chapter 3, and a reader can skip them.
:::

## Why read it

Every channel makes errors. A radio signal from a space probe is weak, a disc has scratches, and a printed code has smudges. The cure is to send more symbols than the message needs, in a pattern that the receiver knows. The set of allowed patterns is a code. Three demands pull against each other: a code must waste few symbols, it must correct many errors, and the correction must be fast.

Shannon proved in 1948 that good codes exist for every noisy channel, but his proof chose the code at random. Hamming and Golay wrote down the first good codes at about the same time. Since then the best tools have come from algebra: subspaces of $\mathbb{F}_q^n$, ideals in polynomial rings and roots in finite fields. The book ends with the algorithm of Guruswami and Sudan (1999). It decodes a Reed-Solomon code of rate $R$ in polynomial time from a fraction close to $1 - \sqrt{R}$ of errors. The usual limit, half the minimum distance, is a fraction of about $(1 - R)/2$. For $R = 1/4$ these fractions are 0.5 and 0.375.

When you finish the book, you can:

- compute the length, the dimension and the minimum distance of a linear code from a generator matrix or a parity check matrix, and decode it by syndromes;
- build the Hamming, Golay, Reed-Solomon, BCH and Reed-Muller codes, and prove their minimum distances;
- prove the bounds of Singleton, Hamming, Plotkin and Gilbert and Varshamov, and place a family of codes on the plane of rate and relative distance;
- treat a cyclic code as an ideal of $\mathbb{F}_q[x]/(x^n - 1)$, and read a bound on its distance from its zeros;
- decode a Reed-Solomon code up to half its distance by the algorithms of Berlekamp and Welch, of Peterson, Gorenstein and Zierler, of Sugiyama, and of Berlekamp and Massey;
- compute the weight enumerator of a dual code by the MacWilliams identity, and bound the size of a code by linear programming;
- find designs in the words of a code by the theorem of Assmus and Mattson;
- decode an expander code in linear time by flipping bits;
- read the full proof of the algorithm of Guruswami and Sudan, and use it to decode a Reed-Solomon code beyond half its distance.

## Who this book is for

The book is for students in the fourth year of university who have finished D2 Combinatorics and A5 Galois Theory. It is also for adults who learn on their own. You may study with friends or a class, run the programs together and compare the results. Four volumes start from this book: C38 Quantum Computation, D16 Pseudorandomness, D19 Designs and Decompositions and P19 Modern Coding Theory.

The book has two roots: linear algebra over a finite field, whose subspaces D2 counts, and the finite fields of A5. From D2 you need Section 4.4, which counts the subspaces of $\mathbb{F}_p^n$ by the Gaussian binomials. The same proof works over every finite field. D2, Section 4.6 promised that a linear code is such a subspace, and Chapter 2 of this book starts there. You also need the count of irreducible polynomials by Möbius inversion of D2, Section 9.6.

From A5 you need Chapter 5 above all: a field with $q$ elements exists and is unique, its multiplicative group is cyclic, and its subfields and its Frobenius map are known. If you followed the path of A5 to finite fields and coding, through A5, Chapters 1, 2, 4, 5, 6 and 7, this book is its next step. No section of this book needs the main theorem of Galois theory for infinite extensions or the theorem on solvable equations.

The two volumes stand on earlier ones, and this book uses those too. A1 gave the first code of the series, the Hamming code of length 7 in A1, Section 4.7, with matrices, rank and null spaces. A2 gives quotient spaces and annihilators, and A3 gives cosets and group actions. A4 gives polynomial rings, ideals, Euclid's algorithm and the Chinese remainder theorem. D1 gives graphs in D1, Chapters 9 and 10, and finite probability spaces with the inequalities of Markov and Chebyshev in D1, Chapter 15. The closure of this book also holds F1, N1 and the school volumes. You do not need P1 or P5: Chapter 1 builds the noisy channel as a finite probability space.

Take the test @sec:d5-are-you-ready first. It takes about 45 minutes. Each answer names the section of A1, A2, A4, A5, D1 or D2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question about a code that you can hold, such as the Hamming code of length 7 or the 759 words of weight 8 of the Golay code. The Go program of the chapter answers the small case by search. The theorem then answers the general case, and the text compares the two.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with proofs, and examples. A long proof starts with its plan in numbered steps, and the proof follows the plan.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/D5` of the source of the book, with tests that check it. From Chapter 5 on, the chapters share one package for the arithmetic of finite fields, `examples/D5/gf`, which is tested against the tables of A5.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Sixteen exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution or a hint.

Some theorems are stated without proof, because their proofs need more than this book can hold. Among them are the theorem of Tietäväinen and van Lint on perfect codes in Chapter 3 and Gleason's theorem on self-dual codes in Chapter 10. The bound of McEliece, Rodemich, Rumsey and Welch in Chapter 10 and the explicit expanders of Chapter 12 are stated too. The text marks each of them, says where to find its proof, and checks it on examples where a computation can reach it.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on. The library of the series has a module for each chapter of this book. The Lean library Mathlib has the Hamming distance, the entropy functions, finite fields, polynomials with Euclid's algorithm, Vandermonde determinants and Lagrange interpolation. It has no linear, cyclic, Reed-Solomon, BCH, Reed-Muller or Golay codes, no weight enumerators, no Steiner systems, no expanders and no list decoding. So the definitions for these topics are in the library of the series.

## How to read

Read each proof with a pencil. Before you read a proof, take a small code and write down its words. Then ask what decides the question: a count of balls, a rank, a root of a polynomial or a sum of characters. After you read the proof, close the book and write it again in your own words.

The book keeps three rules.

- Each chapter opens with a question about a code that you can hold, and a program answers the small case by search.
- Each decoder is a program. It sends random words through a channel, decodes them, and prints the number of failures next to the bound of the theorem. The seed is fixed, and the text gives the seed and the number of trials.
- Each chapter has eight figures, and Chapter 13 has ten. A program draws each figure, and a Go package in `examples/D5` computes the numbers of the chapter, so you can compute them again.

You can check some numbers of the book now. The Hamming code of length 7 has 16 words: 1 of weight 0, 7 of weight 3, 7 of weight 4 and 1 of weight 7. The binary Golay code has $2^{12}$ words of length 23, and the balls of radius 3 around them fill the space without overlap. Indeed $2^{12}(1 + 23 + 253 + 1771) = 2^{23}$. Take a Reed-Solomon code of length 32 and dimension 4 over $\mathbb{F}_{32}$. Unique decoding corrects 14 errors, Sudan's algorithm 19, and the algorithm of Guruswami and Sudan 22.

Run the program of a chapter after you have decoded a word by hand. Then add one error more than the theorem allows, and see what the decoder answers.

## Notation

$\mathbb{F}_q$ is the field with $q$ elements, and $\mathbb{F}_q^n$ is the space of words of length $n$ over it. The weight $\operatorname{wt}(x)$ of a word $x$ is the number of its nonzero positions. The distance $d(x, y)$ of two words is the number of positions where they differ. $V_q(n, r)$ is the number of words at distance at most $r$ from a fixed word.

An $(n, M, d)_q$ code has $M$ words of length $n$ over an alphabet with $q$ symbols, and $d$ is the smallest distance between two of them. An $[n, k, d]_q$ code is linear: a subspace of $\mathbb{F}_q^n$ of dimension $k$ with minimum distance $d$. The index $q$ is left out when $q = 2$, and $d$ is left out when it is not needed. $R$ is the rate of a code, $k/n$ for a linear code, and $\delta = d/n$ is its relative distance. $A_q(n, d)$ is the largest number of words in a code of length $n$ and minimum distance $d$. $C^\perp$ is the dual code of $C$. $h$ and $h_q$ are the binary and the $q$-ary entropy functions, and $\log_2$ is the logarithm to base 2.

$R_n$ is the ring $\mathbb{F}_q[x]/(x^n - 1)$, and the index keeps it apart from the rate $R$. $\operatorname{RS}_q[n, k]$ is a Reed-Solomon code and $\operatorname{RM}(r, m)$ is a Reed-Muller code. $W_C(x, y)$ is the weight enumerator of $C$, and $K_k$ is a Krawtchouk polynomial. $S(t, k, v)$ is a Steiner system, and $J_q(\delta)$ is the Johnson radius of Chapter 13.

A reference such as "A5, Proposition 5.3" points to a result of A5.

## The four parts

Part I, Chapters 1 to 4, is about codes and their limits. Chapter 1 defines codes, distance and the noisy channel, and proves Shannon's theorem for the binary symmetric channel. Chapter 2 turns a code into a subspace, given by a generator matrix or a parity check matrix, and decodes it by syndromes. Chapter 3 builds the Hamming and Golay codes, whose balls fill the space without overlap. Chapter 4 proves the bounds that every code obeys, and the bound of Gilbert and Varshamov that good codes reach.

Part II, Chapters 5 to 9, builds codes from algebra. Chapter 5 prepares the arithmetic of finite fields and its Go package. Chapter 6 shows that cyclic codes are ideals. Chapter 7 builds Reed-Solomon and BCH codes from the values and the zeros of polynomials. Chapter 8 decodes Reed-Solomon codes up to half the distance by four algorithms, and starts with that of Berlekamp and Welch. Chapter 9 uses polynomials in several variables for the Reed-Muller codes, and decodes them by votes.

Part III, Chapters 10 and 11, joins codes to combinatorics. Chapter 10 proves the MacWilliams identity, which gives the weights of a dual code from the weights of the code. Chapter 11 proves the theorem of Assmus and Mattson and finds the Steiner system $S(5, 8, 24)$ in the Golay code.

Part IV, Chapters 12 and 13, decodes fast and beyond half the distance. Chapter 12 builds codes from expander graphs and decodes them in linear time. Chapter 13 allows a short list of answers in place of one, and proves the algorithms of Sudan and of Guruswami and Sudan.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a goal or to a later book. The program of @fig:d5-chapter-graph checks that each path holds every chapter that its chapters use.

- The core, for every reader: Chapters 1 to 4.
- The path to the milestone: Chapters 1, 2 and 4 to 8, and Chapter 13.
- The path to designs and combinatorics (D19): Chapters 1 to 6, 10 and 11.
- The path to algorithms (D16 and P19): Chapters 1, 2, 4 to 8, 12 and 13.
- A course of one semester: Chapters 1 to 8.
