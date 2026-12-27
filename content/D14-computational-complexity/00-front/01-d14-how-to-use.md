---
title: How to use this book
---

A map has a million countries, and somebody sends you a coloring of it with three colors. He says that two countries with a common border never have the same color. To be sure, you must compare the colors at each border. If you look at a hundred borders only, you can miss the one border that is wrong. So it seems that a proof with one small error can be trusted only by a reader who reads all of it.

This is not so. The sender can write the proof in another form, which is longer but not much longer, and in which each false claim shows its errors almost everywhere. You toss some coins, and the coins tell you a few places of the proof. You read only these places. If the map has a coloring, there is a proof that you always accept. If it has none, you reject each proof with probability at least $\frac12$. The number of places is the same for a map with a million countries and for a map with a thousand.

This is the PCP theorem. It was proved in 1992 for all problems in NP, and Dinur gave a new proof in 2007. It is the milestone of the book. The theorem has a second side. Take a formula in which each clause has three literals, and ask for an assignment that satisfies as many clauses as possible. If P is not NP, there is a constant $c < 1$ such that no algorithm in polynomial time always comes within the factor $c$ of the best assignment. So for some problems a good answer is as hard to find as the best one.

Computational complexity asks what a machine can do with a bounded amount of a resource. The resource can be time, memory, coins, the size of a circuit, or questions to somebody who knows more. The largest questions of the subject are open. On 24 December 2026 nobody has a checked proof that P is not NP. But much is known about how the resources compare, and this book proves it. @fig:d14-chapter-graph shows the way.

::: figure fig:d14-chapter-graph {fig=d14-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 5, 11 and 12 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, the proof of the milestone needs only one section of Chapter 1 and one section of Chapter 6.
:::

## Why read it

An algorithm shows what can be done. A theorem of this book often shows what a whole class of machines cannot do, or that two kinds of machines can do the same. Many of these theorems are surprises. A machine that guesses does not need much more memory when it has to stop guessing. A computation of $t$ steps needs only about $\sqrt{t}$ cells of memory. If the coins can be removed from one famous test, then some function needs large circuits.

The theorems also save work. If you know that a problem is complete for a class, you know which algorithms not to look for. If you know that a proof method cannot separate P from NP, you know that a new idea is necessary, and you know what the idea must do.

When you finish the book, you can:

- prove that more time or more memory decides more sets, and say why the same proof does not separate P from NP;
- place a problem in the list L, NL, P, NP, PSPACE, EXP, and prove that it is complete for its class;
- replace a nondeterministic machine with memory $s$ by a deterministic one with memory of the order $s^2$, and prove that NL is closed under complement;
- find the level of the polynomial hierarchy to which a problem belongs, from its quantifiers;
- make the error of a randomized algorithm small, and say what is necessary to remove its coins;
- build an explicit expander graph, and prove that its second eigenvalue is small;
- turn a machine into circuits, and derive a collapse of the hierarchy from small circuits for SAT;
- prove that the permanent is #P-complete, and that one count decides each set of the polynomial hierarchy;
- define the class BQP of quantum computers, and prove that a quantum search among $N$ elements needs at least a constant times $\sqrt{N}$ questions;
- say what an oracle shows about a proof method, and why most known lower bounds for circuits are natural proofs;
- run the sum-check protocol by hand, and prove that IP = PSPACE;
- prove the PCP theorem, and derive from it that some problems have no approximation scheme if P ≠ NP.

## Who this book is for

The book is for students in the first year of a graduate program who have finished F5 Computability, D4 Probabilistic Method and D12 Algorithms. It is also for adults who learn on their own. Six later volumes use it directly. They are A22 on constraint satisfaction, A28 on tensor rank, C38 on quantum computation, D16 on pseudorandomness, D24 on circuits and proofs, and D26 on exact exponents.

You do not need physics, coding theory, Fourier analysis or logic beyond F2. You need these parts of earlier books.

- From F5: Chapter 2 on Turing machines, Chapters 6 and 7 on the universal machine and on reductions, and Chapter 14 on time. Also Sections 8.1 and 8.2, Sections 10.1 to 10.5 on quantifiers and oracles, and Section 12.6 on palindromes.
- From D12: Chapters 11 and 12 on P, NP and the first NP-complete problems. Section 4.6 on hash functions, Section 7.6 on set cover and Sections 8.4 and 8.6 on two dynamic programs are used once or twice.
- From D4: Section 1.2 on means, and Sections 11.1, 11.2 and 11.5 on algorithms without coins and on pairwise independence.
- From P1: Chapters 1, 2, 4 and 5 and Section 10.3. Markov's inequality, Chebyshev's inequality and Hoeffding's inequality are used most.
- From A1: Chapter 7 on determinants, Section 3.8 on walks in a graph, Sections 10.1 and 10.2 on inner products, and Sections 12.1, 12.2 and 12.6 on symmetric matrices.
- From F2: Section 1.4 on truth assignments and Sections 2.1, 2.2 and 2.7 on normal forms and satisfiability.
- From D3: Chapter 10 on the matrices of a graph.
- From P3: Sections 3.3 and 3.5 on pairwise independence and on the zero-one law of Kolmogorov.
- From F1: Chapter 9 on arithmetic modulo a prime.

The closure of this book also holds D1, F3, G1, N1, N2, N3 and N6, and school volumes. Take the test @sec:d14-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, on an example that you can hold in your head.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the search with little memory of Savitch, the sum-check protocol, and a small simulator of a quantum computer. The programs are in the folder `examples/D14` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has Turing machines, a definition of functions that a machine computes in polynomial time, the permanent, and the lemma of Schwartz and Zippel. We found no class P or NP in it, no hierarchy theorem, no Boolean circuits and no PCP theorem. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. Two of them are the parallel repetition theorem of Raz and the theorem of Håstad on linear equations. The text marks each of them with the word "stated" and names its source. No result with a full proof rests on such a theorem. A few results do rest on one, for example the hardness of set cover in Section 12.6. Each of these names the stated theorem in its first words.

Many results need an assumption that nobody can prove today, such as P ≠ NP. Then the assumption is in the first words of the result. When the text says that a question is open, it gives a date.

The last section of each chapter, except Chapters 3 and 4, shows where the chapter meets another volume. The heading or the first lines of that section name the volume. No later section of this book uses such a section.

## How to read

Do not read a proof about machines as a list of symbols. Ask first what is written on each tape, or what is kept in memory, at one moment of the run. When you know this, the bound is often easy to find. Then ask three questions.

1. Which resource does the proof spend, and which does it save? The proof of Savitch's theorem saves memory and spends much time.
2. Does the proof look inside a machine, or does it only run the machine and use its answer? A proof that only runs machines stays true when all machines get the same oracle. Chapter 9 shows why such a proof cannot decide if P = NP.
3. Does the result hold for each input, or for most inputs? An error bound of a randomized algorithm in this book holds for each input. The probability is over the coins.

Some objects come back in many chapters. Test each new definition on them.

- SAT, the set of satisfiable formulas. It is complete for NP, its count is complete for #P, and its version with quantifiers is complete for PSPACE.
- The path problem: is there a path from $s$ to $t$ in a directed graph? It is complete for NL.
- The permanent, a determinant without signs. It is hard to compute exactly, and it can be computed approximately if no entry is negative.
- An expander, a graph with few edges in which a short random walk is almost at a uniform place. It makes a gap grow in Chapter 11 and saves coins in Chapter 12.
- A low-degree polynomial over a finite field. Two different ones agree at few points, so one random point tells them apart.

## Notation

The input is a word $x$ over $\{0, 1\}$, if the text names no other alphabet, and $n$ is its length. In Chapters 11 and 12 the letter $n$ also counts variables or vertices, and the text says so. A problem is a set of words. All logarithms are to the base 2. The natural logarithm is $\ln$.

A class has a name in roman type, as in $\mathrm{P}$, $\mathrm{NP}$ and $\mathrm{PSPACE}$. The class $\mathrm{DTIME}(T)$ has the sets that a machine with several tapes decides in time $O(T(n))$. In F5 the class $\mathrm{TIME}(T)$ is for machines with one tape, and Section 1.2 compares the two. The classes $\mathrm{NTIME}(T)$, $\mathrm{SPACE}(S)$ and $\mathrm{NSPACE}(S)$ are the ones for nondeterministic time and for memory. For memory the input tape is read-only and does not count. A time bound is at least $n + 1$ and a memory bound is at least $\log n$, unless the text says otherwise.

A reduction in polynomial time is $\le_p$, as in D12, and a reduction in logarithmic space is $\le_{\ell}$. The classes $\Sigma_k^p$ and $\Pi_k^p$ of the polynomial hierarchy have an upper index $p$, and the classes of the arithmetical hierarchy of F5 have none. The class $\mathrm{P}^A$ belongs to machines that may ask the oracle $A$.

A graph can have loops and parallel edges from Section 5.6 on. In D3 it has none. The permanent of a matrix is $\operatorname{perm} M$. A state of a quantum computer is $\lvert \psi \rangle$, and this notation is only in Chapter 8. Probabilities are over the coins of the machine, and an expectation is $\mathbb{E}$, not the class $\mathrm{E}$ of exponential time. A reference such as "D12, Section 12.2" points to a section of D12.

## The four parts

Part I, Chapters 1 to 4, is on time and memory. Chapter 1 proves that a machine with more time decides more sets, and it finds the exact place where the proof needs a good simulation. Chapter 2 returns to P and NP. It proves for the case P ≠ NP that there are problems between them, and that no sparse set is NP-complete. Chapter 3 is on memory. Its theorems are those of Savitch, of Immerman and Szelepcsényi, and of Williams, who proved in 2025 that time $t$ needs only about $\sqrt{t}$ of memory. Chapter 4 puts quantifiers in front of a problem in P, and it shows two oracles that give opposite answers to the question of P and NP.

Part II, Chapters 5 to 8, gives the machine something more. In Chapter 5 it has coins, and the chapter builds an explicit family of expander graphs. In Chapter 6 there is a new circuit for each length of the input. In Chapter 7 the machine learns how many certificates there are, and this number is enough to decide every set of the polynomial hierarchy. In Chapter 8 it is a quantum computer.

Part III, Chapter 9, asks why nobody has proved that P is not NP. It gives three reasons, each with a proof: many methods relativize, many are natural, and many algebrize.

Part IV, Chapters 10 to 12, is on proofs and approximation. In Chapter 10 a weak verifier talks to a strong prover and learns the truth about each problem in PSPACE. In Chapter 11 the proof is a long word of which the verifier reads a few bits, and the chapter proves the PCP theorem. Chapter 12 finds how well some hard problems can be approximated, and where this ends.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:d14-chapter-graph checks this section by section. Some sections also state a result from outside the path, or name one to compare. The statement is enough there.

- The milestone: Sections 1.2, 5.7, 5.8, 6.2, 11.2 to 11.9, 12.2 and 12.3.
- Memory: Sections 1.2 to 1.5, 3.2 to 3.5, 3.8 and 3.9.
- Proofs by conversation: Sections 1.2 to 1.6, 2.2, 3.2, 3.6, 3.8, 5.2, 5.3, 7.2, 10.2, 10.6 and 10.7.
- Counting: Sections 1.2 to 1.6, 2.2, 4.2, 4.4, 5.2, 5.3 and 7.1 to 7.7.
- Quantum computers, also the path to C38 Quantum Computation: Sections 1.2 to 1.6, 2.2, 4.2, 4.4, 5.2, 5.3 and 7.2, and Chapter 8.
- The path to D24 Circuit and Proof Complexity: Sections 1.2 to 1.6, 2.2, 3.2, 3.3, 3.6, 4.2 to 4.4, 4.8, 5.2 and 5.3. Then read Chapter 6 and Sections 9.4 to 9.8.
- The path to D16 Pseudorandomness: Sections 1.2 to 1.6, 2.2, 3.2, 3.3, 5.2, 5.3, 5.6 to 5.9, 6.2 and 6.3. Then read Sections 11.2 to 11.9 and 12.2 to 12.4.
- The path to A22 Constraint Satisfaction: Sections 1.2, 5.7, 5.8, 6.2, 11.2 to 11.9, 12.2, 12.3, 12.5, 12.8 and 12.9.
- A course of one semester: Sections 1.2 to 1.6, 2.2, 2.4, 3.2 to 3.6, 3.8, 4.2 to 4.4, 4.8 and 5.2 to 5.5. Then read Sections 6.2, 6.4, 6.5, 7.1 to 7.4, 10.2, 10.6 and 10.7.
