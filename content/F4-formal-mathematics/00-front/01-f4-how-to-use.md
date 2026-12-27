---
title: How to use this book
---

A1 proves that a linear map from a space of dimension 5 onto a space of dimension 3 has a kernel of dimension 2. The proof takes half a page, and you checked each line of it yourself. A proof in a research paper can take a hundred pages, and it uses a thousand pages of other papers. Who checks all of that? A proof assistant is a computer program that checks every step of a proof, down to the axioms. This book teaches you to state and prove mathematics in the proof assistant Lean 4, with its library of mathematics, Mathlib. At the end of Part III, you prove the rank-nullity theorem of A1 in Lean, from the definitions to the last step. @fig:f4-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:f4-chapter-graph {fig=f4-front-chapter-graph width=0.95}
The eleven chapters of this book in four parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Parts III and IV both start from Part II, and Part II starts from Part I.
:::

## Why read it

F1 gave you a first look at Lean: a short section at the end of most chapters, and all of Chapter 12. There you read and wrote short proofs. This book goes further in three ways. It shows what the objects of Lean are: terms, types, propositions, inductive types, structures and classes. It shows how to work in a library of more than 100 000 definitions and 250 000 theorems. You learn how it is laid out, how its names are made, and how to find a lemma in it. It shows how a large formal proof is planned and shared among many people.

Formal proofs are now part of research. The proof of the Kepler conjecture on the packing of spheres, the four colour theorem and a central theorem of condensed mathematics were all checked by proof assistants. Each later book of this series ties its theorems to Lean proofs, and this book teaches you to read and write those proofs.

When you finish the book, you can:

- install Lean 4 and Mathlib, read the goal state and the error messages, and get help;
- read any term, type and proposition, and say why a proof is a term whose type is its statement;
- define inductive types and functions by recursion, and prove facts about them by induction;
- write a proof with tactics, as a term, or as a mix of the two;
- define structures and classes, and follow the classes of Mathlib from monoids to vector spaces;
- find a lemma in Mathlib by its name, by its statement or by a search in words;
- choose the right automatic tactic, and say what it can prove and what it cannot;
- work with sets, functions and quotients as Mathlib does;
- formalize a chapter of A1 from the definitions to the rank-nullity theorem;
- read the plan of a large project and contribute a part of it;
- say what the kernel of Lean checks, which axioms a proof uses, and how the Lean proofs of this series are tied to the books.

## Who this book is for

The book is for students in the second year of university who have finished F1 Proofs and A1 Linear Algebra. It is also for adults who learn on their own and want to check their mathematics by computer. You need no experience of programming. Each program in the book is short, and the book explains each line the first time that it appears.

You need all of F1, and Chapter 12 most of all. Chapter 9 of this book also uses Chapters 4 to 6 of A1: vector spaces, bases, dimension and linear maps. Take the test @sec:f4-are-you-ready first. It takes about 40 minutes. Each answer names the section of F1 or A1 that teaches the skill, so a wrong answer tells you what to read before you start.

F7 Type Theory follows this book. It gives the theory behind Lean: the rules of the type theory, and the proofs about the rules. This book uses the rules and does not prove things about them.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, examples in Lean and, where there are statements about mathematics, proofs. A box with the name "Pitfall" names an error that is easy to make. A box with the name "In Lean", in a few sections, gives the name of a statement in the Lean library of the series and the statement as Lean reads it.
5. Programs in the language Go, in a few chapters. Each one shows how a part of Lean works, in a small form: a type checker, a search for instances, a normal form for polynomials. The programs are in the folder `examples/F4` of the source of the book, with tests that check them.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Most exercises are done in Lean. Every exercise has a solution or a hint at the end of its chapter.

## The Lean code of this book

Lean checked all the Lean code in this book. It used the version of Lean and of Mathlib that the Lean proofs of this series use: Lean 4.36.0 and the Mathlib release of the same number. Each section of a chapter is one Lean file. It starts with the line `import Mathlib`, and its blocks of code run in order. What Lean prints, such as a goal state or an error message, is shown in a grey box with no colours, and it was copied from Lean, not typed.

Lean and Mathlib change every month. A lemma can get a new name, and a tactic can become stronger. If a block of this book fails in a newer version, the error message usually names the change, and Chapter 6 shows how to find the new name. To get the exact results of the book, use the versions above. Chapter 1 shows how.

## How to read

Read this book with Lean open. Type each example yourself, do not copy it. Look at the goal state after each line, and guess what the next line does before you run it. When a proof fails, read the first error message, fix that line, and run again.

Before you read a proof in Lean, write the proof on paper. A proof assistant checks a proof, but it does not find the idea. After you read the Lean proof, close the book and write it again.

## Notation

Lean code is set in a font of fixed width, as `Nat.succ_le_iff`. Mathematics is set as in the other books of the series, as $n + 1 \le m$. Lean uses the same symbols as mathematics where it can: `ℕ`, `ℝ`, `∀`, `∃`, `→`, `∧`, `∨`, `¬`, `↔`, `∈`, `⊆`. Chapter 1 shows how to type them. A reference such as "F1, Section 12.4" points to a section in F1, and "A1, Theorem 6.2" points to a numbered statement in A1.

## The four parts

Part I, Chapters 1 to 4, gives the language: the editor and the goal state, terms and types, propositions as types, inductive types, tactic proofs and term proofs, and structures and classes. Part II, Chapters 5 to 8, turns to the library. It shows how Mathlib is laid out and how its names are made, how to find a lemma, the automatic tactics, and sets, functions and quotients in Lean. Part III, Chapter 9, formalizes A1, Chapter 6 from the definitions to the rank-nullity theorem. Part IV, Chapters 10 and 11, is about large projects. It gives the history of large formal proofs and the plans that let many people share one proof. It also shows how the Lean proofs of this series are built and tied to the books.

## Reading paths

You can read the book in order. The paths below are shorter.

- To use Lean in your own mathematics: Chapters 1 to 4 and 6 to 9. You reach the formal proof of the rank-nullity theorem.
- Towards F7 Type Theory: Chapters 1 to 4, and Sections 8.6 and 8.7. Then read F7.
- To read the Lean proofs of the other books of this series: Chapters 1 and 2, and Chapter 11.
- To contribute to Mathlib or to the Lean proofs of this series: Chapters 1 to 6, then Chapters 10 and 11.
