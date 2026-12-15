---
title: "Number patterns and their rules"
---

Square tiles make the figures of @fig:npt-opening. Figure 1 is one tile. Each new figure puts a ring of tiles around the figure before it. The first four figures use 1, 5, 13 and 25 tiles. How many tiles does figure 100 use?

::: figure fig:npt-opening {fig=s20-npt-opening width=0.9}
A pattern of tiles. Each figure is the figure before it with a new ring of darker tiles around it. The figures use 1, 5, 13 and 25 tiles.
:::

A rule that gives the count from the number of the figure is faster. The counts go up by 4, then by 8, then by 12. The steps grow, so the rule is not "add the same number each time". It is not "multiply by the same number" either, because $\frac51 = 5$ but $\frac{13}{5} = 2.6$. In this chapter we learn to find rules of this kind and to test them. We also learn a warning: a few numbers never prove a rule. In @sec:npt-differences the count for figure 100 takes a few lines.

::: note {for=teachers}
@sec:npt-lists defines a sequence and its terms, and treats a sequence as a function on the whole numbers $1, 2, 3, \dots$. @sec:npt-formulas uses a formula for the $n$-th term: it computes terms, decides whether a number is a term, and draws a sequence as dots. @sec:npt-differences proves that constant differences give a linear formula and that constant second differences give a quadratic formula. @sec:npt-many-rules proves that the first terms of a sequence never fix the next term, with the regions of a circle as the main example. @sec:npt-behaviour defines increasing and decreasing sequences and tests them by differences and by ratios. The chapter does not define the limit of a sequence. Chapter 10 gives a meaning to the sum of infinitely many terms, and N1 Calculus defines limits.
:::

## Goals

After this chapter you can:

1. write the terms of a sequence from a formula, from a step rule or from a pattern, and use the notation $a_n$;
2. decide whether a given number is a term of a sequence;
3. compute the sequence of differences and the second differences, and find a linear or a quadratic formula from them;
4. explain with an example why the first terms of a sequence do not fix the terms after them;
5. prove that a sequence is increasing or decreasing.

## What you need

From S8, Chapters 1 to 3, you need step rules, growing patterns and the general rule of a pattern. From S17, Chapter 1, you need functions and the notation $f(n)$ (@def:dom-function). From S17, Chapter 8, you need the interpolating polynomial (@thm:rft-interpolation). From S15, Chapters 6 and 8, you need to solve quadratic equations (@thm:zp-zero-product, @thm:qf-formula).
