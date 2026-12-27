---
title: Are you ready?
---

This test checks the skills that this book uses from F2 Logic, F3 Set Theory, F5 Computability and F7 Type Theory. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:f13-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 2, 3 and 9 are needed for Chapter 1, and Questions 1 and 13 for Chapter 2. Questions 5, 6 and 7 are needed for Chapter 3, Question 10 for Chapter 5, and Question 8 for Chapter 6. Questions 14 and 15 are needed for Chapter 7, Question 11 for Chapters 8 and 10, and Questions 4 and 12 for Chapter 9.

## Logic and arithmetic

1. Describe a derivation in natural deduction of $\exists x \, \forall y \, R(x, y) \to \forall y \, \exists x \, R(x, y)$. In which steps must you check the eigenvariable condition? Show that the converse has no derivation.
2. Two axioms of Peano arithmetic say $\forall x \, (x + 0 = x)$ and $\forall x \, \forall y \, (x + S(y) = S(x + y))$. Prove $\forall x \, (0 + x = x)$ from them. To which formula do you apply the induction schema? Why is induction necessary, although each single case $0 + \bar{n} = \bar{n}$ needs no induction?
3. Let $T$ be Peano arithmetic with the extra axiom $\neg \mathrm{Con}_{\mathsf{PA}}$. Is $T$ consistent? Are all its theorems true? Does $T$ prove that $\mathsf{PA}$ is consistent?
4. Add a new constant $c$ to the language of arithmetic. Show that there is a structure in which all true sentences of arithmetic hold and also $c > 0$, $c > 1$, $c > 2$ and so on. Which theorem do you use?

## Ordinals

5. Put the ordinals $\omega + 1$, $1 + \omega$, $\omega \cdot 2$, $2 \cdot \omega$ and $(\omega + 1) \cdot \omega$ in order, and say which of them are equal.
6. Compute the Cantor normal form of $(\omega^2 + \omega \cdot 3 + 1) + (\omega^2 \cdot 2 + 5)$ and of $2^{\omega \cdot 2 + 1}$. Which is larger, $\omega^{\omega} + \omega^3$ or $\omega^{\omega} + \omega^2 \cdot 7$? What is the smallest ordinal $\alpha$ with $\omega^{\alpha} = \alpha$ called, and of which sequence is it the limit?
7. Let $A$ be a set of ordinals below $\alpha$. Suppose that each $\beta < \alpha$ is in $A$ if all ordinals below $\beta$ are in $A$. Prove that $A$ contains all ordinals below $\alpha$. Give a linear order with a set $A$ for which the same conclusion is false.
8. Write 10 in hereditary base 2. Compute the next member of the Goodstein sequence that starts with 10. Write the ordinal that belongs to each of the two numbers. Why does this show that the sequence ends?

## Computability

9. Define multiplication by primitive recursion from addition, and then $x \mapsto 2^x$ from multiplication. Name a computable function that is not primitive recursive, and say what one proves about it to see this.
10. Let $K$ be the set of all numbers $e$ such that program $e$ halts on the input $e$. Show that $K$ is computably enumerable. Why is its complement not computably enumerable?
11. For a program $e$, consider three statements: it halts on the input 0, it halts on each input, and it halts on finitely many inputs only. Write each of them with quantifiers over a decidable relation. In which class $\Sigma_n$ or $\Pi_n$ is it?
12. A program tests if $x$ is a prime number by a division of $x$ by each number from 2 to $x - 1$. The input $x$ has $n$ binary digits. How many divisions can this take, as a function of $n$? Is this polynomial time? Show that the set of the composite numbers is in NP.

## Proofs and terms

13. Derive the sequent $p \to q, \; q \to r \Rightarrow p \to r$ in the intuitionistic sequent calculus without the cut rule. What does the cut rule say? Why does the sequent $\Rightarrow \bot$ have no derivation without cuts?
14. Write the negative translation of $p \vee \neg p$, where $p$ is an atom. Show that intuitionistic logic proves it, although it does not prove $p \vee \neg p$.
15. Write a term of System T that doubles a number, with the recursor $R_{\mathbb{N}}$. Compute its value on the numeral $\underline{2}$. How many steps of the recursor do you need?
