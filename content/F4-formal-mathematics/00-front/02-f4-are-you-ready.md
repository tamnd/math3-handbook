---
title: Are you ready?
---

This test checks the skills that this book uses from F1 Proofs and A1 Linear Algebra. It has 15 questions. Do Questions 1 to 9 and 12 to 15 with a pencil, and Questions 10 and 11 by reading. Most people need about 40 minutes. The answers are at the back of the book, in @sec:f4-answers, and each answer names the section of F1 or A1 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 11 are needed from Chapter 1 on. Questions 12 to 15 are needed for Chapter 9.

## Statements and quantifiers

1. Is $(p \to q) \to (\neg q \to \neg p)$ a tautology? Give a reason.
2. Write the negation of the statement "for every $\varepsilon > 0$ there is an $N$ such that $|a_n| < \varepsilon$ for all $n \ge N$", with no "not" in front of a quantifier.

## Proofs and induction

3. Prove that the square of an odd integer is odd.
4. Prove by induction that $1 + 3 + 5 + \dots + (2n - 1) = n^2$ for every natural number $n \ge 1$.
5. The factorial is defined by $0! = 1$ and $(n + 1)! = (n + 1) \cdot n!$. Compute $4!$ from this definition, one step at a time. Which theorem of F1 says that such a definition gives exactly one function on the natural numbers?

## Sets, functions and relations

6. Prove that $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ for all sets $A$, $B$ and $C$.
7. Let $f : \mathbb{R} \to \mathbb{R}$ with $f(x) = x^2$. Find the image $f([-1, 2])$ and the preimage $f^{-1}([1, 4])$. Is $f$ injective?
8. Prove that the composition of two injective functions is injective.
9. On the integers, let $a \sim b$ when 3 divides $a - b$. Prove that $\sim$ is an equivalence relation, and list its equivalence classes.

## Lean

10. Read this proof. Say in words what each of its three tactic lines does, and what the goal is after the line `constructor`.

```lean
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  · exact hp
  · exact hq
```

11. A Lean file has a theorem whose proof is `sorry`. Does the file compile? What does the command `#print axioms` print for this theorem?

## Linear algebra

12. Show that the set of vectors $(x, y, z)$ in $\mathbb{R}^3$ with $x + y + z = 0$ is a subspace. Find a basis of it and its dimension.
13. Define the kernel and the image of a linear map $T : V \to W$. Prove that the kernel is a subspace of $V$.
14. State the rank-nullity theorem. The linear map $T : \mathbb{R}^4 \to \mathbb{R}^2$ is given by $T(x_1, x_2, x_3, x_4) = (x_1 + x_2, x_3 + x_4)$. Find the dimensions of its kernel and its image.
15. Write the matrix of the linear map $T(x, y) = (x + 2y, 3x)$ in the standard basis of $\mathbb{R}^2$. Then write the matrix of $T \circ T$.
