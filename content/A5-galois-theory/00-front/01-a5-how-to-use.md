---
title: How to use this book
---

The quadratic formula solves $x^2 + bx + c = 0$ with one square root. In the sixteenth century, Italian algebraists found formulas for equations of degree 3 and 4 that use square roots and cube roots. For degree 5 nobody found a formula, and in the nineteenth century Ruffini, Abel and Galois showed why. This book proves that the roots of $x^5 - 4x + 2$ cannot be written with $+$, $-$, $\times$, $\div$ and $n$-th roots, starting from the integers. The same ideas show that no construction with ruler and compass doubles a cube or trisects an angle of $60^\circ$. They also show that a field with $q$ elements exists exactly when $q$ is a power of a prime. The tool is the Galois group of a field extension: a finite group, which A3 taught you to study, attached to a field, which A4 taught you to build. Galois's theorem matches the subgroups of this group with the fields between the two ends. @fig:a5-chapter-graph shows the five parts of the book and how they depend on each other.

::: figure fig:a5-chapter-graph {fig=a5-front-chapter-graph width=0.95}
The twelve chapters of this book in five parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. A part also uses every part from which a path of arrows reaches it, so Part IV uses Part II through Part III.
:::

## Why read it

Galois theory turns a question about fields into a question about finite groups, and the group question can be answered. It decides which lengths can be constructed with ruler and compass, and which regular polygons, and it explains Gauss's construction of the regular polygon with 17 sides. It decides which equations can be solved by radicals. It describes every finite field, and the finite fields are the ground on which codes, the cipher AES and much of cryptography are built. It is also the start of algebraic number theory: the group of a polynomial over $\mathbb{Q}$ shows itself again in how the polynomial factors modulo each prime.

When you finish the book, you can:

- compute the degree of a field extension, the minimal polynomial of an element, and inverses, norms and traces in a field $K(\alpha)$;
- build the splitting field of a polynomial and count its automorphisms;
- decide which lengths and which regular polygons can be constructed with ruler and compass, and prove that the cube cannot be doubled and the angle of $60^\circ$ cannot be trisected;
- test a polynomial for multiple roots, and find a primitive element of a finite separable extension;
- construct the field $\mathbb{F}_{p^n}$, find a generator of its multiplicative group, list its subfields, and run a linear feedback shift register;
- prove the fundamental theorem of Galois theory, and draw the lattice of subgroups and the lattice of intermediate fields side by side for $\mathbb{Q}(\sqrt2, \sqrt3)$, $\mathbb{Q}(\sqrt[3]{2}, \omega)$, the splitting field of $x^4 - 2$ and $\mathbb{Q}(\zeta_7)$;
- prove that the cyclotomic polynomial $\Phi_n$ is irreducible over $\mathbb{Q}$, compute the Galois group of $\mathbb{Q}(\zeta_n)$, and construct the regular 17-gon;
- solve the cubic and the quartic by radicals from their Galois groups, and prove Galois's criterion;
- prove that $x^5 - 4x + 2$ is not solvable by radicals, and that the general equation of degree $n \ge 5$ is not;
- compute the Galois group of a cubic or a quartic over $\mathbb{Q}$, and guess the group of any polynomial from its factors modulo primes;
- build an algebraic closure of a field, prove that Liouville's numbers are transcendental, and compute transcendence degrees;
- describe the Galois group of the algebraic closure of $\mathbb{F}_p$ as the profinite integers $\widehat{\mathbb{Z}}$, and state the fundamental theorem for infinite extensions.

## Who this book is for

The book is for students in the third year of university who have finished A4 Rings. It is also for adults who learn on their own and want the theory that answers the classical questions about equations. It is the first book of algebra in the third year, beside A6 Modules and A8 Representations of Finite Groups. A7 Commutative Algebra, T4 Elliptic Curves, D5 Coding Theory, F8 Model Theory and F12 History of Mathematics start from it, and T2 Algebraic Number Theory reaches it through A7.

You need Chapters 1 to 6 and Chapter 10 of A3. They cover groups and subgroups, Lagrange's theorem and the lattice of subgroups, and normal subgroups and quotient groups. They also cover group actions with orbits and stabilizers, Sylow's theorems, the symmetric and alternating groups, and solvable groups. You need Chapters 1 to 6 of A4: rings, ideals, quotient rings, the field $K[x]/(f)$ for an irreducible $f$, the Frobenius map, Euclidean domains, polynomial rings, Gauss's lemma and the tests for irreducible polynomials. You need Chapter 1 of A2, on fields, dimension and the tower law, and the minimal polynomial and the companion matrix of A2, Sections 5.3 and 7.2. You also need the gcd, Euler's function and countable sets from F1, Chapters 8 to 10. Take the test @sec:a5-are-you-ready first. It takes about 40 minutes. Each answer names the section of A2, A3 or A4 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a field that you can compute in, or a small example with numbers, and then gives definitions, theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/A5` of the source of the book, with tests that check them. They compute in fields $\mathbb{Q}(\alpha)$ and $\mathbb{F}_q$, reduce symmetric polynomials, find Gauss periods and cyclotomic polynomials, solve cubics and quartics by their formulas, count real roots, and guess Galois groups from factors modulo primes.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series, and each chapter has one exercise in Lean. F1, Chapter 12 teaches how to read Lean. The Lean library Mathlib has much of Galois theory, but not constructions with ruler and compass, Dedekind's theorem on factors modulo primes or Chebotarev's theorem, so the theorems on these have no Lean proof yet.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Four fields come back in every chapter: $\mathbb{Q}(\sqrt2, \sqrt3)$ of degree 4, $\mathbb{Q}(\sqrt[3]{2}, \omega)$ of degree 6, the fields $\mathbb{Q}(\zeta_n)$ made by the roots of unity, and the finite fields $\mathbb{F}_{p^n}$. Before you read a general theorem, check it on one of them. When a chapter meets a new Galois extension, draw two lattices side by side: the subgroups of its Galois group on the left and its intermediate fields on the right. Write the index on each edge of the first and the degree on each edge of the second. The figures of the book draw them this way.

A computer is useful to check computations in fields of large degree, and the Go programs of the book do most of them. Do the small ones by hand first.

## Notation

Fields are written $K$, $L$, $E$ and $F$, and $L/K$ is a field extension, with $K$ a subfield of $L$. $[L : K]$ is its degree, the dimension of $L$ as a vector space over $K$, as in A2. $K(\alpha)$ is the smallest field that contains $K$ and $\alpha$, and $K[\alpha]$ is the smallest ring that does. $m_\alpha$, or $m_{\alpha, K}$ when the field matters, is the minimal polynomial of an element $\alpha$ over $K$. $N_{L/K}$ and $\operatorname{Tr}_{L/K}$ are the field norm and the field trace. $\operatorname{Aut}(L/K)$ is the group of automorphisms of $L$ that fix $K$, and $\operatorname{Gal}(L/K)$ is the same group when $L/K$ is a Galois extension. $\operatorname{Gal}(f)$ is the Galois group of a polynomial $f$, a group of permutations of its roots. $L^H$ is the fixed field of a group $H$ of automorphisms of $L$.

$\mathbb{F}_q$ is the field with $q$ elements, and $\operatorname{Frob}$ is the Frobenius map $x \mapsto x^p$, as in A4. $\zeta_n$ is a primitive $n$-th root of unity, $e^{2\pi i/n}$ when we work in $\mathbb{C}$, and $\omega = \zeta_3$. $\Phi_n$ is the $n$-th cyclotomic polynomial, and $\varphi$ is Euler's function. $\mathbb{Z}/n$ is the ring of integers modulo $n$, and $(\mathbb{Z}/n)^\times$ is its group of units, as in A3 and A4. $S_n$, $A_n$, $D_n$ and $V_4$ are the symmetric, alternating, dihedral and Klein four groups of A3. $\Delta(f)$ is the discriminant of a polynomial, and $\overline{K}$ is an algebraic closure of $K$. $\mathbb{Z}_p$ is the ring of $p$-adic integers and $\widehat{\mathbb{Z}}$ is the ring of profinite integers. A reference such as "A3, Section 10.3" points to a section of A3.

## The five parts

Part I, Chapters 1 to 3, gives the language of fields: field extensions and their degrees, algebraic elements and minimal polynomials, splitting fields and symmetric polynomials, and the first application, constructions with ruler and compass. Part II, Chapters 4 and 5, gives the two conditions that a Galois extension needs, separability and normality, and builds every finite field. Part III, Chapters 6 and 7, proves the fundamental theorem of Galois theory and works it out for the fields of roots of unity. Part IV, Chapters 8 to 10, is about equations: Kummer extensions and Galois's criterion for solving by radicals, the insolvability of the quintic, and the computation of Galois groups. Part V, Chapters 11 and 12, goes beyond finite extensions, to algebraic closures and transcendental numbers, and to the infinite Galois groups that later books on number theory study.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core, for every reader: Chapters 1, 2, 4 and 6.
- The classical problems: the core, then Chapters 3, 7, 8 and 9.
- The path to finite fields and coding (D5): Chapters 1, 2, 4, 5, 6 and 7.
- The path to number theory (T2 and T4): the core, then Chapters 5, 7, 10 and 12.
- The path to commutative algebra and model theory (A7 and F8): the core, then Chapters 5 and 11. For A7, also read Sections 12.1 and 12.2, on the algebraic closure of a finite field and on inverse limits.
- A course of one semester: Chapters 1 to 4 and 6 to 9.
