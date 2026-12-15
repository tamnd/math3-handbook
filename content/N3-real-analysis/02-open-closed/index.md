---
title: Open sets, closed sets and convergence
---

In N1 the open interval $(0, 1)$ and the closed interval $[0, 1]$ behave in different ways. A continuous function on $[0, 1]$ has a largest value, while $f(x) = 1/x$ on $(0, 1)$ has none. A sequence in $[0, 1]$ that converges has its limit in $[0, 1]$, while the sequence $1/n$ in $(0, 1)$ converges to $0$, outside the interval. The difference lies in the ends. Each point of $(0, 1)$ has room on both sides inside the interval, and $[0, 1]$ keeps the limits of its sequences.

::: figure fig:mtop-opening {fig=n3-mtop-opening width=0.7}
An open set $U$ of the plane. About each of its points $x$ there is a ball $B(x, r)$ that lies inside $U$. Near the edge of $U$ the radius must be small, and a point of the edge itself is not in $U$.
:::

This chapter makes the two ideas precise in each metric space. A set is open when each of its points is the centre of a ball inside the set, as in @fig:mtop-opening. A set is closed when it contains the limits of its sequences. With these two words come the limit points, the interior, the closure and the boundary of a set, the dense sets and the separable spaces. Most proofs use only balls and the triangle inequality, so they hold in each metric space. The examples of Chapter 1 show where the plane is a poor guide. In the discrete metric each set is open and closed, and in $\ell^\infty$ there are uncountably many points at distance 1 from each other.

## Goals

After this chapter you can:

- decide whether a set of a metric space is open, closed, both or neither, with balls or with sequences;
- prove limits in a metric space, and compare convergence in $\ell^\infty$ with convergence of each coordinate;
- find the limit points, the isolated points, the interior, the closure and the boundary of a set;
- prove that a set is dense, and decide whether a space is separable;
- decide whether two metrics are equivalent, and test the rules of a metric on a computer;
- find the open and the closed sets of a subspace.

## Prerequisites

From Chapter 1 you need metric spaces, balls, subspaces, the distance to a set and the spaces $\ell^1$, $\ell^\infty$, $B(X)$ and $C[a, b]$ (@def:ms-metric-space, @def:ms-ball, @def:ms-subspace-metric, @def:ms-distance-to-set, @def:ms-sequence-spaces). From N1 you need limits of sequences and subsequences (@def:sequence-limit, @def:subsequence), the density of $\mathbb{Q}$ (@thm:reals-rationals-dense) and the Weierstrass approximation theorem (@thm:weierstrass-approximation). From F1 you need complements and the laws of De Morgan for families of sets (@def:complement, @prop:sets-de-morgan-families), countable sets (@def:countable, @prop:card-countable-union) and the diagonal argument (@thm:cantor-diagonal).
