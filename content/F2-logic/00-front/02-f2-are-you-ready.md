---
title: Are you ready?
---

This test checks the skills that this book uses from F1 Proofs. It has 15 questions. Do them with a pencil and no computer. Most people need about 40 minutes. The answers are at the back of the book, in @sec:f2-answers, and each answer names the section of F1 that teaches the skill. The questions use the notation of F1, with $\Rightarrow$ for "implies" and T and F for the truth values.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 3 and 7 to 10 are needed from Chapter 1 on. Questions 4 to 6 are needed for Chapters 5 and 6. Question 11 is needed for Chapters 2 and 7, questions 12 to 14 for Chapters 4, 7, 8 and 11, and question 15 for Chapter 10.

## Statements

1. Make the truth table of $((p \Rightarrow q) \wedge (q \Rightarrow r)) \Rightarrow (p \Rightarrow r)$. Is it a tautology?
2. Show that $p \Rightarrow q$ and $\neg q \Rightarrow \neg p$ are logically equivalent, and that $p \Rightarrow q$ and $q \Rightarrow p$ are not. Then write the contrapositive of "if $n^2$ is even, then $n$ is even".
3. Write a statement that uses only $p$, $q$, $\neg$ and $\wedge$ and is logically equivalent to $p \vee q$. Do the same for $p \Rightarrow q$.

## Quantifiers

4. Write the negation of $\forall \varepsilon > 0 \; \exists \delta > 0 \; \forall x \; (|x| < \delta \Rightarrow |f(x)| < \varepsilon)$, with the $\neg$ moved in until it stands only in front of a predicate, or not at all.
5. On the domain $\mathbb{N}$, which of the statements $\forall x \, \exists y \, (x < y)$ and $\exists y \, \forall x \, (x < y)$ is true? Give a reason for each answer, and say why the order of the quantifiers matters.
6. Let $P(x)$ and $Q(y)$ be predicates on a domain with at least one object, and let $S$ be a statement in which $x$ does not occur. Show that $(\exists x \, P(x)) \Rightarrow S$ and $\forall x \, (P(x) \Rightarrow S)$ have the same truth value. Then find a statement in prenex form, with all quantifiers at the front, that has the same truth value as $\exists x \, P(x) \Rightarrow \forall y \, Q(y)$.

## Proofs

7. Prove by cases that $n^2 + n$ is even for each integer $n$. Then prove by contradiction that there is no smallest positive rational number.

## Induction and recursion

8. Prove by induction that $1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1$ for each $n \ge 1$.
9. Let $a_1 = 1$, $a_2 = 3$ and $a_n = a_{n-1} + 2a_{n-2}$ for $n \ge 3$. Prove by strong induction that $a_n = (2^{n+1} + (-1)^n)/3$ for each $n \ge 1$.
10. Let $f(0) = 1$ and $f(n + 1) = 2f(n) + 1$ for each $n \in \mathbb{N}$. Compute $f(4)$, and prove that $f(n) = 2^{n+1} - 1$ for each $n$. Which theorem of F1 says that these two equations define exactly one function $f : \mathbb{N} \to \mathbb{N}$?

## Relations

11. On $\mathbb{Z}$, let $a \sim b$ when 4 divides $a - b$. Prove that $\sim$ is an equivalence relation. Is the rule $[a] \mapsto [a^2]$ a well-defined function from the quotient set $\mathbb{Z}/{\sim}$ to itself? Is the rule $[a] \mapsto$ (the remainder of $a$ on division by 8) a well-defined function from $\mathbb{Z}/{\sim}$ to $\mathbb{N}$? Give a reason for each answer.

## Countable and uncountable sets

12. For each $n \ge 1$, let $A_n = \{m/n : m \in \mathbb{Z}\}$. Show that each $A_n$ is countable, and conclude that $\mathbb{Q}$ is countable.
13. Let $\Sigma$ be a countable set of symbols. Prove that the set of all finite strings of symbols from $\Sigma$ is countable. Conclude that there are countably many statements built from the letters $p_0, p_1, p_2, \dots$ with $\neg$, $\wedge$, $\vee$, $\Rightarrow$ and parentheses.
14. Prove that the set of all functions from $\mathbb{N}$ to $\{0, 1\}$ is uncountable. Use question 13 to show that some set of natural numbers is not described by any finite string of symbols from a countable set $\Sigma$.

## The natural numbers

15. Let $E = \{0, 2, 4, \dots\}$ be the set of even natural numbers, with $z = 0$ and $s(n) = n + 2$. Is $(E, z, s)$ a Peano system? Then let $a$ be an object that is not a natural number, let $P = \mathbb{N} \cup \{a\}$ and $z = 0$, and let $s(n) = n + 1$ for $n \in \mathbb{N}$ and $s(a) = a$. Which of the three conditions of a Peano system hold for $(P, z, s)$, and which fail?
