---
title: Are you ready?
---

This test checks the skills that this book uses from F1 Proofs and F2 Logic. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:f5-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 5 are needed from Chapter 1 on. Questions 6 and 7 are needed for Chapters 1 and 14. Questions 8 to 10 are needed for Chapters 7 to 9. Questions 11 to 15 are needed for Chapters 9, 10 and 13, and questions 12 and 13 also for Chapters 1 and 3.

## Induction, recursion and counting

1. Prove by induction that $1 + 2 + \cdots + n = \frac{n(n + 1)}{2}$ for every $n \ge 1$.
2. Define $f \colon \mathbb{N} \to \mathbb{N}$ by $f(0) = 1$ and $f(n + 1) = 2f(n) + 1$. Compute $f(0), \ldots, f(4)$, guess a closed form for $f(n)$, and prove it.
3. Cantor's pairing is $\pi(m, n) = T(m + n) + n$, where $T(d) = \frac{d(d + 1)}{2}$. Compute $\pi(2, 3)$. Find the pair $(m, n)$ with $\pi(m, n) = 12$.
4. Show that the set of infinite sequences of zeros and ones is not countable.
5. Show that the set of finite strings over the alphabet $\{a, b\}$ is countable.

## Propositional logic

6. Write the truth table of $(p \to q) \wedge (q \to p)$. For which valuations is it true?
7. Write $(p \wedge q) \to r$ in conjunctive normal form. Is the set of clauses $\{p \vee q, \ \neg p, \ \neg q\}$ satisfiable?

## First-order logic

8. In the language with one binary relation symbol $R$, write a sentence that says that $R$ is a strict linear order with no largest element. Give a structure that is a model of it, and a strict linear order that is not.
9. State Gödel's completeness theorem. Suppose that a machine can list the axioms of a theory $T$. Why can a machine then list the sentences $\sigma$ with $T \models \sigma$?
10. A program is given a finite tree of formulas and must decide whether the tree is a correct derivation. What must it check at each node, and why does it always stop?

## Arithmetic and coding

11. Use the axioms $x + 0 = x$ and $x + S(y) = S(x + y)$ of Robinson arithmetic to prove $\bar{2} + \bar{2} = \bar{4}$ in $\mathsf{Q}$, where $\bar{n}$ is the numeral $S(S(\cdots S(0)))$ with $n$ symbols $S$.
12. Is the formula $\exists z < S(y) \; (x \cdot z = y)$ bounded? What does it say about $x$ and $y$ in $\mathbb{N}$? Is the formula $\exists y \, (y + y = x)$ bounded, and is it equivalent in $\mathbb{N}$ to a bounded formula?
13. In the Gödel numbering of F2, the symbols $\bot$, $\neg$ and $\wedge$ have the numbers 1, 2 and 3, and the string $s_1 \cdots s_k$ has the number $p_1^{\# s_1 + 1} \cdots p_k^{\# s_k + 1}$, where $p_i$ is the $i$-th prime. Which string has the number $5400$? Is it a formula?
14. Gödel's $\beta$ function sends $(c, d, i)$ to the remainder of $c$ divided by $1 + (i + 1)d$. Find $c$ and $d$ with $\beta(c, d, 0) = 1$ and $\beta(c, d, 1) = 2$.
15. State Gödel's first incompleteness theorem in the form of F2. What does the hypothesis "a decidable set of axioms" ask for, and why can it not be dropped?
