---
title: Are you ready?
---

This test checks the skills that this book uses from F6 Category Theory and F2 Logic, and from F3 Set Theory and G1 Topology, which these two need. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:f10-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 3, 5, 6 and 10 are needed for Chapter 1, Question 15 for Chapter 2, and Questions 4 and 9 for Chapter 3. Question 7 is needed for Chapter 4, Question 8 for Chapter 5, and Questions 11 and 12 for Chapter 6. Questions 13 and 14 are needed for Chapter 9.

## Categories, functors and sheaves

1. Let $\mathcal{C}$ be the category with two objects $V$ and $E$ whose only arrows besides the identities are $s, t \colon V \to E$. Why is a presheaf $P$ on $\mathcal{C}$ the same as a directed graph? Draw the graphs of the representable presheaves of $V$ and of $E$. What does the Yoneda lemma say about the maps from the second graph to $P$?
2. Let $P$ be the graph with the vertices $a$ and $b$ and one edge $e$ from $a$ to $b$. List the objects and the arrows of the category of elements of $P$. Does this category have a terminal object, and what does the answer say about $P$?
3. Let $f \colon \{1, 2, 3, 4\} \to \{0, 1\}$ send each number to its remainder modulo 2. Find the pullback of $f$ along the inclusion of $\{0\}$. How many elements does the pullback of $f$ along $f$ have? Why does a category with all products and all equalizers have all limits?
4. What is the colimit of the sequence $\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z} \to \cdots$ of sets in which each map is $n \mapsto 2n$? When do two elements of the first and the third copy become equal? Which limits commute with colimits of this kind?
5. Let $A$ be a set. What is the right adjoint of the functor $X \mapsto X \times A$ on the category of sets, and what is the counit? Why does $X \mapsto X \times A$ preserve coproducts? Show with one example that $X \mapsto X^A$ does not.
6. Let $f \colon \{1, 2, 3\} \to \{a, b, c\}$ with $f(1) = a$ and $f(2) = f(3) = b$. The map $B \mapsto f^{-1}(B)$ on subsets has a left and a right adjoint. Compute both at the set $\{1, 2\}$.
7. What is a subobject of an object $X$ of a category? How many subobjects does a set with 3 elements have? The special adjoint functor theorem asks for a coseparating set. Find one with a single member in the category of sets.
8. Let $T(X)$ be the set of the finite words with letters in $X$. Describe the unit and the multiplication that make $T$ a monad. What is an algebra for this monad?
9. For an open set $U$ of the real line let $P(U)$ be the set of the constant functions $U \to \mathbb{R}$. Why is $P$ not a sheaf? What are the sections over $U$ of the sheaf associated with $P$? What is its stalk at 0?

## Logic

10. Let $a$, $b$, $x$ be elements of a Boolean algebra. Show that $a \wedge x \le b$ holds if and only if $x \le \neg a \vee b$. How many atoms does a Boolean algebra with 16 elements have, and how many ultrafilters?
11. Which of the formulas $A \to \neg\neg A$, $\neg\neg A \to A$ and $A \vee \neg A$ have a derivation without the rule of classical reasoning? Write down a derivation for each such formula.
12. Derive $\forall x \, \exists y \, R(x, y)$ from $\exists y \, \forall x \, R(x, y)$. Give a structure that shows that the other direction fails. Where does the rule for "there is" need a condition on its variable?

## Sets and spaces

13. Let $A$ be an infinite set. What is the size of the set of the finite subsets of $A$? What is the size of the set of the functions from finite subsets of $A$ to $\{0, 1\}$? What is the size of the set of all functions from $\mathbb{N}$ to $\mathbb{R}$?
14. What does the continuum hypothesis say? What is a strong limit cardinal, and why is $\beth_\omega$ one?
15. Let $U = (0, 1) \cup (1, 2)$ in the real line. Find the interior $V$ of the complement of $U$, and then the interior of the complement of $V$. Is the union of infinitely many open sets open, and is the intersection?
