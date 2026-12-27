---
title: How to use this book
---

Alice and Bob agree in public on the prime 2039 and the number 4. Alice picks the secret 123 and sends $4^{123} \equiv 572$. Bob picks the secret 456 and sends $4^{456} \equiv 1777$. Alice raises 1777 to the power 123, Bob raises 572 to the power 456, and both get 348. Eve hears 2039, 4, 572 and 1777. Can she find 348? With numbers of this size a short program finds it at once. With a prime of 2048 bits nobody knows a way, and nobody has proved that there is none. So what does it mean to say that the exchange is safe? T1 and T4 taught how to compute such an exchange. This book asks what can be proved about an adversary who computes too. It gives three things for each method: a definition of what the adversary may do, an assumption, and a proof that whoever breaks the method also breaks the assumption. @fig:c9-chapter-graph shows the eleven chapters of the book and how they depend on each other.

::: figure fig:c9-chapter-graph {fig=c9-front-chapter-graph width=0.95}
The eleven chapters of this book in four parts, with short titles. The boxes of each part share a color. A solid arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of solid arrows reaches it. A dashed arrow says that only one section makes the use, or that only one section is used, and its number stands beside the arrow. Sections 8.7 and 9.8 and the paragraph on EdDSA in Section 8.6 use Chapter 7. Chapter 10 uses Sections 4.3 and 5.1.
:::

## Why read it

Each web page, each payment and each message on a phone rests on a few methods of cryptography. For most of history a cipher was trusted until somebody broke it. The modern subject works in another way. It first defines security as a game between a challenger and an adversary. Then it proves that an adversary who wins the game can be turned into a program that solves a hard problem, such as factoring large numbers. The proof does not show that the problem is hard. It shows that the scheme is at least as strong as the problem, so that people can study one clean problem in place of many schemes.

The book starts with secret keys. It shows how a short random key becomes a long pad, a cipher and a proof of who wrote a text. Then two people who never met agree on a key, by RSA, by the powers modulo a prime, and by elliptic curves. Signatures and zero-knowledge proofs follow. A large quantum computer would break the methods of Part II, and Part IV answers with lattices. The milestone of the book is Regev's encryption scheme from learning with errors. Its security rests on the worst case of lattice problems. The last chapter describes the three standards of 2024. Two of them rest on lattices, and the third uses only a hash function.

When you finish the book, you can:

- define a security game, prove that the one-time pad is perfectly secret and that its key cannot be shorter, and write a proof by reduction with its loss;
- say what a one-way function is, prove the theorem of Goldreich and Levin, and build generators, functions and permutations that no efficient adversary tells from random ones;
- prove that counter mode is secure under chosen plaintexts, explain each step of AES, and break a scheme that answers padding errors;
- build message authentication codes from functions and from polynomials, prove the theorem of Merkle and Damgård, and combine encryption with authentication;
- list the ways in which plain RSA fails, prove Wiener's theorem, and prove that a padded or hashed form is secure in the random oracle model;
- compare the three Diffie-Hellman problems, prove that ElGamal is secure under the decisional one, and prove the lower bound for generic algorithms;
- choose a safe elliptic curve, break an anomalous curve and a curve of small embedding degree, and build encryption with names as keys from a pairing;
- define a digital signature, prove the security of Lamport's, full-domain hash and Schnorr signatures, and explain the exchange that starts a web connection;
- write a zero-knowledge proof with its simulator, prove that 3-coloring has one, and turn a conversation into a signature or a short proof;
- bound the shortest vector of a lattice by Minkowski's theorem, and run the LLL algorithm;
- prove the security of Regev's scheme from learning with errors, and explain how its hardness follows from the worst case of lattice problems;
- multiply with the number-theoretic transform, and describe the three post-quantum standards of 2024 with the proofs behind them.

## Who this book is for

The book is for students in the fourth year of university who have finished T4 Elliptic Curves and P1 Probability. You need not have studied algorithms or complexity: Chapter 1 defines what an efficient adversary is. It is also for programmers and for adults who learn on their own. You may study with friends or a class, attack each other's toy ciphers and compare the numbers.

From T4 you need Chapters 1 to 4 and 6 to 9, and Section 10.3 for the class number. The chapters hold the group law, the kernel of reduction, Hasse's bound and the structure of the group over a finite field. They also hold supersingular curves, the discrete logarithm on a curve, ECDSA, isogenies and the Weil pairing. Chapters 7 and 8 use most of them, and Section 10.3 uses ECDSA. Chapters 1 to 6 do not use curves, but Chapters 4 and 6 use two results of T4, Section 7.3, whose proofs work in every finite cyclic group.

From P1 you need Chapters 1 to 6, 10, 12 and 13. These hold conditional probability, independence, expectation, the common distributions and the exponential tail bounds. They also hold the total variation distance and the methods of simulation.

From T1 you need Chapters 1 and 2, Sections 3.1, 3.2, 3.4, 3.5, 4.6 and 7.4, and Chapter 11. These hold arithmetic modulo $n$, orders and primitive roots, and Euler's criterion. They also hold square roots modulo a prime and modulo $n$, the Jacobi symbol, Legendre's criterion for convergents, and the tests and methods for primes and factors.

The closure of this book also holds A1 to A5, D1, F1, N1, N2, N3, N5 and the school volumes. From A5 you need finite fields and cyclotomic polynomials, from A4 quotient rings, and from A3 cyclic groups and the subgroups of $\mathbb{Z}^n$. From A1 you need the Gram-Schmidt process. From D1 you need running times and graphs, from A2 the discrete Fourier transform, and from N5 the theta function. D12 Algorithms, D5 Coding Theory, N8 Fourier Analysis and T2 Algebraic Number Theory are not in the closure. Many readers have met them, and Chapters 1, 3, 10 and 11 end with link sections to them. You can skip these link sections. Take the test @sec:c9-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill. @sec:c9-recall lists what the book recalls from earlier volumes.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question, such as how a stranger can check who wrote a text. The chapter computes an answer on a small system before it states a theorem.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with proofs, and worked examples. A long proof starts with its plan in numbered steps, and the proof follows the plan.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/C9` of the source of the book, with tests that check it.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Eighteen exercises on a ladder of four steps, and twenty in Chapters 5 and 10. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution or a hint.

A few theorems are stated without proof, because their proofs need more than this book can hold. Coppersmith's theorem on small roots in Chapter 5, and Minkowski's theorem and the quantum step in Regev's theorem in Chapter 10, are among them. The text marks each of these theorems and says where to find its proof.

Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on. The Lean library Mathlib has finite fields, the Legendre and Jacobi symbols, convergents, the group of an elliptic curve, lattices and Minkowski's theorem. It has no cipher, no security game, no signature and no learning with errors. So the Lean exercises of this book work with the algebra, the counting and the inequalities inside the proofs.

## How to read

Proofs by reduction are the main content of this book. Read each one with a pencil, and draw the two players and the messages between them. Ask three questions of each proof. What does the adversary see? Where does the hard problem enter? How much is lost on the way? After you read the proof, close the book and write it again in your own words.

The book keeps four rules.

- The same small systems run through the book, and a chapter that uses one meets it before a theorem. There are five of them. The first two are an RSA key with the modulus 1032247 and a group of order 1019 modulo 2039. The others are three elliptic curves over the field with 1019 elements, a lattice in the plane, and a small case of Regev's scheme. @sec:c9-recall describes each of them.
- An attack or a computation comes before each definition. A definition of security first shows a scheme that fails it, and a theorem is followed by a check on one of the small systems.
- Every number that the text prints is computed again by a Go program, so you can compute it again.
- Each chapter has 8 to 10 figures, each drawn by a program in the folder `figs/C9`. A figure program that shows a computed fact checks that fact, such as a count of points, a probability or a size.

You can check some numbers of the book now. The RSA key with $N = 1019 \cdot 1013 = 1032247$ and $e = 3$ sends 2024 to $2024^3 \bmod N = 461920$. The strings of digits 69235 and 95303 have SHA-256 values that start with the same 32 bits. The curve $y^2 = x^3 + 5x + 33$ over the field with 1019 elements has exactly 1019 points, and Chapter 7 shows why this is a disaster. The lattice of all integer combinations of $(23, 14)$ and $(37, 23)$ contains the vector $(1, 3)$, and it has no shorter nonzero vector.

The small systems are for learning. A program in this book shows an idea. It does not hide its running time, its keys are far too short, and nobody has searched it for faults. Do not protect real data with it, or with any cipher that you wrote from a book. Use a library that experts maintain, such as the package `crypto` of Go. Several chapters name the package that does their work. Attack only systems that are your own, or whose owner has asked you to.

## Notation

The security parameter is $\lambda$, and an efficient algorithm runs in time polynomial in $\lambda$. T1 writes $\lambda_C(n)$ for Carmichael's function, and Chapter 5 keeps the letter $C$, so the two do not meet. An adversary is $\mathcal{A}$, a challenger is $\mathcal{C}$ and a reduction is $\mathcal{B}$. The advantage of $\mathcal{A}$ is written $\mathrm{Adv}$. In a game where $\mathcal{A}$ guesses a bit $b$, it is $|\Pr[b' = b] - 1/2|$. We write $x \leftarrow S$ for a uniform choice from a finite set $S$, and $x \leftarrow D$ for a choice by the law $D$. $\Pr$ is the probability over all random choices of a game, which P1 writes $\mathbb{P}$. The total variation distance of two laws is $\Delta(X, Y)$, which P1 writes $d_{TV}$. The sign $\oplus$ is the sum of words bit by bit, the xor, and $\|$ joins words.

A scheme for encryption is a triple $(\mathrm{Gen}, \mathrm{Enc}, \mathrm{Dec})$. A mechanism for keys is $(\mathrm{Gen}, \mathrm{Encaps}, \mathrm{Decaps})$, an authentication code is $(\mathrm{Gen}, \mathrm{Mac}, \mathrm{Vrfy})$, and a signature scheme is $(\mathrm{Gen}, \mathrm{Sign}, \mathrm{Vrfy})$. The secret key is $sk$ and the public key is $pk$. $H$ is a hash function or a random oracle.

In Chapter 5, $N = pq$ is an RSA modulus. In Chapters 6, 8 and 9, $\mathbb{G}$ is a group of prime order $q$ with the generator $g$, written with products. Groups of points of a curve are written with sums, as in T4. In Chapters 10 and 11, $q$ is the modulus and vectors are rows. The letter $n$ is the dimension in Chapter 10, and the degree of $X^n + 1$ in Chapter 11. The rows of a basis matrix are the basis vectors. A discrete Gaussian of width $s$ has the weights $e^{-\pi \|x\|^2/s^2}$. Here $\|x\|$ is the length of the vector $x$, while $\|$ between two words joins them. For $s \ge 2$ the standard deviation on $\mathbb{Z}$ is close to $s/\sqrt{2\pi}$. The logarithm $\log_2$ is written with its base, and $\log$ without a base is the natural logarithm. A reference such as "T4, Theorem 6.9" points to a result of T4.

## The four parts

Part I, Chapters 1 to 4, is about secret keys. Chapter 1 defines security by games, proves Shannon's theorem on the one-time pad, and introduces proofs by reduction. Chapter 2 starts from one-way functions and builds pseudorandom generators, functions and permutations, up to the theorem of Luby and Rackoff. Chapter 3 encrypts many messages with one key, explains AES and its modes, and shows the first attacks on real protocols. Chapter 4 treats authentication codes, hash functions, Merkle trees and the random oracle model, and joins encryption with authentication.

Part II, Chapters 5 to 7, is about public keys. Chapter 5 defines public-key encryption, shows how plain RSA fails, and proves the security of padded and hashed forms. Chapter 6 treats the Diffie-Hellman problems, the encryption of ElGamal and of Cramer and Shoup, and the lower bound for generic algorithms. Chapter 7 chooses elliptic curves, attacks weak ones, and uses pairings to make a name a public key.

Part III, Chapters 8 and 9, is about signatures and proofs. Chapter 8 builds signatures from one-way functions, from RSA and from discrete logarithms, and explains certificates. Chapter 9 defines zero-knowledge proofs by a simulator, proves that 3-coloring has one, and turns conversations into short proofs without a conversation.

Part IV, Chapters 10 and 11, is about lattices. Chapter 10 bounds the shortest vector of a lattice by Minkowski's theorem, reduces bases by the LLL algorithm, and reaches the milestone, Regev's scheme with its security. Chapter 11 adds the structure of a ring, and describes the standards ML-KEM, ML-DSA and SLH-DSA.

## Reading paths

You can read the book in order. The paths below are shorter. The program of @fig:c9-chapter-graph checks that each path holds every chapter and section that it uses.

- The core, for every reader: Chapters 1 to 4.
- The public-key path: the core, then Chapters 5 and 6.
- The path to curves: the public-key path, then Chapter 7.
- The path to signatures and proofs: the public-key path, then Sections 8.1 to 8.6 and 8.8, and Sections 9.1 to 9.7. Leave out the paragraph on EdDSA in Section 8.6. That paragraph and Section 8.7 use Chapter 7, and Section 9.8 uses Chapters 6 and 7.
- The path to the milestone: Chapter 1, Sections 4.3 and 5.1, and Chapter 10.
- The path to the post-quantum standards: the public-key path, then Sections 8.1 to 8.6 and 8.8 without the paragraph on EdDSA, and then Chapters 10 and 11.
- A course of one semester: Chapters 1 to 6, with Sections 8.1 to 8.6 and 8.8, without the paragraph on EdDSA in Section 8.6.
