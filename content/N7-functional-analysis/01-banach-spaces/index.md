---
title: "Normed and Banach spaces"
---

How far apart are the functions $f(x) = x^2$ and $g(x) = x$ on $[0, 1]$? The largest gap is $\frac14$, at $x = \frac12$. The area between the graphs is $\int_0^1 (x - x^2) \, dx = \frac16$. The root mean square gap is $\big( \int_0^1 (x - x^2)^2 \, dx \big)^{1/2} = \sqrt{1/30} \approx 0.183$. Each number is a norm of $f - g$, and each norm gives a different space of functions. @fig:bsp-opening shows the first one: $f$ stays in the band of half width $\frac14$ about $g$, and it touches the edge of the band at $x = \frac12$.

::: figure fig:bsp-opening {fig=n7-bsp-opening width=0.7}
The line $g(x) = x$ and the parabola $f(x) = x^2$ on $[0, 1]$, with the band of half width $\varepsilon = \frac14$ about $g$. The parabola stays in the band, and the vertical segment at $x = \frac12$ is the largest gap $\lVert f - g \rVert_\infty = \frac14$.
:::

This chapter collects the normed spaces that the rest of the book uses, and it asks which of them are complete. It then adds four tools that N3 did not give: quotients, the shape of the unit ball, bases, and isomorphisms. In finite dimension all four are simple. In infinite dimension each of them needs a theorem or has a counterexample.

## Goals

After this chapter you can:

- compute norms in $\ell^p$, $c_0$, $C[0, 1]$ and $L^p$, and compare the spaces by inclusion;
- prove that $\ell^p$ is complete, and build the completion of a normed space;
- compute a quotient norm, and find a bounded projection onto a closed subspace of finite codimension;
- decide whether a space is strictly convex or uniformly convex, and find the nearest point of a closed convex set;
- decide whether a space is separable, and expand a continuous function in the Faber-Schauder basis;
- build an isomorphism between two normed spaces, and use the extreme points of a unit ball to show that two spaces are not isometric.

## Prerequisites

From N3 you need normed spaces and Banach spaces (@def:nsp-normed-space, @def:nsp-banach-space), the test by absolutely convergent series (@thm:nsp-absolute-series) and bounded linear maps (@thm:nsp-bounded-continuous). You also need the results on finite dimension (@cor:nsp-finite-dim, @thm:nsp-riesz-lemma), separable spaces (@def:mtop-separable) and the completion of a metric space (@thm:cmpl-completion-exists). From N6 you need the spaces $L^p$ with the inequalities of Hölder and Minkowski, and the Riesz-Fischer theorem (@thm:lsp-riesz-fischer). From A2 you need the quotient space $V/W$ (@def:quo-quotient-space).

All the spaces of this chapter have real scalars, as in N3 and N6. Every definition and theorem also holds for complex scalars, with the same proofs.
