---
title: How to use this book
---

In F1 you used sets as the language of mathematics: a function is a set of pairs, a relation is a subset of a product, and the real numbers form a set. F1 took the sets on trust, and it met the first signs of trouble in Russell's paradox and in Cantor's theorem that no set is as large as its power set. This book makes the sets themselves the object of study. It starts from a short list of axioms, the axioms of Zermelo-Fraenkel set theory with choice (ZFC), and builds all of the numbers of F1 inside them. Then it measures the infinite with two kinds of numbers. Ordinals count the steps of a process that goes on past every natural number, and cardinals measure the size of a set. The book ends at the arithmetic of infinite cardinals: $\kappa \cdot \kappa = \kappa$ for each infinite cardinal $\kappa$, and König's theorem, which shows that the continuum $2^{\aleph_0}$ is not $\aleph_\omega$. @fig:f3-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:f3-chapter-graph {fig=f3-front-chapter-graph width=0.95}
The eleven chapters of this book in four parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Each part uses all the parts before it.
:::

## Why read it

Set theory is the floor on which the rest of mathematics stands. An analyst who takes a maximal ideal uses the axiom of choice. So does an algebraist who takes a basis of an infinite-dimensional vector space, and a topologist who takes a product of infinitely many compact spaces. In each case the proof uses the form of choice called Zorn's lemma, which Chapter 7 proves. When a proof goes on "and so on" past the natural numbers, it uses the transfinite recursion of Chapter 4. A library of formal mathematics such as Mathlib defines ordinals and cardinals as this book does, and the last section of each chapter shows them. Later books on forcing, model theory and the foundations of mathematics start here.

When you finish the book, you can:

- state the axioms of ZFC, tell why each one is there, and build pairs, functions and the number systems $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$ as sets;
- prove that each well-ordered set is isomorphic to exactly one ordinal, and tell successor ordinals from limit ordinals;
- prove statements by transfinite induction, and define functions by transfinite recursion;
- add, multiply and raise ordinals to powers, write an ordinal below $\varepsilon_0$ in Cantor normal form, and prove Goodstein's theorem;
- define cardinals as initial ordinals, and prove $\kappa \cdot \kappa = \kappa$ for each infinite cardinal $\kappa$;
- prove that the axiom of choice, the well-ordering theorem and Zorn's lemma are equivalent, and use Zorn's lemma in algebra and analysis;
- compute cofinalities, tell regular cardinals from singular cardinals, prove König's theorem and derive $2^{\aleph_0} \ne \aleph_\omega$;
- work with filters and ultrafilters on a set, and with closed unbounded and stationary sets, and prove Fodor's lemma;
- describe the cumulative hierarchy $V_\alpha$ and the rank of a set, and prove the reflection principle;
- read and write the statements of this book in Lean with the Mathlib types `Set`, `Ordinal`, `Cardinal` and `ZFSet`.

## Who this book is for

The book is for students in the second year of university who have finished F1 Proofs. It is also for adults who learn on their own and want to know what the infinite sets of mathematics are made of. F9 Forcing and the later books on set theory start from it, and many other books cite its Chapter 7 for Zorn's lemma.

You need all of F1. This book uses six of its chapters most. They are Chapter 4 on sets, Chapters 5 and 6 on functions and relations, Chapter 7 on induction and recursion, Chapter 10 on cardinality, and Chapter 11 on the Peano system. The Lean sections use Chapter 12. Many readers have also read F2 Logic, A2 Advanced Linear Algebra and F4 Formal Mathematics. This book does not need them, but it says where they meet it. Take the test @sec:f3-are-you-ready first. It takes about 40 minutes. Each answer names the section of F1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of F1 that the chapter uses.
4. The sections. Each section starts with a small example that you can check by hand or with a program: a set of three elements drawn as a tree, a well-order of five points, an ordinal below $\omega^2$. Then it gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/F3` of the source of the book, with tests that check them. They code the hereditarily finite sets by natural numbers, check well-orders and compute with ordinals in Cantor normal form. They also run Goodstein sequences, list pairs with the pairing function of Chapter 6, and test filters and closed unbounded sets on small cases.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. A section in Lean at the end of the chapter. It shows how Mathlib states the results of the chapter, and the text explains each line. You can read it without running Lean, and you can skip it with no loss for the rest of the book. Each listing was checked with Lean 4 and Mathlib.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Proofs are the main content of this book. Many of them are proofs by transfinite induction, and many build an object in stages, one stage for each ordinal. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Test each definition on small cases. The finite sets $0 = \emptyset$, $1 = \{0\}$, $2 = \{0, 1\}$ and the first infinite ordinals $\omega$, $\omega + 1$, $\omega \cdot 2$ and $\omega^2$ show most of the ideas of the book. Draw them as trees or as rows of points, and check each new theorem on them before you read its proof. The Go programs of the book check the larger cases.

Keep two questions apart: what the axioms prove, and what is true of the sets that you picture. Some statements, such as the continuum hypothesis, cannot be decided from the axioms of ZFC. The book says where such a statement occurs, and F9 Forcing proves that it cannot be decided.

## Notation

Sets are written $a$, $b$, $x$, $y$, $A$ and $B$. Classes, such as the class $\mathbf{V}$ of all sets and the class $\mathbf{Ord}$ of all ordinals, are written in bold. The signs $\in$ and $=$ are the only symbols of the language of set theory. The signs $\subseteq$, $\emptyset$, $\{x, y\}$, $\bigcup x$ and $\mathcal{P}(x)$ are abbreviations, and Chapter 1 defines them.

Ordinals are $\alpha$, $\beta$, $\gamma$ and $\delta$, with $\lambda$ for a limit ordinal. The least infinite ordinal is $\omega$, and Chapter 2 shows that it is the set $\mathbb{N}$ of F1. The successor of an ordinal $\alpha$ is $\alpha + 1 = \alpha \cup \{\alpha\}$. Cardinals are $\kappa$, $\lambda$ and $\mu$, and the text says when $\lambda$ is a cardinal and not a limit ordinal. The successor cardinal of $\kappa$ is $\kappa^+$. $|A|$ is the cardinal of $A$, and the signs $A \preceq B$ and $A \approx B$ of F1 keep their meaning. Ordinal arithmetic and cardinal arithmetic use the same signs. From Chapter 6 on, each formula with both kinds says which arithmetic it uses, and ordinal powers are written $\omega^\alpha$ and cardinal powers $\kappa^\lambda$.

$\operatorname{cf} \alpha$ is the cofinality of $\alpha$. The alephs $\aleph_\alpha$ are the infinite cardinals in order, and $\omega_\alpha$ is $\aleph_\alpha$ seen as an ordinal. The beth numbers are $\beth_\alpha$, and $\mathfrak{c} = 2^{\aleph_0}$ is the cardinal of $\mathbb{R}$. $V_\alpha$ is a stage of the cumulative hierarchy and $\operatorname{rank}(x)$ is the rank of the set $x$. Mathlib writes `#α` for the cardinal of a type, and `ℵ_ o`, `ω_ o`, `ℶ_ o` and `𝔠` for the alephs, initial ordinals, beth numbers and the continuum; the Lean sections say so. A reference such as "F1, Section 10.6" points to a section of F1.

## The four parts

Part I, Chapters 1 and 2, gives the axioms. It starts from the paradoxes of naive set theory and states the axioms of ZFC one at a time, with the sets that each one makes. Then it builds ordered pairs, functions and the natural numbers as sets. Part II, Chapters 3 to 5, studies the ordinals: well-orders and their order types, transfinite induction and recursion, and the arithmetic of ordinals with the Cantor normal form and Goodstein's theorem. Part III, Chapters 6 to 8, studies the cardinals: the alephs, the equation $\kappa \cdot \kappa = \kappa$, the axiom of choice with its equivalent forms, cofinality and König's theorem. Part IV, Chapters 9 to 11, goes past the cardinals. It studies filters, closed unbounded sets and stationary sets, then the cumulative hierarchy with the rank of a set and the reflection principle, and last the sets of Lean and Mathlib.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1 to 3, Sections 4.1 to 4.4 and 5.1 to 5.5, Chapters 6 and 7, and Sections 8.1 to 8.4.
- The path to the milestone, $\kappa \cdot \kappa = \kappa$ and König's theorem. Sections 1.1 to 1.6 and 2.4 to 2.6, and Chapter 3. Then Sections 4.1 to 4.4, 6.1 to 6.4, 7.1 to 7.4 and 8.1 to 8.4.
- The path for analysis and algebra, with the axiom of choice and Zorn's lemma. Section 1.6, Sections 3.1 to 3.4 and 4.1 to 4.3, Chapter 7, and Sections 9.1 to 9.3.
- The path to F9 Forcing: Chapters 1 to 4, Sections 5.1 to 5.5, Chapters 6 to 8, Sections 9.1 to 9.7, and Chapter 10. The Lean chapter of F9 also uses Section 11.5.
- The Lean path: Sections 1.8, 2.8, 3.8, 5.8, 6.8, 7.7 and 8.7, and Chapter 11, after F1, Chapter 12.
