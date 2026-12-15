---
title: Are you ready?
---

This test checks the skills that this book uses from F1 Proofs. It has 15 questions. Do them with a pencil and no computer. Most people need about 40 minutes. The answers are at the back of the book, in @sec:f3-answers, and each answer names the section of F1 that teaches the skill. The questions use the notation of F1, with $A \preceq B$ when there is an injection from $A$ to $B$ and $A \approx B$ when there is a bijection.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 6 are needed from Chapter 1 on. Questions 7 to 9 and 14 are needed for Chapters 2 to 5, and questions 10 to 13 for Chapters 6 to 8. Question 15 is needed only for the Lean sections at the ends of the chapters.

## Sets

1. Let $X = \{1, 2, 3, 4, 5, 6\}$, $A = \{1, 2, 3, 4\}$ and $B = \{3, 4, 5\}$. Compute $A \cup B$, $A \cap B$, $A \setminus B$ and $X \setminus (A \cup B)$. Then prove that $(X \setminus A) \cap (X \setminus B) = X \setminus (A \cup B)$ for all sets $X$, $A$ and $B$.
2. Write out $\mathcal{P}(\{0, 1\})$ and $\{0, 1\} \times \{a, b, c\}$. If $A$ has $n$ elements, how many elements does $\mathcal{P}(A)$ have? Prove that $\mathcal{P}(A) \cap \mathcal{P}(B) = \mathcal{P}(A \cap B)$ for all sets $A$ and $B$. Is $\mathcal{P}(A) \cup \mathcal{P}(B) = \mathcal{P}(A \cup B)$ always true?

## Functions

3. Let $f, g \colon \mathbb{N} \to \mathbb{N}$ with $f(n) = 2n$, and $g(n) = n/2$ for even $n$ and $g(n) = (n - 1)/2$ for odd $n$. Which of $f$ and $g$ are injective, and which are surjective? Compute $g \circ f$ and $f \circ g$. Then prove that the composition of two injections is an injection.
4. Let $f \colon \mathbb{Z} \to \mathbb{N}$ with $f(n) = |n|$. Find two different right inverses of $f$. Why does $f$ have no left inverse? F1 names an axiom that gives a right inverse for each surjection between infinite sets. Which axiom is it?

## Relations

5. Let $A = \{1, 2, 3, 4, 5, 6\}$ with the partition $\{\{1, 4\}, \{2, 5, 6\}, \{3\}\}$. How many ordered pairs does the equivalence relation of this partition have? Then, on $\mathbb{N} \times \mathbb{N}$, let $(a, b) \sim (c, d)$ when $a + d = b + c$. Prove that $\sim$ is transitive.
6. Order $\mathcal{P}(\{1, 2, 3\})$ by $\subseteq$. Find all upper bounds and the least upper bound of $\{\{1\}, \{2\}\}$. Then remove the set $\{1, 2, 3\}$. Which elements of the set that is left are maximal? Does it have a greatest element?

## Induction and recursion

7. Prove by induction that $2^n > n$ for each $n \in \mathbb{N}$. Then prove by strong induction that each natural number $n \ge 12$ is a sum of 4s and 5s.
8. State the well-ordering principle of $\mathbb{N}$. Use it to prove that there is no sequence $n_0 > n_1 > n_2 > \dots$ of natural numbers that decreases forever. Is the same true in $\mathbb{Z}$? Is it true in the set of rational numbers $q \ge 0$?
9. Let $B_0 = \emptyset$ and $B_{n+1} = B_n \cup \{B_n\}$ for each $n \in \mathbb{N}$. Write out $B_1$, $B_2$ and $B_3$, and count the elements of $B_3$. Prove that $B_n \subseteq B_{n+1}$ for each $n$. Which theorem of F1 says that the two equations define exactly one sequence?

## Cardinality

10. Prove that the set of all finite subsets of $\mathbb{N}$ is countable.
11. Let $f \colon \mathbb{N} \to \mathcal{P}(\mathbb{N})$ with $f(n) = \{k(n + 1) : k \in \mathbb{N}\}$, the set of multiples of $n + 1$. Find the set $D = \{n \in \mathbb{N} : n \notin f(n)\}$, and check that $D \ne f(n)$ for each $n$. Then prove that the set of all sequences of 0s and 1s is uncountable.
12. State Cantor's theorem on the power set. Then let $U$ be a set such that every subset of $U$ is an element of $U$. Show that there is a surjection from $U$ onto $\mathcal{P}(U)$, and conclude that no such set $U$ exists.
13. State the Schröder-Bernstein theorem. Use it to prove that $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$, with the maps $n \mapsto (n, 0)$ and $(m, n) \mapsto 2^m 3^n$.

## The natural numbers

14. Let $P = \{1, 2, 4, 8, \dots\}$ be the set of powers of 2, with $z = 1$ and $s(x) = 2x$. Is $(P, z, s)$ a Peano system? By the recursion theorem, there is exactly one function $g \colon \mathbb{N} \to P$ with $g(0) = 1$ and $g(n + 1) = 2g(n)$. What is $g$, and is it a bijection?

## Lean

15. Write a Lean proof, in the style of F1, Section 12.4, of `example {α : Type} (A B C : Set α) : A ∩ B ⊆ A ∪ C`. Say in words what each line of your proof does.
