---
title: Are you ready?
---

This test checks the skills that this book uses from F2 Logic and F4 Formal Mathematics. It has 15 questions. Do the first nine with a pencil and no computer. For questions 10 to 15 you may use Lean to check your answers after you write them. Most people need about 45 minutes. The answers are at the back of the book, in @sec:f7-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 5 are needed from Chapter 2 on. Questions 6 to 8 are needed for Chapters 3 and 7. Question 9 is needed for Chapters 6 and 13. Questions 10 to 15 are needed for Chapters 7 to 12.

## Natural deduction

1. Give a natural deduction derivation of $(p \to q) \to ((q \to r) \to (p \to r))$. Say which step discharges each assumption.
2. Give a derivation of $\neg \neg (p \vee \neg p)$ that does not use RAA.
3. F2 gave a table of three values $0 < \frac{1}{2} < 1$ with $a \to b = 1$ if $a \le b$ and $a \to b = b$ if $a > b$. Compute the value of Peirce's law $((p \to q) \to p) \to p$ when $p$ has the value $\frac{1}{2}$ and $q$ the value $0$. What does the result show?
4. State the deduction theorem for the Hilbert system of F2.
5. Let $\varphi$ be a formula built from propositional variables with $\to$ only. Let $c(\varphi)$ be the number of symbols $\to$ in $\varphi$, and $v(\varphi)$ the number of occurrences of variables. Prove by induction on formulas that $v(\varphi) = c(\varphi) + 1$.

## First-order logic

6. In the formula $\exists y \, R(x, y)$, which variables are free and which are bound? Is the term $y$ substitutable for $x$ in it? What goes wrong if we replace $x$ by $y$ without care?
7. A student derives $\forall x \, P(x)$ from the open assumption $P(x)$ by the rule ${\forall}\mathrm{I}$. Which condition does the step break? Give a structure that shows that the step is not sound.
8. Give a derivation of $\exists x \, P(x) \to \neg \forall x \, \neg P(x)$ that does not use RAA.
9. State Gödel's second incompleteness theorem in the form of F2.

## Lean

10. Give the types of the terms `fun (n : ℕ) => n + 1` and `fun (α : Type) (a : α) => a`. In which universe is the type of the second term?
11. Write `Prop`, `Type` and `Type 1` in the form `Sort u`. Why does Lean not have `Type : Type`?
12. Write a term, not a tactic proof, of the type `p ∧ q → q ∧ p`, where `p q : Prop`.
13. The recursor `Nat.rec` gives a function `f : ℕ → ℕ` with `f 0 = z` and `f (n + 1) = s n (f n)`. Take `z = 5` and `s n r = r + 2`. Compute `f 3`, and give a formula for `f n`.
14. Let `n : ℕ` be a variable. Which of the equations `2 + 2 = 4`, `n + 0 = n` and `0 + n = n` does Lean prove by `rfl`? Why does one of them fail?
15. Name the three standard axioms of Lean. What does `#print axioms` show for a theorem? Which of the three axioms does the proof of `Classical.em` use?
