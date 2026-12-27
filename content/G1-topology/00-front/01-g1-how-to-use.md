---
title: How to use this book
---

In N3 you studied metric spaces. A distance gave the open balls, the open balls gave the open sets, and the open sets gave convergence, continuity, compactness and connectedness. Many of the proofs of N3 use only three facts about the open sets. The empty set and the whole space are open, a union of open sets is open, and an intersection of two open sets is open. This book takes these three facts as axioms. A set with a family of subsets that satisfies them is a topological space, and the book asks which theorems of N3 stay true in a topological space and which need more. The answer gives a ladder of conditions on a space, from the weakest to metrizability. The book ends at the milestone of Chapter 9, Tychonoff's theorem: any product of compact spaces is compact. The proof uses ultrafilters, and the theorem is equivalent to the axiom of choice of F3. @fig:g1-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:g1-chapter-graph {fig=g1-front-chapter-graph width=0.95}
The twelve chapters of this book in four parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Each part uses all the parts before it.
:::

## Why read it

Topology is the language of continuity. Analysis uses it for spaces of functions, where no single distance gives the right convergence. Geometry uses it for surfaces and manifolds, which are made by gluing pieces of the plane. Algebra uses it for groups such as the circle and the matrix groups, and logic uses it for spaces of ultrafilters. In each case the same short list of ideas does the work: open sets, continuous maps, products and quotients, compactness and connectedness. A library of formal mathematics such as Mathlib states all of its limits with these ideas, with filters as the main tool, and the Lean exercise of each chapter shows how.

When you finish the book, you can:

- define a topology by open sets, closed sets, a closure operator, neighbourhoods, a basis or a subbasis, and pass between them;
- build subspaces, products, quotients and spaces glued from pieces, and prove that maps are continuous by universal properties;
- prove that a space is connected, path-connected, compact or locally compact, and use these properties to tell spaces apart;
- place a space on the ladder of countability and separation axioms, and give a counterexample for each step that fails;
- prove the Urysohn lemma and the Tietze extension theorem, and use partitions of unity;
- work with nets and filters where sequences are not enough, and characterize compactness by ultrafilters;
- prove Tychonoff's theorem with ultrafilters, and say what it costs in choice;
- prove the Urysohn metrization theorem, and state the Nagata-Smirnov theorem and Stone's theorem;
- say which spaces are completely metrizable or Polish, and use the Baire theorem in locally compact spaces;
- give a space of continuous maps the right topology, and use the exponential law and the general Ascoli theorem.

## Who this book is for

The book is for students in the second year of university who have finished N3 Real Analysis and F3 Set Theory. It is also for adults who learn on their own and want the general frame of the spaces that they met in analysis. G5 Algebraic Topology, G4 Manifolds, N6 Measure and F6 Category Theory start from it.

From N3 you need Chapters 2 to 6 most: open and closed sets, completeness, compactness, continuity and connectedness in metric spaces. Chapter 11 of this book uses N3, Chapters 3 and 9 on completeness and the Baire theorem. Chapter 12 uses N3, Chapters 7 and 10 on uniform convergence and the Arzelà-Ascoli theorem. From F3 you need the ordinals and the first uncountable ordinal $\omega_1$ (Chapters 3 and 6) and the cardinals of $\mathbb{R}$ and of its power set (Chapter 6). You also need the axiom of choice with Zorn's lemma (Chapter 7). Chapters 8 and 9 also use the filters and ultrafilters on a set of F3, Chapter 9. Many readers have also read N2 Multivariable Calculus and F2 Logic. This book does not need them, but its Link sections say where they meet it. Take the test @sec:g1-are-you-ready first. It takes about 50 minutes. Each answer names the section of N3 or F3 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book, of N3 and of F3 that the chapter uses.
4. The sections. Each section starts with a small example that you can check by hand: a topology on three points, a subset of the plane, a square with its edges glued. Then it gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/G1` of the source of the book, with tests that check them. They list all the topologies on a finite set, find the orbit of a set under closure and complement, sort finite spaces by the separation axioms, and compute a Urysohn function on a grid.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.
10. One exercise in Lean. It asks you to state a result of the chapter in Mathlib and prove it, and its solution is a short proof that was checked with Lean 4 and Mathlib. You can skip these exercises with no loss for the rest of the book.

## How to read

Proofs are the main content of this book. Most of them are short, and most of them follow from the definitions with one idea. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Test each definition on small spaces. A topology on two or three points, the real line with its usual topology, the cofinite topology on $\mathbb{N}$ and the ordinal space $[0, \omega_1)$ show most of the ideas of the book. Draw pictures: a space as a region of the plane, an open set as a region with a dashed edge, a quotient as a shape with its edges glued. Then check each picture against the definition, since a picture can hide a case.

Keep a list of counterexamples. Much of topology is the knowledge of which conditions imply which, and each implication that fails has a space that shows it. Chapter 6 collects these spaces in one table.

## Notation

Spaces are $X$, $Y$ and $Z$, and their points are $x$, $y$ and $z$. A topology is $\mathcal{T}$, and $(X, \mathcal{T})$ is a topological space; the text writes $X$ when the topology is clear. Families of sets are written in script letters, as $\mathcal{B}$ for a basis and $\mathcal{U}$ for an open cover. $\overline{A}$ or $\operatorname{cl} A$ is the closure of $A$, $\operatorname{int} A$ its interior and $\partial A$ its boundary. $\mathcal{N}(x)$ is the family of neighbourhoods of $x$, and it is also the neighbourhood filter of $x$ from Chapter 8.

$\prod_{i \in I} X_i$ is the product of a family of spaces, with projections $\pi_i$, and $X^I$ is the product of copies of $X$. $X / {\sim}$ is the quotient of $X$ by an equivalence relation, and $X / A$ is the quotient that collapses the subset $A$ to a point. $S^n$ is the unit sphere in $\mathbb{R}^{n+1}$, $D^n$ is the closed unit ball in $\mathbb{R}^n$ and $\mathbb{R}P^n$ is the real projective space. $C(X, Y)$ is the set of continuous maps from $X$ to $Y$, and the text says which topology it has. $\omega_1$ is the first uncountable ordinal of F3, and $\beta X$ is the Stone-Čech compactification of Chapter 9.

Mathlib writes `TopologicalSpace X` for a topology on a type `X`, `IsOpen s` for an open set, `closure s` for the closure, `𝓝 x` for the neighbourhood filter and `Continuous f` for a continuous map. The Lean exercises say what each name means. A reference such as "N3, Section 2.3" points to a section of N3.

## The four parts

Part I, Chapters 1 to 3, gives the spaces and the maps. It states the axioms of a topology in five equivalent forms and defines continuous maps and homeomorphisms. Then it builds new spaces from old ones as subspaces, products and quotients, with the torus, the Möbius band and the projective plane as examples. Part II, Chapters 4 to 7, studies the properties of spaces: connectedness, compactness, the countability axioms and the separation axioms. It ends with the two theorems that make continuous functions on a normal space, the Urysohn lemma and the Tietze extension theorem. Part III, Chapters 8 and 9, replaces sequences by nets and filters, characterizes compactness by ultrafilters, and proves Tychonoff's theorem with the Stone-Čech compactification as its main use. Part IV, Chapters 10 to 12, comes back to metric spaces. It asks which spaces are metrizable, which are completely metrizable, and which topology a space of continuous maps should have.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The path to the milestone, Tychonoff's theorem: Chapters 1 to 3 and 5, then Chapters 8 and 9.
- The path to manifolds and algebraic topology (G4 and G5): Chapters 1 to 7, then Sections 10.1, 10.2 and 10.4, and Section 12.4.
- The path to measure and functional analysis (N6 and N7): Chapters 1 to 3, Chapters 5 to 7, Chapter 9, and Chapters 11 and 12.
- The path for a reader who knows metric spaces well: Chapters 1 to 3 quickly, then Chapters 6 to 12.
