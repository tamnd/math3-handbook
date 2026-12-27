---
title: How to use this book
---

Choose some of the numbers from 1 to 9 so that no three of them are equally spaced. The numbers 1, 2, 4, 8 and 9 are such a choice, and no choice has six numbers. From 1 to 27 the largest choice has 11 numbers. So the largest share falls from $5/9$ to $11/27$. Does it fall to 0? Or can you keep a fixed share, say one number in a thousand, however far you go?

Erdős and Turán asked this question in 1936, for three terms and for any other number of terms. The answer is that the share falls to 0. Roth proved it for three terms in 1953, and Szemerédi proved it for every number of terms in 1975. In other words, a set of integers that keeps a positive share contains equally spaced sequences of every length.

In 1977 Furstenberg found a proof in which almost no number occurs. Write the set as a sequence of the symbols 0 and 1, and shift this sequence by one place again and again. Now you watch a point that moves. The share of the set becomes the size of a region $A$ in a space of sequences, and the shift does not change the size of any region. If the point is in $A$ at the times $a$, $a + n$ and $a + 2n$, then the set contains three equally spaced numbers. So a question about integers is now a question about motion: does a region come back to itself many times, at equal distances of time?

This is ergodic theory. It studies maps that keep a measure, and it asks what almost every orbit does after a long time. The milestone of this book is Furstenberg's theorem on multiple recurrence, with the theorem of Szemerédi as its consequence.

The same theory answers questions of other kinds. Take a real number and write it as a continued fraction. How often is the digit 1? Among the first 1000 digits of $\pi$ after the 3 it has the share 0.413, and for almost every number the share tends to $\log_2(4/3) = 0.4150\ldots$. Take a fair coin and a fair die with three sides, and throw each of them for ever. Is there a code that works by the same rule at each time, gives one symbol for each symbol, and turns one of these random sequences into the other without loss? There is none, and one number, the entropy, proves it. The way to these answers is the way through this book, and @fig:n16-chapter-graph shows it.

::: figure fig:n16-chapter-graph {fig=n16-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapters 1 to 4, 10 and 11 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. A chapter often uses only a few sections of a chapter that it uses. For example, the sections of Chapter 10 that the milestone needs use nothing from Chapters 5 to 9. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

For most maps no formula gives the point after a million steps, and a computer loses the point after a few dozen steps. But the averages along an orbit are often simple. For almost every starting point, the share of time that the orbit spends in a region tends to a limit. If the system is ergodic, this limit is the same for almost every starting point. This is the pointwise ergodic theorem of Birkhoff. The strong law of large numbers is one case of it.

This change of the question makes the theory useful far from mechanics. A sequence of random variables, the digits of a number, a text and a set of integers are all orbits of a shift. So one theorem on averages gives a theorem on each of them.

When you finish the book, you can:

- recognize a system that keeps a measure, and find the invariant density of a map of an interval;
- explain why almost every orbit returns, and compute the mean time of the return;
- prove the mean and the pointwise ergodic theorems, and use them for numbers, for random sequences and for products of matrices;
- decide for rotations, shifts and automorphisms of the torus if they are ergodic, weakly mixing or mixing;
- find the statistics of the digits of a continued fraction;
- read the ergodic properties of a system from the spectrum of one unitary operator;
- compute the entropy of a system, and use it to show that two systems are different;
- split a system into ergodic parts, and work with the measures on these parts;
- prove Szemerédi's theorem by dynamics;
- say which groups allow averages, and prove ergodic theorems for them.

## Who this book is for

The book is for students in the first year of a graduate program who have finished N7 Functional Analysis, N10 Dynamical Systems and P3 Probability Theory. It is also for adults who learn on their own. N27 Smooth Dynamical Systems and D8 Additive Combinatorics use it. Six research volumes use it too: F17 on Borel combinatorics, N37 on pointwise convergence, N43 on ergodic Ramsey theory, N45 on von Neumann algebras, N47 on random Schrödinger operators, and X8 on homogeneous dynamics.

You do not need complex analysis, differential geometry or Fourier transforms on the line. You need these parts of earlier books.

- From N10: its path to this book, Chapters 1, 6, 8, 10 and 11. Rotations of the circle, shifts, topological entropy and unique ergodicity are used most. Section 12.3 has the recurrence theorem for a map that keeps area.
- From N7: Chapters 1 to 5 and 7, and Sections 8.2, 10.2 and 10.5. Projections, the theorem of Alaoglu, extreme points, and compact self-adjoint operators are used most.
- From P3: its path to this book, Chapters 1 to 4 and 9 to 12. Zero-one laws, conditional expectation and martingales are used most. Sections 5.5, 5.7 and 8.6 are needed too, on Prokhorov's theorem, on distances between laws and on relative entropy. One example uses the Brownian motion of Chapter 13.
- From N6: Chapters 1 to 9 and 12, and Sections 10.2, 10.4 and 11.3. They give measures and their images, integrals, product measures, the spaces $L^p$, densities and the theorem of Riesz on $C(X)$.
- From N3: the theorems of Baire and of Stone and Weierstrass.
- From A2: Zorn's lemma and the theorem of Perron and Frobenius. From G1: Tychonoff's theorem. From A1: Markov chains with finitely many states.

The closure of this book is the set of all the books that it needs, directly or through the books above. It also holds D1, F1, F3, N1, N2, N4 and P1, and school volumes. Take the test @sec:n16-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves. As a rule the problem is an experiment with a map or a sequence that a computer can make.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples. The text says for each theorem if the map must be invertible and if the system must be ergodic. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the exact orbit of a point under the doubling map, the entropy of a text from its return times, and the largest subset of 1 to $N$ with no three equally spaced numbers. The programs are in the folder `examples/N16` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has measure-preserving and ergodic maps, Poincaré's recurrence theorem, the mean ergodic theorem and the theorem of Roth. We found no pointwise ergodic theorem, no mixing and no entropy of a measure in it, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need other tools or a book of their own. The convergence theorem of Host and Kra and the theorem of Lindenstrauss for tempered Følner sequences are two of them. The text marks each of them and says where to find its proof. Chapter 9 proves the theorems of Sinai and of Ornstein from one lemma that is stated with its source. Chapters 5, 6, 8, 9, 11 and 12 end with a section whose title starts with "Link". It shows where the chapter meets other books: N10, P3, T1 Elementary Number Theory, D5 Coding Theory, N43 and A3 Groups. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Read each proof with a pencil, and ask three questions of each theorem.

First, what does "almost every" leave out? The words allow a set of measure 0 of exceptions, and this set is often large in other ways. The doubling map has a dense set of periodic points, and the averages along almost every orbit say nothing about them. Find one exception for each theorem of this kind.

Second, does the theorem need an ergodic system? If a space has two parts that the map keeps apart, then the averages have two limits. Test each statement on such a system. It shows at once where a constant must be replaced by a conditional expectation.

Third, what does a computer show? An orbit in floating point is not an orbit of the map, and a million steps are not a limit. The programs of this book use exact integers where they can, and the text says for each table what it cannot show.

Four systems come back in nearly every chapter. Test each new property on them.

- The rotation $x \mapsto x + \alpha$ of the circle, with $\alpha$ irrational. It is ergodic, it keeps every distance, and it never mixes.
- The doubling map $x \mapsto 2x \bmod 1$ on $[0, 1)$, which is the shift on binary digits. It is not invertible.
- The Bernoulli shift, which is a sequence of independent random symbols seen as one point that moves.
- The cat map on the torus $\mathbb{T}^2$, given by the matrix with the rows $(2, 1)$ and $(1, 1)$. It is invertible, and it mixes.

## Notation

A system is $(X, \mathcal{B}, \mu, T)$: a set, a σ-algebra, a probability measure and a measurable map $T$ from $X$ to $X$ with $\mu(T^{-1}A) = \mu(A)$ for each $A \in \mathcal{B}$. The set $T^{-n}A$ holds the points $x$ with $T^n x \in A$, and it has a meaning also if $T$ has no inverse. In N10 a map is $f$ and a function is $\varphi$. Here a map is $T$, and $f$ and $g$ are functions on $X$. The image of $\mu$ under a map is $T_*\mu$.

The circle $\mathbb{T}$ is $\mathbb{R}/\mathbb{Z}$, so its waves are $e^{2\pi inx}$ with integers $n$. Lebesgue measure on the circle, on $[0, 1)$ and on the torus $\mathbb{T}^d$ is $m$. The shift is $\sigma$, and $\Sigma_k$ is the space of sequences of $k$ symbols.

The averages of a function along an orbit are
$$ A_N f(x) = \frac{1}{N}\sum_{n = 0}^{N - 1} f(T^n x) , $$
and $U_T f$ is the function $f \circ T$. The σ-algebra of the invariant sets is $\mathcal{I}$. The conditional expectation of $f$ given a σ-algebra $\mathcal{A}$ is $E(f \mid \mathcal{A})$, which P3 writes as $\mathbb{E}[f \mid \mathcal{A}]$.

The entropy of a system is $h_\mu(T)$, and $h(T)$ is the topological entropy of N10. All logarithms are natural, and the word "bits" says that a logarithm has the base 2. The upper density of a set $E$ of integers is $\bar{d}(E)$. A reference such as "N7, Section 7.5" points to a section of N7.

## The five parts

Part I, Chapters 1 to 3, has the systems and the averages. Chapter 1 defines the systems, builds the examples and says what an ergodic system is. Chapter 2 proves that almost every point returns, and finds how long it takes. It also proves the theorem of van der Waerden on colorings, which Chapter 11 needs. Chapter 3 proves the mean and the pointwise ergodic theorems.

Part II, Chapters 4 to 6, goes deeper into the examples. Chapter 4 orders systems by the way in which they mix. Chapter 5 takes a continuous map and studies all its invariant measures at once, and it proves Weyl's theorem on polynomials. Chapter 6 applies everything so far to the digits of continued fractions.

Part III, Chapters 7 to 9, asks when two systems are the same. Chapter 7 attaches a unitary operator to a system and reads its spectrum. Chapter 8 defines the entropy and computes it. Chapter 9 proves the theorem of Ornstein: two Bernoulli shifts with finitely many symbols are the same system exactly if they have the same entropy.

Part IV, Chapters 10 and 11, takes a system apart. Chapter 10 splits it into ergodic parts and builds the measures on the fibers of a factor. Chapter 11 climbs from factor to factor until it reaches the whole system, and so it proves the milestone.

Part V, Chapter 12, replaces the time $\mathbb{Z}$ by a group. It finds the groups for which averages make sense, and it proves ergodic theorems for them.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:n16-chapter-graph checks this section by section. Some remarks and examples also name a result from outside the path. You can pass over them.

- The milestone: Sections 1.1 to 1.4, 1.6 to 1.8, 2.6, 3.1, 3.2, 3.4, 3.5, 3.7 and 4.1 to 4.6. Then read Sections 10.1 to 10.4, 10.6, 10.8, 11.1 to 11.3 and 11.5 to 11.8.
- The numbers: Sections 1.1 to 1.8, 2.2, 2.5, 3.1 to 3.6, 4.1 to 4.5 and 5.1 to 5.6, and Chapter 6.
- The entropy: Sections 1.1 to 1.8, 2.2, 2.3, 3.1, 3.2, 3.4 to 3.7 and 4.1 to 4.6. Then read Sections 5.2, 6.1 to 6.4 and 7.2, and Chapters 8 and 9.
- The path to N27 Smooth Dynamical Systems: Chapters 1 to 6 and 8, and Sections 10.1 to 10.5.
- The path to N43 Ergodic Ramsey Theory: the milestone, Sections 5.1 to 5.6 and 7.1 to 7.7, the rest of Chapter 11, and Chapter 12.
- The path to N37: Chapters 1 and 3, and Sections 2.2, 2.5, 4.1 to 4.5, 5.1 to 5.6 and 7.1 to 7.5. Then read Sections 12.1 to 12.3, 12.6 and 12.7.
- The path to N45: Chapters 1, 3, 4, 7, 10 and 12, and Sections 2.2, 2.5, 5.1 to 5.7, 8.1 to 8.4 and 9.1 to 9.5.
- The path to N47: Chapters 1 and 3, and Sections 2.2, 2.5, 4.1 to 4.5, 5.1 to 5.4 and 7.1 to 7.5.
- A course of one semester: Chapter 1, and Sections 2.1 to 2.5, 3.1 to 3.7, 4.1 to 4.5, 5.1 to 5.6 and 8.1 to 8.5. Chapter 6 can serve as a project.
