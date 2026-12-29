---
title: Convex functions and conjugates
---

On the space $\ell^2$ of square summable real sequences, weigh the $n$-th coordinate by $n$:
$$ f(x) = \sum_{n=1}^\infty n x_n^2 , $$
with the value $+\infty$ when the series diverges. It is convex and finite on a dense set, but it is continuous at no point where it is finite. The largest value of $\langle x, y \rangle - f(x)$ is $\sum y_n^2 / (4n)$, a function that is finite and continuous everywhere (@fig:lcvf-partner).

::: figure fig:lcvf-partner {fig=c17-lcvf-partner width=0.95}
(a) The weights $n$ of the function $f(x) = \sum n x_n^2$ grow without bound, so $f$ is finite only on the sequences that decay fast. (b) The weights $1/(4n)$ of its conjugate $f^*(y) = \sum y_n^2/(4n)$ are at most $\frac14$, so $f^*(y) \le \frac14 \lVert y \rVert^2$ is finite everywhere.
:::

So a bad function has a good partner. How much of a function can you read from its conjugate? C4 answers this on $\mathbb{R}^n$. In infinite dimension a convex function can be finite and discontinuous, and minimizers need reflexive spaces.

The programs are in `examples/C17/conjugate/`.

## Goals

After this chapter you can:

- decide whether an extended real valued function is proper, convex and lower semicontinuous, and form its closure;
- prove continuity of a convex function from an upper bound near one point, or from completeness and lower semicontinuity;
- compute conjugates by the rules, from a table and point by point for an integral functional, and recover a function as its biconjugate;
- compute an infimal convolution, a distance function and a Lipschitz envelope through their conjugates, and do it for convex data in linear time;
- read coercivity and the existence of a minimizer from the conjugate;
- exchange strong convexity of a function and a Lipschitz gradient of its conjugate on a Hilbert space.

## Prerequisites

From Chapter 1: dual pairs (@def:csep-dual-pair, @thm:csep-dual-pair), separation (@thm:csep-separation, @cor:csep-mazur), the core (@def:csep-core, @thm:csep-core), support functions (@prop:csep-support-function) and recession cones (@prop:csep-recession, @prop:csep-recession-rn). From N7: norming functionals (@thm:hahn-norming), Mazur's theorem (@thm:wtop-mazur), the weakly compact ball of a reflexive space (@thm:wtop-reflexive-ball) and the direct method (@prop:wtop-direct-method). Also from N7: orthogonal decomposition (@thm:hilb-decomposition), the Lax-Milgram theorem (@thm:hilb-lax-milgram) and the duals of the spaces $L^p$ (@thm:refl-lp-dual, @thm:refl-l1-dual). From N3 the Baire category theorem (@cor:baire-category), and from N6 the convergence theorems (@thm:mct-monotone, @thm:mct-fatou).

From C4: epigraphs (@def:cvxf-epigraph), strongly convex and smooth functions (@def:cvxf-strongly-convex, @def:cvxf-l-smooth) and the conjugate on $\mathbb{R}^n$ (@def:cvxf-conjugate). This chapter proves again what it needs of them.
