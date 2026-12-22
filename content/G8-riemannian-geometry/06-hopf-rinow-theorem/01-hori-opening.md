---
title: Two points with no shortest path
---

Let $M = \mathbb{R}^2 \setminus \{0\}$ with the metric of the plane, and let $p = (-1, 0)$ and $q = (1, 0)$. For $h > 0$ the two segments from $p$ to $(0, h)$ and from there to $q$ have the total length $2\sqrt{1 + h^2}$. So $d(p, q) \le 2$. A curve in $\mathbb{R}^2$ from $p$ to $q$ has a length of at least $2$, with equality only if it runs along the segment. The segment contains $0$. Hence $d(p, q) = 2$, and no curve in $M$ has this length.

You can see the fault in three ways.

1. *Geodesics.* The geodesic $\gamma(t) = (-1 + t, 0)$ runs from $p$ towards $q$. It stops at the time $1$.
2. *Distance.* The points $(-\frac1k, 0)$ form a Cauchy sequence for $d$. It has no limit in $M$.
3. *Compact sets.* The set $\{x \in M : |x| \le 1\}$ is closed in $M$ and bounded. It is not compact.

In each case the missing point does the harm. But on a general manifold you do not see any missing points. There is no larger space to look into, and we need conditions on $M$ itself. The three observations give three conditions, and Section 6.3 shows that they are equivalent.

The converse question has a different answer. In an open disc of the plane, the segment is a shortest curve between each two points. But geodesics stop at the boundary, Cauchy sequences can have no limit, and closed bounded sets can fail to be compact. So a manifold with the three faults can still have all its shortest paths. The three conditions suffice for shortest paths, and they are not necessary.

::: check chk:hori-opening
1. Which pairs of points of $M = \mathbb{R}^2 \setminus \{0\}$ have no shortest curve between them?
2. Remove the origin from $\mathbb{R}^3$, and let $p = -q \ne 0$. Is there a shortest curve? What is $d(p, q)$?
3. Remove the closed disc $|x| \le 1$ from the plane. Does each pair of points have a shortest curve?
:::
