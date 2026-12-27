---
title: How to use this book
---

How many points does a line have? There are more of them than natural numbers, as Cantor proved in 1874. Four years later he proposed the next step: each infinite set of real numbers is either countable or as large as the whole line. This is the continuum hypothesis, CH for short. In the language of cardinals it says that $2^{\aleph_0} = \aleph_1$.

No proof of CH from the axioms of ZFC exists, and no proof of its negation, unless ZFC is inconsistent. The two halves of this theorem are the milestone of this book. In 1938 Gödel built inside the universe of sets a smaller universe $\mathbf{L}$, in which CH is true. In 1963 Cohen found a way to add new real numbers to a model of set theory, so many that CH is false in the larger model. His method is called forcing. Since then it has shown for hundreds of other questions that the axioms do not answer them.

The first step of the method can be seen in a small table. Take two questions: "Is 0 in the set?" and "Is 1 in the set?" A condition is a list of answers to some of them. There are 9 conditions: the empty list, 4 lists with one answer and 4 lists with two answers. A list with two answers names one of the 4 subsets of $\{0, 1\}$, and nothing new can come out of it. Now ask such a question for each natural number, and let a condition answer finitely many of them. Take a countable model of set theory. We can choose the answers step by step such that the finished set differs from each set of natural numbers in the model. The finished set is new. Cohen's theorem adds $\aleph_2$ such sets at the same time and shows that no cardinal is lost. @fig:f9-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:f9-chapter-graph {fig=f9-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapter 6 has the milestone. An arrow from one chapter to another says that the second chapter uses the first. The same holds for chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

A proof shows that a statement follows from the axioms. To show that a statement does not follow, we need a model: a structure in which the axioms hold and the statement fails. For the axioms of a group this is easy, since a small table can be a group that does not commute. For the axioms of set theory it is hard, because a model has to contain an image of all of mathematics. This book gives you two ways to build such models. One goes inside, to the sets that formulas can name. The other goes outside, to a set that the model does not have.

The results reach far beyond set theory. Suslin asked if a short list of properties of order picks out the real line. Whitehead's problem asks if a certain class of abelian groups has only free groups. An analyst can ask if the union of $\aleph_1$ sets of measure zero has measure zero. None of these questions has an answer in ZFC, and the axioms and models of this book show why. The method also tells you when you can stop: if a statement holds in one model and fails in another, a proof from ZFC does not exist, and the search needs a new axiom.

When you finish the book, you can:

- decide if a notion means the same in a model as in the whole universe, and prove it;
- build $\mathbf{L}$, and derive the axiom of choice and the generalized continuum hypothesis in it;
- choose a forcing poset for a given purpose, and compute with names and with the forcing relation;
- prove that CH is independent of ZFC, and find the value of $2^{\aleph_0}$ in an extension;
- show that a poset preserves the cardinals, or see how it collapses one;
- give the regular cardinals the powers that Easton's theorem allows;
- use Martin's axiom without any forcing, and prove that it is consistent;
- build an ultrapower of the universe from a measurable cardinal, and prove that $\mathbf{V}$ is not $\mathbf{L}$;
- say which statements on the reals forcing cannot change, and prove that open games are determined, and analytic games too if there is a measurable cardinal;
- say which of these theorems a machine has checked, and in which form.

## Who this book is for

The book is for students in the first year of a graduate program who have finished F2 Logic and F3 Set Theory. Adults who study at home can use it too, since every exercise has a solution or a hint. F16 Large Cardinals and Inner Models, F17 Descriptive Set Theory and Borel Combinatorics and G43 Set-Theoretic Topology start from it.

You need these parts of earlier books.

- From F3: ordinals and recursion in Chapters 3 and 4, with the collapse of Mostowski in Section 4.6. You also need cardinals in Chapter 6, the axiom of choice in Chapter 7, and cofinality and the theorem of König in Chapter 8. Clubs and Fodor's lemma are in Chapter 9, and the stages $V_\alpha$ and the reflection principle are in Chapter 10. Chapter 12 of this book uses the sets of Lean from Chapter 11.
- From F2: Boolean algebras in Sections 2.3 to 2.6, and the completeness theorem in Chapter 7. You also need ultraproducts, elementary substructures and the downward theorem of Löwenheim and Skolem in Sections 8.3 to 8.5, and the incompleteness theorems in Chapter 11.
- From N3: the Baire category theorem in Chapter 9, and sets of measure zero in Section 13.1.
- From G1: Polish spaces in Section 11.3.

You do not need model theory, topos theory or measure theory. The book proves what it uses from them. Take the test @sec:f9-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A question with numbers. Often it is a small case that you can check by hand, such as the 16 sets of the stage $V_4$, a poset with 9 conditions or a game with 5 moves. The chapter explains the answer.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. A general notion is first seen on a finite case. Then come the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the axioms tested on small sets, the first stages of $\mathbf{L}$, the antichains of a finite poset and the winner of a finite game. The programs are in the folder `examples/F9` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has ordinals, cardinals, clubs, a model of the axioms of set theory, and the lemma of Rasiowa and Sikorski on generic filters. It has no constructible universe, no forcing and no measurable cardinals, so many theorems of this book still wait for a formal proof there. Each chapter has one exercise in Lean. F1 teaches how to read Lean, from Section 1.6 on, and Chapter 12 of this book tells what has been checked in other systems.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need larger cardinals or a book of their own. The theorem of Martin and Steel on projective games and Shelah's bound for $2^{\aleph_\omega}$ are two of them. The text marks each of them and says where to find its proof, and no proof of this book uses them.

Set theory moves fast, and some results are younger than this book. A result that exists only as a preprint or as a repository is called a claim here. The text gives its date and a link, and it says that no referee has checked it. No theorem of this book is such a claim, and no proof uses one.

## How to read

Always ask where you are. A sentence such as "the set $x$ is countable" can be true in one place and false in another. There are three places in this book. The first is $\mathbf{V}$, the universe of all sets. The second is a model $M$, often a countable one. The third is the extension $M[G]$, which has the sets of $M$ and new ones. The text says at each step in which of them it works. Do the same in your own notes, and write the letter $M$ or $M[G]$ next to each claim about a model.

Two more habits help.

First, keep the direction of the order in mind. In this book a stronger condition is a smaller one, so $p \le q$ says that $p$ answers all the questions that $q$ answers, and perhaps more. Some books use the other direction.

Second, ask what a hypothesis costs. "Let $M$ be a countable transitive model of ZFC" is a way of speaking. Section 1.7 says what it stands for, and Section 5.8 turns it into a proof that needs only the consistency of ZFC. A measurable cardinal is a different thing: ZFC does not prove that one exists, and each theorem that uses one says so.

A few objects come back in many chapters. Test each new theorem on them.

- The stage $V_4$ with its 16 sets, and the stage $V_{\omega + \omega}$.
- The set $H(\kappa)$ of all sets that are built from fewer than $\kappa$ sets.
- The finite partial functions from $\omega$ to $\{0, 1\}$, which add one new real, and their relative with $\omega_2 \times \omega$ in place of $\omega$.
- The countable partial functions from $\omega_1$ to $\{0, 1\}$, which make CH true.
- The filter of the clubs of $\omega_1$, and a normal ultrafilter on a measurable cardinal.

## Notation

$\mathbf{V}$, $\mathbf{L}$ and $\mathbf{Ord}$ are the classes of all sets, of the constructible sets and of the ordinals. $V_\alpha$ and $L_\alpha$ are the stages of the two hierarchies. $\varphi^M$ is the formula $\varphi$ with all its quantifiers restricted to $M$. $H(\kappa)$ is the set of the sets whose transitive closure has fewer than $\kappa$ elements. Infinite cardinals are $\kappa$, $\lambda$, $\mu$ and $\theta$, and $\mathfrak{c}$ is $2^{\aleph_0}$. These letters are those of F3.

$\mathbb{P}$ and $\mathbb{Q}$ are forcing posets, with conditions $p$, $q$ and $r$ and the largest condition $1$. The sign $p \perp q$ says that $p$ and $q$ are incompatible. $\operatorname{Fn}(I, J)$ is the set of the finite partial functions from $I$ to $J$, and $\operatorname{Fn}(I, J, \kappa)$ is the set of those with fewer than $\kappa$ elements. The letters $G$ and $H$ are generic filters. $\tau$ and $\sigma$ are names, $\tau_G$ is the value of $\tau$, and $\check{x}$ is the canonical name of $x$. $M[G]$ is the generic extension, and $p \Vdash \varphi$ says that $p$ forces $\varphi$. $\lVert \varphi \rVert$ is the Boolean value of $\varphi$.

$\operatorname{Ult}(\mathbf{V}, U)$ is the ultrapower of the universe by an ultrafilter $U$, and $j$ is an elementary embedding with the critical point $\operatorname{crit}(j)$. $\mathcal{N}$ and $\mathcal{C}$ are the spaces $\omega^\omega$ and $2^\omega$. In Chapter 11, $G(A)$ is the game with the payoff set $A$.

A real is an element of $\omega^\omega$, of $2^\omega$ or of $\mathcal{P}(\omega)$, and the text says which. A theorem names its theory if that theory is not ZFC. A reference such as "F3, Section 8.2" points to a section of F3.

## The four parts

Part I, Chapters 1 to 3, looks inside the universe. Chapter 1 asks which sentences keep their meaning in a model. Chapter 2 builds $\mathbf{L}$ from the sets that formulas can name. Chapter 3 proves that the axiom of choice and the generalized continuum hypothesis hold in $\mathbf{L}$, and finds a Suslin line there.

Part II, Chapters 4 to 6, builds larger models. Chapter 4 has posets, dense sets and generic filters. Chapter 5 defines names and proves the forcing theorem: whatever is true in the extension is forced by a condition. Chapter 6 proves Cohen's theorem, and it gives a model of the axioms without choice.

Part III, Chapters 7 to 9, controls the extension. Chapter 7 finds which cardinals survive. Chapter 8 proves Easton's theorem, which says what $2^\kappa$ can be for the regular cardinals $\kappa$. Chapter 9 repeats forcing $\omega_2$ times and gets a model of Martin's axiom.

Part IV, Chapters 10 to 12, looks at what lies past ZFC and at what lies below it. Chapter 10 has measurable cardinals and Scott's theorem that $\mathbf{V} = \mathbf{L}$ fails if one exists. Chapter 11 studies the sets of reals that we can define, and games of infinite length. Chapter 12 tells how computers have checked the independence of CH.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:f9-chapter-graph checks this section by section.

- The shortest path to the milestone: Sections 1.1 to 1.5, 1.7, 2.1 to 2.6 and 3.1 to 3.5. Then come Sections 4.1 to 4.4, 4.6, 4.7, 5.1 to 5.6, 5.8 and 6.1 to 6.4.
- Forcing without $\mathbf{L}$: Sections 1.1 to 1.5, 1.7, 4.1 to 4.4, 4.6, 4.7 and 5.1 to 5.8. Then come Sections 6.1 to 6.3 and 6.6. Read also the first theorem of Section 6.4, which does not need $\mathbf{L}$.
- The path to F16 Large Cardinals and Inner Models: Chapters 1 to 3, and Sections 4.1 to 4.4, 4.6, 4.7 and 5.1 to 5.8. Then come Sections 6.1 to 6.4, 6.6 and 10.1 to 10.8.
- The path to F17 Descriptive Set Theory and Borel Combinatorics: Sections 1.1 to 1.5, 1.7, 1.8, 2.1 to 2.6 and 3.1 to 3.7. Then come Sections 4.1 to 4.4, 4.6, 4.7, 5.1 to 5.8, 6.1 to 6.6, 7.1 to 7.6 and 7.8. Last come Sections 9.1 to 9.8 and 10.1 to 10.3, and Chapter 11.
- The path to G43 Set-Theoretic Topology: the path to F17 without Chapters 10 and 11, and with Section 9.9.
- Machines: the shortest path to the milestone, and Chapter 12.
- A course of one semester: Sections 1.1 to 1.7, 2.1 to 2.6 and 3.1 to 3.5. Then come Sections 4.1 to 4.8, 5.1 to 5.8 and 6.1 to 6.8. It ends with the milestone and a model without choice.
