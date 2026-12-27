---
title: Where to go next
---

You can now say what it means that a cipher is secure, and prove it from an assumption. You can build a pad, a cipher and an authentication code from a short key. You can let two strangers agree on a key, sign a text, and prove a statement while you give away nothing else. You know which attacks end which schemes, and why the subject turned to lattices. You proved that Regev's scheme is secure when learning with errors is hard, and you saw how this problem rests on the worst case of lattice problems. These skills open several roads.

## D12 Algorithms

Chapter 1 defined an efficient adversary, and its link section named the classes P and NP. D12 Algorithms gives the theory in its last two chapters: a model of computation, reductions between problems, and the theorem of Cook and Levin on the problems that are complete for NP. Whether P equals NP is open. If the two classes were equal, no one-way function of Chapter 2 would exist. If they differ, one-way functions may still fail to exist, as far as anybody knows. D12 needs only P1 and its closure, so you can start it now.

## D5 Coding Theory

A code adds symbols to a text so that errors can be found and repaired. Section 3.8 read a step of AES as a code, and Section 11.9 built encryption on the assumption that a random linear code is hard to decode. D5 Coding Theory studies the distance of a code, the bounds that no code can pass, and the codes with fast decoders. Learning with errors is the problem of decoding a random linear code with small errors modulo $q$.

## N8 Fourier Analysis

Section 10.7 stated the Poisson summation formula for a lattice without proof. N8 Fourier Analysis proves it, first on the line and then for a lattice in $\mathbb{R}^n$. After that proof, the part of Chapter 10 on Gaussian sums is complete.

## T2 and the geometry of numbers

Chapter 10 stated Minkowski's theorem without proof and used it to bound the shortest vector of a lattice. Number theory uses the same theorem for the lattices that come from number fields. T2 Algebraic Number Theory is the volume of the series on number fields, and its Chapter 5 proves the theorem. The ring $\mathbb{Z}[X]/(X^n + 1)$ of Chapter 11 is an example of the rings that it studies.

## Proofs, randomness and quantum computers

Three subjects of this book lead to other volumes. Chapter 9 met interactive proofs, and they belong to D14 Computational Complexity, the volume on classes of problems. @sec:rsac-factoring and Sections 6.8 and 10.8 used a quantum computer as a machine that finds periods and prepares states. Chapter 8 of D14 defines quantum circuits and the class of the problems that they solve in polynomial time. D14 needs D12, F5 Computability and D4 Probabilistic Method, so read these first. Chapter 2 met pseudorandomness. The plan of the series has the volume D16 for it, and C38 for quantum computing, but these two are not written yet.

## Choosing a road

If you liked the reductions of Chapters 1 and 2, read D12. If you liked the attacks on curves in Chapter 7, go back to T4 and read its last chapters. If you liked the lattices of Chapter 10, read N8 for the summation formula, and then T2. If you liked the codes of Chapter 11, read D5.

## Books

Katz and Lindell [@katzlindell2020] give an introduction with full definitions and proofs, close in spirit to Parts I to III of this book. Boneh and Shoup [@bonehshoup2023] go further, with concrete bounds, many attacks, pairings and proof systems, in a book that is free on the web. Goldreich [@goldreich2001] treats the foundations: one-way functions, pseudorandomness and zero-knowledge proofs, with every proof in detail. Peikert [@peikert2016] surveys ten years of lattice cryptography, from learning with errors to its uses. Micciancio and Goldwasser [@miccianciogoldwasser2002] study how hard the problems on lattices are.
