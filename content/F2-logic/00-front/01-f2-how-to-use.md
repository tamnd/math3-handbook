---
title: How to use this book
---

In F1 you used logic to prove theorems about numbers, sets and functions. This book makes logic itself the object of study. A formula is a string of symbols, a proof is a tree that a program can check, and a structure is a set with functions and relations on it. With these three objects we can ask questions about mathematics as a whole. Is every true consequence of a set of axioms also provable from them? Can a set of axioms describe the natural numbers and nothing else? Is there a program that decides if a sentence is a theorem? The book answers the first question with Gödel's completeness theorem: a first-order theory is consistent if and only if it has a model. The compactness theorem and the Löwenheim-Skolem theorems follow from it, and they answer the second question with "no". The last chapter states the incompleteness theorems, which answer the third question for arithmetic, and shows the road to their proofs in F5. @fig:f2-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:f2-chapter-graph {fig=f2-front-chapter-graph width=0.95}
The eleven chapters of this book in four parts, with short titles. Every part uses Part I, so Part I is drawn as a band under the others. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Each part uses all the parts before it.
:::

## Why read it

Logic is the language in which all of mathematics is written, and this book studies that language with the methods of mathematics. The results tell you what a proof can do and what it cannot do. A computer that checks proofs, such as Lean, follows rules of the kind that Chapters 3 and 6 write down. A program that decides if a circuit is correct solves the satisfiability problem of Chapter 2. A theorem about all fields of characteristic 0 often follows from facts about finite fields, by the compactness theorem of Chapter 8. Later books on computability, type theory, model theory and set theory start here.

When you finish the book, you can:

- read and write propositional and first-order formulas as objects, prove facts about all formulas by induction on their construction, and define functions on them by recursion;
- put a formula in conjunctive or disjunctive normal form, decide satisfiability with the DPLL algorithm, and compute in a Boolean algebra;
- write derivations in natural deduction, and prove that the system is sound and complete for propositional logic;
- define structures, satisfaction and models, and decide small cases by evaluation on finite structures;
- prove Gödel's completeness theorem by Henkin's method, and derive from it the compactness theorem and the Löwenheim-Skolem theorems;
- use compactness and ultraproducts to build nonstandard models, and decide if a class of structures can be described by first-order sentences;
- prove that a theory is complete by Vaught's test, by an Ehrenfeucht-Fraïssé game or by quantifier elimination;
- tell the Peano system of F1 from first-order Peano arithmetic, and describe the order of a nonstandard model of arithmetic;
- code formulas by numbers, prove the diagonal lemma and Tarski's theorem, and state the two incompleteness theorems with the road to their proofs.

## Who this book is for

The book is for students in the second year of university who have finished F1 Proofs. It is also for adults who learn on their own and want to know what a proof is and what it can reach. F5 Computability, F7 Type Theory, F8 Model Theory, F9 Forcing and F10 Topos Theory start from it.

You need all of F1. This book uses five of its chapters most: Chapters 1 and 2 on connectives and quantifiers, Chapter 7 on induction and recursion, Chapter 10 on countable sets, and Chapter 11 on the Peano system. Many readers have also read D1 Discrete Mathematics, A1 Linear Algebra and F4 Formal Mathematics. This book does not need them, but it says where they meet it. Take the test @sec:f2-are-you-ready first. It takes about 40 minutes. Each answer names the section of F1 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of F1 that the chapter uses.
4. The sections. Each section starts with a small example that you can check by hand or with a program: a truth table, a derivation of three lines, a structure with four elements. Then it gives definitions, theorems with full proofs, and more examples. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Some sections give an algorithm, with a program in the language Go. The programs are in the folder `examples/F2` of the source of the book, with tests that check them. They parse formulas and compute truth tables, decide satisfiability with DPLL, check derivations, evaluate first-order formulas on finite structures, build term models, play Ehrenfeucht-Fraïssé games, compute in arithmetic and compute Gödel numbers.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

Boxes with the name "In Lean" stand after many statements of this book. Such a box gives the name of the statement in Lean and the statement as Lean reads it, and you can skip it. Many theorems of the book are also proved in Lean, a computer program that checks every step of a proof, in the Lean library of the series. F1 teaches how to read Lean, from Section 1.6 on. Sections 3.9 and 6.8 of this book compare its rules with the rules of Lean.

## How to read

Proofs are the main content of this book, and many of them are proofs by induction on formulas or on derivations. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Keep two levels apart. A formula such as $p \to q$ is an object that the book studies. A statement such as "if $\Gamma \vdash \varphi$, then $\Gamma \models \varphi$" is a claim that the book makes about such objects, and its proof uses the logic of F1. Many errors in logic come from mixing the two levels.

Test each definition on small cases. A formula with two variables, a derivation of three lines and a structure with three or four elements show most of the ideas of the book. Write them out and check each new theorem on them before you read its proof. The Go programs of the book check the larger cases.

## Notation

The symbols $\neg$, $\wedge$, $\vee$, $\to$, $\leftrightarrow$ and $\bot$ belong to the formulas that the book studies. F1 writes $\Rightarrow$ and $\Leftrightarrow$ for "implies" and "if and only if" between statements. This book keeps $\Rightarrow$ and $\Leftrightarrow$ for its own statements about formulas, and Chapter 1 shows the two levels in a figure. Propositional variables are $p$, $q$, $r$ and $p_0$, $p_1$, $p_2$. Formulas are $\varphi$, $\psi$ and $\chi$, and sets of formulas are $\Gamma$ and $\Delta$. A truth assignment $v$ takes the values 0 and 1, where F1 writes F and T. $\Gamma \models \varphi$ says that $\varphi$ is a consequence of $\Gamma$, and $\Gamma \vdash \varphi$ says that $\varphi$ is derivable from $\Gamma$.

A structure is written $\mathfrak{A}$ or $\mathfrak{B}$, and its universe is $A$ or $B$. Many books and the Lean library write $M$ and $N$. $\mathfrak{A} \models \varphi[s]$ says that $\mathfrak{A}$ satisfies $\varphi$ under the assignment $s$, and $\mathrm{Th}(\mathfrak{A})$ is the set of sentences true in $\mathfrak{A}$. $\mathfrak{A} \cong \mathfrak{B}$ is isomorphism, $\mathfrak{A} \equiv \mathfrak{B}$ is elementary equivalence and $\mathfrak{A} \preccurlyeq \mathfrak{B}$ says that $\mathfrak{A}$ is an elementary substructure of $\mathfrak{B}$. $\varphi(t/x)$ is the result of putting the term $t$ in place of the free occurrences of $x$ in $\varphi$. In arithmetic, $S$ is the successor symbol, $\bar{n}$ is the numeral made of $n$ copies of $S$ applied to $0$, and $\ulcorner \varphi \urcorner$ is the Gödel number of $\varphi$. A reference such as "F1, Section 7.5" points to a section of F1.

## The four parts

Part I, Chapters 1 to 4, studies propositional logic. It defines formulas and truth assignments, proves the unique readability theorem and uses induction on formulas. It gives normal forms, Boolean algebras and the satisfiability problem with the DPLL algorithm. It sets up natural deduction, and proves that it derives exactly the consequences. Part II, Chapters 5 and 6, adds quantifiers: first-order languages, structures, Tarski's definition of satisfaction, and natural deduction with rules for $\forall$, $\exists$ and $=$. Part III, Chapters 7 and 8, proves Gödel's completeness theorem by Henkin's method, and derives the compactness theorem, ultraproducts and the Löwenheim-Skolem theorems. Part IV, Chapters 9 to 11, studies theories: definable sets, complete and categorical theories, quantifier elimination, Peano arithmetic with its nonstandard models, and the statements of the incompleteness theorems.

## Reading paths

You can read the book in order. The paths below are shorter, and each one leads to a group of later books.

- The core path, for one semester: Chapters 1, 3, 5 and 7, and Sections 4.1 to 4.5, 6.1 to 6.6, 8.1, 8.2 and 8.4 to 8.6.
- The path to F5 Computability: Chapters 1, 3, 5 and 11, and Sections 6.1 to 6.5, 7.1, 7.7 and 10.1 to 10.3.
- The path to F7 Type Theory: Chapters 1 and 3, Section 4.1, and Sections 6.1 to 6.5 and 6.8.
- The model theory path, to F8 Model Theory: Chapter 1, and Sections 2.1, 2.3 to 2.6, 3.1 to 3.6 and 4.1 to 4.6. Then come Chapter 5, Sections 6.1 to 6.6, Chapters 7, 8 and 9, and Sections 10.2 to 10.6.
- The computation path: Chapter 1, Sections 2.1, 2.2, 2.7 and 2.8, Sections 3.8, 5.6 and 6.7, Section 9.4 and Section 11.1, with the Go programs.
