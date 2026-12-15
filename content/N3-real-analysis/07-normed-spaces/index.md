---
title: Uniform convergence, normed spaces and C(K)
---

N1 studied uniform convergence of real functions, and Chapter 1 turned it into convergence in the space $B(X)$ of bounded functions with the uniform distance. This chapter takes that view further. A sequence of functions becomes a sequence of points of one space, and a question about the functions becomes a question about this space. In @fig:nsp-opening the graphs of $f_n$ enter a band about the graph of $f$, and the points $f_n$ enter a ball about the point $f$.

::: figure fig:nsp-opening {fig=n3-nsp-opening width=1}
Two views of uniform convergence. On the left, the graphs of $f_4$ and $f_8$ lie in the band of half width $\varepsilon$ about the graph of $f$. On the right, the functions are points of the space $C[0, 1]$, and the points $f_n$ with $n \ge 4$ lie in the ball of radius $\varepsilon$ about $f$.
:::

The spaces of functions and sequences of the earlier chapters have more than a metric. They are vector spaces, and their distances come from a length, the norm, which behaves well under sums and multiples. Such a space is a normed space, and a complete normed space is a Banach space. The space $C(K)$ of the continuous functions on a compact metric space is a Banach space, and so are $\ell^1$, $\ell^2$ and $\ell^\infty$.

Completeness gives a test for series: in a Banach space each series whose norms have a finite sum converges. The Weierstrass M-test is this test in the space $B(X)$. The integral and the derivative are linear maps between normed spaces, and the chapter asks which linear maps are continuous. The answer is the bounded maps. The integral is one of them, and the derivative is not. The chapter ends with the spaces of finite dimension, where all norms are equivalent and the closed unit ball is compact. A lemma of Riesz shows that the closed unit ball is compact in no other normed space.

## Goals

After this chapter you can:

- check the axioms of a norm, and compute the norms of sequences and functions in $\ell^p$, $B(X)$ and $C(K)$;
- decide whether a sequence of maps converges uniformly, and use uniform convergence to show that a limit is continuous;
- prove that a normed space is complete, or find a Cauchy sequence with no limit;
- use the M-test, and pass to the limit under an integral and under a derivative;
- compute or bound the operator norm of a linear map, such as an integral operator, and show that a linear map is not bounded;
- use the equivalence of norms in finite dimension, and Riesz's lemma in infinite dimension;
- compute a sup norm with a certified error bound by a program.

## Prerequisites

From Chapter 1 you need the spaces $\ell^1$, $\ell^2$, $\ell^\infty$ and $B(X)$ (@def:ms-sequence-spaces, @thm:ms-uniform-distance). From Chapter 3 you need complete spaces and the completeness of $B(X)$ (@def:cmpl-complete, @prop:cmpl-cauchy-bounded, @thm:cmpl-closed-subspace, @thm:cmpl-bounded-functions). From Chapters 4 and 5 you need compact sets, the extreme value theorem and uniform continuity (@def:cpt-compact, @thm:cpt-heine-borel, @thm:mcont-extreme-value, @thm:mcont-heine-cantor). From N1 you need uniform convergence of real functions and the Riemann integral (@def:uniform-convergence, @thm:uniform-limit-continuous, @thm:uniform-limit-derivative, @thm:riemann-criterion).
