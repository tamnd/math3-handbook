---
title: "Invariant measures of continuous maps and unique ergodicity"
---

The numbers $2^{n^2}$ with $n = 1, 2, 3, \dots$ are $2, 16, 512, 65536, 33554432, \dots$ and their leading digits are $2, 1, 5, 6, 3, 6, 5, 1, 2, 1, \dots$. What share of them is $1$? @fig:uqe-opening shows the shares of the nine digits for $n \le 1000$. They are close to Benford's law, which N10 proves for the powers $2^n$ by a rotation of the circle. For the exponents $n^2$ we need another map.

::: figure fig:uqe-opening {fig=n16-uqe-opening width=0.95}
The share of each leading digit among the numbers $2^{n^2}$ with $1 \le n \le 1000$, and Benford's law $\log_{10}(1 + \frac1d)$.
:::

The ergodic theorems of Chapter 3 say what happens at almost every point. Here the point is fixed, and a null set may contain it. This chapter takes a continuous map of a compact space and looks at all its invariant measures together. If there is only one, the averages of each continuous function converge at each point.

## Goals

After this chapter you can:

- prove that the extreme points of the set of invariant measures are the ergodic measures, and that almost every point of such a measure is generic;
- approximate the invariant measures of a full shift by periodic orbits;
- decide when a rotation of a compact group is uniquely ergodic;
- prove Weyl's theorem on polynomials with skew products;
- find the frequencies of the words of a primitive substitution;
- name a minimal map with more than one invariant measure.

## Prerequisites

You need systems, skew products and ergodicity from Chapter 1 (@def:mps-system, @def:mps-skew, @thm:mps-ergodic-forms), and the pointwise ergodic theorem (@thm:bkh-birkhoff). From N10 you need uniquely ergodic maps (@def:erg-uniquely-ergodic, @thm:erg-unique-uniform), Weyl's criterion (@thm:erg-weyl) and sequence spaces (@def:symb-cylinder). From N6 and N7 you need the measures of positive functionals (@thm:rmk-riesz) and the weak-star topology (@prop:wtop-sequential, @thm:wtop-krein-milman). @sec:uqe-substitutions uses the theorem of Perron and Frobenius from A2 (@thm:man-perron-frobenius).

In this chapter $X$ is a nonempty compact metric space with its Borel sets, and $T : X \to X$ is continuous. The map need not be invertible, so the doubling map and the one-sided shifts are included.
