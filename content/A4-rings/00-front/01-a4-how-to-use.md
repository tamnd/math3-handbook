---
title: How to use this book
---

The integers and the polynomials in one variable behave in the same way. In both you can divide with a remainder, find a greatest common divisor with Euclid's algorithm, and write each element as a product of primes in one way. In the numbers $a + b\sqrt{-5}$ with $a$ and $b$ integers, the last rule fails: $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$, and no factor in either product splits further. This book finds what the integers and the polynomials have in common, and it explains why the rule fails in other rings. Its third part proves one theorem about modules over a ring. Two results of earlier books follow from it: the classification of the finite abelian groups in A3 and the canonical forms of matrices in A2. @fig:a4-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:a4-chapter-graph {fig=a4-front-chapter-graph width=0.95}
The eleven chapters of this book in four parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II is used by Parts III and IV, and Part III is used by Part IV.
:::

## Why read it

A ring is a set where you can add, subtract and multiply. The integers, the integers modulo $n$, the polynomials and the square matrices are rings. The ideas of this book apply to all of them at once. With them you can build the finite fields that codes and cryptography use, and you can test a polynomial for factors. You can also solve many congruences together, and you can see why a matrix is similar to exactly one matrix in rational canonical form. Galois theory, algebraic number theory, algebraic geometry and algebraic topology all start from rings and modules.

When you finish the book, you can:

- work with rings, subrings, ideals and ring homomorphisms, and with the rings $\mathbb{Z}/n$, $\mathbb{Z}[i]$, $\mathbb{Z}[\sqrt{d}]$, $F[x]$, rings of matrices and rings of functions;
- make quotient rings, use the isomorphism theorems, and decide when a quotient ring is an integral domain or a field;
- build the field of fractions of an integral domain, and find the characteristic of a field;
- prove that a Euclidean domain is a principal ideal domain and that a principal ideal domain has unique factorization, and find rings where factorization is not unique;
- prove Gauss's lemma and that $R[x]$ has unique factorization when $R$ has it, and test a polynomial for irreducibility;
- use the Chinese remainder theorem for ideals, with interpolation of polynomials as one of its cases;
- work with modules, submodules, quotient modules, direct sums, free modules and exact sequences;
- prove the structure theorem for finitely generated modules over a principal ideal domain with the Smith normal form;
- get from it the classification of finitely generated abelian groups and the rational canonical and Jordan forms;
- prove Hilbert's basis theorem and use the ascending chain condition.

## Who this book is for

The book is for students in the second year of university who have finished A3 Groups and A2 Advanced Linear Algebra. It is also for adults who learn on their own and want the ring theory that the rest of mathematics uses. It is the second book of algebra in the second year. A5 Galois Theory, A6 Modules, F6 Category Theory and G5 Algebraic Topology start from it.

You need Chapters 1 to 3 and 8 of A3: groups, homomorphisms, quotient groups, the isomorphism theorems and the finitely generated abelian groups. You need Chapters 1, 2 and 5 to 7 of A2: fields, quotient spaces, polynomials of an operator, the minimal polynomial, and the Jordan and rational canonical forms. You also need Chapters 6 to 9 of F1: equivalence relations, divisibility, primes and congruences. Many readers have also read T1 Elementary Number Theory. This book does not need it, but it says where they meet. Take the test @sec:a4-are-you-ready first. It takes about 40 minutes. Each answer names the section of A3, A2 or F1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a picture or a small example with numbers, and then gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/A4` of the source of the book, with tests that check them. They compute in $\mathbb{Z}/n$ and in finite fields, factor Gaussian integers, test polynomials for irreducibility and solve systems of congruences. They also compute the Smith normal form and the canonical forms of a matrix, and find the generators of a monomial ideal.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. F1 teaches how to read Lean, from Section 1.6 on.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Test each definition on small rings. The integers modulo 12, the Gaussian integers drawn as points of the plane, the polynomials with coefficients modulo 2 and the $2 \times 2$ matrices show most of the ideas of the book. Write out their tables, draw their pictures, and check each new theorem on them before you read its proof.

A computer is useful to check computations in large rings, and the Go programs of the book do most of them. Do the small ones by hand first.

## Notation

Every ring in this book has an element $1$, and a ring homomorphism sends $1$ to $1$. Some books do not ask for a $1$, and Chapter 1 gives an example. From Chapter 3 on, the rings are commutative, and the text says so where it matters. $R^\times$ is the group of units of a ring $R$, as $U(n) = (\mathbb{Z}/n)^\times$ in A3. $(a)$ is the ideal generated by $a$, and $(a_1, \dots, a_n)$ is the ideal generated by $a_1, \dots, a_n$. $I + J$, $IJ$ and $I \cap J$ are the sum, the product and the intersection of two ideals. $R/I$ is the quotient ring, and $a + I$ is the class of $a$.

$\mathbb{Z}/n$ is the ring of integers modulo $n$, as in A3, and $\mathbb{F}_p$ is the field $\mathbb{Z}/p$ for a prime $p$. $R[x]$ is the ring of polynomials with coefficients in $R$, $F(x)$ is the field of rational functions over a field $F$, and $\operatorname{Frac} R$ is the field of fractions of an integral domain $R$. $\mathbb{Z}[\sqrt{d}]$ is the ring of the numbers $a + b\sqrt{d}$ with $a$ and $b$ integers, and $N(a + b\sqrt{d}) = a^2 - db^2$ is their norm. Modules are written $M$ and $N$, $R^n$ is the free module of rank $n$, and $\operatorname{Hom}_R(M, N)$ is the set of homomorphisms from $M$ to $N$. For a linear operator $T$ on a vector space $V$ over $F$, $V_T$ is $V$ as a module over $F[x]$, as in A2, Chapter 7. A reference such as "A3, Section 8.4" points to a section of A3.

## The four parts

Part I, Chapters 1 to 3, gives the language: rings and their examples, ideals and homomorphisms, quotient rings with the isomorphism theorems, prime and maximal ideals, integral domains and fields of fractions. Part II, Chapters 4 to 7, is about factorization. It compares Euclidean domains, principal ideal domains and unique factorization domains, proves Gauss's lemma, gives tests for irreducible polynomials, and proves the Chinese remainder theorem for rings. Part III, Chapters 8 to 10, gives modules and their homomorphisms, proves the structure theorem over a principal ideal domain with the Smith normal form, and recovers the canonical forms of A2 from it. Part IV, Chapter 11, gives the chain conditions and Hilbert's basis theorem, the start of commutative algebra.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1 to 5, Sections 6.1 to 6.3, Chapter 7, and Chapters 8 and 9.
- The path to A5 Galois Theory: Chapters 1 to 6.
- The path to A6 Modules: Chapters 1, 2, 4, 8, 9 and 11.
- The linear algebra path: Chapters 1, 2, 4, 8, 9 and 10.
- The number theory path: Chapters 1 to 4, Chapter 7 and Section 11.6.
- The computation path: Sections 2.6, 4.3, 6.4 to 6.6, 7.5, 9.3 and 11.4, with the Go programs.
