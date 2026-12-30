---
title: How to use this book
---

Add the numbers $1, \frac14, \frac19, \frac1{16}, \ldots$ until you have ten of them. The sum is 1.5497677. The infinite series has the sum $\frac{\pi^2}{6} = 1.6449341$, so ten terms leave an error of almost 0.1. There is a cheap way to do better. Add $\frac1{10} - \frac1{200} + \frac1{6000}$ to the sum of the ten terms. The error is now $3.3 \cdot 10^{-7}$. Without the corrections, you need about three million terms for an error of this size. Euler and Maclaurin knew where these three corrections come from, and how to find the next ones.

The next ones hold a surprise. The corrections become smaller for a while, and then they grow without an end, so their series diverges. It is still a good tool, if you stop at the right place. The integral $S(x) = \int_0^\infty \frac{e^{-t}}{1 + xt} \, dt$ shows this in a short example. Its series is $1 - x + 2x^2 - 6x^3 + \cdots$, and it diverges for each $x > 0$. At $x = 0.1$ nine terms give the integral with an error of $1.9 \cdot 10^{-4}$. Fifteen terms are worse, and thirty terms give $-65$ in place of 0.9156. The book says in what sense such a series belongs to a function, and where to stop.

A sum can also hide what you want to know. There are 78,498 primes up to a million, and $\frac{x}{\ln x}$ gives 72,382 there. The quotient is 1.084, and it falls slowly to 1 as $x$ grows. This is the prime number theorem. Some weighted averages over the primes are easy to compute. The hard part is the way back, from the average to the primes. Norbert Wiener found the condition for such a way back, in his paper of 1932. The weight of the average has a Fourier transform, and this transform must have no zero on the real line.

Wiener's theorem and the prime number theorem that follows from it are the milestone of the book. Both have a full proof in Chapter 4. Around them stand the functions that answer questions of this kind: the gamma function, the hypergeometric functions, the orthogonal polynomials and the functions of Bessel. Two chapters are on transforms, and the last two are on approximation by polynomials. @fig:n23-chapter-graph shows the way.

::: figure fig:n23-chapter-graph {fig=n23-front-chapter-graph width=0.95}
The thirteen chapters of this book, with short titles, in frames for the five parts. The shaded Chapter 4 holds the milestone. It has no arrow, because it uses no other chapter. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, Chapter 9 needs only two sections of Chapter 1.
:::

## Why read it

Many problems end with an integral, a sum or a differential equation that no elementary function solves. The answer often has a name already, and with the name come a series for small values, a formula for large ones, a list of zeros and a way to compute. Then a hard question becomes a short one. The tones of a round drum are given by the zeros of the functions of Bessel. The period of a pendulum is a multiple of a hypergeometric function of its largest angle. If a numerical integral on $[-1, 1]$ may use only ten points, the best ones are the zeros of a Legendre polynomial.

The methods matter even more than the list of functions. How large is an integral if a parameter in it is large? How near can a polynomial of degree 20 come to a given function? Does a sum have a limit if its averages have one? The book gives answers with proofs, and with error bounds that you can use in a program.

When you finish the book, you can:

- prove an identity for the gamma function from its functional equation and one property of growth or convexity;
- compare a sum with an integral, and give an error bound together with the sign of the error;
- say when a summation method is regular, and compute the value that Abel, Borel or Euler gives to a divergent series;
- prove Wiener's Tauberian theorem, and derive the prime number theorem from it;
- write an asymptotic expansion, say what it means, and stop at its best term;
- find the size of an integral with a large parameter, by the methods of Laplace, of stationary phase and of steepest descent;
- transform a hypergeometric function, and find its behavior near 1 and near infinity;
- find the recurrence, the zeros and the Gauss rule of the orthogonal polynomials of a measure;
- compute Bessel functions and their zeros for small and for large arguments;
- invert a Laplace, a Mellin or a Hankel transform, and read the growth of a function from the poles of its transform;
- decide whether a polynomial is the best approximation of a function, and compute the best one;
- say how fast the best approximation converges for a function with a given smoothness, and go back from the speed to the smoothness.

## Who this book is for

The book is for students in the first year of a graduate program who have finished N4 Ordinary Differential Equations and N8 Fourier Analysis. It is also for adults who learn on their own. Two later volumes use it directly. N25 is on differential and difference equations in the complex domain, and N39 is on approximation by rational functions.

You do not need functional analysis beyond a few facts on Hilbert spaces, and no number theory. The facts on primes that Chapter 4 uses are proved there or in N5. You need these parts of earlier books.

- From N4: Section 2.7 on the Laplace transform, and Sections 5.1 to 5.3 on linear systems and the Wronskian. Then Sections 6.2 to 6.7 on series solutions with the functions of Legendre, Hermite, Airy and Bessel, and Section 8.3 on the zeros of solutions.
- From N5: Sections 2.6 and 2.7 on logarithms and powers, Section 3.7 on Cauchy's theorem, and Chapter 4 on his integral formula. Then Sections 5.1 to 5.3 on Laurent series and Chapter 6 on residues. Also Sections 7.2 to 7.5 on the zeros of holomorphic functions, Section 11.7 on Hadamard's theorem, and Sections 12.4 to 12.8 on the gamma function and the zeta function.
- From N6: Section 3.6 on the measures of Lebesgue and Stieltjes, Chapter 6 on dominated convergence, and Chapter 7 on the theorems of Tonelli and Fubini. Then Sections 8.2 to 8.6 on the spaces $L^p$, and Section 10.6 on absolutely continuous functions.
- From N8: Section 1.7 on absolutely convergent Fourier series, Sections 2.4 to 2.6 on the means of a Fourier series, and Section 3.7 on the Bernoulli polynomials. Then Chapter 5 on the Fourier transform, and Sections 7.3 and 7.4 on Poisson summation.
- From N3: Sections 5.4 and 5.5 on continuous functions on compact spaces, Chapter 12 on functions of bounded variation, and Sections 14.6 and 14.7 on approximation by polynomials.
- From N7: Section 2.5 on orthonormal bases, and Section 5.2 on the theorem of Banach and Steinhaus.
- From N1: Sections 12.4 to 12.7 on improper integrals and the gamma function, Section 14.7 on the polynomials of Bernstein, and Section 15.6 on Abel's theorem.

The closure of this book also holds N2, A1, A2, G1, F1, F3 and school volumes. Take the test @sec:n23-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, on an example with numbers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter has programs in the language Go. Examples are the zeta function with an error bound, a Gauss rule from a matrix, Miller's recurrence for Bessel functions, and the exchange method for the best polynomial. The programs are in the folder `examples/N23` of the source of the book, with tests that check the numbers of the text.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the theorem of Bohr and Mollerup, the inversion of the Mellin transform, and the theorem of Wiener and Ikehara. We found no theorem of Wiener for $L^1(\mathbb{R})$ in it, no lemma of Watson, no Hankel transform and no theorem of Jackson. So many theorems of this book still wait for a proof in Mathlib. Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs are long or need tools that this book does not have. Two of them are Titchmarsh's theorem on convolutions and Graf's addition theorem for Bessel functions. The text says each time that it gives no proof, and it names a source. No result with a full proof rests on such a theorem.

When the text says that something is unknown, it gives a date. A preprint that no referee has read is named with its date, and no proof of the book uses it.

The last section of each chapter has the word "Link" in its heading. It shows where the chapter meets another volume. No later section uses it.

## How to read

Most theorems of this book compare two things as a variable goes to a limit. Before you read a proof, ask three questions.

1. Which variable moves, and which ones are fixed? A formula for large $x$ and fixed $\nu$ can be false if $\nu$ grows with $x$. The word "uniformly" says for which values one constant is enough.
2. Where does the main part come from? For an integral it is often a small neighborhood of one point: an end, a maximum, or a saddle point. For a transform it is a pole. Find the point first, and the first term of the answer follows from it.
3. What does the error bound use? A bound with numbers can go into a program. A bound with an unknown constant gives only the speed.

Some objects come back in many chapters. Test each new definition on them.

- The gamma function. It is an integral, a product, a solution of $f(x + 1) = x f(x)$, a factor in many expansions, and the Mellin transform of $e^{-x}$.
- The series $1 - 2 + 3 - 4 + \cdots$. It diverges, and Abel's method gives it the sum $\frac14$.
- The integral $S(x)$ of the first page, with its divergent series. Try each statement on asymptotic expansions on it first.
- The Bessel function $J_0$. It gives the shape of a round drum in its lowest tone. It has a power series that is good near 0, and an expansion that is good far away.
- The functions $e^x$ and $\lvert x \rvert$ on $[-1, 1]$. The first is easy to approximate by polynomials, and the second is not, since it has a corner.

## Notation

The natural logarithm of a positive number is $\ln x$. For a complex $z$ outside $(-\infty, 0]$ the principal logarithm is $\operatorname{Log} z$, and a power is $z^s = e^{s \operatorname{Log} z}$. The function $\operatorname{Log} \Gamma$ is the continuous logarithm of $\Gamma$ on this set that is real for $z > 0$. It is not always the principal logarithm of the number $\Gamma(z)$. The product $a (a + 1) \cdots (a + n - 1)$ is $(a)_n$, and the Bernoulli number $B_1$ is $-\frac12$.

The Fourier transform is $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi} \, dx$, as in N8. The Laplace transform of $f$ is $\mathcal{L} f(s) = \int_0^\infty e^{-st} f(t) \, dt$, and the Mellin transform is $f^*(s) = \int_0^\infty f(x) x^{s-1} \, dx$. The inner product $\langle f, g \rangle = \int \overline{f} g \, d\mu$ is conjugate-linear in $f$, as in N7 and N8. N4 conjugates the second place. All integrals are integrals of Lebesgue, unless the text says "improper".

The sign $\sim$ has two uses. Between two functions, $f \sim g$ says that $\frac{f}{g}$ tends to 1. With a series on the right side, $f \sim \sum a_n \varphi_n$ says that the series is an asymptotic expansion of $f$. Then the error after $N$ terms is $O(\varphi_N)$ for each $N$, and the series itself can diverge.

The letter $\psi$ is the digamma function $\frac{\Gamma'}{\Gamma}$. In Chapter 4 it is the sum of Chebyshev over prime powers, and the text says so. $P_n$ is the Legendre polynomial with $P_n(1) = 1$, and $p_n$ is the orthonormal polynomial of degree $n$ of a given measure. The least error of a polynomial of degree at most $n$ as an approximation of $f$ is $E_n(f)$. A reference such as "N5, Section 12.4" points to a section of N5.

## The five parts

Part I, Chapters 1 to 4, is on sums and limits. Chapter 1 finds the properties that select the gamma function among all functions with $f(x + 1) = x f(x)$. Chapter 2 compares a sum with an integral, and derives Stirling's formula in the plane with an error bound. Chapter 3 gives a value to many divergent series, and it asks when two methods must agree. Chapter 4 goes back from the mean to the thing itself, with Wiener's theorem and the prime number theorem.

Part II, Chapters 5 and 6, is on asymptotics. Chapter 5 says what an asymptotic expansion is, and proves Watson's lemma, which turns a series near 0 into an expansion near infinity. Chapter 6 treats integrals with a large parameter. It moves the path of integration through a saddle point, and it finds the behavior of the functions of Airy on both sides of 0.

Part III, Chapters 7 to 9, is on special functions. Chapter 7 has the hypergeometric functions, a family with three parameters that contains the logarithm, the arcsine and the elliptic integrals. Chapter 8 starts from a measure and builds its orthogonal polynomials, their zeros and the best rules for numerical integrals. Chapter 9 is on the functions of Bessel: their integrals, their size, their zeros and the waves on a disc.

Part IV, Chapters 10 and 11, is on transforms. Chapter 10 proves that the Laplace transform determines the function, which N4 used without a proof, and it inverts the transform with an integral in the plane and with derivatives on the real line. Chapter 11 shows how the poles of a Mellin transform give the behavior of a function near 0. It ends with the transform of Hankel.

Part V, Chapters 12 and 13, is on approximation. Chapter 12 asks for the best approximation of a function by a polynomial, or by a function of a more general space. It proves that the best one is unique and shows how to compute it. In Chapter 13 the degree grows. The theorems of Jackson and Bernstein say that the speed of the best approximation and the smoothness of the function determine each other.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:n23-chapter-graph checks this section by section. Some sections also state a result from outside the path, or name one to compare. The statement is enough there. The first section of each chapter is its opening question, and it is short, so read it as well.

- The milestone: Sections 4.2, 4.4, 4.5 and 4.7.
- Prime numbers, with two proofs of the theorem: Sections 4.2, 4.4, 4.5 and 4.7 to 4.9.
- Divergent series: Sections 1.3, 2.2, 2.3, 3.2 to 3.9, 5.1, 5.2 and 5.8.
- Integrals with a large parameter: Sections 1.3, 1.7, 5.1 to 5.6, 5.8 and 6.2 to 6.6.
- Special functions: Sections 1.2 to 1.4, 1.7, 2.2, 2.3, 2.5, 5.2, 5.3, 5.5, 5.6, 6.2, 6.3 and 6.5. Then read Chapters 7, 8 and 9.
- Transforms: Sections 1.2 to 1.4, 1.7, 1.8, 2.2 to 2.5, 2.7, 5.2, 5.5, 5.6, 7.2, 8.2, 8.6 and 8.7. Then read Sections 9.2, 9.3, 10.1 to 10.5, 10.8, 10.9 and 11.1 to 11.8.
- Approximation: Chapters 12 and 13.
- The path to N25 Differential and Difference Equations in the Complex Domain: Sections 1.2 to 1.4, 1.7, 2.2, 2.3, 2.5 and 5.1 to 5.8. Then Sections 6.2, 6.5, 6.6, 7.2 to 7.5, 7.7 and 9.2 to 9.4.
- The path to N39 Rational Approximation: Chapter 12, and Sections 13.2 to 13.7 and 13.9.
- A course of one semester: Sections 1.2 to 1.4, 1.7, 2.2 to 2.5, 3.2, 3.4, 4.2, 4.4, 4.5 and 4.7. Then read Sections 5.2, 5.3, 5.5, 5.6, 6.2, 6.5, 6.6, 7.2, 8.2 to 8.4 and 8.7. End with Sections 9.2 to 9.5, 12.2 to 12.5, 13.2, 13.3, 13.5 and 13.6.
