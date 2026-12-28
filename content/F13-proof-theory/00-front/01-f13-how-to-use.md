---
title: How to use this book
---

Write the number 4 as $2^2$. Change each 2 into a 3 and take away 1. The result is $3^3 - 1 = 26$. In base 3 this is $2 \cdot 3^2 + 2 \cdot 3 + 2$. Now change each 3 into a 4 and take away 1, which gives 41. The next numbers are 60, 83, 109, 139, 173 and 211, and the sequence looks as if it grows for ever. It does not. It ends with 0 when the base is $3 \cdot 2^{402653211} - 1$, a number with 121210695 digits. The same game ends for each number at the start. This is the theorem of Goodstein, and F3 proves it.

The proof in F3 uses infinite ordinals, but the theorem speaks of whole numbers only. Is there a proof from the usual axioms for whole numbers, those of Peano arithmetic? Kirby and Paris showed in 1982 that there is none. This theorem is strange. There are infinitely many proofs in Peano arithmetic, and nobody can look through them all. How can one know that none of them ends with the theorem of Goodstein?

The way is to treat a proof as an object that one can measure. A formal proof is a tree. It can have detours, places where it proves a general statement only to use one case of it. Gentzen found in the 1930s how to take the detours out. The tree becomes much larger, and in arithmetic it becomes infinite, but its height is an ordinal below a fixed bound, the ordinal $\varepsilon_0$. A tree without detours hides nothing. One can read from it how fast a function can grow if Peano arithmetic proves that its program always stops. The sequences of Goodstein last longer than all these functions allow. @fig:f13-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:f13-chapter-graph {fig=f13-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 4 and 5 have the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses each chapter from which a path of arrows leads to it. Only the arrows that no other path of arrows gives are drawn. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

Gödel showed in 1931 that a consistent theory with enough arithmetic and a computable list of axioms cannot prove its own consistency. Logic books often stop there. This book asks what comes after. If Peano arithmetic cannot prove that it is consistent, what exactly does it lack? The answer of Gentzen is one principle: induction along the ordinal $\varepsilon_0$. Peano arithmetic proves this induction up to each smaller ordinal, and it does not prove it up to $\varepsilon_0$ itself. A weak theory of finite means with that one induction added proves that Peano arithmetic is consistent. This theorem, with the list of the functions that Peano arithmetic proves total, is the milestone of the book.

The same method answers questions that look different. Does a proof that a number exists contain a program that finds the number? How much induction does a theorem need? What is left of arithmetic if each program must run in polynomial time? Which axioms on sets of numbers are behind the theorems of a first course in analysis? In each case we take the proofs of a theory, give them a simple form, and read the answer from the form.

When you finish the book, you can:

- say what is left of Hilbert's program after Gödel, and tell a finitary proof from another one;
- remove the cuts from a derivation in first-order logic, and say how large the result can be;
- read witnesses from a proof that something exists, by the theorem of Herbrand;
- compute with codes for the ordinals below $\varepsilon_0$, and walk down from an ordinal in controlled steps;
- prove the theorem of Gentzen in both directions, and say which induction the consistency proof uses;
- decide for a computable function with a known growth if Peano arithmetic can prove that it is total;
- prove that the theorem of Goodstein, the hydra game and the principle of Paris and Harrington are true and have no proof in Peano arithmetic;
- turn a proof in arithmetic into a program, by realizability and by the Dialectica interpretation of Gödel;
- say how much induction a proof needs, and what changes if all bounds must be polynomial;
- place a theorem of analysis among five systems of second-order arithmetic, and explain what the ordinals $\Gamma_0$ and $\psi(\varepsilon_{\Omega + 1})$ measure.

## Who this book is for

The book is for students in the first year of a graduate program who have finished F3 Set Theory, F5 Computability and F7 Type Theory. Adults who study at home can use it too, since every exercise has a solution or a hint. Three planned volumes start from it: the planned volume F20 Reverse Mathematics, the planned volume F22 Proof Mining and the planned volume D24 Circuit and Proof Complexity.

You need these parts of earlier books.

- From F2: König's lemma in Section 4.6, prenex formulas in Section 5.8, natural deduction in Chapters 3 and 6, and the completeness and compactness theorems in Chapters 7 and 8. Section 9.6 has the interpretations of one structure in another. Peano arithmetic is in Chapter 10, and Gödel numbers and the two incompleteness theorems are in Chapter 11. F5 and F7 need F2 too, so you have probably read it.
- From F3: well-orders in Chapter 3, and transfinite induction and recursion in Chapter 4. You also need all of Chapter 5 on the arithmetic of ordinals, with the ordinal $\varepsilon_0$ in Section 5.6 and the theorem of Goodstein in Section 5.7. Chapter 12 of this book also uses the first uncountable ordinal from Section 6.2 of F3.
- From F5: primitive recursive functions in Chapter 3, and the normal form of Kleene in Section 4.4. You also need the halting problem and computably enumerable sets from Chapters 6 and 8, and Chapter 9 on incompleteness with the theorem of Löb. Chapter 5 of this book also uses register programs from Section 1.2 of F5. Chapters 8 and 10 use the arithmetical hierarchy from Chapter 10 of F5. Chapter 9 uses time and the class NP from Sections 14.1 to 14.3. It also uses machines with several tapes, and a tape as two numbers, from Sections 2.4 and 2.5.
- From F7: the sequent calculus and cut elimination for propositional logic in Chapter 4, which prepares Chapter 2. Chapter 7 also uses proofs as constructions from Section 3.1, the negative translation from Section 3.7 and System T from Section 8.1.

You do not need forcing, measure theory or functional analysis. Chapter 10 uses real numbers and intervals as in a first course, and it defines again what it uses. The book does not repeat the proofs of the completeness theorem or of the incompleteness theorems. It recalls what they say and names the section that has them. Take the test @sec:f13-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question that you can try by hand. It can be a proof of $2 + 2 = 4$ from eight rules, a game with boxes, or a hydra with a few heads. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A general notion is first seen on a small derivation or a small ordinal. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Many proofs of this book are programs: they take a derivation and give back another one. Each chapter has programs in the language Go for its main constructions. They are in the folder `examples/F13` of the source of the book, with tests that check the numbers of the text.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has the functions of Veblen on ordinals, well-quasi-orders and primitive recursive functions. It has no sequent calculus and no theory of proofs in arithmetic, so many theorems of this book still wait for a formal proof there. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are longer problems that guide you to a theorem. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. The finite form of the theorem of Kruskal in Section 6.8, the last two of the five systems in Section 10.8 and the upper bound in Section 12.5 are examples. The text marks each of them and says where to find its proof, and no proof of this book uses them.

Some of the newest results have not been refereed. A result that exists only as a preprint is called a claim here. The text gives its date and a link, and it says that no referee has checked it. No theorem of this book is such a claim, and no proof uses one.

## How to read

Take a pencil and draw the derivations as trees. A lemma that changes a derivation is easy to follow on a tree with five nodes, and it is hard to follow as a formula. The programs of `examples/F13` let you do the same with larger trees.

Two habits help.

First, ask in which theory a statement is proved. "It is true that each Goodstein sequence ends" and "Peano arithmetic proves that each Goodstein sequence ends" are two sentences. The first is a theorem and the second is false. This book never uses one of them for the other, and your notes should not do so either.

Second, write two numbers next to each derivation. The first is its height. The second is its cut rank, which says how complicated its detours are. Each step of cut elimination makes the second number smaller and the first number larger. If you know how much larger, you know most of the theorem.

A few objects come back in many chapters. Test each new theorem on them.

- The induction axiom for one formula, with its derivation as a comb that has a tooth for each number.
- The ordinal $\varepsilon_0$, with the towers $\omega$, $\omega^{\omega}$, $\omega^{\omega^{\omega}}$ below it.
- The function of Ackermann, which is computable and grows faster than each primitive recursive function.
- The sentence $\mathrm{Con}_{\mathsf{PA}}$, which says that no number codes a proof of $0 = 1$ in Peano arithmetic.
- The Goodstein sequence that starts with 4.

## Notation

The letters $A$, $B$ and $C$ are formulas, and $\Gamma$ and $\Delta$ are finite sets of formulas. The sign $\Gamma_0$ with the index 0 is always an ordinal, from Chapter 11 on. We write $T \vdash A$ if the theory $T$ proves $A$. In $\vdash^{\alpha}_{\rho} \Gamma$ the upper number $\alpha$ bounds the height of a derivation, and each cut in it has a rank below the lower number $\rho$.

$\mathsf{PA}$ is Peano arithmetic, $\mathsf{Q}$ is the small theory of Robinson, $\mathsf{PRA}$ is primitive recursive arithmetic and $\mathsf{HA}$ is arithmetic with intuitionistic logic. $\mathsf{I}\Sigma_n$ has induction only for the formulas of the class $\Sigma_n$. The sentence $\mathrm{Con}_T$ says that $T$ is consistent.

Ordinals are $\alpha$, $\beta$, $\gamma$, and limits are $\lambda$. The $n$-th step down from $\lambda$ is $\lambda[n]$. The fast-growing functions are $F_{\alpha}$. They repeat $n + 1$ times, so that $F_{\alpha + 1}(n)$ is the result of $n + 1$ uses of $F_{\alpha}$ on $n$. Some books and Mathlib repeat $n$ times, and their numbers are different. Take care when you compare.

$\varphi_e$ with a Latin index is the function that program $e$ computes, as in F5. $\varphi_{\alpha}$ with a Greek index is a function of Veblen on ordinals, in Chapters 11 and 12 only. A reference such as "F3, Section 5.6" points to a section of F3.

## The four parts

Part I, Chapters 1 and 2, makes a proof into an object. Chapter 1 has the program of Hilbert, a theory for finite means, and what the second theorem of Gödel says about them. Chapter 2 removes the cuts from derivations in first-order logic, and it finds the witnesses that a proof hides.

Part II, Chapters 3 to 6, is about Peano arithmetic and $\varepsilon_0$. Chapter 3 builds the codes for ordinals that a weak theory can handle. Chapter 4 has the theorem of Gentzen in both directions. Chapter 5 finds all functions that Peano arithmetic proves total. Chapter 6 uses them to show that some true statements on finite things have no proof there.

Part III, Chapters 7 to 9, reads programs from proofs and makes the theories weaker. Chapter 7 has realizability and the interpretation of Gödel. Chapter 8 measures how much induction a proof uses. Chapter 9 goes down to polynomial time.

Part IV, Chapters 10 to 12, goes up. Chapter 10 adds sets of numbers, with five systems of axioms for them. Chapter 11 goes to the ordinal $\Gamma_0$ and proves the theorem of Kruskal on finite trees. Chapter 12 looks at a definition that uses the set that it defines, and at the ordinal of Bachmann and Howard. Its last step is an outline.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the main results of its sections use, and the program of @fig:f13-chapter-graph checks this section by section. Some examples, remarks and side results point to a section outside the path. You can skip them.

- The shortest path to the milestone: Sections 1.1 to 1.5, 2.1 to 2.3, 3.1 to 3.6, 4.1 to 4.8 and 5.1 to 5.7.
- True statements that Peano arithmetic cannot prove: Sections 1.1 to 1.5, 2.1 to 2.3, 3.1 to 3.6, 4.1 to 4.5, 4.7 and 4.8. Then come Sections 5.1 to 5.7 and 6.1 to 6.7.
- Programs from proofs: Sections 1.1 to 1.6, 2.1 to 2.5, 3.1 to 3.6, 4.1 to 4.5, 4.7, 4.8 and 5.1 to 5.7. Then come Chapter 7 and Sections 8.1 to 8.5 and 9.1 to 9.7.
- Larger ordinals: Sections 1.1 to 1.5 and 2.1 to 2.3, Chapter 3, and Sections 4.1 to 4.7, 5.1, 5.2 and 8.1 to 8.5. Then come Sections 10.1 to 10.8, 11.1 to 11.8 and 12.1 to 12.8.
- The path to the planned volume F20 Reverse Mathematics: Sections 1.1 to 1.5, 2.1 to 2.3, 3.1 to 3.6 and 3.8. After them read Sections 4.1 to 4.7, 5.1, 5.2 and 8.1 to 8.5. Then come Chapter 10 and Sections 11.1 to 11.8.
- The path to the planned volume F22 Proof Mining: Sections 1.1 to 1.6, 2.1 to 2.5 and 3.1 to 3.6. After them read Sections 4.1 to 4.5, 4.7, 4.8 and 5.1 to 5.7. Then come Chapter 7 and Sections 8.1 to 8.5.
- The path to the planned volume D24 Circuit and Proof Complexity: Sections 1.1 to 1.5, 2.1 to 2.4, 2.8, 5.1, 5.2 and 8.1 to 8.5. Then comes Chapter 9.
- A course of one semester: the shortest path to the milestone. Add Sections 2.4 and 6.1 to 6.3.
