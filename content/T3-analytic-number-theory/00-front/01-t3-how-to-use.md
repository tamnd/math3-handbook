---
title: How to use this book
---

There are 78 498 primes below one million. Divide each of them by 7 and sort them by the remainder. The prime 7 itself leaves 0. The other primes fall into six classes, and the counts are 13 063, 13 065, 13 105, 13 069, 13 105 and 13 090. No rule for prime numbers mentions the number 7. Still the six classes are equal to within 42 primes.

Now divide by 997. There are 996 classes, and an equal share is about 79 primes. The class of 951 gets only 60, and the class of 979 gets 95. So the shares are still of the same size, but the largest errors are now about a quarter of the share. For a larger divisor the picture gets worse. No proof is known that every divisor $q$ near the cube root of the bound, for example, behaves well.

This book proves that almost all of them do. Take all divisors $q$ up to nearly the square root of $x$, take for each $q$ the class prime to $q$ with the largest error, and add these errors. The sum is much smaller than the number of primes up to $x$. This is the theorem of Bombieri and Vinogradov, the milestone of this book. Many proofs about primes that seem to need the generalized Riemann hypothesis need only this theorem. @fig:t3-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:t3-chapter-graph {fig=t3-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapter 11 has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it. The proof of the milestone uses sections of each of Chapters 1 to 10, but only some sections of each, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

The primes are defined by multiplication, and most questions about them are about size: how many are there up to $x$, how far apart are they, how are they shared among the classes modulo $q$? Algebra does not answer such questions. Dirichlet put the primes into a function of a real variable. Riemann let the variable be complex, and he read the number of primes from the zeros and poles of the function.

The method has a price. The zeros are hard to find, and for some of them we know only that they are not too near a certain line. This book shows how much follows from the little that is known. It also shows how a mean over many moduli can replace what is not known about one modulus.

When you finish the book, you can:

- move between a sequence, its sums and its Dirichlet series;
- find mean values of arithmetic functions, and prove the theorems of Mertens;
- bound the zeta function in the critical strip, and compute it with a known error;
- prove the prime number theorem, first without an error term and then with one;
- work with characters modulo $q$, their Gauss sums and their L-functions;
- prove Dirichlet's theorem on primes in arithmetic progressions, and its asymptotic form;
- write the primes as a sum of waves over the zeros, and say what the Riemann hypothesis gives;
- use the theorem of Siegel and Walfisz, and say why nobody can compute its constants;
- bound exponential sums by the methods of Weyl, van der Corput and Vinogradov;
- prove the large sieve and the theorem of Bombieri and Vinogradov, and use them;
- say what is known about the Riemann hypothesis in 2026.

## Who this book is for

The book is for students in the first year of a graduate program who have finished T1 Elementary Number Theory and N5 Complex Analysis. Adults who study at home can use it too, since every exercise has a solution or a hint. T7 Modular Forms, T9 Sieve Methods, T18 The Riemann Zeta Function and T19 The Circle Method start from it.

You do not need the Lebesgue integral, Fourier analysis or number fields. Where the book needs a fact of Fourier analysis, it proves it. You need these parts of earlier books.

- From T1: congruences and the Chinese remainder theorem in Chapter 1, primitive roots in Chapter 2, and the Legendre and Jacobi symbols in Chapters 3 and 4. Above all you need Chapter 5 on arithmetic functions and Chapter 10 on the bounds of Chebyshev. Section 1.7 also uses the number of ways to write $n$ as a sum of two squares, from Chapter 6.
- From N5: contour integrals and residues in Chapters 3 to 7, and the lemma of Schwarz in Section 9.5. You also need Jensen's formula and Hadamard's theorem in Chapter 11, and the gamma and zeta functions in Chapter 12.
- From N3: uniform convergence in Chapter 7, the Riemann-Stieltjes integral in Chapter 12, and the density of trigonometric polynomials in Chapter 14.
- From N2: Fubini's theorem on a box, and the derivative of an integral with a parameter.
- From N1: harmonic numbers and Euler's constant.

The closure of this book also holds A1, F1 and school volumes. Take the test @sec:t3-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with numbers. Often it is a table of an exact count beside a simple formula, and the chapter explains the difference.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. An estimate is first seen in numbers. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are a sieve that works in blocks, the zeta function with a bound for the error, the primes from the zeros, and the largest error for every modulus at once. The programs are in the folder `examples/T3` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the functional equations of $\zeta(s)$ and $L(s, \chi)$, Dirichlet's theorem and the prime number theorem without an error term, also for a class modulo $q$. It has no zero-free region, no large sieve and no theorem of Siegel and Walfisz, so most theorems of the later chapters still wait for a formal proof. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need other tools or a book of their own. The zero-free region of Vinogradov and Korobov and Weil's bound for Kloosterman sums are two of them. The text marks each of them and says where to find its proof. Seven chapters end with a section whose title starts with "Link", and the last section of Chapters 10, 11 and 12 looks ahead to a planned volume. Each of these ten sections shows where the chapter meets a book outside the closure. These books are T2 Algebraic Number Theory, T9 Sieve Methods, T18 The Riemann Zeta Function, N7 Functional Analysis, N8 Fourier Analysis and N10 Dynamical Systems. No later section of this book uses one of these ten sections.

## How to read

Most proofs of this book end with an estimate such as "the sum is $x + O(x/\log x)$". Read each proof with a pencil, and ask three questions of each estimate.

First, is it better than the trivial bound? A sum of $N$ numbers of absolute value 1 is at most $N$ in absolute value. The estimate says something only in the range where it is smaller than that. Find the range before you read the proof.

Second, on what does the constant depend? The text writes $O_A(\cdot)$ or $O_\varepsilon(\cdot)$ when it depends on a letter. When a modulus $q$ is in the statement, ask whether the constant depends on $q$. The whole of Chapter 8 is about this question.

Third, does the proof give a number for the constant? If it does, the constant is called effective. The constants in the theorem of Siegel are not effective: we know that they exist, and the proof does not tell us any value.

A few numbers come back in many chapters. Test each new theorem on them.

- The primes below one million, and their classes modulo a small $q$.
- The first zero of the zeta function, $\frac12 + 14.1347\ldots i$. Its wave is the largest one in the primes.
- The character modulo 4 that is 1 at $4k + 1$ and $-1$ at $4k + 3$. Its L-function has the value $\pi/4$ at 1.
- The discriminant $-163$. Its L-function has an unusually small value at 1, and a zero at the height 0.2029, close to the real axis.

## Notation

$\log$ is the natural logarithm, as in T1. The letter $p$ is always a prime, and $n$, $m$ and $d$ are positive integers. A complex variable is $s = \sigma + it$, with real $\sigma$ and $t$. A zero of $\zeta(s)$ or $L(s, \chi)$ in the critical strip is $\rho = \beta_\rho + i\gamma_\rho$. The index stays, since $\gamma$ with no index is Euler's constant.

$\Lambda$, $\mu$, $\tau$, $\varphi$ and $\omega$ are the functions of T1: von Mangoldt's function, the Möbius function, the number of divisors, Euler's function and the number of prime divisors. $\pi(x)$ is the number of primes up to $x$, $\theta(x)$ is the sum of $\log p$ over them, and $\psi(x)$ is the sum of $\Lambda(n)$ for $n \le x$. The logarithmic integral $\operatorname{li}(x)$ is the integral of $1/\log t$ from 2 to $x$. For the class of $a$ modulo $q$ we write $\pi(x; q, a)$ and $\psi(x; q, a)$.

A character modulo $q$ is $\chi$, the principal one is $\chi_0$, and $g(\chi)$ is the Gauss sum. Many books write $\tau(\chi)$ for it. We put $e(x) = e^{2\pi i x}$, and $\lVert x \rVert$ is the distance from the real number $x$ to the nearest integer.

$f(x) = O(g(x))$ says that $|f(x)| \le C g(x)$ in the range that the text names, with a constant $C$. $f(x) = o(g(x))$ says that $f(x)/g(x)$ tends to 0, and $f(x) \sim g(x)$ says that it tends to 1. The letters $c$ and $C$ are positive constants that can change from line to line. Many papers write $f \ll g$ for $f = O(g)$. This book does not use that sign.

A reference such as "N5, Section 12.7" points to a section of N5.

## The four parts

Part I, Chapters 1 to 3, goes from sums over integers to the prime number theorem. Chapter 1 turns a sequence into a Dirichlet series and finds mean values without complex analysis. Chapter 2 studies the size of the zeta function in the critical strip and writes it as a product over its zeros. Chapter 3 proves the prime number theorem by a short contour integral. Part II, Chapters 4 and 5, does the same for the classes modulo $q$. Chapter 4 has the characters, their Gauss sums and their L-functions. Chapter 5 proves Dirichlet's theorem, and that the classes get equal shares in the limit.

Part III, Chapters 6 to 8, asks how large the error is. Chapter 6 finds regions without zeros. Chapter 7 writes the primes as a sum over the zeros and gets the error term from the region. Chapter 8 lets the modulus grow with $x$, and it proves the theorem of Siegel and Walfisz.

Part IV, Chapters 9 to 12, replaces what is not known about one zero by a mean over many sums. Chapter 9 bounds sums of $e(f(n))$ over integers and over primes. Chapter 10 proves the large sieve, which bounds many such sums at the same time. Chapter 11 joins both in the proof of the milestone. Chapter 12 is about the Riemann hypothesis: other forms of it, what is proved about the zeros, and what follows from it.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:t3-chapter-graph checks this section by section.

- The milestone: Sections 1.1 to 1.6, 2.1 to 2.6, 2.8, 3.1, 3.2, 4.1 to 4.8 and 5.1 to 5.4. Then come Sections 6.1 to 6.7, 7.2 to 7.7, 8.2, 8.3, 8.5 and 8.6. The last part is Sections 9.1, 9.2, 9.6, 10.1 to 10.3, 10.5, 10.8 and 11.1 to 11.4.
- The path to T9 Sieve Methods: the path of the milestone, with Sections 1.7, 1.8, 10.4, 10.6, 10.7 and 11.5 to 11.8.
- The path to T7 Modular Forms: Sections 1.1 to 1.6, 2.1 to 2.5, 4.1 to 4.7, 7.2, 9.1, 9.2 and 9.8.
- The path to T18 The Riemann Zeta Function: Sections 1.1 to 1.8, 2.1 to 2.8, 3.1 to 3.4, 3.6 and 3.8. Then come Sections 4.1 to 4.8, 5.1 to 5.4, 6.1 to 6.8, 7.2 to 7.8, 9.1, 9.2, 9.4 and 9.5. The last part is Sections 10.1 to 10.3, 10.6 and 12.1 to 12.6.
- The path to T19 The Circle Method: the path of the milestone up to Section 8.6, and Sections 9.1 to 9.3, 9.6 and 9.7.
- A course of one semester: Chapters 1 to 3, and Sections 4.1 to 4.8, 5.1 to 5.6, 6.1 to 6.4 and 7.1 to 7.6. It ends with the prime number theorem with an error term.
