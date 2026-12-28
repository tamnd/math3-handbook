---
title: How to use this book
---

Here are three systems with infinitely many equations, one for each $j = 0, 1, 2, \ldots$. The numbers $y_j$ are given, and we look for numbers $x_0, x_1, x_2, \ldots$ whose squares have a finite sum. The squares of the $y_j$ have a finite sum too.

$$
x_{j+1} - 2 x_j = y_j, \qquad 2 x_{j+1} - x_j = y_j, \qquad 2 x_{j-1} - x_j = y_j \ \text{ with } x_{-1} = 0 .
$$

They look alike, and they behave in three ways. The first system has exactly one solution for each right side. The second has a solution for each right side too, but never only one, since you can add any multiple of $1, \frac12, \frac14, \ldots$ to it. The third has at most one solution, and it has none unless $y_0 + \frac{y_1}{2} + \frac{y_2}{4} + \cdots = 0$. So the number of free constants minus the number of conditions is $0$ for the first system, $1$ for the second and $-1$ for the third.

There is a way to see these three numbers without solving anything. Let $z$ go once around the unit circle, and draw the curves $z^{-1} - 2$, $2 z^{-1} - 1$ and $2z - 1$. The first curve does not go around the point 0. The second goes around it once in the negative direction, and the third once in the positive direction. The number of the system is minus the number of turns.

This is a case of the theorem of Gohberg and Krein, and it is the milestone of the book. It says that an analytic question, how many solutions there are, has an answer that you can read from a picture. The systems above are the discrete form of an integral equation on a half-line. An integral equation has the unknown function under an integral sign, as in $u(x) - \int k(x, y) u(y) \, dy = g(x)$. The book starts with equations whose count is always 0, as for a square matrix. Then it asks what happens if the kernel $k$ has a singularity, or if the interval has no end. @fig:n24-chapter-graph shows the way.

::: figure fig:n24-chapter-graph {fig=n24-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. Part V stands to the left of Part IV, so that the arrows stay short. The shaded Chapters 8, 10 and 11 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, the milestone needs one section of Chapter 8 and three of Chapter 10.
:::

## Why read it

A differential equation in a region asks for a function at each point of the region. Written as an integral equation, it often asks only for a density on the boundary. In Chapter 5 a harmonic function in an ellipse is found from 64 numbers on its edge, with an error of $2 \cdot 10^{-11}$ at a point inside. This is why engineers solve problems on wings, antennas and cracks with integral equations.

The other reason is the theory itself. Fredholm's paper of 1903 showed that an integral equation behaves like a linear system of finite size, and functional analysis began with it. The equations that do not behave so gave the index, an early example of a number that analysis and topology both compute.

When you finish the book, you can:

- turn a differential equation with initial or boundary values into an integral equation, and say if it is of the first or of the second kind;
- write the resolvent kernel of a Volterra equation, and decide from a Laplace transform if its solution stays bounded;
- compute a Fredholm determinant, and read eigenvalues from its zeros;
- say how fast the singular values of a kernel fall, and what this means for an equation of the first kind;
- invert Abel's equation, and find a function from its integrals over lines;
- solve the Dirichlet and the Neumann problem in a smooth region with a density on its boundary;
- find the boundary values of a Cauchy integral, and solve a singular integral equation in closed form;
- solve a scalar Riemann-Hilbert problem, and count its solutions from one winding number;
- factor a symbol, and solve an equation on the half-line;
- prove both limit theorems of Szegő on Toeplitz determinants, and the theorem of Gohberg and Krein;
- write a solver for a boundary integral equation, and say how its work grows with the number of points.

## Who this book is for

The book is for students in the first or second year of a graduate program who have finished N7 Functional Analysis and N8 Fourier Analysis. It is also for adults who learn on their own. Engineers who use a boundary element program can follow the path "A solver for the Laplace equation" below to see why it works. Two later volumes build on the book, one on differential equations in the complex domain and one on inverse problems.

You do not need to know anything about integral equations. You need these parts of earlier books.

- From N7: Chapters 2 and 3 on Hilbert spaces and bounded operators, Chapter 5 on uniform bounds and bounded inverses, and Chapter 8 on the spectrum. Sections 9.2 to 9.8 are on compact operators and the index. Sections 10.2 to 10.7 are on the spectral theorem and singular values, and Sections 11.2 to 11.4 on Banach algebras.
- From N8: Sections 1.3 to 1.7, 2.4 to 2.6, 3.2 and 3.3 on Fourier series, and Sections 5.2, 5.3 and 5.6 on the Fourier transform. Also Sections 6.3 and 6.6 on Plancherel's theorem and the Hilbert transform.
- From N5: Sections 3.6 and 3.7 on winding numbers, Chapter 4 on Cauchy's formula, and Chapters 5 to 7 on residues and the argument principle. Sections 8.2 to 8.4 are on harmonic functions. Sections 11.5 to 11.7 on entire functions are needed in Chapters 2 and 10, and Section 12.5 on the gamma and beta functions in Chapters 1 and 4.
- From N2: Section 3.4 on curvature, Sections 8.3 and 8.5 on inverse and implicit functions, Section 12.6 on the angle and the winding number, and Chapter 13 on Green's theorem.
- From N3: Chapter 8 on contractions, where the first integral equation is solved. Also Chapter 10 on the Arzelà-Ascoli theorem and Chapter 14 on approximation by polynomials. Lebesgue's integral is used on almost every page, as N7 uses it.
- From A2: Section 9.1 on the triangular form of a matrix.
- From N1: Sections 13.5 and 13.6 on the trapezoid rule and Simpson's rule, with the expansion of the error. Only Chapter 12 needs them.

Take the test @sec:n24-are-you-ready first. It takes about 75 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and one equation, or one matrix, with numbers. The chapter explains the numbers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make. The last section has the word "Link" in its heading.
5. Algorithms. Each chapter has programs in the language Go. Examples are a solver for the Dirichlet problem, a program for Fredholm determinants, and a fast multipole method. The programs are in the folder `examples/N24` of the source of the book, with tests that check the numbers of the text.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has compact operators, the alternative of Fredholm, and Fredholm operators with their index. We found no layer potential in it, no singular integral operator on a curve and no Toeplitz operator. So most theorems of this book still wait for a proof in Mathlib. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution at the end of its chapter.

Some theorems are stated without proof, because their proofs need tools that this book does not have. Two of them are the theorem of Lidskii on traces, and the theorem of Deift, Its and Krasovsky on symbols with zeros and jumps. The text marks each of them with the word "stated" and names its source. No result with a full proof rests on such a theorem.

When the text says that a question is open, it gives a date. The Link section shows where the chapter meets another volume, and no later section uses it.

## How to read

Work with a pencil, and do not believe a formula before you have seen one number from it. Ask three questions at each equation.

1. Where does the kernel have a singularity, and how strong is it? If it is weaker than the dimension, the operator is compact, and Chapter 2 applies. If it is like $\frac{1}{x - y}$ on a line, the operator is not compact, and Chapters 6 to 8 apply.
2. In which space is the solution? The equation for a thin wing in Section 7.1 has infinitely many solutions, and only one of them is finite at the rear edge.
3. Is the equation of the first kind or of the second? In the first kind the unknown function stands only under the integral. Then small errors in the data can become large errors in the solution.

Some objects come back in many chapters. Test each new theorem on them.

- The kernel $\min(x, y)$ on $[0, 1]$. It is the inverse of a differential operator, so its eigenvalues are known.
- Abel's kernel $\frac{1}{\sqrt{t - s}}$. It occurs with a slide, with a radial function in the plane, and with an equation that has a memory.
- An ellipse with the half axes 2 and 1. All potentials on it can be computed, and the programs of Chapters 5 and 12 use it.
- The unit circle, where the singular operator $S$ only changes the sign of half of the Fourier coefficients.
- The kernel $\lambda e^{-|x - y|}$ on a half-line, for which each step of Chapter 9 can be done by hand.
- The symbol $\frac52 - z - \frac1z$ and its matrices with three diagonals.

## Notation

The scalar field is $\mathbb{C}$ if the text does not say "real". An equation of the second kind is $u - \lambda K u = g$, with the unknown function $u$, the given function $g$ and the operator $(Ku)(x) = \int k(x, y) u(y) \, dy$. An equation of the first kind is $K u = f$. A characteristic value is a number $\lambda$ for which $u = \lambda K u$ has a solution $u \ne 0$. So it is the reciprocal of an eigenvalue, and the letter $\mu$ is for eigenvalues.

Some words and signs have a fixed meaning.

- A closed curve $\Gamma$ of Chapters 5 to 8 is a Jordan curve with a parametrization of class $C^2$ whose derivative is never 0. A section says so when it needs more, and Section 5.9 says when there are corners.
- A function $\varphi$ on $\Gamma$ is Hölder of order $\alpha$ if $|\varphi(t) - \varphi(\tau)| \le c\,|t - \tau|^\alpha$, with $0 < \alpha < 1$. For $\alpha = 1$ the word is Lipschitz.
- A theorem marked "stated" has a source and no proof.
- The function $\log$ is the natural logarithm, which N2 and N5 also write as $\ln$.

Signs cause more errors in this subject than ideas. The rules of the book are these.

- A closed curve has the region on its left, and the normal $n$ points out of the region.
- $\Phi^+$ is the limit of a function $\Phi$ from the left side of the curve, so from inside, and $\Phi^-$ is the limit from the right.
- In Chapter 5 the letter $\Phi$ is the function $\frac{1}{2\pi} \log \frac{1}{|x|}$, and in Chapters 6 to 8 it is a function that is holomorphic off $\Gamma$.
- $S_0$ is the operator of the single layer potential, and $S$ without an index is the singular operator with the kernel $\frac{1}{\pi i (\tau - t)}$.
- The index of an operator $A$ is $\dim \ker A - \dim \operatorname{coker} A$. The letter $\kappa$ is a winding number, and in Chapter 5 $\kappa(t)$ is a curvature.
- The Fourier transform of N8 has $e^{-2\pi i x \xi}$. Chapter 9 uses $e^{i \omega x}$, as books on this subject do, and @rem:whop-transform says how to go from one to the other.

The words "Hankel operator" and "Hankel matrix" are always written in full, since Hankel's name also belongs to a transform and to a function. A reference such as "N7, Section 9.5" points to a section of N7.

## The five parts

Part I, Chapters 1 to 3, is on equations whose kernel can be integrated. In Chapter 1 the integral goes from 0 to $t$, so the present depends only on the past, and there is always exactly one solution. Chapter 2 follows Fredholm's own way, and it finds an entire function whose zeros are the characteristic values. Chapter 3 asks how fast the singular values fall, and why an equation of the first kind is so sensitive to errors.

Part II, Chapters 4 and 5, has two old problems. Abel asked in 1823 for the shape of a slide from the time of descent, and his method also finds a function from its integrals over lines. Chapter 5 solves the Dirichlet and the Neumann problem with densities on the boundary.

Part III, Chapters 6 to 8, has kernels with a singularity like $\frac{1}{\tau - t}$. Chapter 6 finds the limits of a Cauchy integral at its curve. Chapter 7 solves equations with the singular operator $S$, and there the number of solutions and the number of conditions can differ. Chapter 8 computes the difference from a winding number.

Part IV, Chapters 9 to 11, has convolutions on a half-line and their matrices. Chapter 9 solves them with a factorization. Chapter 10 is on the matrices of Toeplitz and their determinants, with both limit theorems of Szegő. Chapter 11 proves the theorem of Gohberg and Krein, and it finds the earlier counts again as cases of it.

Part V is Chapter 12. It makes programs from the theory, and it proves how fast their errors fall. Its fast multipole method adds the potentials of $N$ charges at all their places in a time that grows like $N$, and not like $N^2$.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:n24-chapter-graph checks this section by section. Some sections also name a result from outside the path to compare. The first section of each chapter is its opening question, and it is short, so read it as well.

- The milestone: Sections 8.2, 10.2 to 10.4 and 11.2 to 11.4.
- Equations with a memory: Sections 1.2 to 1.9.
- Determinants of kernels: Sections 2.2, 2.4 to 2.9 and 12.2 to 12.4.
- Equations of the first kind and inverse problems: Sections 1.2 to 1.4, 1.6, 3.2 to 3.8 and 4.2 to 4.9.
- A solver for the Laplace equation: Sections 2.2 to 2.4, 5.2 to 5.9, 6.2 to 6.6, 7.2, 7.5, 7.6 and 12.2 to 12.9.
- Jump problems in the plane: Sections 2.3, 6.2 to 6.8, 7.2 to 7.5, 7.7 and 8.2 to 8.9. This is the path to the planned volume Differential and Difference Equations in the Complex Domain.
- Equations on the half-line: Sections 1.2, 1.3, 1.7, 1.8, 8.2 and 9.2 to 9.8.
- Toeplitz determinants: Sections 2.2, 2.4, 2.5, 2.8, 2.9 and 10.2 to 10.9.
- The index: Sections 1.2, 1.3, 1.7, 1.8, 2.2, 2.4, 2.5, 2.8, 2.9, 6.2 to 6.6, 8.2 to 8.4 and 8.8. Then read Sections 9.2, 10.2 to 10.4 and 11.2 to 11.9.
- A course of one semester: Sections 1.2 to 1.4, 2.2 to 2.5, 3.2 to 3.5, 3.7, 5.2 to 5.6 and 6.2 to 6.6. Then read Sections 7.2 to 7.4, 8.2 to 8.5, 10.2 to 10.5, 11.2 to 11.5 and 11.7. The course ends with Sections 12.2, 12.3 and 12.5.
