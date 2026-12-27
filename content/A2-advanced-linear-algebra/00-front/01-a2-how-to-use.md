---
title: How to use this book
---

Two square matrices of size 10 are given. Is there a change of basis that turns one into the other? A1 answered this question for matrices with a basis of eigenvectors. A matrix with random entries has such a basis, but many matrices that come from differential equations, from recurrences and from graphs do not. This book gives the full answer. Over the complex numbers, two matrices are similar exactly when they have the same Jordan form. Over any field, they are similar exactly when they have the same rational canonical form. On the way it gives the language in which most of later mathematics speaks about linear maps: quotients, duals, invariant subspaces, forms and tensors. @fig:a2-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:a2-chapter-graph {fig=a2-front-chapter-graph width=0.95}
The fourteen chapters of this book in five parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. All parts start from Part I. Part III uses the polynomials of operators of Part II, and Part V uses the Jordan form of Part II and the spectral theorem and the forms of Part III. Part IV needs only Part I.
:::

## Why read it

A1 worked with lists of real numbers and with matrices. Its spaces were inside $\mathbb{R}^n$, and its proofs often used a basis. This book works with vector spaces over any field, and with the maps between them, and it uses a basis only when a basis helps. The fields include the finite fields of coding theory and cryptography, the rational numbers of exact computation, and the complex numbers of quantum mechanics and signal processing.

When you finish the book, you can:

- work with quotient spaces and dual spaces without a choice of basis;
- split a space under one operator into invariant subspaces, and find the minimal polynomial, the Jordan form and the rational canonical form of a matrix;
- decide if two matrices are similar, over any field;
- use complex inner product spaces, adjoints, unitary and normal operators, and the spectral theorem in its full form;
- classify the bilinear and quadratic forms over the real numbers with Sylvester's law of inertia;
- compute with tensor products and exterior powers, and read the determinant as the action of a map on the top exterior power;
- bound eigenvalues and errors with norms, Gershgorin discs and min-max, and prove the Perron-Frobenius theorem;
- name the main algorithms of numerical linear algebra, with their cost and their stability.

## Who this book is for

The book is for students in the second half of the first year of university who have finished A1 Linear Algebra. It is also for adults who learn on their own and want the linear algebra that the rest of mathematics uses. It is the last book of the first year. A4 Rings, A6 Modules, C1 Numerical Analysis, N4 Ordinary Differential Equations and N7 Functional Analysis start from it, and @sec:a2-where-next tells what each later book uses.

You need all of A1, and the proofs of F1 Proofs: induction, sets and functions, equivalence relations, and countable sets. Chapter 13 also uses the sequences and series of N1 Calculus. Take the test @sec:a2-are-you-ready first. It takes about 40 minutes. Each answer names the section of A1 or F1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/A2` of the source of the book, with tests that check them.
6. Boxes with the name "In Lean". Most theorems of the book are also proved in Lean, a computer program that checks every step of a proof. The box gives the name of the theorem in Lean and its statement as Lean reads it. You can skip these boxes. F1 teaches how to read them, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Test each definition on small examples. The smallest field has two elements, and the plane over the field with three elements has only nine points, so you can draw all of it. A matrix of size 2 or 3 shows most of the ideas of a matrix of size 100.

A computer with a computer algebra program, or with the Go programs of the book, is useful to check computations. Do the small ones by hand first.

## Notation

In A1, vectors were bold: $\mathbf{v}$. In this book they are plain: $v$. The letter $F$ is a field, $V$ and $W$ are vector spaces over $F$, and $T$ is a linear map, called an operator when it maps $V$ into $V$. A reference such as "A1, Theorem 6.2" points to a numbered statement in A1. From Chapter 8 on, a complex inner product $\langle u, v \rangle$ is linear in $v$ and conjugate linear in $u$. Physics and Lean use this order. Some books use the other order, and Chapter 8 shows how to translate.

## The five parts

Part I, Chapters 1 to 4, gives the language: vector spaces over any field, quotient spaces, dual spaces, and the subspaces that an operator maps into themselves. Part II, Chapters 5 to 7, studies one operator. It brings in the minimal polynomial, proves the Cayley-Hamilton theorem, and finds the Jordan form and the rational canonical form. Part III, Chapters 8 to 10, adds lengths and angles: complex inner products, the spectral theorem for normal operators, and the classification of bilinear and quadratic forms. Part IV, Chapters 11 and 12, builds tensor products and exterior powers. Part V, Chapters 13 and 14, turns to analysis and computation.

## Reading paths

You can read the book in order. The three paths below are shorter, and each one leads to a group of later books.

- The algebra path: Chapters 1 to 7, then Chapters 10 to 12. It leads to A3 Groups, A4 Rings and A6 Modules.
- The analysis path: Chapters 1 to 6, 8, 9 and 13. It leads to N4 Ordinary Differential Equations and N7 Functional Analysis.
- The computation path: Chapters 1 to 6, 8, 9, 13 and 14. It leads to C1 Numerical Analysis, C3 Numerical Linear Algebra and C4 Optimization.
