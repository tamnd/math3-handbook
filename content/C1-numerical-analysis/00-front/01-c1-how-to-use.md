---
title: How to use this book
---

In a computer, $0.1 + 0.2$ is not $0.3$. The quadratic formula, typed in as it stands, can lose every digit of the small root. Newton's method finds $\sqrt{2}$ to 16 digits in five steps, but the same method on a polynomial with a double root needs about fifty steps for the same digits. The polynomial that passes through 21 equally spaced values of the function $1/(1 + 25x^2)$ is wrong by almost 60 near the ends of the interval. The polynomial through 21 well chosen points is wrong by less than 0.02 anywhere. Elimination with no exchange of rows solves a system of two equations whose answer is close to $(1, 1)$, and it gives $(0, 1)$. A step of explicit Euler that is a little too long makes the computed solution of a decaying equation grow without bound. A two-step method that looks more accurate than any other method of its kind gives a number near $-4 \cdot 10^{20}$ after 40 steps on the equation $y' = y$, where the true value is about 55. This book teaches why each of these things happens, and how to compute so that it does not happen. Its milestone is a pair of theorems of Germund Dahlquist. A linear multistep method converges if and only if it is consistent and zero-stable. A linear multistep method that is stable for every decaying linear problem has order at most 2. @fig:c1-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:c1-chapter-graph {fig=c1-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part II is used by Parts III and IV, and Part III by Part IV.
:::

## Why read it

N1 Calculus ends with a first look at numerical methods: floating point numbers, bisection, fixed points, Newton's method, the trapezoidal and Simpson rules, Richardson extrapolation and Euler's method. A1 and A2 add elimination, the QR factorization, the condition number, the power method and conjugate gradients. This book continues from there. Each method comes with a proof of how fast it converges or how large its error is. It also comes with a run with real numbers that shows the proof at work, and with a program that you can run and change. The book also asks a question that the earlier books leave open: when a computed answer is wrong, is the problem to blame or the method? The words for this are conditioning and stability, and Chapter 1 defines them. Every later chapter uses them.

When you finish the book, you can:

- model floating point arithmetic, bound the rounding error of sums, products and polynomial values, and tell a badly conditioned problem from an unstable algorithm;
- solve one equation, and a system of equations, by bracketing, fixed point iteration, Newton's method and the secant method, and prove the order of each method;
- interpolate with the barycentric formula, bound the error, explain the Runge phenomenon with the Lebesgue constant, and use Chebyshev points and cubic splines;
- prove the equioscillation theorem, compute least squares and minimax approximations, and read the smoothness of a function from the decay of its Chebyshev coefficients;
- interpolate periodic data with sums of sines and cosines, derive the fast Fourier transform, and use it for convolution, for derivatives and for Chebyshev coefficients;
- differentiate and integrate numerically with the right step, prove the errors of the Newton-Cotes and Gaussian rules, and write an adaptive quadrature;
- solve linear systems by elimination with pivoting, explain Wilkinson's theorem on its backward error, and use band and sparse structure;
- solve large sparse systems with Jacobi, Gauss-Seidel, successive over-relaxation and preconditioned conjugate gradients, and predict the rate from the spectrum;
- compute eigenvalues with the power method, inverse iteration, the Rayleigh quotient iteration, the QR algorithm and Sturm sequences, and say how well an eigenvalue is determined;
- solve initial value problems with Runge-Kutta and multistep methods with a control of the step size, prove that they converge, and choose an implicit method for a stiff problem;
- state and prove Dahlquist's equivalence theorem and the second Dahlquist barrier.

## Who this book is for

The book is for students in the second year of university who have finished N2 Multivariable Calculus and A2 Advanced Linear Algebra, and so N1 Calculus, A1 Linear Algebra and F1 Proofs. It is also for engineers, scientists and programmers who use numerical software and want to know why it works and when it fails. C3 Numerical Linear Algebra and C13 Monte Carlo Methods start from it, and through C3 it leads to C10 Numerical PDE.

You need N2 and A2, and through them N1, A1 and F1. This book uses some chapters of them most. From N1 it uses Chapter 8 on the mean value theorem, Chapter 9 on Taylor's theorem with remainder and Chapter 13 on numerical methods. It also uses Chapter 14 on uniform convergence and the Weierstrass approximation theorem, and Chapter 17 on differential equations. From N2 it uses Chapter 1 on norms and Chapters 4 and 5 on the derivative of a map of $\mathbb{R}^n$. From A1 it uses Chapters 2 and 3 on elimination and the LU factorization, and Section 8.8 on the power method. It also uses Chapters 10 to 13 on orthogonality, least squares, symmetric matrices and the condition number. From A2 it uses Chapter 7 on companion matrices and Section 8.7 on the discrete Fourier transform. It also uses Chapter 13 on the spectral radius and on eigenvalue bounds, and Chapter 14 on the first numerical linear algebra. Many readers have also read N3 Real Analysis, D12 Algorithms and P1 Probability. This book does not need them, but it says where they meet it. Take the test @sec:c1-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a small computation that you can follow with a pocket calculator or a short program: $\sqrt{2}$ by four methods, a function sampled at eleven points, a system of three equations. Then it gives definitions, algorithms, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on.
5. Algorithms. Each algorithm is written in pseudocode and as a program in the language Go. The programs are in the folder `examples/C1` of the source of the book. Each package has tests that check the programs against known answers and against the error bounds of the theorems. The programs use only the standard library of Go, so you need nothing else to run them.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics and in software, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Exercises marked (Compute) ask you to run a program of the chapter, change it, and explain what you see. Every exercise has a solution or a hint at the end of its chapter.

## How to read

A numerical method has three parts to understand: what it computes, how large its error is, and what it costs. Before you read a proof, run the method on the small example of the section, and watch the error from step to step. For an iteration, a proof of order $p > 1$ says that the number of correct digits grows by a factor of about $p$ at each step. For a rule with a step $h$, it says that the error falls by a factor of $2^p$ when the step is halved. Check this in the numbers. After you read a proof, close the book and write the proof again in your own words.

Then run the Go program, and compare what it measures with what the theorem says. Most figures of this book are plots of real runs, with the error on a logarithmic scale, and the slope that the theorem predicts drawn next to the measured curve. When the two do not agree, there is a reason: the function is not smooth enough, the rounding error has taken over, or the step is too long for stability. The text says which, and the exercises ask you to find it yourself.

## Notation

The book writes $\operatorname{fl}(x)$ for the floating point number nearest to $x$, and $u = 2^{-53}$ for the unit roundoff of double precision. The machine epsilon of A2 is $2u$. $\gamma_n = nu/(1 - nu)$, as in A2. $\kappa_f(x)$ is the relative condition number of a function $f$ at $x$, and $\kappa(A)$ is the condition number of a matrix, as in A1. $f[x_0, \dots, x_k]$ is a divided difference, $\Lambda_n$ is a Lebesgue constant, and $E_n(f)$ is the error of the best uniform approximation of degree $n$. $T_n$ is the Chebyshev polynomial of degree $n$ in Chapters 4 to 6. In N1 the same letter is the trapezoidal sum and the Taylor polynomial, and this book writes those in words. Vectors are bold lower case, as $\mathbf{x}$, and matrices are capital letters, as in A1.

Some symbols have a meaning in this book that differs from their meaning in other books of the series. In Chapters 11 and 12, $\rho(\zeta)$ and $\sigma(\zeta)$ are the two characteristic polynomials of a multistep method. They are not the spectral radius of A2 or a singular value, and in these chapters the book writes "the spectral radius of $A$" in words. $R(z)$ is the stability function of a method in Chapter 12, not a remainder. The discrete Fourier transform of Chapter 5 has no factor $1/\sqrt{N}$, unlike the unitary transform of A2: the book writes $\hat c_k = \frac{1}{N}\sum_j f_j e^{-ikx_j}$ and says so where it starts. Pseudocode indexes arrays from 1, and the Go programs index them from 0. All computations are in IEEE double precision unless a section says otherwise. A reference such as "N1, Section 13.4" points to a section of N1.

## The four parts

Part I, Chapters 1 and 2, gives the foundations. It models the rounding error of floating point arithmetic and defines the condition of a problem and the stability of an algorithm. Then it solves one equation, and systems of equations, with methods whose order it proves. Part II, Chapters 3 to 6, approximates functions. It interpolates with polynomials and splines, and explains why equally spaced points fail and Chebyshev points do not. It proves the equioscillation theorem for the best uniform approximation and derives the fast Fourier transform. Then it builds rules for derivatives and integrals from the interpolants, up to Gaussian and Clenshaw-Curtis quadrature. Part III, Chapters 7 to 9, solves linear systems and eigenvalue problems. It proves that elimination with partial pivoting is backward stable in practice, uses band and sparse structure, iterates on large sparse systems, and computes eigenvalues with the power method, the QR algorithm and Sturm sequences. Part IV, Chapters 10 to 12, solves initial value problems. It proves the convergence of one-step methods, builds Runge-Kutta methods with step size control, proves Dahlquist's equivalence theorem for multistep methods, and explains stiffness, stability regions and the second Dahlquist barrier.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1 and 2 and Sections 3.1 to 3.5, 4.3 to 4.5, 5.1 to 5.4 and 6.1 to 6.5. Then Sections 7.1 to 7.3, 8.1 to 8.3 and 8.6, and Chapters 10 and 11.
- The path to the milestone: Sections 1.1 to 1.6, 2.3, 3.1, 3.4 and 6.1, and Chapters 10 to 12.
- The approximation path, before N3 Real Analysis and the spectral methods of C10: Chapter 1 and Chapters 3 to 6.
- The linear algebra path, before C3 Numerical Linear Algebra: Chapter 1 and Chapters 7 to 9.
- The computing path, for programmers: every Go program of the book and every (Compute) exercise, with the sections that each program comes from.
