---
title: Sequences and limits
---

Bisection in Chapter 1 gave the intervals $[1, 2]$, $[1, \tfrac32]$, $[\tfrac54, \tfrac32]$ and so on, and their left ends $1, 1, \tfrac54, \tfrac{11}{8}, \dots$ close in on $\sqrt{2}$. At school you said that such numbers "approach" $\sqrt{2}$, or "get as close as you like" to it. This chapter turns those words into a definition that you can check. @fig:seq-sequence-plot shows the two pictures of a sequence that we use throughout.

::: figure fig:seq-sequence-plot {fig=n1-sequence-plot width=1}
The sequence $a_n = 1 + (-1)^{n+1}/n$, that is $2, \tfrac12, \tfrac43, \tfrac34, \tfrac65, \dots$, drawn in two ways. (a) On the number line the terms crowd round 1 from both sides, but the order of the terms is lost. (b) As the points $(n, a_n)$ over the index axis, the order stays visible, and the terms close in on the dashed line at height 1.
:::

The definition says: for each tolerance $\varepsilon > 0$, from some index on, every term lies within $\varepsilon$ of the limit. It has three quantifiers, and most of the chapter is practice in reading and using them. We prove that a limit is unique, that a convergent sequence is bounded, and that limits respect sums, products, quotients and inequalities. Then we work out the limits that later chapters use again and again: $1/n$, $r^n$, $\sqrt[n]{c}$, $\sqrt[n]{n}$ and $n^k/r^n$. The chapter ends with sequences that grow without bound.

## Goals

After this chapter you can:

- prove from the definition that a given sequence tends to a given limit, and find an index $N$ for a given $\varepsilon$;
- prove that a sequence does not converge, by negating the definition;
- find limits of sums, products and quotients with the algebra of limits, and say when the rules do not apply;
- use the squeeze theorem and the order properties of limits;
- state and prove the standard limits of $r^n$, $\sqrt[n]{c}$, $\sqrt[n]{n}$ and $n^k/r^n$;
- tell apart a sequence that tends to infinity from one that is only unbounded.

## Prerequisites

You need Chapter 1: the absolute value and the triangle inequality (@thm:reals-triangle), the Archimedean property and its corollary $1/n < \varepsilon$ for large $n$ (@cor:reals-one-over-n), and $n$-th roots (@thm:reals-nth-root). From F1 you need quantifiers and their negation (F1, Chapter 2), sequences as functions on the natural numbers (F1, Chapter 5), and induction with Bernoulli's inequality and the binomial theorem (F1, Chapter 7).
