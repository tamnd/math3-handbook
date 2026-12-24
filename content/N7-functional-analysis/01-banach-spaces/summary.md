---
title: Summary
---

- The first spaces are $C[0, 1]$ with the sup norm, the sequence spaces $\ell^p$ for $1 \le p \le \infty$, and the subspaces $c$, $c_0$ and $c_{00}$ of $\ell^\infty$ (@sec:bsp-examples). For $p < q$, $\ell^p \subseteq \ell^q$, and each inclusion is strict (@ex:bsp-inclusions). The norm in $\ell^p$ of a finite sequence is computed after scaling by its largest term (@alg:bsp-pnorm).
- A normed space is complete exactly when each absolutely convergent series converges. With this test, $\ell^p$ is complete, and $c_0$ and $c$ are closed in $\ell^\infty$ (@thm:bsp-ellp-complete). Each normed space has a completion, unique up to an isometric isomorphism (@thm:bsp-completion). The completion of the polynomials with the sup norm is $C[0, 1]$.
- In finite dimension all norms are equivalent, and every linear map is bounded. In infinite dimension the unit ball is not compact, by Riesz's lemma, and a Banach space has no countable Hamel basis (@sec:bsp-finite-dim).
- The quotient norm of $x + M$ is the distance from $x$ to the closed subspace $M$ (@def:bsp-quotient-norm). If $X$ is a Banach space, so is $X/M$ (@thm:bsp-quotient-banach). A closed subspace of finite codimension is complemented (@def:bsp-complemented, @prop:bsp-finite-codim). @alg:bsp-quotient finds the quotient norm modulo a line in $\mathbb{R}^n$.
- In a strictly convex space the unit sphere has no segments, and in a uniformly convex space midpoints of points far apart lie well inside the ball (@def:bsp-uniformly-convex). $\ell^1$, $\ell^\infty$, $c_0$, $C[0, 1]$ and $L^1[0, 1]$ are not strictly convex (@prop:bsp-not-strictly-convex). By Clarkson's inequalities, $L^p$ is uniformly convex for $1 < p < \infty$ (@prop:bsp-clarkson). In a uniformly convex Banach space each point has exactly one nearest point in a closed convex set (@thm:bsp-nearest-point).
- $\ell^p$ for $p < \infty$, $c_0$ and $C[0, 1]$ are separable, and $\ell^\infty$ and $L^\infty[0, 1]$ are not (@prop:bsp-ellinfty-nonseparable). The hats of the Faber-Schauder system form a Schauder basis of $C[0, 1]$, with coefficients from the values at dyadic points (@thm:bsp-faber-schauder, @alg:bsp-faber). A space with a Schauder basis is separable (@thm:bsp-basis-separable). Enflo's space shows that the converse fails.
- An isomorphism of normed spaces is a linear bijection, bounded both ways (@def:bsp-isomorphism). The spaces $c$ and $c_0$ are isomorphic but not isometric: the unit ball of $c$ has an extreme point, and that of $c_0$ has none (@prop:bsp-c-c0).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c$ | the space of the convergent real sequences, with the sup norm | @sec:bsp-examples |
| $c_0$ | the space of the real sequences that tend to 0, with the sup norm | @sec:bsp-examples |
| $c_{00}$ | the space of the real sequences with only finitely many terms not 0 | @sec:bsp-examples |
| $X/M$ | the quotient of a normed space $X$ by a closed subspace $M$, with the quotient norm | @sec:bsp-quotient |
| $L_n f$ | the broken line through the points $(m/2^n, f(m/2^n))$, the Faber-Schauder interpolant of level $n$ of $f$ | @sec:bsp-bases |
