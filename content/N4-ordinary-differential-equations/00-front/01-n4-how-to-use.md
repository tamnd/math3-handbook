---
title: How to use this book
---

A pendulum swings, a population grows until food runs out, a current flows in a circuit, two species of fish compete in a lake. Each of these is described by a differential equation: a rule that gives the rate of change of a state from the state itself. N1 Calculus solved the first examples by formulas, and N3 Real Analysis proved that the solution of an initial value problem exists and is unique. Most equations have no solution in closed form. This book shows what you can still say about them. You can prove that a solution exists for all time or that it blows up. You can compute it to a known accuracy or expand it in a series. You can decide whether an equilibrium is stable, and prove that a closed orbit exists without a formula for it. @fig:n4-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:n4-chapter-graph {fig=n4-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. An arrow that follows from a chain of two arrows is not drawn. So Part IV also uses Part I. Parts II and III do not use each other.
:::

## Why read it

Differential equations are the language of the natural sciences and of engineering. Newton's laws, the equations of a circuit, the models of epidemics and of chemical reactions, and the equations of a robot arm are all systems of ordinary differential equations. The same equations appear inside pure mathematics. Geodesics on a surface, the flows of vector fields in topology, and the special functions of number theory and physics are solutions of such systems.

The book takes two views of an equation. The first view is the view of N1: find the solution, by a formula, a series or a program. The second view looks at all the solutions together, as the orbits of a flow, and asks questions about their shape. Where do the solutions go as time increases? Which states attract the states near them? Does a solution return to where it started? The second view goes back to Poincaré, and the milestone of the book, the Poincaré-Bendixson theorem, is its first major result. It says when a solution in the plane must approach a closed orbit.

When you finish the book, you can:

- solve the standard equations of first order, and read the behaviour of an autonomous equation from its phase line;
- solve every linear system with constant coefficients by the matrix exponential, and classify the linear systems in the plane by trace and determinant;
- prove that a maximal solution exists, decide whether it exists for all time, and use the flow of an autonomous system;
- bound the difference of two solutions with Grönwall's inequality, differentiate a solution with respect to its initial value, and judge the error of a Runge-Kutta computation;
- work with fundamental matrices and the Wronskian, and decide the stability of a linear system with periodic coefficients by Floquet theory;
- find series solutions at ordinary points and regular singular points, with Legendre's and Bessel's equations as the main examples;
- solve boundary value problems with Green's functions, and expand a function in the eigenfunctions of a Sturm-Liouville problem;
- decide the stability of an equilibrium by linearization and by a Lyapunov function;
- draw and read phase portraits in the plane, prove that a periodic orbit exists or does not exist, and apply the Poincaré-Bendixson theorem.

## Who this book is for

The book is for students in the second year of university who have finished N2 Multivariable Calculus, N3 Real Analysis and A2 Advanced Linear Algebra. It is also for adults who learn on their own and want the theory of differential equations with full proofs. Scientists and engineers who use differential equations can read a shorter path through the book (see "Reading paths" below). N9 Partial Differential Equations, N10 Dynamical Systems and N23 Special Functions, Asymptotics and Approximation start from this book.

You need the equations of N1, Chapter 17: separable and linear equations, direction fields, the Picard-Lindelöf theorem on a short interval, and Euler's method. You need the matrix exponential and the Jordan form of A1, Chapter 9 and A2, Chapter 6, the derivative and the line integrals of N2, and the contraction mapping principle and compactness of N3. Take the test @sec:n4-are-you-ready first. It takes about 45 minutes. Each answer names the section of N1, N2, N3, A1 or A2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Most chapters give an algorithm with a program in the language Go. Examples are a Runge-Kutta solver, the exponential of a matrix, a series solution, a boundary value solver and a Poincaré map. The programs are in the folder `examples/N4` of the source of the book, with tests that check them. Most figures of phase portraits and of solutions are drawn from the output of such a program.
6. Boxes with the name "In Lean". Some theorems of the book are also proved in Lean, a computer program that checks every step of a proof. The box gives the name of the theorem in Lean and its statement as Lean reads it. You can skip these boxes. F1 teaches how to read them, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Draw the picture first. Before you solve an equation, sketch its direction field or its phase portrait by hand. Find the equilibria, the curves where one component of the field is zero, and the direction of the field between them. Then check the sketch with a program. Most of the theorems of Parts III and IV turn a picture of this kind into a proof.

Read each proof with a pencil. The proofs of existence in Part I use the contraction mapping principle and Grönwall's inequality again and again. The proofs in Part II use the linear algebra of A1 and A2. The proofs in Part IV use the Jordan curve theorem of N2. After you read a proof, close the book and write it again in your own words.

Do not trust a computed solution without a reason. A program gives numbers for every equation, also for an equation whose solution blows up or is not unique. Chapter 4 shows how to bound the error of a computation and when no bound is possible.

## Notation

A dot or a prime is a derivative with respect to time: $\dot x = x' = dx/dt$. A system of equations is $x' = f(t, x)$, with $x$ in $\mathbb{R}^n$, and an autonomous system is $x' = f(x)$. The flow of an autonomous system is $\varphi_t(x)$ or $\varphi(t, x)$: the value at time $t$ of the solution that starts at $x$. The exponential of a square matrix $A$ is $e^{A}$, and $e^{tA}$ is the flow of $x' = Ax$. For a linear system $x' = A(t)x$, a fundamental matrix is $\Phi(t)$ and the principal matrix is $\Phi(t, s)$. The Wronskian is $W$, a Green's function is $G(t, s)$, and $\dot V$ is the derivative of a function $V$ along the solutions of a system. The $\omega$-limit set of a point $x$ is $\omega(x)$. A reference such as "N3, Theorem 8.4" points to a numbered statement in N3.

## The four parts

Part I, Chapters 1 to 4, is about solutions. Chapter 1 solves the standard equations of first order and reads autonomous equations from their phase lines. Chapter 2 solves every linear system with constant coefficients by the matrix exponential, and classifies the linear systems in the plane. Chapter 3 proves the existence of maximal solutions and builds the flow. Chapter 4 proves that solutions depend continuously and differentiably on their data, and uses the same estimates to bound the error of numerical methods. Part II, Chapters 5 to 8, is about linear equations with variable coefficients. Its topics are fundamental matrices and Floquet theory, series solutions and Bessel functions, boundary value problems and Green's functions, and the Sturm-Liouville theory of eigenvalues and oscillation. Part III, Chapters 9 and 10, is about the stability of equilibria, by linearization and by Lyapunov functions. Part IV, Chapters 11 and 12, is about the plane: phase portraits, first integrals, the index of a curve, limit cycles, and the Poincaré-Bendixson theorem, the milestone of the book.

## Reading paths

You can read the book in order. Chapters 1 to 4 are the core, and every path starts with them, apart from the path for scientists and engineers. The paths below add chapters for the book that you read next.

- To N9 Partial Differential Equations: the core, then Chapters 5 to 8.
- To N10 Dynamical Systems: the core, then Chapters 5 and 9 to 12.
- To N23 Special Functions, Asymptotics and Approximation: the core, then Chapters 5, 6 and 8.
- For scientists and engineers: Chapters 1, 2, 4, 7, 9 and 11.
- A course of one semester: Chapters 1 to 5 and 9 to 11.
