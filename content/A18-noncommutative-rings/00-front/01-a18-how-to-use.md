---
title: How to use this book
---

A6 studied rings through their modules, and its main theorem said that a ring whose modules all split into simple pieces is a product of matrix rings over division rings. Most rings that occur in algebra and analysis are far from that case. The ring of differential operators with polynomial coefficients is simple over a field of characteristic $0$, but it has no simple module of finite dimension and no minimal left ideal. A free algebra on two letters has left ideals that need infinitely many generators. This book studies such rings. It asks what survives of a ring in a simpler object: a ring of fractions, a primitive quotient, an associated graded ring, a center, or the growth of the dimensions of its pieces. Its main theorem, Goldie's theorem, says that a ring has a semisimple ring of left fractions exactly when it is a semiprime left Goldie ring. So a prime Noetherian ring sits inside a ring $M_n(D)$, and the theorem of Artin and Wedderburn applies again one step away. @fig:a18-chapter-graph shows the twelve chapters and how they depend on each other.

::: figure fig:a18-chapter-graph {fig=a18-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles. The colour of a box gives its part, as the key shows. An arrow from one chapter to another says that the second uses proofs of the first. Arrows that follow from others are left out, so Chapter 8 also uses Chapters 1 and 3 through Chapter 5. Chapter 4, with Goldie's theorem, is the milestone and has a heavy frame.
:::

## Why read it

Rings that do not commute are the language of much of modern mathematics. The Weyl algebra is the algebra of linear differential equations with polynomial coefficients, and the theory of D-modules starts from its modules. Quantum planes are the simplest spaces of noncommutative geometry, and quantum groups act on them. Rings with a polynomial identity are close to their centers, and the theorems of Kaplansky and Posner make them almost commutative. Growth measures the size of an algebra by one number. Each of these subjects has a small example that you can compute by hand, and the book starts each idea with one.

The book also reaches problems that were open until 2026, and problems that are open on 2026-12-29. In July 2026 an explicit polynomial map in three variables was announced. It disproves the Jacobian conjecture in dimension $3$ and, with a short argument of Chapter 1, the conjecture of Dixmier on the Weyl algebras $A_n$ for $n \geq 3$. Chapter 12 states the problems of Köthe and Kaplansky with what is proved, what is claimed and what is open.

When you finish the book, you can:

- compute in $A_n(k)$ in normal form, prove that it is a simple Noetherian domain in characteristic $0$, and explain why the conjecture of Dixmier fails for $n \geq 3$;
- test the Ore condition, build the ring of left fractions and compute in it;
- find the prime ideals and the prime radical of a ring, and prove Levitzki's theorem;
- compute uniform dimensions, prove Goldie's theorem, and embed a prime Noetherian ring in a matrix ring over a division ring;
- prove the density theorem, and use it to prove that a ring is commutative when each $x$ has $x^{n} = x$ for some $n \geq 2$ that may depend on $x$;
- build cyclic algebras from a cyclic extension of fields and decide whether they are division algebras;
- compute in skew polynomial rings, find the center of the quantum plane, and prove that its localization is simple when $q$ is not a root of unity;
- prove the theorems of Amitsur and Levitzki, of Kaplansky and of Shirshov on rings with a polynomial identity;
- build a central polynomial, and prove the theorems of Rowen and Posner;
- compute Gelfand-Kirillov dimensions, and prove that no dimension lies strictly between $1$ and $2$;
- prove Bernstein's inequality, and find the Bernstein-Sato polynomials of simple polynomials;
- say what is proved, what is claimed and what is open on 2026-12-29 about the problems of Köthe and Kaplansky, and check Gardam's unit by hand or by computer.

## Who this book is for

The book is for graduate students who have finished A6 Modules. It is also for adults who work through it on their own, with a pencil and a computer. It is a book of the same level as A7 Commutative Algebra, A9 Lie Algebras and A10 Homological Algebra, and it does not need them.

From A6 you need Chapter 1 on modules, opposite rings and the Weyl algebra $A_1(k)$, Chapter 5 on tensor products of algebras, Chapter 8 on free algebras and Chapter 9 on chain conditions. You also need Chapters 10 to 13 of A6, on semisimple rings, the theorem of Artin and Wedderburn, the Jacobson radical and central simple algebras. You need Chapters 2, 3 and 11 of A4, on quotient rings and prime ideals, rings of fractions and Noetherian rings. You also need the roots of polynomials and the fields with a root, from Chapters 2 and 5 of A4. Chapter 12 uses free groups, presentations and nilpotent groups from Chapters 10 and 11 of A3, and the structure of finitely generated abelian groups from Chapter 8. Zorn's lemma comes from Section 1.4 of A2. The book recalls these results by their names and labels, and it does not prove them again. Take the test @sec:a18-are-you-ready first. It has sixteen questions and takes about an hour. Each answer names the section that teaches the skill.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a small ring from the stock of examples below. Then it gives definitions, theorems with full proofs, and more examples. Before each long proof the text gives its plan in a few lines.
5. Programs. Some sections compute, with a program in the language Go. The programs are in the folder `examples/A18` of the source of the book, with tests that check them. For Chapter 1 they compute products in the Weyl algebras in normal form, brackets and Jacobian determinants of polynomial maps, with exact rational arithmetic.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary, with a table of the symbols of the chapter.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from papers. Every exercise has a solution or a hint at the end of its chapter.

Each chapter has one exercise in Lean, a computer program that checks every step of a proof. F1 teaches how to read Lean. The Lean library Mathlib has the rings of fractions of an Ore set (`OreLocalization`), the Jacobson radical (`Ring.jacobson`), the density theorem (`jacobson_density`) and skew polynomial rings $R[x; \sigma]$ (`SkewPolynomial`). It has no Weyl algebra, and it has no Goldie's theorem and no Gelfand-Kirillov dimension.

## Three words with a fixed meaning

A theorem that the book uses and does not prove is marked **stated**, with its source. The text says at this place that the proof is not given here, and no result with a full proof in this book rests on it.

A result from a preprint that is not refereed is written as "a preprint of X (month and year) claims". The text gives the words "not refereed" and the date on which we last checked the preprint. No theorem of the book rests on such a claim.

The word **open** has a date. "Open on 2026-12-29" means that no proof and no counterexample had been published by that day, as far as we know.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

A small stock of rings comes back in every chapter. It is the Weyl algebras $A_1$ and $A_n$, the quantum plane, the free algebra on two letters, and triangular matrices over a field and over $\mathbb{Z}$. It also has $M_n(\mathbb{Z})$, the skew polynomial ring $K[t; \sigma]$ with $K = k(s)$, the quaternions, and the cyclic algebras of Chapter 6. Last come the group algebras of $\mathbb{Z}^n$, of the Heisenberg group and of the Promislow group, and algebras of words. Before you read a general theorem, test it on one of them. A ring in which you can multiply by hand shows you which hypothesis a proof needs.

Do the small products by hand. The normal form of $\partial^2 x^2$ in $A_1$ takes a minute, and it teaches more than the program does. Use the programs for products of high degree and for the computations with polynomial maps in Section 1.8.

## Notation

Rings are written $R$ and $S$. They have a $1$, and a homomorphism keeps it. A field is $k$, $K$ or $F$, and a division ring is $D$. A module is a left module, and an ideal is a two-sided ideal. A property with a side has its side in its name: left Noetherian, left Ore, left Goldie. A Noetherian ring without a side is Noetherian on both sides. An element is regular when it is a zero divisor on neither side.

$A_n = A_n(k)$ is the $n$-th Weyl algebra, with generators $x_i$ and $\partial_i$, and $[a, b] = ab - ba$. $Z(R)$ is the center of $R$ and $J(R)$ its Jacobson radical. $\ell(X)$ and $r(X)$ are the left and right annihilators of a set $X$. $\operatorname{Nil}_*(R)$ is the prime radical and $\operatorname{Nil}^*(R)$ the upper nilradical. $\operatorname{u.dim} M$ is the uniform dimension of a module $M$. $R[x; \sigma, \delta]$ is a skew polynomial ring, with $x r = \sigma(r) x + \delta(r)$. $k\langle X \rangle$ is the free algebra on a set $X$, and $s_m$ is the standard polynomial of degree $m$. $\operatorname{GK}(A)$ is the Gelfand-Kirillov dimension of an algebra $A$. $d(M)$ and $e(M)$ are the dimension and the multiplicity of a module over $A_n$. $k[G]$ is the group algebra of a group $G$. A reference such as "A6, Section 11.4" points to a section of A6.

## The four parts

Part I, Fractions, has Chapters 1 to 4. Chapter 1 starts with the Weyl algebra and the rings of differential operators and ends with the problem of Dixmier. Chapters 2 to 4 build rings of left fractions by Ore's condition, study prime and semiprime rings, and prove Goldie's theorem. Part II, Structure, has Chapters 5 to 7. It proves Jacobson's density theorem and the structure of primitive rings. It builds division algebras as cyclic algebras and crossed products, and it studies skew polynomial rings and quantum planes. Part III, Identities and growth, has Chapters 8 to 10. It proves the main theorems on rings with a polynomial identity and on central polynomials, and it defines the Gelfand-Kirillov dimension. Part IV, Modules and conjectures, has Chapters 11 and 12. It proves Bernstein's inequality for modules over $A_n$ and studies holonomic modules. It ends with the problem of Köthe and the conjectures of Kaplansky on group rings.

## Reading paths

You can read the book in order. The paths below are shorter.

- The shortest path to Goldie's theorem: Section 2.2, Sections 3.2, 3.3 and 3.5, and Sections 4.2 to 4.6.
- The Weyl algebra: Chapter 1, Sections 2.2 to 2.6, and Chapter 11.
- Rings with a polynomial identity: Sections 3.2, 3.3, 5.2 to 5.5, 8.2 to 8.7 and 9.2 to 9.6, with Section 2.2 for the fractions.
- Growth and quantum planes: Sections 1.2, 2.4, 2.5 and 7.2 to 7.5, and Chapter 10.
- The conjectures: Sections 3.2 to 3.6, Section 8.7 and Chapter 12.
- A course of one semester: Chapters 1 to 5, Sections 7.2 to 7.5 and 8.2 to 8.5, with Chapter 12 as reading.
