---
title: How to use this book
---

Write down the axioms of a vector space over $\mathbb{Q}$ that is not zero. How many countable spaces of this kind are there, if we count isomorphic ones as one? A space is determined by its dimension, and the dimension can be 1, 2, 3 and so on, or countably infinite. So there are infinitely many. Now ask for the spaces that have as many elements as $\mathbb{R}$. A basis of such a space also has as many elements as $\mathbb{R}$, so there is exactly one.

Ask the same two questions about dense linear orders without endpoints. The answers change places. Cantor proved that $(\mathbb{Q}, <)$ is the only countable one. Among the orders with as many elements as $\mathbb{R}$ there are infinitely many that are not isomorphic. For a set without any structure both answers are 1. In these examples the answer is the same for all uncountable sizes: one model of each such size, or many models of each. In 1954 Łoś asked if this is always so. Can a list of axioms have one model of one uncountable size and two models of the next one?

Morley proved in 1965 that it cannot, if the language is countable and the axioms decide each sentence. Nothing in the question mentions a dimension. Yet the proof shows that each theory with one model of an uncountable size hides one. In each of its models there is a set that behaves like a line. Points of the line can be independent, and a basis of the line determines the model, as a basis determines a vector space. This theorem is the milestone of the book. @fig:f8-chapter-graph shows the thirteen chapters and the way to it.

::: figure fig:f8-chapter-graph {fig=f8-front-chapter-graph width=0.95}
The thirteen chapters of this book, with short titles, in frames for the five parts. The shaded Chapter 11 has the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

A logic course looks at one formula and asks if it is true or if it has a proof. This book looks at all the models of a theory at the same time. It asks which elements they can have, which sets a formula can cut out of them, and how many models there are. These questions belong to logic, but their answers are often theorems of algebra, geometry and combinatorics.

Here are three examples. Take a sentence about addition and multiplication. If it is true in $\mathbb{C}$, it is true in each algebraically closed field of characteristic $p$, for all primes $p$ except finitely many. Chapter 5 proves this, and it uses finite fields to prove a theorem on maps of $\mathbb{C}^n$. A polynomial in several variables with real coefficients that is nowhere negative is a sum of squares of quotients of polynomials. That was Hilbert's seventeenth problem, and in Chapter 6 a short argument with models solves it. The third example is about finite graphs. In at least 99.8 percent of the graphs on the vertices 1 to 50, each two vertices have a common neighbor. Chapter 9 proves that each first-order sentence about graphs is true in almost all large finite graphs or in almost none, and that one infinite graph decides which.

When you finish the book, you can:

- use compactness to pass from finite pieces to an infinite object, and to find a model with an element that you want;
- prove quantifier elimination for a theory with one test, and read from it which sets are definable;
- move a statement between $\mathbb{C}$ and fields of large characteristic, and between $\mathbb{R}$ and all real closed fields;
- decide by an algorithm if a sentence about real numbers, or about integers with addition, is true;
- describe the elements that a model could have by their types, realize the types in a large model, and omit them in a small one;
- count the countable models of a theory in the standard examples, and explain why the number is never two;
- build an infinite structure from its finite pieces;
- compute the Morley rank of a definable set, and prove that an infinite field in which each formula has a rank is algebraically closed;
- prove Morley's theorem with all its steps;
- recognize a stable formula, and explain what independence over a model means;
- cut a set that is definable in an o-minimal structure into cells, and find its dimension and its Euler characteristic.

## Who this book is for

The book is for students in the first year of a graduate program who have finished F2 Logic, F3 Set Theory and A5 Galois Theory. Adults who study at home can use it too, since every exercise has a solution or a hint. Two later volumes start from it: F18 O-Minimality and Diophantine Geometry, and F19 Stability and Neostability.

You need these parts of earlier books.

- From F2: languages, structures and truth in Chapter 5, and compactness, ultraproducts and elementary substructures in Chapter 8. Chapter 9 of F2 has complete theories, the test of Vaught and the first quantifier elimination. Chapters 7 and 9 of this book also use Boolean algebras from Sections 2.3 to 2.5 of F2. Chapter 8 uses the construction of a model from witnesses in Chapter 7 of F2, and Chapter 10 uses König's lemma from its Section 4.6. Section 4.6 of this book needs Presburger arithmetic from Section 10.6 of F2, and Section 8.9 needs Peano arithmetic and the incompleteness theorems from Chapters 10 and 11 of F2.
- From F3: sums, products and powers of cardinals in Chapter 6, and the lemma of Zorn in Section 7.3. Cofinalities are in Sections 8.1 to 8.3, ultrafilters in Sections 9.1 to 9.3, and recursion on ordinals in Section 4.3.
- From A5: extensions and degrees in Chapter 1, symmetric polynomials in Section 2.7, finite fields in Chapter 5, and algebraic closures and transcendence degree in Chapter 11. Chapters 6 and 10 also use Galois theory from Chapters 4 and 6 of A5, and Section 10.9 uses Section 8.4 of A5.
- From books that these three need: ordered fields, limits and the intermediate value theorem from N1, bases of vector spaces from A2, and polynomial rings and ideals from A4. Of A3 you need the theorems of Sylow and abelian groups with finitely many generators.

You do not need topology, probability or algebraic geometry. The book does not prove the completeness theorem, compactness, or the theorem of Łoś again. It recalls what they say and names the section of F2 that proves them. Take the test @sec:f8-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A small and concrete question: two orders, one graph, one polynomial or one table. The question comes back when the theorem that answers it is there.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each new notion is shown at once in the same few examples. Then come the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Chapters 4, 5, 6, 8, 9 and 13 have programs in the language Go. They decide sentences, project sets, count types, build graphs and count cells. They are in the folder `examples/F8` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has first-order languages, ultraproducts, compactness and the test of Vaught. At the end of 2026 it had no Morley rank and no theory of forking. The notes of many chapters name the parts of Mathlib that belong to the chapter. Boxes with the name "In Lean" stand after some statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Each chapter has at most one exercise in Lean, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, and most of them guide you through a proof. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. Examples are Shelah's theorem for uncountable languages in Section 11.9, and Wilkie's theorem on the exponential function in Section 13.8. The text marks each of them and says where to find its proof, and no proof of this book uses them.

Some old questions of this subject saw new work while the book was written. A result that exists only as a preprint is called a claim here. The text gives its date and a link, and it says that no referee has checked it. No theorem of this book is such a claim, and no proof uses one.

## How to read

Take a pencil, and test each new notion on the examples below before you read its first theorem.

Three habits help.

First, ask which formulas are allowed. A set that you can see is not always a set that a formula can define. In $(\mathbb{R}, <)$ no formula defines the set of the integers. In the field $\mathbb{C}$ no formula defines $\mathbb{R}$, and in the field $\mathbb{R}$ the order can be defined by "the difference is a square".

Second, ask where an element lives. A description such as "larger than each integer" may have no solution in one model and a solution in a larger one. Before you use an element, say which model has it.

Third, read the hypotheses on the theory and on the language. Some theorems need a countable language, some need a complete theory, and some need infinite models. Each statement says which of these it uses, and the exercises show what goes wrong without them.

A few structures come back in many chapters. Test each new theorem on them.

- An infinite set with no structure at all, where a formula sees only which elements are equal.
- An infinite vector space over a field, where dimension is the dimension of linear algebra.
- The order of the rational numbers, where each type is a cut.
- An algebraically closed field, where formulas talk about polynomial equations.
- The field of the real numbers with its order, from Chapter 6 on.
- The random graph, from Chapter 8 on, which contains each finite graph.

## Notation

$\mathcal{L}$ is a language, and $|\mathcal{L}|$ is the number of its formulas, which is at least $\aleph_0$. Structures are $\mathfrak{M}$ and $\mathfrak{N}$, and their universes are $M$ and $N$. F2 uses the letters $\mathfrak{A}$ and $A$ for these. In this book $A$ and $B$ are sets of parameters, and $a$, $b$, $c$ are elements or finite tuples of elements. $T$ is a theory, which is a set of sentences.

$\mathfrak{M} \equiv \mathfrak{N}$ says that the same sentences are true in both structures, and $\mathfrak{M} \preccurlyeq \mathfrak{N}$ says that $\mathfrak{M}$ is an elementary substructure of $\mathfrak{N}$. The set that $\varphi$ defines in $\mathfrak{M}$ is $\varphi(\mathfrak{M})$. "Definable" means definable with parameters. If the parameters have to come from a set $A$, the text says "over $A$".

$\operatorname{tp}(a/A)$ is the type of $a$ over $A$, which is the set of all formulas with parameters from $A$ that are true of $a$. $S_n(A)$ is the set of all complete types over $A$ in $n$ variables. $\operatorname{acl}(A)$ is the algebraic closure of $A$ in a structure and $\operatorname{dcl}(A)$ is the definable closure. $\operatorname{MR}$ is the Morley rank.

The theories with short names are $\operatorname{DLO}$ for dense linear orders without endpoints, $\operatorname{ACF}$ for algebraically closed fields, $\operatorname{ACF}_p$ for those of characteristic $p$, and $\operatorname{RCF}$ for real closed fields. "Countable" means finite or of size $\aleph_0$. A reference such as "F2, Section 8.3" points to a section of F2.

## The five parts

Part I, Chapters 1 to 3, has the tools. Chapter 1 compares structures of different sizes, and it states the milestone. Chapter 2 finds models by compactness and studies which theories have axioms of a simple form. Chapter 3 builds models as ultraproducts, among them a field that behaves like a finite field of infinite size.

Part II, Chapters 4 to 6, finds out what formulas can define. Chapter 4 has the test for quantifier elimination and an algorithm for the integers with addition. Chapter 5 treats algebraically closed fields, and Chapter 6 does the same for the real numbers and proves Tarski's theorem.

Part III, Chapters 7 to 9, is about types and countable models. Chapter 7 describes possible elements by types and builds models that realize many of them. Chapter 8 omits types, and it counts countable models. Chapter 9 builds structures from finite pieces and proves the zero-one law for finite graphs.

Part IV, Chapters 10 and 11, is the way to the milestone. Chapter 10 measures definable sets by a rank and finds the sets that behave like a line. Chapter 11 proves Morley's theorem.

Part V, Chapters 12 and 13, enters two worlds in which formulas behave well. Chapter 12 forbids formulas that order an infinite set, and it finds a notion of independence. Chapter 13 allows an order, but it wants each definable subset of the line to be a finite union of points and intervals. The planned volumes F18 and F19 go on from there.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the main results of its sections use, and the program of @fig:f8-chapter-graph checks this section by section. Some examples, remarks and side results point to a section outside the path. You can skip them.

- The shortest path to the milestone: Sections 1.1 to 1.8, 2.1, 2.2, 2.8, 2.9, 4.1 to 4.3 and 4.5. Then come Sections 5.1 to 5.3, 5.5, 7.1 to 7.3, 7.5, 7.6, 8.1 to 8.4, 10.1 to 10.6 and 11.1 to 11.8.
- Fields and algebra: Sections 1.1 to 1.4, 1.6 to 1.9, 3.1 to 3.3, 3.5, 3.7 and 4.1 to 4.3. Then come Chapters 5 and 6.
- Graphs and combinatorics: Sections 1.1 to 1.7, 2.1, 2.2, 2.8, 2.9, 3.1 to 3.3, 3.5 and 3.7. Then come Sections 4.1 to 4.3, 4.5, 5.1 to 5.3, 7.1 to 7.6, 7.9 and 8.1 to 8.6. Last come Chapter 9 and Sections 12.1 to 12.3 and 12.9.
- The path to F18 O-Minimality and Diophantine Geometry: Sections 1.1 to 1.4, 1.6 to 1.9, 4.1 to 4.3 and 4.5. Then come Sections 5.1 to 5.4, 6.1 to 6.7 and 6.9, and Chapter 13.
- The path to F19 Stability and Neostability: Chapter 1, and Sections 2.1, 2.2, 2.8, 2.9, 4.1 to 4.3 and 4.5. Then come Sections 5.1 to 5.3, 5.5, 7.1 to 7.7, 7.9, 8.1 to 8.8 and 9.1 to 9.6. Last come Sections 10.1 to 10.7 and 11.1 to 11.8, and Chapter 12.
- A course of one semester: the shortest path to the milestone. Add Sections 3.1 to 3.3, 3.5, 3.7, 4.6, 5.4, 5.6, 5.8 and 5.9.
