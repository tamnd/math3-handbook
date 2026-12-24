---
title: Where to go next
---

You can now compare time, memory, coins, circuits, counts and proofs, and you can say which of these comparisons are theorems and which are only believed. You also have a proof of the PCP theorem. These skills open several roads.

## D16 Pseudorandomness

Section 6.3 proves that a good generator removes the coins from every algorithm in BPP. It states that such a generator exists if some function in exponential time is hard for circuits. D16 builds the generator of Nisan and Wigderson and proves that it works if the function is hard on most inputs. It also returns to expanders. It has the zig-zag product, the walk on an expander that repeats a test with few coins, and extractors, which turn a weak random source into a good one. Its milestone is the theorem of Reingold (2008): the undirected path problem of Section 5.6 is in L. D16 needs D5 Coding Theory as well.

## D25 Probabilistically Checkable Proofs

D25 starts where Chapters 11 and 12 end. It proves results that this book only states: the parallel repetition theorem of Raz, the theorem of Håstad on proofs of which a verifier reads three bits, and the theorem on 2-to-2 games. The last one is its milestone. It is the strongest refereed result so far in the direction of the unique games conjecture. D25 needs D9 and D16.

## D24 Circuit and Proof Complexity

Chapter 6 counts circuits, and Chapter 9 says why it is hard to go further. D24 goes further for circuits with a restriction. It proves that parity needs large circuits of constant depth, and that cliques need large circuits if no gate is a negation. It also treats the length of proofs in propositional logic. Its milestone is the theorem of Williams (2011) that Section 9.8 states: NEXP does not have polynomial-size circuits of the class $\mathrm{ACC}^0$. D24 needs D9 as well.

## D26 Fine-Grained Complexity

In this book each polynomial is as good as any other. D26 asks for the exponent. It has reductions which show that a faster algorithm for one problem in P would give a faster one for many others. Its milestone is a theorem of Vassilevska Williams and Williams. It links the shortest paths between all pairs of vertices, the search for a negative triangle and some other problems. Either all of them have algorithms with an exponent below 3, or none of them has. D26 needs D15 as well.

## C38 Quantum Computation

Chapter 8 has one kind of circuit and a few algorithms. C38 has the whole theory. It has the quantum Fourier transform, the algorithm of Shor that factors numbers, and the algorithm of Grover for a list of any length. It also has the class QMA, the quantum form of NP. A real quantum computer makes errors. The milestone of C38 is a family of codes that corrects many errors and wastes few qubits. C38 needs C14 Information Theory and D5 as well.

## A22 Constraint Satisfaction

Chapters 11 and 12 use constraints to measure how much of a problem can be satisfied. A22 asks when all constraints can be satisfied together. Its milestone is the dichotomy theorem of Bulatov and of Zhuk (2017): for a finite list of permitted constraints on finitely many values the problem is in P or is NP-complete. So for these problems there is nothing between P and NP-complete, in contrast to the theorem of Ladner in Section 2.4. A22 needs A14 as well.

## A28 Tensor Rank

Section 7.4 asks how large a determinant must be if it is equal to a permanent. A28 studies this question with algebraic geometry, and it asks the same kind of question for the product of two matrices. It has the best known methods for fast matrix multiplication, and it proves why some of them cannot reach the exponent 2. A28 needs A9 and G7 as well.

## D9 Boolean Functions

Chapter 11 uses characters to test if a function is linear. D9 builds a full theory from this idea. It finds which functions depend on few variables, how a function reacts to noise, and why the majority is the most stable function among those in which no variable has much influence. The theorem on the unique games conjecture in Section 12.9 needs this fact. D9 needs D4, and not this book.

## D15 Randomized Algorithms

Section 7.9 states that the permanent of a matrix with no negative entry has an approximation scheme. D15 proves it with a Markov chain on matchings. It also has algorithms for data that are too large to store. D15 needs D4, D12 and P4 Markov Chains and Mixing Times, and not this book.

## C9 Cryptography and C7 Combinatorial Optimization

Cryptography needs a problem that is hard on most inputs, and not only on some. C9 has the one-way functions and pseudorandom functions that Chapter 9 uses, and proofs that show a fact and nothing else. C7 has algorithms with a guaranteed ratio, such as the one of Goemans and Williamson, with the linear and semidefinite programs behind them. Neither of the two needs this book.

## Other books

Five books cover much of the ground of this one, each with its own order and taste.

- S. Arora and B. Barak, *Computational Complexity: A Modern Approach*, is the closest to this book, and it goes further in circuits, in quantum computers and in PCP.
- M. Sipser, *Introduction to the Theory of Computation*, is a friendly first course, good for the machines of Chapter 1 and for space.
- C. Papadimitriou, *Computational Complexity*, has the classes of the 1980s and 1990s in detail, with many complete problems.
- O. Goldreich, *Computational Complexity: A Conceptual Perspective*, explains what each definition is for, and it is strong on coins and on interactive proofs.
- M. Nielsen and I. Chuang, *Quantum Computation and Quantum Information*, is the standard book for the subject of Chapter 8.

Reread your own notes with one question in mind. For each theorem, does the proof look inside the machine, or does it only run it? A reader who can answer this knows which theorems are true with every oracle, and which ones carry an idea that a proof of P ≠ NP could use.
