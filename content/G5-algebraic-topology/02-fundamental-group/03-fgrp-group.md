---
title: The fundamental group
---

The product of two loops at $x_0$ is again a loop at $x_0$. So the laws of @prop:fgrp-path-laws make the path classes of loops at one point into a group. This section defines it, shows that it does not depend on the basepoint up to isomorphism, and computes it for convex sets.

## The group of loops

::: definition def:fgrp-fundamental-group (Fundamental group)
Let $x_0 \in X$. The **fundamental group** $\pi_1(X, x_0)$ is the set of the path classes $[f]$ of the loops $f$ at $x_0$, with the product $[f] [g] = [f \cdot g]$.
:::

::: lean def:fgrp-fundamental-group
:::

::: theorem thm:fgrp-group (The fundamental group is a group)
$\pi_1(X, x_0)$ is a group. Its identity is the class of the constant loop $c_{x_0}$, and the inverse of $[f]$ is $[\bar{f}]$.
:::

::: proof
The product is well defined by @lem:fgrp-product-classes, and $f \cdot g$ is a loop at $x_0$ when $f$ and $g$ are. Part 1 of @prop:fgrp-path-laws gives the associative law, part 2 says that $[c_{x_0}]$ is an identity, and part 3 says that $[\bar{f}]$ is an inverse of $[f]$.
:::

::: lean thm:fgrp-group
:::

The powers of a loop class are classes of loops run several times. For instance $[\omega_1]^n = [\omega_n]$ in $\pi_1(S^1, (1, 0))$ for $n \ge 1$, by @exr:fgrp-power-degree. The group need not be abelian. Chapter 3 shows that the figure eight has a group in which the two circles give classes that do not commute.

::: example ex:fgrp-convex (Convex sets)
Let $C \subseteq \mathbb{R}^n$ be convex and $x_0 \in C$. Any two loops at $x_0$ are path homotopic, by the straight line homotopy of @sec:fgrp-path-homotopy. So $\pi_1(C, x_0)$ is the trivial group. This holds for $\mathbb{R}^n$ and for the discs $D^n$.
:::

## Change of basepoint

Let $h$ be a path from $x_0$ to $x_1$. A loop $f$ at $x_0$ gives the loop $\bar{h} \cdot f \cdot h$ at $x_1$: go back along $h$ to $x_0$, run $f$, and return along $h$ (@fig:fgrp-basepoint). By part 1 of @prop:fgrp-path-laws the brackets in a product of several paths do not change the class, so we omit them.

::: figure fig:fgrp-basepoint {fig=g5-fgrp-basepoint width=0.7}
The change of basepoint along a path $h$ from $x_0$ to $x_1$. A loop $f$ at $x_0$ goes round the hole of an annulus. The loop $\bar{h} \cdot f \cdot h$ at $x_1$ runs $\bar{h}$ from $x_1$ to $x_0$, then $f$, then $h$ back to $x_1$. It is drawn a little to one side of $h$, so that the two runs along $h$ can be seen.
:::

::: theorem thm:fgrp-basepoint (Change of basepoint)
Let $h$ be a path from $x_0$ to $x_1$. The rule
$$ \beta_h [f] = [\bar{h} \cdot f \cdot h] $$
is a well defined isomorphism $\beta_h \colon \pi_1(X, x_0) \to \pi_1(X, x_1)$. It depends only on the path class of $h$.
:::

::: proof
By @lem:fgrp-product-classes the class $[\bar{h} \cdot f \cdot h]$ depends only on $[f]$ and $[h]$. By @prop:fgrp-path-laws,
$$ \beta_h [f] \, \beta_h [g] = [\bar{h} \cdot f \cdot h \cdot \bar{h} \cdot g \cdot h] = [\bar{h} \cdot f \cdot c_{x_0} \cdot g \cdot h] = [\bar{h} \cdot f \cdot g \cdot h] = \beta_h ([f] [g]) , $$
so $\beta_h$ is a homomorphism. The same laws give $\beta_{\bar{h}} \beta_h [f] = [h \cdot \bar{h} \cdot f \cdot h \cdot \bar{h}] = [f]$, and likewise $\beta_h \beta_{\bar{h}}$ is the identity of $\pi_1(X, x_1)$. So $\beta_h$ is an isomorphism with the inverse $\beta_{\bar{h}}$.
:::

::: lean thm:fgrp-basepoint
:::

The **change of basepoint** is the isomorphism $\beta_h$. If $X$ is path-connected, the groups $\pi_1(X, x_0)$ at all points are isomorphic, and we often write $\pi_1(X)$ for any one of them. The isomorphism depends on the class of $h$. If $h'$ is another path from $x_0$ to $x_1$ and $\gamma = [\bar{h} \cdot h']$, a loop class at $x_1$, then $\beta_{h'}[f] = \gamma^{-1} \, \beta_h[f] \, \gamma$. So $\beta_h$ and $\beta_{h'}$ differ by a conjugation, which is the identity when the group is abelian (@exr:fgrp-abelian-basepoint).

## Simply connected spaces

::: definition def:fgrp-simply-connected (Simply connected space)
A **simply connected space** is a path-connected space $X$ with $\pi_1(X, x_0)$ trivial for one point $x_0$, and so, by @thm:fgrp-basepoint, for every point.
:::

::: lean def:fgrp-simply-connected
:::

Convex sets are simply connected, by @ex:fgrp-convex, and so are star-shaped sets (@exr:fgrp-star-shaped). In a simply connected space any two paths with the same ends are path homotopic (@exr:fgrp-simply-connected-paths). Section 2.4 shows that each contractible space is simply connected, and Section 2.6 states that the spheres $S^n$ with $n \ge 2$ are too. The circle and the torus are not, as Section 2.5 proves.

The group sees only the path component of the basepoint. Let $C$ be the set of the points of $X$ that are joined to $x_0$ by a path. A loop at $x_0$ has a path-connected image that contains $x_0$, so the image lies in $C$. The same holds for a path homotopy of such loops, since $I \times I$ is path-connected. So each loop at $x_0$ lies in $C$, and a loop that shrinks in $X$ shrinks in $C$. Thus the inclusion of $C$ induces an isomorphism from $\pi_1(C, x_0)$ onto $\pi_1(X, x_0)$. For instance, let $X$ be the union of a circle and a point $y$ outside it. Then $\pi_1(X, y)$ is trivial, and Section 2.5 shows that $\pi_1(X, x_0) \cong \mathbb{Z}$ for $x_0$ on the circle.

All the path classes of a space, between all pairs of points, form a groupoid under the product of @eq:fgrp-product, by @prop:fgrp-path-laws. It is called the fundamental groupoid of $X$, and F6 meets it as an example of a groupoid. The group $\pi_1(X, x_0)$ consists of its arrows from $x_0$ to $x_0$, and $\beta_h$ is the conjugation by the arrow $[h]$. The groupoid keeps the information of all basepoints at once, and Chapter 3 uses it for the van Kampen theorem.

::: check chk:fgrp-group
1. What is $\pi_1(X, x_0)$ when $X$ is a point? When $X = \mathbb{R}^2 \setminus \{ (x, 0) : x \le 0 \}$?
2. Let $h$ be the constant path at $x_0$. What is $\beta_h$?
3. Let $X$ be the union of two disjoint closed discs in the plane. Is $X$ simply connected? Is $\pi_1(X, x_0)$ trivial at each point?
:::
