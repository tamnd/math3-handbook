---
title: Where to go next
---

You can now read a proof and check each of its steps, and you can write a direct proof, a proof by contrapositive, by contradiction, by cases and by induction. You can work with sets, functions, equivalence relations and orders, and you know the divisibility, the primes and the congruences of the integers. You can compare the sizes of infinite sets, and you can turn a short proof into Lean. Seven books start from this one, and all seven are written. Some of the books after them are not written yet, and the sections below say which ones.

## N1 Calculus

Section 11.5 found that the set of rationals with square less than 2 has no least upper bound in $\mathbb{Q}$. N1 starts there. Its Chapter 1 takes the real numbers as an ordered field in which every nonempty set that is bounded above has a least upper bound, as in Section 6.7. Then N1 defines limits with the quantifiers of Chapter 2, in the form "for every $\varepsilon > 0$ there exists $N$". Its milestone is the fundamental theorem of calculus, in Chapter 11. From this book it uses Chapters 2, 3, 5, 6, 7, 10 and 11 most. A2 Advanced Linear Algebra, N2 Multivariable Calculus, N3 Real Analysis and P1 Probability start from N1, and all four are written. A2 and N2 need A1 Linear Algebra as well, and P1 needs D1.

## D1 Discrete Mathematics

D1 counts. It starts from the functions of Chapter 5, the induction and the binomial theorem of Chapter 7, and the pigeonhole principle of Section 10.2. It counts with inclusion and exclusion, which gives a formula for Euler's function of Section 9.5, and it solves recurrences with generating functions. Its Chapter 8 counts the partitions of a set, which are the equivalence relations of Chapter 6. The second half of the book is about graphs, trees, matchings and colorings. The last chapter measures how fast algorithms run, with the master theorem and the shortest paths of Dijkstra. From this book D1 uses Chapters 3 to 10. D2 Combinatorics, D3 Graph Theory, D11 Olympiad Combinatorics and P1 Probability start from D1, and all four are written. D2 and D3 need A1 Linear Algebra as well, and P1 needs N1.

## T1 Elementary Number Theory

Chapter 9 ended with congruences, the theorems of Fermat and Euler, the Chinese remainder theorem and RSA. T1 asks which numbers are squares modulo a prime, which primes are sums of two squares, and which equations have solutions in integers. Its milestone is the law of quadratic reciprocity, with two proofs, in its Chapter 4. Its Chapter 11 tests large numbers for primality and factors them, which is the question on which the safety of RSA rests. T1 uses Chapters 8 and 9 most, with Chapters 3, 6 and 7 and the pigeonhole principle of Section 10.2. From the school books it uses S15 and Chapter 10 of S23 as well. T2 Algebraic Number Theory, T3 Analytic Number Theory and T4 Elliptic Curves start from T1, and all three are written.

## F2 Logic

Chapters 1 and 2 used truth tables and quantifiers as tools. F2 makes them objects of study. It defines formulas, proofs and structures, and asks when a formula that is true in every structure has a proof. Its milestone is Gödel's completeness theorem, in its Chapter 7, with the compactness and Löwenheim-Skolem theorems in its Chapter 8. Its Chapter 10 compares the induction axiom of Section 11.1 with its first-order form, and studies the models of Peano arithmetic that are not isomorphic to $\mathbb{N}$. Its last chapter states the incompleteness theorems. F2 uses Chapters 1, 2, 7, 10 and 11 most. F5 Computability and F7 Type Theory start from F2 and are written, and F7 needs F4 Formal Mathematics as well. F8 Model Theory and F9 Forcing also start from F2 and are written, and F9 needs G1 Topology as well. F10 Topos Theory will start from F2 and F6 Category Theory, and it is not written yet.

## F3 Set Theory

Section 4.7 showed that the set of all sets that do not contain themselves leads to a contradiction. F3 starts from this paradox and gives the axioms of Zermelo and Fraenkel, which avoid it. It builds the natural numbers and the ordinals inside these axioms. Its Chapter 6 on cardinals starts from Chapter 10, with the Schröder-Bernstein theorem and Cantor's theorem. Its Chapter 7 proves that the axiom of choice of Section 10.8 is equivalent to Zorn's lemma and to the well-ordering theorem. Its milestone is the arithmetic of infinite cardinals: $\kappa \cdot \kappa = \kappa$ for every infinite cardinal $\kappa$, and König's theorem, which shows that $2^{\aleph_0} \ne \aleph_\omega$. F3 uses Chapters 4 to 7, 10 and 11 most, and its Lean sections use Chapter 12. G1 Topology starts from F3 and N3 Real Analysis, and it is written. F8 Model Theory starts from F3, F2 and A5 Galois Theory, and it is written.

## A3 Groups and F4 Formal Mathematics

Both books need A1 Linear Algebra as well as this book.

A3 starts from the eight symmetries of a square. The cosets of a subgroup are the equivalence classes of Chapter 6, and the quotient sets of Section 6.5 become quotient groups. The congruences of Chapter 9 give the groups $\mathbb{Z}_n$, and Fermat's little theorem becomes a case of Lagrange's theorem. Its milestone is the theorems of Sylow, in its Chapter 5. A3 asks for all of this book, and it uses Chapters 5 to 9 most. A4 Rings starts from A3 and A2 Advanced Linear Algebra, and it is written.

F4 teaches you to write proofs in Lean 4 with its library Mathlib. It asks for all of this book, and Chapter 12 most of all. Its Chapter 8 does the sets, functions and quotients of Chapters 4 to 6 in Lean. Its Chapter 9 formalizes Chapter 6 of A1, up to the rank-nullity theorem, which is its milestone. F7 Type Theory starts from F4 and F2, and it is written.

## Other books

Velleman's How to Prove It and Hammack's Book of Proof, which is free to read, cover much of this book, with many more exercises. Macbeth's The Mechanics of Proof gives each proof in Lean beside the proof in words, at the level of this book. Pólya's How to Solve It is a short book on how to find the idea of a proof. Halmos's Naive Set Theory goes further than Chapters 4 and 10, and F3 goes further again. Hardy and Wright's An Introduction to the Theory of Numbers is the classical reference for the results of Chapters 8 and 9, and goes much further. Landau's Foundations of Analysis and Tao's Analysis I build the numbers from the Peano axioms, as Chapter 11 does, and go on to the real numbers. The Natural Number Game proves the rules of Section 11.2 in Lean, one level at a time, in a web browser. The notes of each chapter name these and other books.
