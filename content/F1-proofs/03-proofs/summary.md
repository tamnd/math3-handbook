---
title: Summary
---

- A proof is a finite chain of statements. Each statement is an axiom, a definition, an earlier theorem, a hypothesis, or it follows from earlier statements by a rule of logic (@def:proof). Examples are not a proof.
- An integer $n$ is even if $n = 2k$ and odd if $n = 2k + 1$ for an integer $k$ (@def:even, @def:odd). Each integer is even or odd, and no integer is both (@prop:even-or-odd).
- A direct proof of "if $P$, then $Q$" assumes $P$, unfolds the definitions, and reaches $Q$. The sum of two odd integers is even (@prop:sum-of-odds-even), and their product is odd (@prop:pf-odd-product).
- A proof by contrapositive proves "if not $Q$, then not $P$". It shows that $n^2$ is even only when $n$ is even (@prop:square-even-iff).
- A proof by contradiction assumes the negation and reaches a false statement. It shows that no rational number has the square 2, so $\sqrt2$ is irrational (@thm:no-rational-square-two).
- A proof by cases proves the conclusion in each case, and the cases must cover all the possibilities. A proof by exhaustion checks finitely many cases one by one.
- One counterexample disproves a "for all" statement. It must satisfy the hypothesis and fail the conclusion. The formula $n^2 + n + 41$ gives primes for $n$ from 0 to 39 and fails at $n = 40$.
- In Lean, `intro` takes an arbitrary object or a hypothesis, `rcases` takes out a witness or splits cases, `exact` closes a goal, `apply` uses a theorem, and `by_contra` starts a proof by contradiction.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{Q}$ | the rational numbers | @sec:proof-by-contradiction |
