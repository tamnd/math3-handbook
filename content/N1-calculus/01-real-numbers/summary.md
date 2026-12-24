---
title: Summary
---

- The rationals have gaps: the set of positive rationals with square less than 2 has no least upper bound in $\mathbb{Q}$ (@prop:reals-rationals-gap).
- An ordered field obeys eleven axioms for $+$, $\cdot$ and $<$. All rules of inequalities follow from them. The absolute value $\lvert x \rvert$ gives the distance $\lvert x - y \rvert$, and $\lvert x - c \rvert < r$ means $c - r < x < c + r$.
- The triangle inequality $\lvert x + y \rvert \le \lvert x \rvert + \lvert y \rvert$ holds in each ordered field (@thm:reals-triangle).
- The supremum is the least upper bound. $\mathbb{R}$ is a complete ordered field: each nonempty set that is bounded above has a supremum. A number $s$ is $\sup A$ when it is an upper bound and for each $\varepsilon > 0$ some element of $A$ passes $s - \varepsilon$ (@prop:reals-sup-approx).
- The natural numbers are not bounded above, so $1/n < \varepsilon$ for large $n$ (@thm:reals-archimedean). Each real $x$ has an integer part $\lfloor x \rfloor$, and between two reals lies a rational (@thm:reals-rationals-dense).
- Each $x > 0$ has exactly one positive $n$-th root (@thm:reals-nth-root). Bisection on exact rationals computes $\sqrt{2}$ to any number of places.
- Nested closed bounded intervals have a common point, and exactly one when their lengths shrink to 0 (@prop:reals-nested-intervals). Decimal expansions are nested intervals of length $10^{-k}$.
- $\mathbb{R}$ is uncountable (@thm:reals-uncountable), so most real numbers are irrational.
- Dedekind cuts or Cauchy sequences build $\mathbb{R}$ from $\mathbb{Q}$, and any two complete ordered fields are the same up to one renaming (@prop:reals-unique-field).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{R}$ | the field of the real numbers | @sec:completeness-axiom |
| $\lvert x \rvert$ | the absolute value of a real number | @sec:ordered-field |
| $\sup A$ | the supremum of a set, its least upper bound | @sec:completeness-axiom |
| $\inf A$ | the infimum of a set, its greatest lower bound | @sec:completeness-axiom |
| $\lfloor x \rfloor$ | the integer part of a real number, the largest integer at most $x$ | @sec:archimedean |
| $\sqrt[n]{x}$ | the positive $n$-th root of a positive real number | @sec:real-roots |
| $[a, b]$ | the closed interval from $a$ to $b$ | @sec:nested-intervals |
| $(a, b)$ | the open interval from $a$ to $b$ | @sec:nested-intervals |
