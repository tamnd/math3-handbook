---
title: "Poincaré recurrence"
---

Take a picture of $124 \times 124$ pixels, and move the pixel $(i, j)$ to $(2i + j, \, i + j)$, with both numbers taken modulo $124$. After two steps the picture is torn into strips, and after five steps it looks like noise. Go on, and after $15$ steps the picture is back, pixel for pixel. @fig:prc-opening shows six of the steps. Why must the picture come back, and what is left of this when the pixels become points?

::: figure fig:prc-opening {fig=n16-prc-opening width=0.95}
A picture of $124 \times 124$ pixels under the cat map, at the steps $0$, $1$, $2$, $5$, $10$ and $15$.
:::

The answer needs one idea: the space has finite measure, so enough sets of equal measure must meet. Poincaré used it in 1890 in his work on the motion of three bodies [@poincare1890]. Here it gives the return of almost every point, the mean time of the return, and a bound for the time in which a set meets itself. On a compact space without a measure we find many returns at once, and with them van der Waerden's theorem on progressions.

## Goals

After this chapter you can:

- prove that almost every point of a set returns to it infinitely often;
- compute the mean return time to a set, and tell it from the mean waiting time from a random start;
- build a Rokhlin tower of a given height;
- bound the first time at which a set meets its preimage;
- prove van der Waerden's theorem by a minimal set of the shift;
- split a map of an infinite measure space into a conservative and a dissipative part;
- compute the law of a return time, and van der Waerden numbers by a search.

## Prerequisites

From Chapter 1 you need systems (@def:mps-system), standard spaces (@def:mps-standard), ergodic systems (@def:mps-ergodic, @thm:mps-ergodic-forms) and the examples @thm:mps-rotation, @prop:mps-doubling and @prop:mps-bernoulli-ergodic. From N6 you need the continuity of measures (@thm:salg-continuity) and monotone convergence (@thm:mct-monotone). Section 2.6 uses minimal sets (@def:erg-minimal-set) and the shift (@def:symb-shift) of N10.

A set means a measurable set, and $T^{-n}A$ is the set of the $x$ with $T^n x \in A$. A null set may be left out before we call a map invertible.
