---
title: How to use this book
---

The prime 13 is $2^2 + 3^2$, and the prime 7 is not a sum of two squares. The congruence $x^2 \equiv 2 \pmod{7}$ has the solutions $x \equiv 3$ and $x \equiv 4$, and $x^2 \equiv 3 \pmod{7}$ has none. The equation $x^2 - 61y^2 = 1$ has a solution in positive integers, and the smallest one has $x = 1766319049$. A computer decides in a fraction of a second that a number with 600 digits is prime, and no known method finds the factors of a product of two such primes. This book explains each of these facts. Its central theorem is the law of quadratic reciprocity, which it proves in two ways. @fig:t1-chapter-graph shows the six parts of the book and how they depend on each other.

::: figure fig:t1-chapter-graph {fig=t1-front-chapter-graph width=0.95}
The twelve chapters of this book in six parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. Part VI uses all the other parts, so it is drawn as a band over them. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II is used by Parts III and V, and Part III by Parts IV and V.
:::

## Why read it

F1 Proofs teaches divisibility, primes, congruences, the theorems of Fermat and Euler, the Chinese remainder theorem and RSA. This book asks the next questions. Which primes are sums of two squares? When does $x^2 \equiv a \pmod{p}$ have a solution, and how do you find it? Which equations have integer solutions, and how do you prove that an equation has none? How many primes are there up to $x$? How does a computer test a number with hundreds of digits for primality? The answers use only the integers, but they are some of the deepest and oldest results of mathematics. The book needs only F1, so a strong student of the last year of high school can read it. Its last chapter collects the methods of number theory that olympiad problems use.

When you finish the book, you can:

- compute in $\mathbb{Z}/n\mathbb{Z}$: solve linear and polynomial congruences, lift a root modulo $p$ to a root modulo $p^k$, and split a problem modulo $n$ into problems modulo prime powers;
- compute the order of a unit modulo $n$, find primitive roots, and say which moduli have them;
- decide whether $x^2 \equiv a \pmod{p}$ has a solution with the Legendre and Jacobi symbols and the law of quadratic reciprocity, and find the solution;
- prove quadratic reciprocity in two ways: by Gauss's lemma and a count of lattice points, and by Gauss sums;
- work with multiplicative functions, Dirichlet convolution and Möbius inversion, and estimate sums of arithmetic functions;
- say which numbers are sums of two squares and in how many ways, and prove that every positive integer is a sum of four squares;
- compute continued fractions and their convergents, and use them for best approximations and for Pell's equation;
- solve Diophantine equations by factoring, by congruences and by infinite descent;
- prove Chebyshev's bounds for the number of primes up to $x$, and Bertrand's postulate;
- test an integer with hundreds of digits for primality, factor small numbers, and explain why RSA works and what can break it;
- use orders, lifting the exponent, Vieta jumping and Zsigmondy's theorem on olympiad problems.

## Who this book is for

The book is for students in the second year of university who have finished F1 Proofs. It is also for strong high school students who prepare for mathematical olympiads, and for adults who want to learn the number theory that cryptography and the rest of mathematics use. It is the first book of the shelf on number theory. T2 Algebraic Number Theory, T3 Analytic Number Theory and T4 Elliptic Curves start from it.

You need F1, in particular Chapters 8 and 9: divisibility, Euclid's algorithm and Bézout's identity, primes and unique factorization, congruences, the theorems of Fermat and Euler, the Chinese remainder theorem and RSA. You also need from F1 the proofs by contradiction of Chapter 3, the equivalence relations of Chapter 6, induction and binomial coefficients from Chapter 7, and the pigeonhole principle of Chapter 10. From school you need quadratic equations and Vieta's formulas (S15), and the roots of unity in the complex plane (S23, Chapter 10). Many readers have also read D1 Discrete Mathematics, N1 Calculus and A3 Groups. This book does not need them, but it says where they meet it. Take the test @sec:t1-are-you-ready first. It takes about 40 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a table or a small computation that you can do by hand, and then gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Many sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/T1` of the source of the book, with tests that check them. They compute powers and inverses modulo $n$, primitive roots, square roots modulo $p$, Legendre and Jacobi symbols, arithmetic functions, continued fractions, solutions of Pell's equation, and they test numbers for primality and factor them.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. F1 teaches how to read Lean, from Section 1.6 on.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Number theory is an experimental subject. Before you read a theorem, compute: list the squares modulo 13, the orders of the units modulo 11, the continued fraction of $\sqrt{7}$. Most theorems of this book were found from tables like these, and a table often shows the idea of a proof. A computer is useful for large tables, and the Go programs of the book make most of them. Do the small ones by hand first.

## Notation

The book writes $\mathbb{Z}/n\mathbb{Z}$ for the integers modulo $n$, and $(\mathbb{Z}/n\mathbb{Z})^\times$ for its units, the classes that have an inverse. F1 writes $\mathbb{Z}_n$ for the same set, and A3 writes $U(n)$ for the units. Later books on number theory use $\mathbb{Z}_p$ for another object, the $p$-adic integers, so this book does not use $\mathbb{Z}_n$. The order of $a$ modulo $n$ is $\operatorname{ord}_n(a)$. The Legendre symbol $\left(\frac{a}{p}\right)$ is $1$ when $a$ is a nonzero square modulo $p$, $-1$ when it is not a square, and $0$ when $p$ divides $a$. The exponent of the prime $p$ in $n$ is $v_p(n)$. Chapter 5 uses $\tau(n)$ for the number of divisors of $n$, $\sigma(n)$ for their sum, and $\mu(n)$ for the Möbius function; some books write $d(n)$ for $\tau(n)$. Chapter 10 uses $\pi(x)$ for the number of primes up to $x$, and $\log x$ for the natural logarithm. A reference such as "F1, Section 9.5" points to a section of F1.

## The six parts

Part I, Chapters 1 and 2, studies the integers modulo $n$: linear and polynomial congruences, the units, the Chinese remainder theorem as a map and lifting to prime powers. It then studies the orders of units and primitive roots. Part II, Chapters 3 and 4, asks which numbers are squares modulo a prime. It defines the Legendre symbol and proves the law of quadratic reciprocity, the milestone of the book, in two ways. Part III, Chapters 5 and 6, studies functions such as the number and the sum of the divisors of $n$, with Dirichlet convolution and Möbius inversion. It then decides which numbers are sums of two and of four squares. Part IV, Chapters 7 to 9, approximates real numbers by fractions with continued fractions, solves Pell's equation with them, and solves other Diophantine equations by factoring, congruences and descent. Part V, Chapters 10 and 11, counts primes with the bounds of Chebyshev and Bertrand's postulate, takes a first look at primes in arithmetic progressions, and tests numbers for primality and factors them. Part VI, Chapter 12, collects the methods of the book that olympiad problems use.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1 to 5, Sections 6.1 to 6.3, Sections 7.1 to 7.4, and Chapter 8.
- The olympiad path: Chapters 1 to 3, Section 4.1, Sections 6.1 to 6.3, Chapter 9 and Chapter 12.
- The computation and cryptography path: Chapters 1 and 2, Sections 3.1, 3.2 and 3.4, Section 4.6 and Chapter 11, with the Go programs.
- The path to T2 Algebraic Number Theory and T4 Elliptic Curves: Chapters 1 to 4 and Chapters 6 to 9.
- The path to T3 Analytic Number Theory: Chapters 1 and 2, Chapter 5 and Chapter 10.
