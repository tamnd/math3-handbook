---
title: How to use this book
---

When Lean accepts a proof, what has it checked, and why should we believe the answer? F4 Formal Mathematics taught you to write proofs that Lean accepts. It used the rules of Lean as a user meets them: terms have types, a proposition is a type whose terms are its proofs, and a small program, the kernel, checks every proof term. This book states those rules as formal systems and proves theorems about them. It starts from the λ-calculus, a calculus of functions with no types at all. It adds types step by step until it reaches the type theory of Lean, and on the way it proves that the systems are consistent. @fig:f7-chapter-graph shows the four parts of the book, the chapters in each, and how the parts depend on each other.

::: figure fig:f7-chapter-graph {fig=f7-front-chapter-graph width=0.95}
The four parts of this book and the chapters in each. An arrow from one part to another says that the second part uses the first. An arrow that follows from a chain of other arrows is not drawn, so the parts form a chain. Part I, shaded, holds the λ-calculus and the simple types that every later part uses. The core of the book is Chapters 1, 2, 3, 5, 7 and 8.
:::

## Why read it

A proof in Lean is a term, and checking the proof means checking the type of the term. This idea, that proofs are programs and propositions are types, is the correspondence of Curry and Howard. It joins two subjects that grew apart: the logic of F2, with its derivations and rules, and the theory of programs, with its functions and their evaluation. Each side explains the other. A step of evaluation removes a detour from a proof, so a proof that cannot be simplified further is a program that has finished its work. A logic is consistent when its programs always stop, because a closed proof of a false statement would have to stop at a value of the empty type, and the empty type has no values.

The milestone of the book is a theorem of this kind. Girard's normalization theorem says that every term of System F, the λ-calculus with types that quantify over all types, has no infinite reduction. So second-order intuitionistic propositional logic, the logic of System F, is consistent. The proof needs a new idea, reducibility candidates, because the method that works for simple types goes in a circle once a type can quantify over itself. The same circle returns in Lean's universe `Prop`, which also quantifies over itself.

The second half of the book builds the type theory of Lean: dependent types, inductive types with their recursors, the calculus of inductive constructions, and a hierarchy of universes. It shows why a type of all types gives a contradiction, what the identity type is and how univalence reads it, and what the kernel of Lean checks and what it trusts. It ends with the strength of the whole system: Lean proves that ZFC is consistent, and ZFC with infinitely many inaccessible cardinals proves that Lean is consistent.

When you finish the book, you can:

- write λ-terms with names and with de Bruijn indices, substitute without capture, and prove the Church-Rosser theorem;
- type a term of the simply typed λ-calculus, find its principal type, and prove strong normalization by Tait's method;
- turn a natural deduction proof into a λ-term and back, and read a step of reduction as the removal of a detour from a proof;
- prove cut elimination for a sequent calculus of intuitionistic propositional logic, and use it to prove the subformula property and the decidability of the logic;
- program with polymorphic types in System F, and read a free theorem from a type;
- prove Girard's normalization theorem by reducibility candidates, and say why the proof cannot be done in second-order arithmetic;
- type check terms with Π-types and Σ-types, and decide definitional equality by normalization;
- write the recursor of an inductive type from its constructors, and say why a constructor may not take an argument of a negative type;
- state the rules of the calculus of inductive constructions and match them with the declarations of Lean;
- explain the universes of Lean, the impredicativity of `Prop` and proof irrelevance, and follow Girard's paradox in the short form of Hurkens;
- prove the groupoid laws of the identity type by path induction, state the univalence axiom, and say why it contradicts the `Prop` of Lean;
- name what the kernel of Lean checks and what it trusts, prove Diaconescu's theorem, and list the axioms that a theorem uses;
- explain why a normalizing type theory is consistent, and compare the strength of Lean with that of ZFC.

## Who this book is for

The book is for students in the third year of university who have finished F2 Logic and F4 Formal Mathematics. It is also for adults who learn on their own and want to know why a proof assistant can be trusted, with full proofs, many pictures and programs to run. Programmers who want the theory behind typed functional languages can read a shorter path through the book (see "Reading paths" below). F11 Homotopy Type Theory, F13 Proof Theory and F24 Large-Scale Formalization start from this book.

You need the natural deduction of F2 for propositional and first-order logic, with its open and discharged assumptions, the difference between intuitionistic and classical logic, the eigenvariable condition, and the statements of the incompleteness theorems. From F4 you need to read and write short terms and proofs in Lean 4. You also need to know function types, dependent function types, the universes `Prop` and `Type`, inductive types and their recursors, definitional equality, and the three axioms of Lean. Take the test @sec:f7-are-you-ready first. It takes about 45 minutes. Each answer names the section of F2 or F4 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. A theorem that the book states without proof says so, and names a source. A box with the name "Pitfall" names an error that is easy to make. A long proof, such as a proof of normalization, starts with its plan in numbered steps and a table of the predicates that it defines.
5. Algorithms. Each chapter gives a small type checker or normalizer in the language Go for the calculus of the chapter. Each program prints its work step by step: a reduction as a list of terms, a typing as a derivation tree, a check of definitional equality as the steps of normalization on both sides. The traces have the same form as the derivations and tables of the text. The programs are in the folder `examples/F7` of the source of the book, with tests that check each trace that the text prints. Many figures of the book are drawn from the output of such a program.
6. Lean. Every chapter meets its calculus again in Lean 4, the system that you used in F4. A Church numeral is a Lean term, a Π-type is a Lean `∀`, a recursor is `Nat.rec`, and the axioms of a theorem are the output of `#print axioms`. Each Lean block of the text was checked by Lean, and you can type it in and see the same judgement. Boxes with the name "In Lean" give the name of a theorem in Lean or in the library Mathlib, and its statement as Lean reads it. Mathlib has no λ-calculus and no System F, so the formal versions of the main theorems of the book are new work in the companion library of the book.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every chapter has an exercise to run with the programs of the chapter and an exercise to do in Lean. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Run the checker before you read the proof. A typing rule is short, and it is easy to read it without seeing what it does. Type a term from the text into the checker of the chapter, run it, and compare its derivation with the one on the page. Then change one type and see where the check fails and why.

Write each term three ways. A term of this book can be written on paper with names, given to the Go program with de Bruijn indices, and given to Lean with its own syntax. When the three disagree, one of them has an error, and finding it teaches more than the agreement.

Keep the two levels apart. Most theorems of this book are about a calculus: they say that every term of a system has some property. The proof of such a theorem is an ordinary proof by induction, on terms, on types or on derivations, and not a term of the system. When the text proves a theorem in Lean, it builds a model of the calculus inside Lean and proves the theorem about the model. Most errors in this subject come from mixing the calculus that is studied with the logic that studies it.

Read "by induction on the derivation" with the derivation in front of you. A proof by induction on derivations has one case for each rule. The text works the case that carries the idea and leaves the routine cases as exercises with solutions. Write out one routine case yourself before you go on.

## Notation

A λ-term is written $\lambda x.M$, with application $M\,N$ to the left and the body of $\lambda$ as far to the right as it goes; $\lambda x{:}A.M$ is the form with a type. $M[x := N]$ is the substitution of $N$ for $x$ in $M$; F2 wrote $\varphi[t/x]$ for the same operation on formulas. $M \to_\beta N$ is a step of β-reduction, $M \twoheadrightarrow_\beta N$ a sequence of steps and $M =_\beta N$ conversion, and the same symbols with η or βη add η-reduction. A context is $\Gamma = x_1 : A_1, \ldots, x_n : A_n$, and $\Gamma \vdash M : A$ says that $M$ has the type $A$ in $\Gamma$. Simple types are built from base types $o, p, q$ by $A \to B$, with products $A \times B$ and sums $A + B$. In System F, $\forall X.A$ is a polymorphic type, $\Lambda X.M$ a type abstraction and $M\,A$ a type application. $\Pi(x : A).B$ and $\Sigma(x : A).B$ are the dependent types, which Lean writes `(x : A) → B` and `(x : A) × B`. $\Gamma \vdash A \equiv B$ says that $A$ and $B$ are definitionally equal. The universes are `Sort u`, `Prop` and `Type u`, as in F4. $\mathrm{Id}_A(a, b)$ is the identity type, $\mathrm{refl}_a$ its constructor and $J$ its eliminator, and $A \simeq B$ is an equivalence of types. A sequent is written $\Gamma \Rightarrow A$. $\mathrm{SN}$ is the set of strongly normalizing terms, and $\nu(M)$ is the length of the longest reduction of $M$. A reference such as "F2, Theorem 3.9" points to a numbered statement in F2.

## The four parts

Part I, Chapters 1 to 4, is about the λ-calculus and simple types. Chapter 1 defines the untyped λ-calculus, substitution and de Bruijn indices, and proves the Church-Rosser theorem. Chapter 2 adds simple types, finds principal types, and proves by Tait's method that every typed term is strongly normalizing. Chapter 3 is the correspondence of Curry and Howard between natural deduction and typed terms, with the subformula property, the inhabitation problem and Kripke models. Chapter 4 proves cut elimination for a sequent calculus of intuitionistic propositional logic.

Part II, Chapters 5 and 6, is about polymorphism. Chapter 5 defines System F, encodes data in it, and proves the abstraction theorem of Reynolds, from which free theorems follow. Chapter 6 proves Girard's normalization theorem by reducibility candidates, the milestone of the book, and with it the consistency of second-order intuitionistic propositional logic.

Part III, Chapters 7 to 11, is about dependent types. Chapter 7 defines Π-types and Σ-types, the λ-cube and the calculus of constructions, and builds a bidirectional type checker. Chapter 8 studies inductive types, their recursors, strict positivity and W-types. Chapter 9 puts these together into the calculus of inductive constructions and builds a small kernel. Chapter 10 studies universes, the impredicative `Prop`, proof irrelevance and Girard's paradox. Chapter 11 studies the identity type, path induction and the univalence axiom.

Part IV, Chapters 12 and 13, is about Lean and the strength of type theory. Chapter 12 reads the kernel of Lean: its expressions, its check of definitional equality, quotients and the three axioms. Chapter 13 proves consistency by normalization and by models, and places Lean among the set theories.

## Reading paths

You can read the book in order. Chapters 1, 2, 3, 5, 7 and 8 are the core, and most paths start with them. The paths below add chapters for the goal that you have.

- To the milestone: Chapters 1, 2, 3, 5 and 6.
- To the kernel of Lean: the core, then Chapters 9, 10 and 12.
- To univalence: the core, then Chapters 9, 10 and 11.
- To F13 Proof Theory: Chapters 1 to 6 and Section 8.1 on System T, then Chapters 9, 10 and 13.
- For programmers: the core, then Chapter 9.
- A course of one semester: Chapters 1 to 3, 5, 7 to 10 and 12.

Some sections end a chapter with the word "Link" in their heading. They connect the chapter to a book that is not a prerequisite of this one. The books are F5 Computability, for the untyped λ-calculus as a model of computation, and F6 Category Theory, for cartesian closed categories, natural transformations and equivalences of categories. The third is F3 Set Theory, for universes and inaccessible cardinals. You can skip them, and no later chapter needs them.
