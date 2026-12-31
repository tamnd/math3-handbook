---
title: How to use this book
---

Take a map of a country and the sentence "it is raining here". The sentence has no single truth value. It is true on a part of the map, and we agree that this part is open: if it rains at a place, it rains at all places near it. Now take the sentence "it is not raining here". We call it true at a place if no rain falls in some region around the place. On the front line, the edge of the rain, neither sentence is true. So on this map "it rains or it does not rain" is not true everywhere.

The truth values of the map are its open sets. "And" is the intersection, "or" is the union, and "not" is the largest open set that lies outside. Most rules of logic survive. One rule fails: from "not not $A$" we cannot go back to $A$. If the rain covers a region except for one thin line, then "it is not true that it does not rain" holds on the line too.

Now let everything depend on the place and not only the weather. A number becomes a continuous function on the map. A set becomes a sheaf, which is a family of sets that varies with the place. The sheaves form a category in which one can take products, subsets, sets of functions and sets of subsets, as with sets. A category of this kind is called a topos. The truth values can be the open sets of a space, the stages of a growing list, or the parts of an arrow in a graph.

This freedom has two great uses, and they are the milestone of the book. The first is Cohen's theorem on the continuum hypothesis: is there a set of real numbers that is larger than $\mathbb{N}$ and smaller than $\mathbb{R}$? In a suitable topos such a set exists. The second use turns a list of axioms into a topos. For each theory of a certain broad kind there is one topos that contains the most general model of the theory, and each other model is an image of it. @fig:f10-chapter-graph shows the twelve chapters and the way to these two theorems.

::: figure fig:f10-chapter-graph {fig=f10-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapters 9 and 10 have the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter can also use chapters from which a path of arrows reaches it. Only the arrows that no other path of arrows gives are drawn. A chapter often needs only a few sections of an earlier one, and the reading paths below take this into account.
:::

## Why read it

A topos has three faces. It is a world of sets, in which one can reason with elements and functions, but with a logic of its own. It is a space, given by its sheaves, even when it has no points. And it is a theory, up to a change of its language. The book proves that each face describes the same object. Then you can take a question that is hard on one side and answer it on another.

Here are three examples. In the sheaves on a line, the real numbers of the topos are the continuous functions on the line. So a proof about real numbers that uses no excluded middle and no choice is at the same time a proof about continuous functions, and Chapter 6 shows how. The second example is a space without points. Chapter 7 finds sheaves on a "space" that has many open parts and not a single point, and Chapter 9 uses such a space for Cohen's theorem. The third example is a world in which each function from $\mathbb{N}$ to $\mathbb{N}$ can be computed by a program. Chapter 11 builds it, and in it "there is" means "a program finds it".

When you finish the book, you can:

- compute the truth values of a category of presheaves, and evaluate an implication or a negation at a stage;
- decide if a family of arrows covers, check the sheaf condition on a site, and compute a sheafification in two steps;
- recognize a category of sheaves by the axioms of Giraud, and recover a site from it;
- classify subobjects in an elementary topos, and build power objects, exponentials, quotients and slices;
- translate a sentence into the internal language of a topos, and back into a statement about covers;
- say which steps of a proof with sets remain correct in each topos, and which need excluded middle or choice;
- find the points of a topos, and give a topos without points;
- pass between Grothendieck topologies, closure operators and subtoposes;
- prove that the continuum hypothesis can fail in a category that satisfies the axioms for the category of sets;
- write down a geometric theory, build its classifying topos, and read a theorem about the theory from the topos;
- explain why each function on the natural numbers of the effective topos is computable;
- find the notions of this book in the Lean library Mathlib, and say what is not there.

## Who this book is for

The book is for students in the first year of a graduate program who have finished F2 Logic and F6 Category Theory. Adults who study at home can use it too, since every exercise has a solution or a hint. The planned volume F23 Univalent Foundations starts from it.

You need these parts of earlier books.

- From F6: Chapters 1, 2, 4, 5 and 6 on categories, functors, the Yoneda lemma, limits and adjunctions, and equivalences from Chapter 3. You also need Chapter 7 on subobjects and the special adjoint functor theorem, Chapter 8 on monads, and the cartesian closed categories of Chapter 10. Chapter 12 on sheaves on a space is the source of the first examples. The formula for Kan extensions from Chapter 11 is used in three places, and the text recalls it there.
- From F2: natural deduction in Chapters 3 and 6, Boolean algebras and ultrafilters in Sections 2.3 to 2.5, and languages, structures and truth in Chapter 5.
- From books that these two need: Chapters 6 to 9 of F3 on cardinals, the lemma of Zorn and the continuum hypothesis. Chapters 1 to 4 of G1 give topological spaces and connected spaces. You also need group actions from A3, rings and their ideals from A4, and the real numbers as cuts from N1.

You do not need algebraic geometry, computability or forcing. When an example comes from one of these subjects, the text explains it from the start or names the book that has it. Take the test @sec:f10-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. One small and concrete case: a set that grows with time, a graph, a function on a line, or one finite piece of information. The case comes back when the theorem that explains it is there.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each new notion is shown at once in the same few examples. Then come the theorems with full proofs, and more examples. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Chapters 1 to 11 have programs in the language Go. They list sieves and topologies, sheafify small presheaves, evaluate formulas by stages and run expressions with two combinators. They are in the folder `examples/F10` of the source of the book, with tests that check their numbers.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has sites, sheaves, sheafification and subobject classifiers. At the end of 2026 it had no theorem of Giraud, no geometric morphisms and no classifying toposes. Chapter 12 reads what is there. Each other chapter has at most one exercise in Lean, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, and most of them guide you through a proof. Every exercise has a solution or a hint at the end of its chapter.

Some theorems are stated without proof, because their proofs need a book of their own. Examples are Barr's theorem in Section 10.8 and the continuity of all functions on the real numbers of the effective topos in Section 11.9. The text marks each of them and says where to find its proof, and no proof of this book uses them.

A result that exists only as a preprint is called a claim here. The text gives its date and a link, and it says that no referee has checked it. No theorem of this book is such a claim, and no proof uses one.

## How to read

Take a pencil, and compute each new notion for directed graphs before you read its first theorem. Graphs are small enough to draw, and they already have five truth values for an edge.

Three habits help.

First, ask at which stage a statement is made. "There is an $x$" can be true at a stage because an $x$ exists there, or because one exists on each piece of a cover. The second is weaker, and the difference between the two is the subject of Chapter 3.

Second, ask which rules of logic a proof uses. A proof by contradiction shows that something is not false. In a topos this is less than true. The text says so when it uses excluded middle or choice.

Third, read a definition by arrows twice. The first time, read it in the category of sets, where it says something that you know. The second time, read it at one stage of a presheaf.

Five families of examples come back in many chapters. Test each new theorem on them.

- Sets that vary along a chain of stages, such as the days of a week.
- Directed graphs, where an edge and a vertex are the two stages.
- Sets with an action of a group.
- Sheaves on a space, where the stages are the open sets.
- From Chapter 8 on, the sheaves for "not not" on a poset, where a statement holds if it holds densely often.

## Notation

$\mathcal{C}$ and $\mathcal{D}$ are small categories, and $c$, $d$, $e$ are their objects, which are also called stages. $\mathsf{PSh}(\mathcal{C})$ is the category of the presheaves of sets on $\mathcal{C}$. The restriction of an element $x \in P(c)$ along an arrow $f \colon d \to c$ is $x \cdot f$. F6 writes $P(f)(x)$ for it. Sieves are $S$ and $R$, a Grothendieck topology is $J$, and $\mathsf{Sh}(\mathcal{C}, J)$ is the category of sheaves on a site. $\mathsf{Sh}(X)$ is the category of sheaves on a space $X$.

$\mathcal{E}$ and $\mathcal{F}$ are toposes. The object of truth values is $\Omega$, with $\top \colon 1 \to \Omega$ for "true". $PX$ is the power object of $X$, and $B^A$ is the exponential. A geometric morphism $f$ has the inverse image $f^*$ and the direct image $f_*$, with $f^* \dashv f_*$. The maps $\exists_f$ and $\forall_f$ between subobjects are the left and the right adjoint of the inverse image. $U \Vdash \varphi(a)$ says that $\varphi$ holds for $a$ at the stage $U$.

The word "topos" without an adjective means an elementary topos, from Chapter 5 on. A category of sheaves on a small site is a "Grothendieck topos", and the text writes both words. A reference such as "F6, Section 4.3" points to a section of F6.

## The five parts

Part I, Chapters 1 to 3, is about sets that vary. Chapter 1 finds the truth values, the subsets and the functions of a category of presheaves. Chapter 2 says what a cover is in a category without points. Chapter 3 proves that each presheaf has an associated sheaf, and it finds the truth values of a category of sheaves.

Part II, Chapters 4 to 6, says what a topos is. Chapter 4 has the axioms of Giraud, which recognize the categories of sheaves. Chapter 5 has the much shorter axioms of Lawvere and Tierney. Chapter 6 gives each topos a language in which one can reason as with sets.

Part III, Chapters 7 and 8, is about maps between toposes. Chapter 7 defines geometric morphisms and points, and proves Deligne's theorem that many toposes have enough points. Chapter 8 finds the parts of a topos, one for each operator on its truth values with three simple rules.

Part IV, Chapters 9 and 10, has the milestone. Chapter 9 builds a topos in which the continuum hypothesis fails and one in which it holds. Chapter 10 builds the classifying topos of a geometric theory.

Part V, Chapters 11 and 12, is about computation. Chapter 11 builds a topos from programs. Chapter 12 reads the definitions of the book in Mathlib, and it says where the subject goes.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that the main results of its sections use, and the program of @fig:f10-chapter-graph checks this section by section. Some examples, remarks and side results point to a section outside the path. You can skip them.

- The shortest path to the milestone: Sections 1.1 to 1.7, 1.9, 2.1 to 2.7, 3.1 to 3.8 and 4.1 to 4.4. Then come Chapter 5 and Sections 6.1 to 6.6, 6.9, 7.1 to 7.5, 8.1 to 8.6 and 8.8. Last come Chapter 9 and Sections 10.1 to 10.6.
- Only the independence of the continuum hypothesis: the same path without Chapter 10, and with only Section 7.2 from Chapter 7.
- Logic and computation: Sections 1.1 to 1.7, 1.9, 2.1 to 2.6, 3.1 to 3.8 and 4.1 to 4.3. Then come Chapters 5 and 6, Sections 7.2, 8.1 to 8.6 and 8.8, and Chapter 11.
- Geometry: Chapters 1 to 4, Sections 5.1 to 5.8, and Chapter 7.
- The path to F23 Univalent Foundations: Chapters 1 to 8, and then Section 12.8.
- The path to condensed sets: Chapters 1 to 4, Sections 5.1 to 5.6 and 7.1 to 7.8, and Chapter 12.
- A course of one semester: Sections 1.1 to 1.7, 1.9, 2.1 to 2.7, 3.1 to 3.8 and 4.1 to 4.3. Then come Chapter 5 and Sections 6.1 to 6.6 and 7.2. The course ends with Sections 6.9, 8.1 to 8.6 and 8.8 and Chapter 9, or with Sections 7.3 to 7.5 and 10.1 to 10.6.
