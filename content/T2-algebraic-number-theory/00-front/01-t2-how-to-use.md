---
title: How to use this book
---

In the ring $\mathbb{Z}[\sqrt{-5}]$ the number 6 has two factorizations, $2 \cdot 3$ and $(1 + \sqrt{-5})(1 - \sqrt{-5})$. None of the four factors can be split further, so unique factorization fails here. Now look at a sum that has nothing to do with this ring at first sight.

$$1 + \frac13 + \frac17 + \frac19 - \frac1{11} - \frac1{13} - \frac1{17} - \frac1{19} + \frac1{21} + \dots$$

The denominators are the numbers prime to 10. The sign of $1/n$ depends on $n$ modulo 20, and it is plus in the classes 1, 3, 7 and 9. The first eight terms give 1.308, and the terms with $n < 20000$ give 1.4049. The exact value is $h\pi/\sqrt{20}$, and $\pi/\sqrt{20} = 0.70248...$, so $h = 2$.

The integer $h$ is the class number of the field $\mathbb{Q}(\sqrt{-5})$. It is 1 when unique factorization holds in the ring of integers of the field, and otherwise it measures how far it fails. So a sum of fractions knows how numbers factor in $\mathbb{Z}[\sqrt{-5}]$. In 1839 Dirichlet proved such formulas for quadratic fields, and Dedekind found the formula that holds for every number field. This book builds the objects of that formula one after the other and proves it in Chapter 10. @fig:t2-chapter-graph shows the eleven chapters of the book in four parts and how they depend on each other.

::: figure fig:t2-chapter-graph {fig=t2-front-chapter-graph width=0.95}
The eleven chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1 to 7 and 10 hold the proof of the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

Many questions about integers become easier in a larger ring. To solve $x^2 + 5 = y^3$ in integers, write the left side as $(x + \sqrt{-5})(x - \sqrt{-5})$. To study $x^p + y^p = z^p$, use a root of unity $\zeta$ of order $p$ and split the left side into $p$ linear factors. In 1847 this looked like a proof of Fermat's Last Theorem. The proof used unique factorization in the larger ring, and this can fail.

Kummer and Dedekind repaired the method. Every nonzero ideal of the larger ring is a product of prime ideals in exactly one way. The ideals fall into classes, and the class number says how far they are from being principal. This book proves that the class number is finite, and it finds the structure of the units, the elements whose inverse is also in the ring. Both proofs look at the ring as a lattice in space and find a lattice point in a convex body.

The milestone of the book is the analytic class number formula. A number field $K$ has a zeta function $\zeta_K(s)$, a sum over the ideals of its ring of integers. It has a pole at $s = 1$, and the residue there is

$$\frac{2^{r_1} (2\pi)^{r_2} h R}{w \sqrt{\lvert d \rvert}}.$$

Here $h$ is the class number, $R$ measures the size of the units, $w$ counts the roots of unity in $K$, and $d$ is the discriminant. The number $r_1$ counts the ways to put $K$ into the real numbers, and $r_2$ counts the pairs of other ways to put it into the complex numbers.

When you finish the book, you can:

- decide whether an algebraic number is an integer, and find an integral basis and the discriminant of a field of small degree;
- compute the norm of an ideal, and use ideals to solve equations such as $x^2 + 5 = y^3$;
- find how a prime number factors in a number field, from a polynomial modulo $p$ or from a Frobenius element;
- use lattices and Minkowski's theorem to find small elements of ideals;
- compute the class group of a field of small discriminant, with proof;
- find the rank of the group of units, fundamental units in small cases, and the regulator;
- pass between quadratic forms and ideals of quadratic fields, and decide by a congruence which primes are $x^2 + 5y^2$;
- prove the first case of Fermat's Last Theorem for every regular prime;
- prove the class number formula, and use it to compute a class number;
- compute with $p$-adic numbers, use Hensel's lemma, and test an equation over $\mathbb{Q}$ in all completions.

## Who this book is for

The book is for students in the fourth year of university who have finished T1 Elementary Number Theory, A7 Commutative Algebra and N5 Complex Analysis. It is also for adults who learn on their own, with friends or in a study group. Two later books start from it, T5 Local Fields and T8 Diophantine Approximation.

You do not need measure theory, topology beyond metric spaces, elliptic curves or the theory of characters of finite groups. You need these parts of earlier books.

- From A7: its path to this book, which is Chapters 1 to 5 and 10. They give the prime spectrum, localization, Noetherian rings, integral extensions and Dedekind domains. Chapters 1 and 2 of this book use only Chapter 5 of A7. Chapter 10 of A7 is needed from Chapter 3 on.
- From A5: Chapter 1 for the degree, the norm and the trace, and Chapter 4 for separable extensions and the primitive element theorem. You also need Chapter 2 for splitting fields, and Chapters 5 to 7 for finite fields, Galois groups and cyclotomic fields. Section 8.4 gives Hilbert's theorem 90. Sections 10.1, 10.4 and 10.5 give the discriminant, reduction modulo a prime and the statement of Chebotarev's theorem.
- From A4: Chapters 1 to 9. They give ideals and quotients, quadratic rings, unique factorization, irreducible polynomials, and the Smith normal form with stacked bases.
- From T1: its path to this book, which is Chapters 1 to 4 and 6 to 9. They give congruences, quadratic reciprocity, sums of squares, continued fractions, Pell's equation and first Diophantine equations.
- From N5: Section 12.6 for the Riemann zeta function, and before it power series, holomorphic functions and residues.
- From A3: the structure of finite abelian groups in Chapter 8, for Chapter 10.
- From A6: Section 3.4 for the statement of Steinitz's theorem, for Section 3.6.
- From N2 and N3: volumes as integrals, for Chapters 5 and 10, and the completion of a metric space, for Chapter 11.

The closure of this book also holds A1, A2, F1 and N1, and the school volumes except S22. Take the test @sec:t2-are-you-ready first. It takes about 45 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question about numbers, which the chapter answers.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A new idea is first seen in one small field, with numbers that you can check by hand. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the search for an integral basis, the factorization of a prime number, the class group of a field and the digits of a $p$-adic root. The programs are in the folder `examples/T2` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the ring of integers, the finiteness of the class group, Dirichlet's unit theorem and the class number formula. It has no regular primes and no genus theory, so some theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, most of them from papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, most of them because their proofs need the tools of later books. Chebotarev's density theorem and the functional equation of $\zeta_K(s)$ are two of them. The text marks each of them and says where to find its proof. Six chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure. These books are G1 Topology, G6 Riemann Surfaces, T4 Elliptic Curves and C9 Cryptography. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Compute as much as you prove. The general theorems were found from tables of examples, and a small field shows most of the ideas. Find how the primes 2, 3, 5, 7 and 11 factor in each new field that you meet. A few fields come back in many chapters. Test each new definition and each theorem on them.

- $\mathbb{Q}(\sqrt{-5})$, the field of the first lines of this book, with class number 2.
- $\mathbb{Q}(\sqrt{-23})$, with class number 3, and $\mathbb{Q}(\sqrt{-26})$, whose class group explains why $1^2 + 26 = 3^3$.
- $\mathbb{Q}(\sqrt{10})$, a real quadratic field with infinitely many units and class number 2.
- $\mathbb{Q}(\sqrt[3]{2})$ and $\mathbb{Q}(\sqrt[3]{7})$, two cubic fields. The first has class number 1 and the second has class number 3.
- The field of a root of $x^3 - x^2 - 2x - 8$. Dedekind used it to show that a ring of integers need not have the form $\mathbb{Z}[a]$.
- $\mathbb{Q}(\zeta_p)$, the field of the roots of unity of order $p$, where $p$ is a prime.

Many numbers in this book are computed twice, by hand in the text and by a program of the chapter. Do the same: guess the size of an answer, compute it by hand, and then run the program.

## Notation

$K$ is a number field, a finite extension of $\mathbb{Q}$ of degree $n$. When fields are nested, $F \subseteq K \subseteq L$. $\mathcal{O}_K$ is the ring of integers of $K$. An embedding is a homomorphism of $K$ into $\mathbb{C}$, and it is written $\sigma$ or $\tau$. In Chapter 4 the same letters are elements of a Galois group, and in Chapter 10 $\sigma$ is the real part of $s$. There are $r_1$ real embeddings and $r_2$ pairs of complex ones, so $n = r_1 + 2r_2$.

$\operatorname{N}_{L/K}$ and $\operatorname{Tr}_{L/K}$ are the norm and the trace, and they have no index when the lower field is $\mathbb{Q}$. $\operatorname{disc}$ is the discriminant of a basis or of a polynomial, and $d_K$ is the discriminant of the field $K$, with its sign. In Chapter 8, $d$ is a fundamental discriminant and $\chi_d$ is its character.

$\mathfrak{a}$ and $\mathfrak{b}$ are ideals or fractional ideals, and $\operatorname{N}\mathfrak{a}$ is the norm of an ideal, a positive integer. The word "prime" without another word means a prime number of $\mathbb{Z}$. A nonzero prime ideal $\mathfrak{p}$ of $\mathcal{O}_K$ is called a prime of $K$, and $\mathfrak{P}$ is a prime of $L$ over it. $e$, $f$ and $g$ are the ramification index, the residue degree and the number of primes over $p$. The letter $f$ is also a polynomial or a quadratic form, and then its variables are written, as in $f(x)$.

$\operatorname{Cl}(K)$ is the ideal class group and $h_K$ is its order. $\mu_K$ is the group of the roots of unity in $K$ and $w_K$ is its order. T1 uses $\mu$ for the Möbius function. $\varepsilon$ is a unit and $R_K$ is the regulator, and the index $K$ is left out when the field is clear. $\Lambda$ is a lattice in $\mathbb{R}^n$, and $\operatorname{covol}(\Lambda)$ is the volume of its cell. C9 writes $L$ and $\det(L)$ for them. $M_K$ is the Minkowski bound. $\zeta_n$ is a root of unity of order $n$, $\zeta(s)$ is the Riemann zeta function and $\zeta_K(s)$ is the Dedekind zeta function of $K$. $\lvert x \rvert_p$ is the $p$-adic absolute value, $\mathbb{Q}_p$ is the field of $p$-adic numbers and $\mathbb{Z}_p$ is the ring of $p$-adic integers. A reference such as "A7, Section 5.3" points to a section of A7.

## The four parts

Part I, Chapters 1 and 2, is about the integers of number fields. Chapter 1 defines the ring $\mathcal{O}_K$, puts $K$ into the complex numbers, and proves that $\mathcal{O}_K$ has a basis over $\mathbb{Z}$. Chapter 2 uses the norm, the trace and the discriminant to find such a basis, and to prove that no integer is missing.

Part II, Chapters 3 and 4, is about ideals and primes. Chapter 3 factors ideals into primes, defines the norm of an ideal, and uses ideal classes on two equations. Chapter 4 asks how a prime number factors in a larger ring. It finds the answer from a polynomial modulo $p$, shows which primes ramify, and proves quadratic reciprocity by Frobenius elements.

Part III, Chapters 5 to 7, is about lattices, classes and units. Chapter 5 proves Minkowski's theorem on lattice points in convex bodies, and finds a small element in each ideal. Chapter 6 uses it to prove that the class group is finite, and to compute class groups. Chapter 7 proves Dirichlet's theorem on the units, and finds fundamental units.

Part IV, Chapters 8 to 11, goes in four directions. Chapter 8 studies quadratic fields by the binary quadratic forms of Gauss. Chapter 9 studies the fields of roots of unity, and proves the first case of Fermat's Last Theorem for regular primes. Chapter 10 counts ideals and proves the milestone, and then Dirichlet's theorem on primes in progressions. Chapter 11 builds the $p$-adic numbers, and finds all places of a number field.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, except for two sections that one path names. The program of @fig:t2-chapter-graph checks this section by section.

- The milestone: Chapters 1 to 7, then Sections 10.1 to 10.5.
- Fermat's Last Theorem for regular primes: Chapters 1 to 4, then Sections 9.1 to 9.7.
- Quadratic fields: Chapters 1 to 4, then Chapter 8, with Sections 10.1 and 10.7 as a second look. Section 10.7 takes the class number formula of Section 10.5 and the L-functions of Section 10.6 as given.
- The path to T5 Local Fields: Chapters 1 to 8 and 11.
- The path to T8 Diophantine Approximation: Chapters 1 to 8 and Sections 11.1 to 11.7.
- A course of one semester: Chapters 1 to 3, Sections 4.1 to 4.5, and Chapters 5 to 7.
