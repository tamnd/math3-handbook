---
title: O-minimal structures and cell decomposition
---

Where is the polynomial $x^3 - x$ positive? On the intervals $(-1, 0)$ and $(1, \infty)$. For each polynomial in one variable the answer has this form: finitely many intervals. Where is $\sin x = 0$? At the infinitely many points $k\pi$, which contain no interval. @fig:omin-opening shows the two sets.

::: figure fig:omin-opening {fig=f8-omin-opening width=0.95}
Left: the graph of $x^3 - x$, and in color on the axis the set where it is positive. Right: the graph of $\sin x$ and its zeros. The picture leaves out the unbounded parts: the set on the left goes on to $+\infty$, and the zeros on the right go on in both directions.
:::

This chapter studies ordered structures in which only sets of the first kind appear. A structure is *o-minimal* if each definable subset of its line is a finite union of points and intervals. The condition speaks about one dimension only. Still it controls the definable sets and functions in all dimensions. Each definable set is cut into finitely many cells of a simple shape. Each definable function is continuous on the pieces of such a cut.

The main example is an ordered field that is real closed. There the definable sets are the semialgebraic sets of Chapter 6. The theory also holds for richer structures, for example for the real field with the exponential function. For that one a different, difficult theorem shows that it is o-minimal, and we state it. All that follows from o-minimality is proved here.

Section 13.2 gives the definition and examples. Sections 13.3 to 13.5 lead to the main theorem, the decomposition into cells. Sections 13.6 and 13.7 use it for components, uniform bounds, the dimension and the Euler characteristic. Section 13.8 states what is known about analytic functions, the exponential function and rational points, and Section 13.9 computes cells of the plane by a program.

## Goals

After this chapter you can:

1. decide for many ordered structures if they are o-minimal;
2. choose a point from each set of a definable family by a definable rule;
3. prove that a definable function of one variable has only finitely many changes of behavior;
4. cut the space $M^n$ into cells that fit to given definable sets, and prove that this is always possible;
5. bound the number of components in a definable family, and pass o-minimality to structures with the same sentences;
6. compute the dimension and the Euler characteristic of a definable set, and use them to show that no definable bijection exists;
7. compute a cell decomposition of the plane for polynomials with rational coefficients, by hand and by a program.

## Prerequisites

From F2 you need definable sets (@def:dfn-definable, @thm:dfn-automorphism) and the dense orders (@def:dfn-dlo, @thm:dfn-dlo-qe). From Chapter 1 you need codes for definable sets (@def:mstr-elimination-imaginaries, @lem:mstr-codes). From Chapter 4 you need the ordered groups of @def:qelm-doag. From Chapter 6 you need real closed fields (@thm:rcfm-equivalents, @cor:rcfm-line), and for Section 13.9 also Sturm's theorem (@thm:rcfm-sturm). Section 13.9 uses resultants (@def:splf-resultant). From N1 you need suprema and continuous functions on the line. Chapters 10 to 12 are not used.
