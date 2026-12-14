---
title: Limits of functions and continuity
---

At school a limit is found by putting the number into the formula, or by cancelling first when the formula gives $0/0$. A continuous function is one whose graph is drawn without lifting the pen. Both rules work for the functions of school, and both fail for others. @fig:cont-failures shows three functions that the rules cannot handle: one with a jump, one with a hole, and one that oscillates faster and faster.

::: figure fig:cont-failures {fig=n1-continuity-failures width=1}
Three ways to be discontinuous at a point. (a) A jump: the two one-sided limits exist and differ; the brace marks the jump. (b) A removable discontinuity: the limit exists, but the value is somewhere else. (c) An oscillation: $\sin(1/x)$ (Chapter 16 defines $\sin$) swings between $-1$ and 1 more and more often near 0, and has no one-sided limit at 0.
:::

This chapter defines the limit of a function with $\varepsilon$ and $\delta$, in the style of the limit of a sequence in Chapter 2. A picture comes first: a box around a point of the graph, whose height is the tolerance on the values and whose width is the tolerance on the inputs. The sequential criterion then ties the new limits to the old ones, so the rules for sums, products and quotients of sequences carry over without new work. With limits in hand, continuity is a short definition, and the continuous functions include all polynomials, quotients of polynomials, roots and their compositions. The chapter ends with the ways a function can fail to be continuous, and with a gallery of functions that test the definition. Chapter 6 then proves what continuity on an interval gives: the intermediate value theorem and the extreme value theorem.

## Goals

After this chapter you can:

- prove from the definition that a polynomial or a rational function has a given limit, by turning each $\varepsilon$ into a $\delta$;
- compute one-sided limits and limits at infinity, and show that a limit does not exist with two sequences;
- use the sequential criterion to carry facts about sequences to facts about functions;
- prove that sums, products, quotients and compositions of continuous functions are continuous;
- classify a discontinuity as a jump, a removable discontinuity or an essential one, and prove that a monotone function has only jumps;
- explain where the Dirichlet function, Thomae's function and $x \sin(1/x)$ are continuous.

## Prerequisites

You need the limit of a sequence with $\varepsilon$ and $N$ (@def:sequence-limit), its uniqueness (@thm:limit-unique), the rules for limits of sums, products and quotients (@thm:limit-algebra), and the squeeze theorem (@thm:squeeze) from Chapter 2. From Chapter 1 you need the supremum (@def:reals-supremum), the density of the rationals (@thm:reals-rationals-dense) and the triangle inequality $|x + y| \le |x| + |y|$ (@thm:reals-triangle). One proof uses that $\mathbb{Q}$ is countable, from F1, Chapter 10. The functions $\sin$ and $\sqrt{\phantom{x}}$ appear in examples; Chapter 16 defines $\sin$, and Chapter 1 proves that square roots exist (@thm:reals-nth-root).
