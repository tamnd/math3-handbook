---
title: Geometry and area
---

In geometry the boxes are pieces of the plane. D1 cut a unit square into $n^2$ small squares, and found two of $n^2 + 1$ points at distance at most $\sqrt2/n$ (@ex:pig-square-points). This section uses the same cut with a larger count, and then replaces points by area.

## Points in a square

::: example ex:php-fifty-one (Fifty-one points)
Fifty-one points lie in a square of side 1. Then three of them lie in a disc of radius $\frac17$. Cut the square into $25$ small squares of side $\frac15$, as in @fig:php-square-points. Since $51 > 2 \cdot 25$, the general principle puts at least $\lceil 51/25 \rceil = 3$ points into one small square. The disc about the centre of that small square through its corners has radius half the diagonal,
$$ \frac{\sqrt2}{10} \approx 0.1414 < 0.1428 \approx \frac17 . $$
So the disc of radius $\frac17$ about the same centre holds the small square and the three points.
:::

::: figure fig:php-square-points {fig=d11-php-square-points}
Fifty-one random points in a unit square, cut into a $5 \times 5$ grid. The shaded small square holds at least three of the points, and the circle of radius $\frac17$ about its centre passes outside its corners.
:::

The numbers were chosen to fit. With 25 boxes, 51 points are the fewest that force three into a box. The radius $\frac17$ is a round number a little above $\frac{\sqrt2}{10}$. In problems of this kind, find the number of boxes from the count of points, and then check that a box fits into the shape that the problem names.

## Area as a box

Points have no size, but regions do. Area gives a pigeonhole principle for regions: if pieces of total area more than $A$ lie in a region of area $A$, two of the pieces overlap. Indeed, if no two pieces had a common point, the area of their union would be the sum of their areas, more than $A$. But the union lies in the region, whose area is only $A$.

A lattice point is a point $(a, b)$ of the plane with integer coordinates. We write $\mathbb{Z}^2$ for the set of lattice points. The lines $x = a$ and $y = b$ for integers $a$ and $b$ cut the plane into unit cells, and each cell is a unit square $[a, a+1) \times [b, b+1)$ with a lattice point at its lower left corner.

::: theorem thm:php-blichfeldt (Blichfeldt's lemma)
Let $R$ be a bounded region of the plane with area more than 1. Then $R$ holds two different points $x$ and $y$ such that $x - y$ is a lattice point [@blichfeldt1914].
:::

::: proof
The unit cells cut $R$ into finitely many pieces, since $R$ is bounded. For each lattice point $u$, let $R_u$ be the part of $R$ in the cell with lower left corner $u$, and move it by $-u$. The moved piece $R_u - u$ lies in the unit cell $[0, 1) \times [0, 1)$, and it has the same area as $R_u$. The areas of the pieces add up to the area of $R$, which is more than 1, the area of the cell. So two moved pieces overlap: there are lattice points $u \ne v$ and a point $z$ with $z \in R_u - u$ and $z \in R_v - v$. Then $x = z + u$ lies in $R_u$ and $y = z + v$ lies in $R_v$, both in $R$. They are different, since $u \ne v$, and $x - y = u - v$ is a lattice point.
:::

::: lean thm:php-blichfeldt
:::

@fig:php-blichfeldt draws the proof. The ellipse has area about $1.81$, and the grid cuts it into six pieces. Moved into one cell, the pieces cover parts of the cell several times.

::: figure fig:php-blichfeldt {fig=d11-php-blichfeldt}
Left: an ellipse of area about $1.81$ over the grid of unit cells, cut into six pieces. Right: the six pieces moved by lattice vectors into one cell, drawn twice as large. They overlap, and the marked point $z$ lies in two of them. The points $x$ and $y$ of the ellipse that move to $z$ differ by the lattice vector $(1, 0)$.
:::

The lemma has a second form. Move $R$ by $-y$. The moved region holds the lattice points $0 = y - y$ and $x - y$. So a region of area more than 1 can be moved so that it covers two lattice points. The bound 1 is the best possible: the unit cell $[0, 1) \times [0, 1)$ has area 1. Any two of its points differ by a vector with both coordinates between $-1$ and $1$, not both 0, so not by a lattice point.

## Minkowski's theorem

A region $R$ is convex if, with any two of its points, it holds the segment between them. It is symmetric about the origin if, with each point $p$, it holds $-p$. A disc about the origin, a square centred at the origin and an ellipse centred at the origin are convex and symmetric.

::: theorem thm:php-minkowski (Minkowski's theorem in the plane)
Let $R$ be a bounded convex region of the plane, symmetric about the origin, with area more than 4. Then $R$ holds a lattice point other than the origin [@minkowski1896].
:::

::: proof
Let $\frac12 R$ be the region of all points $\frac12 p$ with $p$ in $R$. Its area is a quarter of the area of $R$, so it is more than 1. By @thm:php-blichfeldt, $\frac12 R$ holds two different points $\frac12 p$ and $\frac12 q$ whose difference is a lattice point $w$. Here $p$ and $q$ are in $R$, and so is $-q$, by symmetry. The midpoint of $p$ and $-q$ is $\frac12 p - \frac12 q = w$, and it lies in $R$ by convexity. Since $\frac12 p \ne \frac12 q$, the lattice point $w$ is not the origin.
:::

::: lean thm:php-minkowski
:::

The open square of all points $(x, y)$ with $\lvert x \rvert < 1$ and $\lvert y \rvert < 1$ has area 4, and its only lattice point is the origin. So the bound 4 is the best possible. The proof combines three things: Blichfeldt's lemma for the existence of two points, symmetry to turn $q$ into $-q$, and convexity to take a midpoint. Each is needed, as @chk:php-area asks.

Minkowski used the theorem to study numbers, not points. A region defined by inequalities in $x$ and $y$ holds a point with integers $x$ and $y$, and that point solves the inequalities in integers. @exr:php-dirichlet-minkowski proves in this way a form of the approximation theorem of Dirichlet from D1 Chapter 4 (@thm:dirichlet-approximation), with the bound $\frac1N$ in place of $\frac{1}{N+1}$.

::: check chk:php-area
1. How many points in a unit square force four of them into a disc of radius $\frac17$, by the argument of @ex:php-fifty-one?
2. Give a bounded region of area more than 4, symmetric about the origin but not convex, that holds no lattice point other than the origin.
3. Give a bounded convex region of area more than 4, not symmetric about the origin, that holds no lattice point at all.
:::
