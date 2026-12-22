---
title: The ideal $(x^2, xy)$
---

Let $k$ be a field and $I = (x^2, xy)$ in $k[x, y]$. Both generators are multiples of $x$, and $x^2 \in I$, so $\operatorname{rad}(I) = (x)$ and $V(I)$ is the line $x = 0$. But $I \neq (x)$: every term of an element of $I$ has degree at least $2$, so $x \notin I$. @ex:prsp-embedded left a question open. What does $I$ hold beyond the line?

## Two pieces

The answer is an intersection of two ideals:
$$ (x^2, xy) = (x) \cap (x^2, y) . $$ {#eq:pdec-opening}
Both generators lie in $(x)$ and in $(x^2, y)$, which gives one inclusion. For the other, let $f \in (x) \cap (x^2, y)$ and write $f = xg$. Every element of $(x^2, y)$ becomes a multiple of $x^2$ when we put $y = 0$. So $x \, g(x, 0)$ is a multiple of $x^2$, and $g(x, 0)$ is a multiple of $x$. Then $g \in (x, y)$, and $f = xg \in (x^2, xy)$.

The first piece $(x)$ is a prime: it is the ideal of the line. The second piece $(x^2, y)$ is primary with the radical $(x, y)$, by A4, @def:noeth-primary. Its quotient $k[x, y]/(x^2, y) \cong k[x]/(x^2)$ has the basis $1, x$. A polynomial $f$ lies in $(x^2, y)$ exactly when $f(0, 0) = 0$ and $\partial f / \partial x (0, 0) = 0$. So the second piece is a point at the origin that remembers one derivative, in the direction of the $x$-axis.

Together, @eq:pdec-opening says that $f \in I$ exactly when $f$ vanishes on the line $x = 0$ and its derivative across the line vanishes at the origin. The line carries an extra point, and this point is not on the line as a set, only as a condition of first order. Geometers call it an *embedded point* (@fig:pdec-opening).

::: figure fig:pdec-opening {fig=a7-pdec-opening width=0.6}
The zero set of $(x^2, xy)$ is the line $x = 0$, drawn as the vertical axis. The ideal holds one more condition at the origin: the derivative in the direction of the arrow must vanish there. This fat point is the component $(x^2, y)$.
:::

## A second decomposition

The pieces are not unique. For every $a \in k$,
$$ (x^2, xy) = (x) \cap (x^2, y + ax) . $$ {#eq:pdec-opening-a}
To see this, put $y' = y + ax$. Then $k[x, y] = k[x, y']$, and $xy' = xy + ax^2$, so $(x^2, xy') = (x^2, xy)$. The argument for @eq:pdec-opening, with $y'$ in place of $y$, gives @eq:pdec-opening-a. The ideal $(x^2, y + ax)$ is again primary with the radical $(x, y)$. Now the fat point remembers the derivative in the direction $(1, -a)$, along the line $y + ax = 0$ (@fig:pdec-two-decompositions).

Every direction that leaves the line works, and only those. The direction $(0, 1)$ of the line itself gives $(x, y^2)$, and $(x) \cap (x, y^2) = (x)$ loses the condition. A4, @exr:noeth-two-decompositions gives one more choice, $(x) \cap (x, y)^2$, where the point remembers both derivatives.

::: figure fig:pdec-two-decompositions {fig=a7-pdec-two-decompositions width=0.95}
Two decompositions of $(x^2, xy)$. Left, $(x) \cap (x^2, y)$: the fat point at the origin points along the $x$-axis. Right, $(x) \cap (x^2, y + x)$: it points along the line $y = -x$. The line $x = 0$ is the same in both.
:::

## What stays the same

A4, @thm:noeth-lasker-noether proves that every proper ideal of a Noetherian ring is a finite intersection of primary ideals. Our example shows what such a decomposition can and cannot tell us. In every decomposition above:

1. there are two pieces, with the radicals $(x)$ and $(x, y)$;
2. the piece with the radical $(x)$ is $(x)$ itself;
3. the piece with the radical $(x, y)$ changes from one decomposition to the next.

This chapter proves that the first two facts hold for every ideal of a Noetherian ring, and explains the third. A4, @sec:noeth-primary promised that the radicals in a shortest decomposition depend only on $I$. @sec:pdec-first-uniqueness proves it, and @sec:pdec-associated finds these radicals inside $A/I$ as the associated primes. @sec:pdec-embedded shows that the components at the minimal primes, such as $(x)$, are unique. The others, such as $(x^2, y)$, sit at embedded primes, and they are not. @sec:pdec-modules extends the theory to modules, and @sec:pdec-computing computes decompositions of monomial ideals.

::: check chk:pdec-opening
1. Show that $x^2 y^5 \in (x) \cap (x^2, y)$ and write it in $(x^2, xy)$.
2. Show that $x \notin (x) \cap (x^2, y + 3x)$.
3. Is $(x^2, xy) = (x) \cap (x^2, y^2)$?
:::
