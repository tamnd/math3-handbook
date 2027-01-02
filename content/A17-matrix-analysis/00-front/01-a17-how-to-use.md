---
title: How to use this book
---

Two springs hold a small ball in a plane. If only the first spring is there, the stiffness of the ball in the two best directions is 3 and 1. If only the second is there, the two numbers are 2 and 1. Both springs act together. What are the two numbers now?

The answer depends on one thing that we did not say: the angle between the springs. In the language of matrices, $A$ is a real symmetric matrix with the eigenvalues 3 and 1, and $B$ is one with the eigenvalues 2 and 1. We want the eigenvalues of $A + B$. If the axes of the two matrices agree, the answer is 5 and 2. If one matrix is turned by a right angle, the answer is 4 and 3. For each angle between, the two numbers have the sum 7, and the larger one lies between 4 and 5.

So we know the full answer for matrices with two rows. One equality and one double inequality say which pairs are possible. What is the answer for matrices with three rows, or with a hundred? Hermann Weyl asked this question in 1912 and found some of the inequalities. In 1962 Alfred Horn wrote down a list for each size, and he conjectured that his list is complete. The proof was found at the end of the twentieth century. It is the milestone of this book, and Chapters 10 and 11 have it in full.

The way to it goes through much of the theory of matrices. @fig:a17-chapter-graph shows the thirteen chapters.

::: figure fig:a17-chapter-graph {fig=a17-front-chapter-graph width=0.95}
The thirteen chapters of this book, with short titles, in frames for the five parts. The shaded Chapters 10 and 11 have the milestone. An arrow from one chapter to another says that the second chapter uses the first. An arrow is drawn only if no other path of arrows joins the same two chapters. A chapter without an incoming arrow needs only earlier books.
:::

## Why read it

A matrix is often not known exactly. Its entries come from a measurement, from a sum of many small effects, or from a choice that is not made yet. The question is then what can still be said about its eigenvalues. This book collects the answers.

Here are three examples. The first is a table of data with an error in each entry. Chapter 6 says how far the eigenvalues and the eigenvectors can move, and Chapter 5 finds the best approximation of the table by a simple one. The second example is a surprise. If $A$ and $B$ are positive definite and $B - A$ is too, then $\sqrt{B} - \sqrt{A}$ is also positive definite, but $B^2 - A^2$ can fail to be. Chapter 8 finds all functions that behave like the square root. The third example is a network in which each edge may have the sign $+$ or $-$. Among all choices of the signs, one makes all eigenvalues small. Chapter 12 proves that it exists, and the proof does not show the choice. It computes the average of polynomials.

When you finish the book, you can:

- decide if two matrices of size 2 are the same up to a change of the orthonormal basis, and draw a numerical range;
- bound the eigenvalues of a sum and of a part of a matrix, and say when the bound is sharp;
- find a matrix with a given diagonal and given eigenvalues, or show that there is none;
- prove an inequality for all unitarily invariant norms at once;
- say how far eigenvalues and eigenvectors can move under a small change of the matrix;
- work with Schur complements and with the order on the Hermitian matrices, and test if a linear map is completely positive;
- recognize a matrix monotone function, and write it as an integral of simple fractions;
- factor a totally positive matrix, and count the sign changes of its eigenvectors;
- write Horn's inequalities for small sizes, prove that they are necessary, and explain why they are sufficient;
- compute a Littlewood-Richardson coefficient with tableaux and with hives;
- use the average of real-rooted polynomials to prove that a good choice exists;
- prove the theorem of Marcus, Spielman and Srivastava, and explain what it says about a famous problem of Kadison and Singer.

## Who this book is for

The book is for students in the first year of a graduate program who have finished A2 Advanced Linear Algebra and N3 Real Analysis. Adults who study at home can use it too, since every exercise has a solution or a hint.

You need these parts of earlier books.

- From A2: Chapter 9 on the spectral theorem, the polar decomposition and singular values, and Chapter 13 on norms of matrices, Gershgorin's discs and the first inequalities for eigenvalues. Chapter 1 also uses unitary matrices and the Gram-Schmidt process from Chapter 8, and one result on commuting matrices from Chapter 4. Chapter 12 on exterior powers is needed for Chapters 5, 9 and 10, and Kronecker products from Chapter 11 for Chapters 6 to 8.
- From N3: compact sets in normed spaces, the derivative of a map between normed spaces, and the inverse function theorem. Chapter 8 also needs the Stieltjes integral and the space of square summable sequences.
- From N1: derivatives, integrals and power series. Chapter 8 also needs the theorem of Weierstrass on approximation by polynomials.
- From A1: elimination, determinants, eigenvalues and orthogonal projections.

You do not need complex analysis, measure theory, algebraic geometry or the theory of graphs. Where such a subject usually enters, the book has a proof by matrices, or it proves the small part that it needs. Take the test @sec:a17-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. One small case with numbers: a matrix with two or three rows. The case comes back when the theorem that explains it is there.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A small example comes first, and then the theorems with full proofs. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. The chapters have programs in the language Go. They draw numerical ranges, build a matrix with given eigenvalues and diagonal, and list Horn's inequalities. They are in the folder `examples/A17` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Each chapter has at most one exercise in Lean, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, and most of them guide you through a proof. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. The text marks each of them and says where to find its proof, and no proof of this book uses them.

A result that exists only as a preprint is called a claim here. The text gives its date and a link, and it says that no referee has checked it. No theorem of this book is such a claim, and no proof uses one.

## How to read

Take a pencil, and compute the case with two rows before you read a proof. For a Hermitian matrix with two rows, the trace and the determinant give the eigenvalues, and most theorems of the book can be seen there.

Three habits help.

First, ask when an inequality is an equality. A bound that is never reached can often be made better. The text gives the case of equality, or an example that reaches the bound.

Second, watch the order. The eigenvalues of a Hermitian matrix stand in decreasing order, and the $k$-th eigenvalue of a sum has no simple formula in the $k$-th eigenvalues of its parts. Many false proofs come from two lists in different orders.

Third, test a statement about matrices first on numbers, then on diagonal matrices, and then on two matrices that do not commute. A statement that is true in the first two cases often fails in the third. The square in the example above is of this kind.

Four families of matrices come back in many chapters. Test each new theorem on them.

- Diagonal matrices, where a theorem becomes a statement about lists of numbers.
- Projections of rank 1, which have one eigenvalue 1 and all others 0.
- The nilpotent Jordan blocks, which are far from normal.
- Permutation matrices, and the matrix in which all entries are equal.

## Notation

Matrices are complex, unless the text says "real". $M_n$ is the set of the matrices with $n$ rows and $n$ columns, and $H_n$ is the real vector space of the Hermitian ones. $A^*$ is the adjoint of $A$. The inner product is $\langle x, y \rangle = x^* y$, as in A2, so it is conjugate linear in the first place.

The eigenvalues of a Hermitian matrix are $\lambda_1(A) \ge \lambda_2(A) \ge \cdots \ge \lambda_n(A)$, each one repeated by its multiplicity, and $\lambda(A)$ is the vector of these numbers. In the same way $\sigma_1(A) \ge \sigma_2(A) \ge \cdots$ are the singular values. $\lVert A \rVert$ is the operator norm, which is the largest singular value, and $\lVert A \rVert_F$ is the Frobenius norm.

Two signs look alike. For two Hermitian matrices, $A \preceq B$ says that $B - A$ is positive semidefinite. For two vectors, $x \prec y$ says that $x$ is majorized by $y$, and Chapter 3 defines this. The book never writes $A \le B$ for matrices. $A \circ B$ is the product entry by entry, which is called the Schur product.

A reference such as "A2, Section 9.4" points to a section of A2.

## The five parts

Part I, Chapters 1 and 2, sees eigenvalues as extreme values. Chapter 1 asks when two matrices are the same up to a unitary change of the basis, and it studies the set of the numbers $x^* A x$. Chapter 2 writes each eigenvalue as a maximum of minima, and it gets the inequalities of Weyl from this.

Part II, Chapters 3 to 6, has the language in which such inequalities are short. Chapter 3 says when one list of numbers is more spread out than another. Chapter 4 finds the possible diagonals of a Hermitian matrix with given eigenvalues. Chapter 5 compares matrices in all invariant norms at once, and Chapter 6 measures the effect of an error.

Part III, Chapters 7 to 9, is about positivity. Chapter 7 works with positive semidefinite matrices and with the maps that preserve them. Chapter 8 proves Loewner's theorem on the functions that respect the order on Hermitian matrices. Chapter 9 is about matrices in which each minor is positive.

Part IV, Chapters 10 and 11, has the milestone. Chapter 10 proves that certain inequalities decide which eigenvalues are possible for a sum. Chapter 11 proves that Horn's list gives the same inequalities, and it solves a problem on whole numbers with the same tools.

Part V, Chapters 12 and 13, chooses matrices with the help of polynomials. Chapter 12 finds good signs for the edges of a graph. Chapter 13 cuts a set of vectors into two parts of nearly the same size in each direction, and this solves the problem of Kadison and Singer.

## Reading paths

You can read the book in order. The paths below are shorter. Some examples, remarks and exercises point to a section outside the path. You can skip them.

- The shortest path to the milestone: Sections 2.1 to 2.4, Chapter 10, and Sections 11.1 to 11.4.
- The saturation theorem: the path to the milestone, and then Sections 11.5 to 11.7.
- Norms and the effect of errors: Chapters 2 to 6.
- Order and convexity: Sections 1.8, 2.1 to 2.4 and 2.7, and then Chapters 7 and 8.
- Total positivity: Section 5.7 up to the end of its first proposition, and then Chapter 9.
- Polynomials and graphs: Sections 2.1 to 2.5, and then Chapters 12 and 13.
- A course of one semester: Sections 2.1 to 2.4, 2.7, 3.1 to 3.5, 3.7, 4.1 to 4.3, 4.6 and 5.1 to 5.5. Then come Sections 6.1 to 6.4, 6.6, 6.7 and 7.1 to 7.5. The course has three possible ends: Chapter 10 with Sections 11.1 to 11.4, or Sections 1.8 and 7.7 with Chapter 8, or Section 2.5 with Chapters 12 and 13.
