---
title: How to use this book
---

Add $\tfrac12 + \tfrac14 + \tfrac18 + \cdots$, and after ten terms the total is $0.9990234375$. No number of terms takes it past $1$. Add $1 + \tfrac12 + \tfrac13 + \cdots$, and the total passes $2$ after four terms, $3$ after eleven and $10$ after $12367$, and in the end it passes every number. The eleven terms $1 + 1 + \tfrac12 + \tfrac16 + \cdots + \tfrac1{10!}$ give $e = 2.7182818\ldots$ with seven correct decimals, and Taylor's theorem proves that all seven are right. The equation $x^3 = x + 1$ has one real root, $1.324717957244746$. Bisection gains about $0.3$ digits of it in each step, and Newton's method from $1.5$ reaches all $16$ digits of a `float64` number after $5$ steps. Machin's formula and the series of the arctangent give the first $1000$ decimals of $\pi$ from $934$ terms, with a proof that each decimal is right. The series $1 - \tfrac13 + \tfrac15 - \cdots$ for $\pi/4$ would need more than $10^{1000}$ terms for the same digits. Takagi's function is a sum of sawtooth waves: it is continuous at every point, and it has a derivative at no point. This book explains each of these facts. It starts from the axioms of the real numbers and proves the theorems that school calculus uses without proof: limits, continuity, derivatives, integrals and series. It also builds the exponential function, the logarithm, the sine and the cosine, and it computes with all of them on a computer with a proved bound on the error. Its milestone is the fundamental theorem of calculus, proved from the completeness axiom (@thm:ftc-first, @thm:ftc-second), with $\exp$, $\ln$, $\sin$ and $\cos$ built from their power series in Chapter 16. @fig:n1-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:n1-chapter-graph {fig=n1-front-chapter-graph width=0.95}
The seventeen chapters of this book in five parts, with short titles. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. An arrow that follows from a chain of arrows is not drawn. So Part III also uses Part I, Part IV also uses Parts I and II, and Part V also uses Parts II and III. The dashed arrow is the one use that goes back: Chapter 12 uses the sine, the cosine and the number $\pi$ of Chapter 16.
:::

## Why read it

At school, calculus is a set of rules. The derivative of $x^3$ is $3x^2$, the derivative of $\sin x$ is $\cos x$, and the integral of $x^2$ from $0$ to $1$ is $\tfrac13$. A continuous function on a closed interval has a largest value, and a root of an equation lies where the sign changes. The rules give the right answers for the functions of school, and nobody says why. Some of them fail for other functions. The function $x^2 \sin(1/x)$, with the value $0$ at $0$, has a derivative at every point, but its derivative is not continuous at $0$. The terms of $1 - \tfrac12 + \tfrac13 - \cdots$ can be put in a new order so that the sum is any number that you choose. A sequence of continuous functions can converge at every point to a function that is not continuous. To tell when a rule holds, you need its proof, and the proofs need an exact description of the real numbers.

This book gives that description and the proofs. Chapter 1 states the axioms of a complete ordered field, and every later theorem follows from them. The proofs use the language of F1 Proofs: quantifiers, sets, functions and induction. So the book is also where you learn to use that language on real questions, with $\varepsilon$ and $\delta$. The same arguments come back in every later book on analysis, on probability and on computation. The series refers to this book for the real numbers and for the theorems of one variable, so N2, N3, A2 and P1 cite its sections by number.

The book also computes. Bisection, Newton's method, the trapezoidal rule, Simpson's rule, Euler's method and the series of the elementary functions each come with an error bound. Each is also a short program in Go, whose tests check the bound. When the book says that a program gives $\ln 2 = 0.6931471805599453$, it also proves how many of these digits are right.

When you finish the book, you can:

- state the axioms of the real numbers, find the supremum and the infimum of a set, and prove that $\sqrt{2}$ exists and that the real numbers are uncountable;
- prove from the definition that a sequence has a given limit, compute limits with the algebra of limits and the squeeze theorem, and prove that a monotone bounded sequence converges;
- prove the Bolzano-Weierstrass theorem, use Cauchy sequences, and compute the limit superior and the limit inferior;
- decide whether a series converges with the comparison, ratio, root and alternating series tests, and explain why a conditionally convergent series can be rearranged to any sum;
- prove that a function is continuous with $\varepsilon$ and $\delta$, and use the intermediate value theorem, the extreme value theorem and uniform continuity;
- prove the rules of differentiation, the mean value theorem and L'Hôpital's rule, and sketch a graph from the signs of $f'$ and $f''$;
- bound the error of a Taylor polynomial, and decide with higher derivatives whether a critical point is a maximum or a minimum;
- define the Riemann integral by lower and upper sums, prove that continuous and monotone functions are integrable, and prove the fundamental theorem of calculus;
- integrate by parts, by substitution and by partial fractions, decide whether an improper integral converges, and prove that $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$ and Stirling's formula;
- explain how a computer stores a number, and find roots and integrals by bisection, fixed point iteration, Newton's method, the trapezoidal rule, Simpson's rule and Romberg's table, with a bound on the error of each;
- decide whether a sequence of functions converges uniformly, exchange a limit with an integral or a derivative under the conditions of the theorems, and prove the Weierstrass approximation theorem;
- find the radius of convergence of a power series, differentiate it term by term, and compute $\pi$ to many digits with a proved error bound;
- define $\exp$, $\ln$, $a^x$, $\sin$, $\cos$ and $\pi$ from power series, prove their main identities, and prove that $e$ and $\pi$ are irrational;
- solve separable and linear differential equations of first order, prove the theorem of Picard and Lindelöf, and bound the error of Euler's method.

## Who this book is for

The book is for students in the first year of university who have read F1 Proofs or read it at the same time. It is also for engineers, scientists, economists and programmers who use calculus every day and want to know why its rules hold and when they fail. Teachers of school mathematics can find here the proofs behind each rule that they teach. Most readers have met derivatives and integrals at school, and the chapters often start from the school rule. The book does not assume them. It defines each limit, derivative and integral again and proves each rule.

You need F1 Proofs and the algebra of school. From F1 the book uses quantifiers and their negation (Chapter 2), proof by contradiction (Chapter 3), sets and functions with inverse functions (Chapters 4 and 5), and upper bounds (Chapter 6). It also uses induction, Bernoulli's inequality, the binomial theorem and the sign $\sum$ (Chapter 7), countable sets (Chapter 10) and the gap in the rationals (Chapter 11). From school you need fractions, powers, absolute values, and the habit of drawing numbers on a line. A1 Linear Algebra and D1 Discrete Mathematics are books of the same year. This book does not need them, and you can read them in any order beside it. Take the test @sec:n1-are-you-ready first. It takes about 40 minutes. Each answer names the section of F1 that teaches the skill, so a wrong answer tells you what to read before you start.

Many readers learn this subject with others. Fourteen chapters end their exercises with a part called "Talk about it". It has questions to discuss with a partner or a group, such as whether $0.999\ldots = 1$ is a fact or a definition, and small projects to share. A proof that you explain to a friend, step by step, is a proof that you understand.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of F1 that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples with numbers. A long proof starts with its plan. A box with the name "Pitfall" names an error that is easy to make, such as cancelling a limit that does not exist or exchanging two limits without a theorem that allows it.
5. Algorithms. Sixteen algorithms are written in pseudocode and as programs in the language Go. The programs are in the folder `examples/N1` of the source of the book, in the module `github.com/tamnd/math3-handbook/examples`. Part I has the packages `bisection` (Chapters 1 and 6), `limits` (Chapter 2), `heron` (Chapter 3) and `series` (Chapter 4). Part III has `riemann` (Chapter 10), `logarithm` (Chapter 11), `harmonic` (Chapter 12), and `fixedpoint`, `newton` and `quadrature` (Chapter 13). Parts IV and V have `bernstein` (Chapter 14), `machin` (Chapter 15), `elementary` (Chapter 16) and `euler` (Chapter 17). Each package has tests that check the programs against the bounds of the theorems. The programs use only the standard library of Go, so you need nothing else to run them.
6. Boxes with the name "In Lean". Most theorems of the book are also proved in Lean, a computer program that checks every step of a proof, and 111 of the 115 sections have such a box. The box gives the name of the theorem in Lean and its statement as Lean reads it. You can skip these boxes. F1, Chapter 12 teaches how to read them.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary, with a table of the symbols of the chapter and the section where each one is defined.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic books. Exercises marked (Compute) ask you to run a program, change it, and explain what you see. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Proofs are the main content of this book, and most of them are short. Read each proof with a pencil. Before you read it, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words. Then explain it to someone. The definition of a limit has three quantifiers, "for every $\varepsilon > 0$ there is an $N$ such that for all $n \ge N$", and most errors in this book come from their order. When a proof chooses $N$ or $\delta$, ask which numbers it may depend on.

Compute before you prove. Before you try to prove that $\sqrt[n]{n} \to 1$, compute $\sqrt[n]{n}$ for $n = 10$, $100$ and $1000$. Before you try to prove that a series converges, add its first terms with a calculator or with the program of the chapter. A table of numbers shows what is true and often suggests why. It does not prove anything: the harmonic series looks bounded in floating point, because a computer stops adding terms that are smaller than the last digit of the total.

Draw a picture for each definition. A sequence that converges to $L$ enters the band between $L - \varepsilon$ and $L + \varepsilon$ and stays there. A function that is continuous at $a$ maps a small interval about $a$ into a band about $f(a)$. A lower sum is a staircase under a graph. Most proofs in the book start from such a picture, and the figures of each chapter draw it for you.

Test each theorem with an example where it fails. The extreme value theorem needs a closed bounded interval and a continuous function. Find a function on $(0, 1)$, and a function with one jump on $[0, 1]$, that have no largest value. Each hypothesis of a theorem is there because some function breaks the theorem without it, and the chapter usually shows that function.

## Notation

$\mathbb{N} = \{0, 1, 2, \dots\}$ is the set of natural numbers, as in F1, and $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$ are the integers, the rationals and the real numbers. A sequence $(a_n)$ is a function on the positive integers unless its index is said to start at $0$, as in $(r^n)_{n \ge 0}$. $[a, b]$ is a closed interval and $(a, b)$ an open one, and the context tells an open interval from a pair of numbers. $|x|$ is the absolute value, $\sup S$ and $\inf S$ are the supremum and the infimum of a set $S$, $\lfloor x \rfloor$ is the largest integer at most $x$, and $\sqrt[n]{x}$ is the $n$-th root. $\lim_{n \to \infty} a_n$ is the limit of a sequence, $a_n \to L$ says that $a_n$ tends to $L$, and $\infty$ is not a real number. $\limsup$ and $\liminf$ are the limit superior and the limit inferior. $\lim_{x \to a} f(x)$ is the limit of a function, and $x \to a^+$ and $x \to a^-$ give the limits from the right and from the left.

$f'$ and $\dfrac{df}{dx}$ are the derivative, $f'_+$ and $f'_-$ the one-sided derivatives, and $f''$ and $f^{(n)}$ the higher derivatives. $C^k$ is the class of functions with $k$ continuous derivatives, and $C^\infty$ the class of functions with derivatives of every order. $T_n$ is the Taylor polynomial of degree $n$ and $R_n$ its remainder. $o(g)$ and $O(g)$ are the symbols of Landau near a point or at infinity. $L(f, P)$ and $U(f, P)$ are the lower and upper sums of $f$ for a partition $P$, $S(f, P, t)$ is a Riemann sum with tags $t$, and $\operatorname{mesh}(P)$ is the length of the longest piece of $P$. $\int_a^b f$ is the integral, $[G]_a^b = G(b) - G(a)$, and $\int_a^\infty f$ is an improper integral. $\gamma$ is the constant of Euler and $\Gamma$ the gamma function. $\operatorname{fl}(x)$ is the number that a computer stores for $x$, and $T_n(f)$ and $S_n(f)$ are the trapezoidal and the Simpson approximations with $n$ panels. $\lVert g \rVert_D$ is the uniform norm on a set $D$, the supremum of $|g|$ on $D$, and $B_n f$ is the Bernstein polynomial of degree $n$ of $f$. $\binom{\alpha}{n}$ is a binomial coefficient for any real $\alpha$.

$\exp$, $\ln$, $\sin$, $\cos$, $\tan$, $\arctan$, $\sinh$ and $\cosh$ are the elementary functions of Chapter 16, and $a^x = \exp(x \ln a)$ for $a > 0$. $\ln$ is the natural logarithm. Chapter 11 writes $\ell(x) = \int_1^x dt/t$ for it, before Chapter 16 proves that $\ell = \ln$. Angles are in radians. The number $\pi$ has its school meaning in the examples of Chapters 1 to 15, and Chapter 16 defines it as twice the first positive zero of the cosine (@def:pi). In Chapter 17, $y'$ is the derivative of an unknown function $y$, and $L$ is a Lipschitz constant. $\varphi_n$ are the iterates of Picard, and $h$ and $y_k$ are the step and the values of Euler's method. Pseudocode indexes arrays from 1, and the Go programs index them from 0. A reference such as "F1, Section 7.2" points to a section of F1.

## The five parts

Part I, Chapters 1 to 6, gives the real numbers and limits. Chapter 1 states the axioms of a complete ordered field and proves the Archimedean property, the existence of roots, and that the real numbers are uncountable. Chapter 2 defines the limit of a sequence and the algebra of limits. Chapter 3 uses completeness to prove that monotone bounded sequences converge, to define $e$, and to prove the theorems of Bolzano and Weierstrass and of Cauchy. Chapter 4 treats series of numbers and their tests. Chapter 5 defines the limit of a function and continuity, with a gallery of strange functions. Chapter 6 proves the intermediate value theorem and the extreme value theorem, and treats uniform continuity and inverse functions.

Part II, Chapters 7 to 9, gives derivatives. Chapter 7 defines the derivative as a limit of difference quotients, writes it as the best linear approximation, and proves its rules. Chapter 8 proves the mean value theorem and draws from it monotonicity, L'Hôpital's rule, convexity and the sketch of a graph. Chapter 9 proves Taylor's theorem with the remainders of Lagrange, Cauchy and Peano, and shows a smooth function that is not the sum of its Taylor series.

Part III, Chapters 10 to 13, gives integrals. Chapter 10 defines the Riemann integral by lower and upper sums. Chapter 11 proves the fundamental theorem of calculus, the milestone, and defines the logarithm as an integral. Chapter 12 gives the techniques of integration and the improper integrals, up to the Gaussian integral and Stirling's formula. Chapter 13 turns to computation: floating point numbers, bisection, fixed points, Newton's method, quadrature and Richardson extrapolation.

Part IV, Chapters 14 to 16, gives series of functions and the elementary functions. Chapter 14 treats uniform convergence, Takagi's function and the Weierstrass approximation theorem. Chapter 15 treats power series, Abel's theorem and the digits of $\pi$. Chapter 16 builds $\exp$, $\ln$, $\sin$, $\cos$ and their relatives from power series, defines $\pi$, and proves that $e$ and $\pi$ are irrational.

Part V, Chapter 17, is a first look at differential equations. It solves the equations of growth, of cooling and of the oscillator, proves the theorem of Picard and Lindelöf, and computes solutions with the methods of Euler and Heun.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core, for every reader: Chapters 1 to 11. They give the real numbers, limits, derivatives, integrals and the fundamental theorem.
- A course of one semester: the core, with Sections 1.8, 3.5 and 4.7 left out. Of the later chapters, only Chapters 15 and 16 use these three sections.
- A second course: Sections 3.5 and 4.7, then Chapters 14, 15, 16, 12, 13 and 17, in this order.
- The path to A2 Advanced Linear Algebra: Chapters 1 to 4, then Section 13.1. A2 uses the sequences and series of Part I for the norms of matrices, and the floating point numbers of Section 13.1 for its last chapter.
- The path to N2 Multivariable Calculus, N3 Real Analysis and P1 Probability: the whole book. N2 and N3 cite sections of all five parts, and P1 cites sections of the first four. P1 uses Chapters 4, 12, 15 and 16 most: series, improper integrals, Stirling's formula, power series and the limit $(1 + x/n)^n \to e^x$.
- The path to computation, for C1 Numerical Analysis after N2 and A2: the core, then Chapter 13, Part IV and Chapter 17.

Chapter 12 uses the sine, the cosine and $\pi$ of Chapter 16, for the integrals of powers of the sine, the Gaussian integral and Stirling's formula. Chapter 16 does not use Chapters 12 and 13, so you can read Chapter 16 after Chapter 15 and then come back to Chapters 12 and 13, as the second course above does. If you read in order, use the school meaning of these functions in Chapter 12, and check later that Chapter 16 proves each fact that you used.
