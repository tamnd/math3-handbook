---
title: How to use this book
---

Two groups of order 8 are easy to confuse. One is the group $D_4$ of the symmetries of a square. The other is the group $Q_8$ of the quaternions $\pm 1$, $\pm i$, $\pm j$, $\pm k$. Over the complex numbers each of them has four representations of dimension 1 and one irreducible representation $V$ of dimension 2. The two character tables are equal. In both cases $V \otimes V$ is the sum of the four lines. So a person who has only the table cannot tell the groups apart.

Now look at one more thing. One of the four lines in $V \otimes V$ consists of vectors that no group element moves. Swap the two factors of $V \otimes V$. The line goes to itself, and each of its vectors is multiplied by a sign. For $D_4$ the sign is $+1$, and for $Q_8$ it is $-1$. The swap is a map $V \otimes V \to V \otimes V$ between representations. The table does not record it, and the category of representations does.

How much of a group can you find in this way? The answer is all of it. Take the finite-dimensional representations of a finite group $G$, the maps between them and their tensor products. Take also the functor that forgets the action and keeps the space. Then $G$ is the group of all natural automorphisms of this functor that respect the tensor product. This holds over every field. It also holds for groups that are given by polynomial equations, such as $\mathrm{SL}_2$. These theorems are called Tannaka reconstruction, and the last one is in the form of Deligne and Milne (1982). They are the milestone of the book.

A category with a tensor product is a monoidal category. Vector spaces have such a product, and so do sets, graded spaces, braids, the functors from a category to itself, and the representations of a group. The product is associative only up to an isomorphism, and the first chapters show how to calculate in spite of this. The best tool is a picture: a map is a box, an object is a strand, and a tensor product puts two pictures side by side. This book proves that such a picture is a proof. @fig:f14-chapter-graph shows the way.

::: figure fig:f14-chapter-graph {fig=f14-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 10 and 11 prove the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. Often only a few sections of the earlier chapter are needed. For example, the proof of the milestone in Chapter 11 needs only one section of Chapter 8 and one section of Chapter 9.
:::

## Why read it

Many proofs in algebra have the same form. You write a chain of maps between tensor products, you move a bracket, you use a unit, and you hope that no step depends on a choice. Monoidal categories take this work away. A theorem of Mac Lane says that all these choices give the same map, and the string diagrams show the part of the proof that carries an idea. A proof with ten lines of formulas is often one picture in which a strand is pulled straight.

The second reason is that one definition covers many objects. A monoid in the category of sets is a monoid, in abelian groups it is a ring, and in the functors from a category to itself it is a monad. A dual object is a dual space, and it is also an adjoint functor. A category whose sets of morphisms are replaced by distances is a metric space. You prove a theorem once and read it in each of these places.

When you finish the book, you can:

- prove that a diagram of associators and unit maps commutes, and say which diagrams the coherence theorem does not cover;
- replace a long calculation with tensor products by a picture, and say why the picture is a proof;
- check that an algebra is a bialgebra, find its antipode, and compute its group-like elements;
- decide by braids if two composites of braidings are equal in every braided category;
- find the dual of an object, straighten a string, and compute traces and dimensions;
- read a metric space as an enriched category, and use the Yoneda lemma there;
- compute with ends and coends, compose profunctors, and extend a tensor product from a small category to its presheaves;
- turn a coproduct of an algebra into a tensor product of its modules, and back;
- recover a finite group from its representations and their tensor products, over each field;
- prove the theorem of Deligne and Milne on neutral Tannakian categories;
- say what Deligne's theorem of 2002 states, which steps its proof has, and why its hypothesis on growth is needed.

## Who this book is for

The book is for students in the first year of a graduate program who have finished F6 Category Theory and A8 Representations of Finite Groups. It is also for adults who learn on their own. One later volume uses it directly. This is F25 Tensor Categories, which leads on to X7 Topological Field Theory and X12 Quantum Topology.

You do not need Lie groups, schemes, knots or physics. You need these parts of earlier books.

- From F6: Chapters 1 to 6 on categories, functors, equivalences, the Yoneda lemma, limits and adjunctions, and Chapter 10, which introduces monoidal categories. Also Sections 8.2 to 8.4 on monads, Sections 9.2 to 9.5 on abelian categories, and Sections 11.5 and 11.6 on density, ends and coends.
- From A8: Chapters 1 and 2 on representations and Maschke's theorem, Sections 3.2 to 3.4 on characters, and Section 4.4 on tables of small groups. Chapter 9 on Young tableaux is used in Chapter 12. Section 10.3 on the Frobenius-Schur indicator and Section 11.1 on modules in characteristic $p$ are used once each.
- From A6: Chapters 5 and 6 on tensor products and Hom, Sections 8.1 to 8.3 on the tensor, symmetric and exterior algebra, and Chapter 9 on length. Also Section 7.4 on flat modules, Sections 10.2 and 10.3 on semisimple modules, Sections 11.4 and 11.7 on semisimple rings, and Sections 14.3 and 14.4 on Morita's theorem.
- From A2: Chapter 3 on dual spaces and Chapter 11 on tensor products. Section 5.7 on the Jordan-Chevalley decomposition and Sections 12.2 and 12.7 on exterior and symmetric powers are used once or twice.
- From A3: Section 6.3 on transpositions and the sign, and Sections 11.1 to 11.3 on free groups and presentations.
- From N3: Sections 3.1, 3.2 and 3.5 on complete metric spaces, for the last section of Chapter 7.

F6, Chapter 10 states the coherence theorem and gives the idea of its proof. This book has the whole proof, with units. It recalls the definitions of that chapter in a few lines and then uses them, so read F6, Chapter 10 again before you start.

The closure of this book also holds A1, A4, F1, F3, G1 and N1, and school volumes. Take the test @sec:f14-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a question that the chapter answers, on an example that you can hold in your head.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples with numbers. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the test of the pentagon for a finite group, the braid group acting on a free group, and the search for all families of maps that respect the tensor product. The programs are in the folder `examples/F14` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has monoidal, braided, rigid and enriched categories, the coherence theorem, Hopf algebras, Day convolution, and Tannaka reconstruction for finite groups. We found no braid group in it, no comodules, no categorical trace and no Tannakian categories. So the theorems of Chapters 11 and 12 still wait for a proof in Mathlib. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. Two of them are the theorem of Joyal and Street on pictures that move in the plane, and the theorem of Deligne in Chapter 12. The text marks each of them with the word "stated" and names its source. No result with a full proof rests on such a theorem. A few results do rest on one, and each of these names the stated theorem in its first words. When the text says that a question is open, it gives a date.

Chapters 9 and 10 end with a section that shows where the chapter meets another volume. The heading or the first lines of that section name the volume. No later section of this book uses such a section.

## How to read

Draw while you read. For each equation in Chapters 3 to 6 make the picture yourself, from top to bottom, before you look at the one in the book. Then ask three questions.

1. In which category does the equation live, and what is the tensor product there? In sets each element can be copied, and in vector spaces it cannot. Many wrong proofs carry a habit from one category to another.
2. Is a sentence about a property or about a structure? A functor is not monoidal by itself. It becomes monoidal when you choose two families of maps, and the same functor can have several choices.
3. Which side? A dual can stand on the left or on the right, and a braid can cross over or under. The conventions below decide this once for the whole book.

Some objects come back in many chapters. Test each new definition on them.

- Spaces that are graded by a group. They give associators that cannot be removed in Chapter 1, braidings in Chapter 5, and the simplest groups of Chapter 11.
- The group algebra of a finite group and its dual, the functions on the group. They are the first two Hopf algebras.
- The four-dimensional algebra of Sweedler. It is the smallest Hopf algebra in which neither the product nor the coproduct is commutative.
- Relations between sets, where each set is its own dual.
- The odd line. It has the dimension $-1$, and it is the reason why super vector spaces occur in Deligne's theorem.
- The groups $D_4$ and $Q_8$ from the first page.

## Notation

Categories are $\mathcal{C}$, $\mathcal{D}$ and $\mathcal{V}$, as in F6. The tensor product is $\otimes$ and the unit object is $I$. The associator is $\alpha \colon (A \otimes B) \otimes C \to A \otimes (B \otimes C)$, and the unit maps are $\lambda \colon I \otimes A \to A$ and $\rho \colon A \otimes I \to A$. The braiding is $\sigma_{A,B} \colon A \otimes B \to B \otimes A$. A field is $K$. "Monoidal functor" means that the maps $F(A) \otimes F(B) \to F(A \otimes B)$ are isomorphisms. If they are only maps, the functor is lax.

A composite $g \circ f$ means first $f$ and then $g$. In a picture the box of $f$ stands above the box of $g$, so you read from top to bottom. The tensor product goes from left to right. In the picture of $\sigma_{A,B}$ the strand of $A$ goes from the upper left to the lower right, and it lies over the strand of $B$.

The left dual of $X$ is $X^*$, with the evaluation $X^* \otimes X \to I$ and the coevaluation $I \to X \otimes X^*$. This is the convention of the book of Etingof, Gelaki, Nikshych and Ostrik. Other books change the sides, and Mathlib calls the same object a right dual. Comodules are right comodules. With these choices a representation of a group on the left is a comodule on the right, and the text says so where it matters.

The letter $S$ is the antipode of a Hopf algebra, and $S_n$ is the symmetric group. The braid group on $n$ strands is $B_n$. The end and the coend are $\int_c$ and $\int^c$, as in F6. A reference such as "F6, Section 10.4" points to a section of F6.

## The four parts

Part I, Chapters 1 to 3, is on the rules of the calculus. Chapter 1 has the examples, the unit, and associators that no change of notation can remove. Chapter 2 proves Mac Lane's coherence theorem: each formal diagram of associators and unit maps commutes. The proof lets the category act on itself, as in Cayley's theorem for groups. Chapter 3 proves that string diagrams are correct. Two pictures that differ by a move of independent boxes have the same value in every monoidal category, and no other equation holds in all of them.

Part II, Chapters 4 to 6, adds structure inside a monoidal category. Chapter 4 has monoids with their modules, comonoids, and Hopf algebras, which join both. Chapter 5 is on swapping two factors. Its hero is the braid group, and its main theorem says that braids decide each equation between braidings. Chapter 6 is on duals. It proves that every monoidal natural map between monoidal functors is an isomorphism if all objects have duals, and it defines traces and dimensions.

Part III, Chapters 7 and 8, is on two tools. In Chapter 7 the morphisms of a category form an object of another category, and one of the examples is a metric space. Chapter 8 has the calculus of ends and coends. It gives a tensor product of functors and the convolution of Day. Both chapters need only a little of Chapter 1, so you can read them early.

Part IV, Chapters 9 to 12, is on Tannaka reconstruction. Chapter 9 reads the tensor product of representations from a coproduct. Chapter 10 recovers a finite group, and Chapter 11 does the same for affine group schemes over a field. Chapter 12 asks what is left if no functor to vector spaces is given. It explains Deligne's theorem, and it has categories in which an object has the dimension $\frac12$.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the definitions and proofs of its sections use, and the program of @fig:f14-chapter-graph checks this section by section. Some sections also state a result from outside the path, or name one to compare. The statement is enough there.

- The milestone: Sections 1.2, 1.3, 1.5, 1.6, 2.2 to 2.5, 3.2 to 3.4, 4.2 to 4.5 and 4.8. Then read Sections 6.2 to 6.4, 8.2, 9.3 and 11.2 to 11.5.
- Finite groups: Sections 1.2, 1.3, 1.5, 1.6, 2.2 to 2.5, 3.2 to 3.4, 4.2 to 4.5 and 4.8. Then read Sections 6.2 to 6.4, 9.2 and 10.2 to 10.6.
- Pictures: Sections 1.2 to 1.7, 2.2 to 2.5, 3.2 to 3.8, 5.2 to 5.5 and 6.2 to 6.7.
- Hopf algebras: Sections 1.2, 1.3, 1.5, 1.6, 2.2 to 2.5 and 3.2 to 3.4. Then read Chapter 4 and Sections 6.2, 9.2, 9.3 and 9.6.
- Enrichment and coends, a path that you can read first: Sections 1.2 and 1.5, and Chapters 7 and 8.
- The path to F25 Tensor Categories: Chapters 1 to 6, and Sections 8.2 to 8.6, 9.2 to 9.7, 11.4, 12.2 and 12.7.
- A course of one semester: Sections 1.2 to 1.7, 2.2 to 2.5, 3.2 to 3.4, 4.2 to 4.5 and 4.8. Then read Sections 5.2 to 5.6, 6.2 to 6.6, 9.2, 9.3 and 10.2 to 10.6.
