---
title: Lebesgue's bricks
---

Cover a square by small closed sets. Some point always lies in three of them. This count of overlaps is the start of covering dimension.

Lay bricks in a wall, as in @fig:covd-opening (a). Each row is shifted by half a brick against the row below. A point inside a brick lies in one brick. A point on an edge lies in two bricks, and a corner of a brick inside the wall lies in three. No point lies in four bricks, because the corners of one row lie at the middle of the bricks of the next row. In the grid of squares of @fig:covd-opening (b), four squares meet at each corner. The shift of the rows removes these points.

The size of the bricks does not matter. Shrink the wall by a factor $\lambda > 0$, and the count stays the same. So for each $\varepsilon > 0$ the square has a cover by finitely many closed sets of diameter less than $\varepsilon$ in which no point lies in more than three sets. On a line, closed intervals of length $\varepsilon$ placed end to end give a cover in which no point lies in more than two sets. In space, layers of walls give a cover in which no point lies in more than four bricks, when each second layer is shifted by a suitable vector. An example is a shift by a quarter of a brick along the rows and half a brick across them. A shift by half a brick in one direction only is not enough. The Go package `covers` builds these brick covers in dimensions $1$ to $4$ and checks the counts (@exr:covd-grid-compute).

Lebesgue found in 1911 that the count detects dimension. Engelking's history [@engelking1978, notes to Section 1.1] states the two parts of his observation for the cube $[0, 1]^n$:

1. for each $\varepsilon > 0$, the cube has a cover by finitely many closed sets of diameter less than $\varepsilon$ such that no $n + 2$ of them have a common point;
2. in each cover of the cube by finitely many closed sets of diameter less than $1$, some $n + 1$ of the sets have a common point.

Lebesgue's proof of the second part had a gap. Brouwer gave a proof in 1913 [@brouwer1913], and Lebesgue gave one in 1921, as Engelking reports. The two parts together show that $[0, 1]^n$ and $[0, 1]^m$ are not homeomorphic for $n \ne m$. A homeomorphism of compact metric spaces is uniformly continuous, so it carries closed sets of small diameter to closed sets of small diameter.

The question of this chapter is how to count the overlaps for a space that has no bricks. We replace small sets by refinements of an arbitrary finite open cover, and we ask for the least number of sets that must meet at a point. Section 4.2 makes this precise. The first part of Lebesgue's observation becomes $\dim [0, 1]^n \le n$, which Section 4.7 proves by the product theorem. The second part becomes $\dim [0, 1]^n \ge n$, which the chapter on Euclidean spaces proves.

::: check chk:covd-opening
1. Which points of the wall of @fig:covd-opening (a) lie in exactly two bricks?
2. Cut $[0, 1]$ into the closed intervals $[k/N, (k+1)/N]$ for $k = 0, \dots, N - 1$. How many of these intervals can contain one point?
3. Shift each second row of the grid of @fig:covd-opening (b) by a quarter of a square instead of a half. Is it still true that no point lies in four squares?
:::
