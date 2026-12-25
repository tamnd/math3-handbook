---
title: Two conics
---

## Substitution

Why does substitution count so well for the parabola? The projective conic $yz = x^2$ is the set of the points $[st : t^2 : s^2]$ with $[s : t] \in \mathbb{P}^1$. Let $G$ be a form of degree $e$ that does not vanish on the whole conic. Then $G(st, t^2, s^2)$ is a nonzero form of degree $2e$ in $s$ and $t$. It has exactly $2e$ zeros, if we count each linear factor (@prop:pvar-line-hypersurface). So the conic meets a curve of degree $e$ in $2e$ points, counted in this way.

A line works in the same way, and the count is $1 \cdot e$. This suggests that two curves of degrees $d$ and $e$ meet in $de$ points. But most curves have no parametrization. The cubic $y^2 = x^3 - x$ has none if $\operatorname{char} k \ne 2$ (@prop:mrat-cubic-not-rational). So we need a number for each common point that does not use one.

## Four corrections

The count $de$ is false if we count naively. Four things go wrong.

*Common components.* The curves $xy = 0$ and $xz = 0$ share a line. We must exclude such pairs.

*Points outside the real plane.* The line $y = -1$ and the parabola $y = x^2$ have the common points $(\pm i, -1)$. So the field must be algebraically closed.

*Points at infinity.* Two circles $x^2 + y^2 + ax + by + c = 0$ meet in at most two points of the affine plane, because the difference of the two equations is linear. The other two points are $[1 : i : 0]$ and $[1 : -i : 0]$, and they lie on all circles. So we count in $\mathbb{P}^2$.

*Contact.* A line that moves towards a tangent has two common points with the curve that run together (@fig:bzt-move). The tangent point must count twice.

::: figure fig:bzt-move {fig=g7-bzt-move width=0.62}
The parabola $y = x^2$ and four parallel lines $y = x + c$. The two common points run together as $c$ falls to $-\frac{1}{4}$, where the line is a tangent. For smaller $c$ the points are not real.
:::

The first three corrections choose the right setting: forms without a common factor over an algebraically closed field, in $\mathbb{P}^2$. The last one needs a definition. For a line and a curve, Chapter 6 has the order of a zero on the line (@prop:pcrv-lines). But both curves can be singular at the point, like the cusp $y^2 = x^3$ and the node $y^2 = x^3 + x^2$ at the origin. We want one definition for all cases, and algebra gives it.

::: check chk:bzt-opening
1. Find the four common points of the circles $x^2 + y^2 = 1$ and $(x - 1)^2 + y^2 = 1$ over $\mathbb{C}$.
2. Substitute the parametrization of the conic $yz = x^2$ into $y^2 = z^2$, and count the zeros. Which common points are not real?
3. How often does the line $y = 0$ meet the curve $y = x^3 - x^2$ at the origin?
:::
