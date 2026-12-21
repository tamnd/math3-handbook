---
title: How to use this book
---

About two thousand years ago, a Chinese book of problems, the *Nine Chapters on the Mathematical Art*, asked how much grain one bundle of each of three crops yields. It gave three harvests, which make three linear equations in three unknowns, and it solved them on a counting board. The answer is $9\frac14$, $4\frac14$ and $2\frac34$ measures, and the method of the counting board is the elimination that we still use. On a computer the same method solves a system with 1000 unknowns in about 670 million operations, and a system with twice as many unknowns costs about eight times as much. Seven bits can carry four bits of a message in such a way that the receiver finds and corrects any one wrong bit. The code words are the solutions of three equations in seven unknowns over the field with the two elements 0 and 1. Suppose that each year 10% of the people of a city move to its suburbs and 20% of the people of the suburbs move to the city. Then the shares of the city and the suburbs approach $\frac23$ and $\frac13$, from every start. A grey picture of 128 by 128 pixels is a matrix of 16384 numbers. Its best approximation of rank 20 stores 5140 numbers, and its error, measured by the largest stretch of a matrix, is $0.013$ times that of the picture. A famous table lists four measurements of each of 150 iris flowers. One direction in the space of the four measurements explains 92.5% of the spread of the table. This book explains each of these facts. It solves linear systems and studies the spaces and the maps that they lead to. Then it finds the directions that a matrix does not turn, the best answer to a system with no solution, and the main directions of a table of data. Its milestone is the singular value decomposition (@thm:svd). Every real matrix $A$ of size $m \times n$ is a product $A = U\Sigma V^{\mathsf T}$, where $U$ and $V$ are orthogonal matrices. The matrix $\Sigma$ is zero except for the numbers $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ on its diagonal, where $r$ is the rank of $A$. So every matrix turns the space, stretches it along perpendicular axes, and turns it again, where a turn may include a reflection. The first $k$ terms of the decomposition give the nearest matrix of rank $k$, by the theorem of Eckart and Young (@thm:eckart-young), and that is why the picture above needs only 5140 numbers. @fig:a1-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:a1-chapter-graph {fig=a1-front-chapter-graph width=0.95}
The fourteen chapters of this book in five parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Each of Parts III, IV and V uses every part before it.
:::

## Why read it

S23 Vectors and Complex Numbers drew vectors in the plane and in space, and measured lengths and angles with the dot product. S14 Linear Functions solved two linear equations in two unknowns, and S24 Precalculus fitted a line to data by eye. This book starts from these skills and takes them to any number of unknowns. A system of 3 equations and a system of 3000 equations are solved by the same steps, and the same few ideas say when a solution exists and how many there are. Then the book turns from systems to maps. A matrix is a map that sends lines to lines. The questions about the map are questions about the matrix: which vectors it sends to zero, which vectors it reaches, how it changes areas, and which directions it does not turn.

Linear algebra is used in more places than any other part of mathematics after calculus. A search engine ranks web pages by an eigenvector. A program for graphics moves a model by a product of matrices. A statistician fits a line by least squares, and an engineer solves the equations of a network of resistors by elimination. A picture, a recording or a table of data is a matrix, and the singular value decomposition finds its main parts. The later books of mathematics use linear algebra all the time, from the calculus of several variables to groups, graphs and differential equations. This book gives the theory with full proofs, so that you know why each method works, and the methods as programs, so that you can use them on large problems.

When you finish the book, you can:

- solve a linear system by row reduction, by hand or with a program, and say from the reduced echelon form whether it has no solution, one solution or infinitely many;
- compute with matrices as maps, with the product as composition, the inverse, the LU factorization and the change of basis;
- prove that a set is a subspace, find a basis and the dimension of the four fundamental subspaces of a matrix, and use the theorem on rank and nullity;
- compute a determinant by elimination and by cofactors, and read it as a signed volume and as the factor by which a map changes volumes;
- find eigenvalues and eigenvectors, decide whether a matrix is diagonalizable, and use the answer for powers of matrices, recurrences, Markov chains and systems of differential equations;
- project onto a subspace, make a basis orthonormal by the Gram-Schmidt process and by Householder reflections, and solve a least squares problem by the normal equations and by the QR factorization;
- state and use the spectral theorem for real symmetric matrices, and test a matrix for positive definiteness;
- compute and read the singular value decomposition, with the pseudoinverse, the condition number and the best approximation of lower rank;
- find the principal components of a table of data, and say how much of its spread each one explains;
- read the Lean statement of a theorem of the book, and check that it says what the text says.

## Who this book is for

The book is for students in the first year of university who have finished school mathematics. It is also for students of science, engineering, economics and computing, and for programmers who use linear algebra in their work and want to know what their programs compute. A student of science or engineering can follow every chapter, skip the longer proofs on a first reading, and use the Go programs and the exercises marked (Compute). Many later books start from this one. A2 Advanced Linear Algebra needs all of it. N2 Multivariable Calculus starts from it and from N1 Calculus, and A3 Groups and F4 Formal Mathematics start from it and from F1 Proofs. D2 Combinatorics and D3 Graph Theory start from it and from D1 Discrete Mathematics. All six of these books are written.

You need S24 Precalculus, and through it the school books before it. The book uses some of them most. From S23 it uses the vectors of the plane and of space, with their sums, lengths, angles and dot products, and the complex numbers with their modulus. From S14 and S15 it uses linear and quadratic equations, and from S16 and S19 the theorem of Pythagoras, the cosine rule and the values of sine and cosine. From S17 it uses functions, their composition and their inverses, and from S20 sums with $\sum$ and induction. Chapter 14 uses the mean and the standard deviation of S22. Take the test @sec:a1-are-you-ready first. It takes about 40 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

The book writes full proofs from the first chapter. Its companion is F1 Proofs, which teaches the language of sets and functions and the common forms of proof. You can read F1 first, or read its chapters beside this book when a chapter of this book needs them. The table shows where this book uses F1.

| F1 Proofs | What this book uses | Chapters of this book |
| --- | --- | --- |
| Chapter 4 | sets, and the notation $\{\, x \mid \dots \,\}$ | 1 and 4 |
| Chapter 5 | functions, their composition and their inverses | 1, 3 and 4 |
| Section 2.5 | proofs that an object is unique | 4 |
| Section 3.4 | proof by contradiction | 5 |
| Chapter 7 | proof by induction | 3, 5, 7, 8, 10 and 12 |

The book does not need calculus, except in two places. Sections 9.4 and 9.5 use the derivatives of $e^{at}$, $\cos t$ and $\sin t$, the product rule, and the fact that a function with derivative zero on an interval is constant. Some examples in Sections 6.1, 10.1, 10.2 and 11.5 take derivatives and integrals of polynomials, and of $\sin$ and $\cos$. N1 Calculus teaches these facts, and the sections say which ones they use.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a concrete example, most often in two or three dimensions, that you can compute by hand. Then it gives definitions, theorems with full proofs, and worked examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each method is written as numbered steps, and most of them also as a program in the language Go. The programs are in the folder `examples/A1` of the source of the book, in the module `github.com/tamnd/math3-handbook/examples`. The packages are `mat`, `rref`, `lu`, `codes`, `graphics`, `det`, `eigen`, `markov`, `graph`, `ode`, `qr`, `lsq`, `chol`, `jacobi`, `svd` and `pca`, in the order in which the chapters first use them. Each package has tests that check the programs against answers that you can find by hand. The programs use only the standard library of Go and other packages of the same module, so you need nothing else to run them.
6. Boxes with the name "In Lean". Most theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. The box gives the name of the theorem in Lean and its statement as Lean reads it. You can skip these boxes. F1, Chapter 12 teaches how to read them.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics and in software, and other books.
9. A summary, with a table of the symbols of the chapter.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and many of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Exercises marked (Compute) ask you to run a program of the chapter, change it, and explain what you see. Exercises marked (Lean) ask you to finish a proof in Lean. The Lean library of the series states them, with the proof left out, and has their solutions. Every exercise has a solution or a hint at the end of its chapter.
11. "Talk about it": questions to discuss with a friend or a group, an idea to explain to someone who has not read the chapter, and a small project to show others.

## How to read

Compute before you read the general statement. Most ideas of the book can be seen in the plane: two lines that meet, two arrows and the parallelogram of their sum, the unit circle and the ellipse that a matrix makes of it. Draw the picture, do the example of the section with a pencil, and only then read the theorem. A matrix of size 2 or 3 shows most of what a matrix of size 1000 does, and you can check it by hand.

Read each proof with a pencil. Before you read a proof, try to find the idea for a few minutes. After you read it, close the book and write the proof again in your own words. Many proofs in this book are short once you see which earlier theorem to use. A few are long, such as the proof that the reduced echelon form is unique and the proof of the spectral theorem. On a first reading you can note what such a theorem says, use it, and come back to its proof later.

Then run the Go program of the section on the example of the book, and on an example of your own. A computer does in a second what would take you a day by hand, but it works with a fixed number of digits. Sections 2.7, 11.6 and 13.4 show how much a computation can lose and why. When a program and your hand computation disagree, find out why: the reason is often the most useful thing you learn that day.

Linear algebra is good to study with others. Explain a proof to a friend, and you find the step that you did not understand. Compare your answers to an exercise, and you find that two different bases of one subspace are both right. The questions of "Talk about it" at the end of each chapter are written for this.

## Notation

Vectors are written in bold type, $\mathbf{v}$, and numbers in plain type, $c$. A vector of $\mathbb{R}^n$ is a column of $n$ real numbers. In the text it is often written as a row, as $(1, 2, 3)$, to save space. $\mathbf{u} \cdot \mathbf{v}$ is the dot product and $\lVert \mathbf{v} \rVert$ the length. From Chapter 10 on, $\langle \mathbf{u}, \mathbf{v} \rangle$ is an inner product, which can be the dot product or another one. A matrix is a capital letter, and $a_{ij}$ is its entry in row $i$ and column $j$. $A^{\mathsf T}$ is the transpose, $A^{-1}$ the inverse, and $I$ the identity matrix. $\mathbb{R}^{m \times n}$ is the space of real matrices with $m$ rows and $n$ columns, $\mathcal{P}_n$ the space of polynomials of degree at most $n$, and $\mathbb{F}_2$ the field with two elements. $C(A)$ and $N(A)$ are the column space and the null space of $A$, $C(A^{\mathsf T})$ and $N(A^{\mathsf T})$ its row space and left null space, and $\operatorname{rank} A$ its rank. $\dim V$ is the dimension of $V$, and $[\mathbf{x}]_{\mathcal{B}}$ the coordinate vector of $\mathbf{x}$ in a basis $\mathcal{B}$. For a linear map $T$, $\ker T$ is the kernel, $\operatorname{im} T$ the image, and $[T]_{\mathcal{C}\mathcal{B}}$ the matrix of $T$ in the basis $\mathcal{B}$ of its domain and the basis $\mathcal{C}$ of its target. $\det A$ is the determinant, $p_A(\lambda) = \det(\lambda I - A)$ the characteristic polynomial, $\operatorname{tr} A$ the trace, and $E_\lambda$ the eigenspace for the eigenvalue $\lambda$. $W^{\perp}$ is the orthogonal complement of a subspace $W$, and $\hat{\mathbf{x}}$ a least squares solution. In the singular value decomposition $\sigma_1 \ge \sigma_2 \ge \dots$ are the singular values. $\lVert A \rVert$ is the spectral norm of a matrix, its largest singular value, $\lVert A \rVert_F$ the Frobenius norm, $\kappa(A)$ the condition number and $A^{+}$ the pseudoinverse. The summary of each chapter lists its symbols, with the section where each one starts.

A reference such as "Section 5.6" points to a section of this book, and "S23, Section 3.3" to a section of S23. Pseudocode counts the rows and columns of a matrix from 1, as the text does. The Go programs count them from 0, as Go does, and the Lean library counts the entries of a vector from 0 as well. A2 Advanced Linear Algebra writes vectors in plain type, as most later books do, and says so at its start.

## The five parts

Part I, Chapters 1 to 3, gives the objects of the book. Chapter 1 treats vectors in the plane, in space and with $n$ entries, with linear combinations, the dot product, lines and planes, and the cross product. Chapter 2 solves linear systems by elimination and row reduction, and reads the set of all solutions from the reduced echelon form. Chapter 3 treats matrices as maps, with the product, the inverse, the transpose and the LU factorization, and counts walks in a graph with powers of a matrix. Part II, Chapters 4 to 6, gives the structure behind the computations. Chapter 4 defines vector spaces and subspaces, over the real numbers and over other fields, with the Hamming code as an example. Chapter 5 proves that every basis of a space has the same number of vectors, and finds bases of the four fundamental subspaces of a matrix. Chapter 6 treats linear maps, the theorem on rank and nullity, the matrix of a map and the change of basis. Part III, Chapters 7 to 9, gives the determinant and the eigenvalues. Chapter 7 builds the determinant from three rules and reads it as a volume. Chapter 8 finds eigenvalues and eigenvectors, and diagonalizes a matrix when it can. Chapter 9 uses them on Markov chains, the ranking of web pages, the Laplacian of a graph and systems of differential equations. Part IV, Chapters 10 and 11, adds lengths and angles. Chapter 10 treats inner products, orthonormal bases, projections and the QR factorization, and Chapter 11 solves systems with no solution in the best way, by least squares. Part V, Chapters 12 to 14, is the summit. Chapter 12 proves the spectral theorem for symmetric matrices and treats quadratic forms and positive definite matrices. Chapter 13 gives the singular value decomposition, the milestone, and Chapter 14 uses it to find the principal components of data.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books. All the books named here are written.

- The core, for every reader: Chapters 1 to 8 and 10.
- A course of one semester: Chapters 1 to 8, 10 and 11.
- The path to A2 Advanced Linear Algebra, and through it to the rest of the algebra books: all fourteen chapters. A3 Groups also starts from this book, and it needs Chapters 2, 3, 7 and 10.
- The path to N2 Multivariable Calculus: Chapters 1 to 8 and 10 to 12, then Sections 13.1 to 13.4 for the norm of a matrix.
- The path to D2 Combinatorics and D3 Graph Theory: Chapters 1 to 5, 7, 8, 10 and 12, with Section 9.3 on the Laplacian of a graph.
- The path to F4 Formal Mathematics: Chapters 1 to 6. Chapter 9 of F4 builds vector spaces, bases and linear maps in Lean.
- The path for data and computation: Chapters 1 to 5, 7, 8 and 10 to 14. It leaves out Chapters 6 and 9, which you can read later. Through A2 and N2, it leads to C1 Numerical Analysis, C3 Numerical Linear Algebra and P2 Statistics.
