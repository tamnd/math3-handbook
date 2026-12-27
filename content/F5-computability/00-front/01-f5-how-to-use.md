---
title: How to use this book
---

Is there a program that reads any program and says whether it stops? Is there a method that takes any equation such as $x^3 + y^3 + z^3 = 33$ and says whether it has a solution in integers? Is there a machine that reads a sentence of arithmetic and says whether it is true? The answer to all three questions is no, and this book proves it. To prove that no algorithm exists, we first need an exact definition of an algorithm. F2 Logic used the words "computable", "decidable" and "listable" with their everyday meaning, and it stated some theorems about them without proof. This book makes the words exact, proves most of those theorems, and goes on to the limits of computation. @fig:f5-chapter-graph shows the four parts of the book, the chapters in each, and how the parts depend on each other.

::: figure fig:f5-chapter-graph {fig=f5-front-chapter-graph width=0.95}
The four parts of this book and the chapters in each. An arrow from one part to another says that the second part uses the first. An arrow that follows from a chain of other arrows is not drawn, so the parts form a chain. Part I, shaded, holds the models of computation that every later part uses. The core of the book is Chapters 1 to 4 and 6 to 8.
:::

## Why read it

Computers run programs, and every programmer has met a program that never stops. This book shows that this is a law of mathematics and not a weakness of the tools: no program can decide for every program whether it stops. The same idea, a machine fed its own description, proves Gödel's incompleteness theorems, Tarski's theorem on truth and Church's theorem on the decision problem of logic. It also shows that a short description of a string is not computable, and that Hilbert's tenth problem, the problem of deciding whether a polynomial equation has a solution in integers, has no algorithm. That last theorem, of Matiyasevich, Robinson, Davis and Putnam, is the milestone of the book.

The book has two sides. The first is positive: four different models of computation, register machines, Turing machines, recursive functions and the λ-calculus, compute the same functions. This is the main evidence for the Church-Turing thesis, which says that these functions are exactly the ones that an algorithm computes. The second side is negative: there are problems that no algorithm solves, and they can be compared and ranked. Some are harder than the halting problem. Some sit strictly between the decidable problems and the halting problem.

When you finish the book, you can:

- write programs for register machines, Turing machines and the λ-calculus, run them in the simulators of the book, and read and check their traces;
- prove that these models and the partial recursive functions compute the same functions, and use the Church-Turing thesis with care;
- prove that the Ackermann-Péter function is computable but not primitive recursive;
- build a universal machine, prove the s-m-n theorem, and prove that the halting problem is undecidable;
- reduce one problem to another, and prove undecidable the Post correspondence problem, the word problem for semigroups and the validity of first-order sentences;
- prove Rice's theorem, the Rice-Shapiro theorem and Kleene's recursion theorem, and write a program that prints itself;
- prove that a set is decidable if and only if it and its complement are computably enumerable;
- prove the representability of the computable functions in Robinson arithmetic, the incompleteness theorems and Tennenbaum's theorem, which F2 stated;
- place a set in the arithmetical hierarchy, and prove Post's theorem on the jumps;
- prove that creative sets are complete, build a simple set, and follow the priority method of Friedberg and Muchnik;
- prove that Kolmogorov complexity is not computable, and prove Chaitin's incompleteness theorem;
- follow the proof that every computably enumerable set is Diophantine, and say why Hilbert's tenth problem has no algorithm;
- move between models of computation with a polynomial loss of time, and read the theorem of Cook and Levin as a bounded form of Church's theorem.

## Who this book is for

The book is for students in the third year of university who have finished F2 Logic. It is also for adults who learn on their own and want the theory of computation with full proofs, many pictures and programs to run. Programmers who want to know what a computer cannot do can read a shorter path through the book (see "Reading paths" below). D14 Computational Complexity, F13 Proof Theory and F21 Algorithmic Randomness start from this book, and F15 History of Modern Mathematics uses it.

You need the induction, recursive definitions, countable sets and the diagonal argument of F1 Proofs. From F2 you need propositional and first-order logic, the completeness theorem, Peano arithmetic and Robinson arithmetic, bounded formulas, Gödel numbers, the $\beta$ function and the statements of the incompleteness theorems. Take the test @sec:f5-are-you-ready first. It takes about 45 minutes. Each answer names the section of F1 or F2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with full proofs, and examples. A theorem that the book states without proof says so, and names a source.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Many of them are simulators: a register machine, a Turing machine, an evaluator of recursive functions, a reducer of λ-terms. Each simulator prints its run as a trace, one configuration per line, in the same form as the tables of the text. Others are program transformers, such as the universal program, the s-m-n theorem and the reduction from a machine to a set of dominoes. The programs are in the folder `examples/F5` of the source of the book, with tests that check each trace that the text prints. Most figures of the book are drawn from the output of such a program.
6. Lean. Some theorems of the book are also proved in Lean, a computer program that checks every step of a proof. Its library Mathlib has partial recursive functions, Turing machines, the halting problem and Rice's theorem. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. The notes of each chapter name the theorems of Mathlib on its topic, and one exercise asks for a proof in Lean. You can skip them. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers and classic books. Every exercise has a solution or a hint at the end of its chapter.

## How to read

Run the machine before you read the proof. A definition of a machine is short, and it is easy to read it without seeing what it does. Type a machine from the text into the simulator, run it on a small input, and compare its trace with the table on the page. Then change one instruction and see what breaks.

Draw the reduction before you write it. Most proofs of undecidability in this book have the same shape: assume a machine that decides one problem, build from it a machine that decides another, and reach a contradiction. Draw the machine that you assume as a box, draw the new machine around it, and mark the computable maps on the arrows. The opening figure of each such proof shows the picture.

Read "by the Church-Turing thesis" as a promise. When the text says that a function is computable by the thesis, it means that a program for it can be written, and that you can write it. The first chapters write such programs in full. Later chapters write them in words, and you can check a few of them against the simulators.

Keep the two kinds of statement apart. "Every set in this class is decidable" is proved by giving an algorithm. "This set is not decidable" is proved by showing that no algorithm works, which needs the exact definition. Most errors in this subject come from mixing the two.

## Notation

A partial function from $\mathbb{N}$ to $\mathbb{N}$ is written $f \colon \mathbb{N} \rightharpoonup \mathbb{N}$. We write $f(x)\!\downarrow$ when $f$ is defined at $x$ and $f(x)\!\uparrow$ when it is not, and $f(x) \simeq g(x)$ when both sides are undefined or both are defined and equal. The program with index $e$ computes the partial function $\varphi_e$, and $W_e$ is its domain. $K$ is the halting set $\{e : \varphi_e(e)\!\downarrow\}$. The pairing of F1 is written $\pi(x, y)$, and $\mu y$ is the least-number operator. $T(e, x, s)$ is Kleene's predicate and $U$ the function that reads the output of a computation. The reductions are $A \le_m B$, $A \le_1 B$ and $A \le_T B$, and $A'$ is the jump of $A$. The degrees of the decidable sets and of $K$ are $\mathbf{0}$ and $\mathbf{0}'$. The classes of the arithmetical hierarchy are $\Sigma_n$, $\Pi_n$ and $\Delta_n$. In the λ-calculus, $\lambda x.M$ is an abstraction, $M \to_\beta N$ a step of reduction and $M \twoheadrightarrow_\beta N$ a sequence of steps, and $c_n$ is the Church numeral of $n$. In Chapter 12, $C(x)$ is the plain Kolmogorov complexity of a string $x$ and $K(x)$ its prefix-free complexity, which the argument $x$ tells apart from the halting set $K$. In Chapter 14, $t_M(n)$ is the time of a machine $M$ and $A \le_p B$ a reduction in polynomial time. A reference such as "F2, Theorem 11.6" points to a numbered statement in F2.

## The four parts

Part I, Chapters 1 to 5, is about models of computation. Chapter 1 defines the register machine, the computable functions and the decidable sets, and shows how numbers code strings and lists. Chapter 2 defines the Turing machine and proves that it computes the same functions as the register machine. Chapter 3 studies the primitive recursive functions, which always stop, and the Ackermann-Péter function, which is computable but not primitive recursive. Chapter 4 adds unbounded search, proves that the partial recursive functions are the computable functions, and discusses the Church-Turing thesis. Chapter 5 is the λ-calculus, a model of computation with no machine at all.

Part II, Chapters 6 to 8, is about undecidability. Chapter 6 builds a universal program and proves that the halting problem is undecidable. Chapter 7 compares problems by reductions, proves Rice's theorem, and finds undecidable problems about dominoes, words and first-order logic. It states without proof that the tiling problem is undecidable too. Chapter 8 studies the computably enumerable sets and proves Kleene's recursion theorem.

Part III, Chapters 9 to 11, is about logic and the hierarchy of unsolvable problems. Chapter 9 proves the incompleteness theorems of Gödel from the halting problem. For the second theorem it takes two of the derivability conditions from the literature. It also proves the representability theorem and Tennenbaum's theorem, which F2 stated without proof. Chapter 10 ranks sets by the quantifiers that define them and by the oracles that decide them. Chapter 11 studies the degrees of unsolvability and solves Post's problem by the priority method.

Part IV, Chapters 12 to 14, applies the theory. Chapter 12 measures the information in a string by its shortest description. Chapter 13 proves that Hilbert's tenth problem has no algorithm, the milestone of the book. Chapter 14 counts the steps of a computation and builds the bridge to the classes P and NP and to the theorem of Cook and Levin.

## Reading paths

You can read the book in order. Chapters 1 to 4 and 6 to 8 are the core, and most paths start with them. The paths below add chapters for the goal that you have. A path may take the results that it cites from a chapter that it skips as stated, and the Prerequisites of each chapter name them.

- To incompleteness: the core, then Chapter 9.
- To the milestone: the core, then Chapters 9 and 13.
- To degrees and the hierarchy: the core, then Chapters 9, 10 and 11.
- For programmers: Chapters 1, 2, 5, 6, 7, 12 and 14.
- To D14 Computational Complexity: Chapters 1, 2, 4, 6, 7, 10 and 14.
- To F21 Algorithmic Randomness: the core, then Chapters 9, 10 and 12.
- A course of one semester: Chapters 1 to 4 and 6 to 9.

Some sections end a chapter with the word "Link" in their heading. They connect the chapter to a book that is not a prerequisite of this one. The books are D2 Combinatorics for finite automata, F4 Formal Mathematics for typed terms and F3 Set Theory for ordinals. The others are T1 Elementary Number Theory for Pell's equation and D12 Algorithms for the classes P and NP. You can skip them, and no later chapter needs them.
