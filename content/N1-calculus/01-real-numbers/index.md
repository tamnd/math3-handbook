---
title: The real numbers
---

At school the number line is a solid line. Each point of it is a number, and each number is a point. The rational numbers, the fractions $p/q$, look as if they fill the line: between any two of them lies a third, and @fig:reals-number-line shows them crowding every stretch of it. But they leave holes. The diagonal of the unit square has length $\sqrt{2}$, and no fraction has the square 2. Zoom in near 1.414 and you find fractions on both sides of $\sqrt{2}$, as close as you like, but none at $\sqrt{2}$ itself.

::: figure fig:reals-number-line {fig=n1-number-line width=1}
The natural numbers, the integers and the rationals on one line. The rationals with denominators up to 8 already look like a solid line. The zoom of $[1.40, 1.43]$ shows the rationals with denominators up to 60: they come close to $\sqrt{2}$ from both sides, and none of them is $\sqrt{2}$.
:::

Calculus needs a line without holes. A limit, a root of an equation, the area under a curve: each is a number that a process closes in on. The process is useless if that number may be missing. This chapter fixes the real numbers once for the whole book. We list their rules as axioms: the rules of arithmetic, the rules of order, and the completeness axiom. The last rule says that the line has no holes. Every fact about the real line that you used at school follows from these rules. We prove the facts that calculus uses most: the triangle inequality, the Archimedean property, the density of the rationals, and the existence of $\sqrt{2}$ and of every $n$-th root. Then we show that the real numbers cannot be listed in a sequence, and we sketch how they can be built from the rationals.

## Goals

After this chapter you can:

- state the axioms of a complete ordered field and prove the rules of inequalities and absolute values from them;
- find the supremum and the infimum of a set of numbers, and prove your answer with the approximation property;
- use the Archimedean property to find an integer $n$ with $1/n < \varepsilon$, and a rational number between two real numbers;
- prove that $\sqrt{2}$ and every $n$-th root of a positive number exist, and compute them by bisection;
- use nested intervals to locate a number, and prove with them that the real numbers are uncountable;
- explain in outline how the real numbers are built from the rationals.

## Prerequisites

This chapter uses the language of the companion volume on proofs, F1. You need [[set>|sets]] and [[function>|functions]], quantifiers and their negation (F1, Chapter 2), and proof by contradiction (F1, Chapter 3). You also need upper bounds and least upper bounds in an order (F1, Chapter 6), induction and the well-ordering of the natural numbers (F1, Chapter 7), and countable sets (F1, Chapter 10). F1, Chapter 11 builds the rationals from the integers and finds the gap in them that @sec:rationals-not-enough recalls. From school you need fractions, powers and the habit of drawing numbers on a line. As in all of this book, the natural numbers $\mathbb{N} = \{0, 1, 2, \dots\}$ start at 0.
