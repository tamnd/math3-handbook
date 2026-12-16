---
title: Exercises
---

::: exercise exr:afg-centroid-incentre {level=1}
Let $A = (0, 0)$, $B = (4, 0)$, $C = (0, 3)$. Find the barycentric coordinates of the centroid of $ABC$. The incentre is $(a A + b B + c C)/(a + b + c)$, with the side lengths $a$, $b$, $c$. Find it, and check that it has the distance $1$ from each side line.
:::

::: exercise exr:afg-triangle-map {level=1}
Find the affine map of $\mathbb{R}^2$ that sends $(1, 0)$, $(0, 1)$, $(1, 1)$ to $(0, 0)$, $(2, 0)$, $(0, 2)$, in the form $x \mapsto Mx + t$. Where does it send $(0, 0)$?
:::

::: exercise exr:afg-span-three {level=1}
Find the affine span of the points $(1, 0, 0)$, $(0, 1, 1)$, $(2, 1, 0)$ of $\mathbb{R}^3$ as the solutions of one linear equation.
:::

::: exercise exr:afg-medians {level=2}
Prove @prop:afg-centroid for triangles in $\mathbb{R}^2$ by the method of @sec:afg-ceva-menelaus: check it for the triangle $(0, 0)$, $(2, 0)$, $(1, \sqrt3)$, and use an affine map.
:::

::: exercise exr:afg-varignon-area {level=2}
Let $ABCD$ be a convex quadrilateral in $\mathbb{R}^2$. Prove that the area of the Varignon parallelogram $KLMN$ of @prop:afg-varignon is half the area of $ABCD$.
:::

::: exercise exr:afg-area-ratio {level=2}
Let $f(x) = Mx + t$ be an affine map of $\mathbb{R}^2$. Prove that $f$ multiplies areas by $|\det M|$. Deduce that the three medians cut a triangle into six triangles of equal area.
:::

::: exercise exr:afg-agl-line {level=2}
Prove that $|\mathrm{AGL}_1(\mathbb{F}_p)| = p(p - 1)$ for a prime $p$. Find $|\mathrm{AGL}_2(\mathbb{F}_q)|$.
:::

::: exercise exr:afg-helly-nonconvex {level=2}
Find three sets in $\mathbb{R}^2$, each a union of two discs, such that each two of them meet, but the three have no common point. Then find four connected sets in $\mathbb{R}^2$, each three of which meet, with no common point to all four. Which step of the proof of @thm:afg-helly fails?
:::

::: exercise exr:afg-fundamental-rationals {level=3}
Prove that a bijection of $\mathbb{Q}^2$ that maps each line onto a line is affine. Adapt the proof of @thm:afg-fundamental.
:::

::: exercise exr:afg-caratheodory {level=3}
Prove @thm:afg-caratheodory. Let $X = \sum_{i=1}^{k} \lambda_i X_i$ be a convex combination with all $\lambda_i > 0$ and $k \ge n + 2$. Take a dependence $\sum_i c_i X_i = 0$ with $\sum_i c_i = 0$, and show that $\lambda_i - t c_i$ for a suitable $t > 0$ gives a convex combination with fewer points.
:::

::: exercise exr:afg-helly-infinite {level=3}
1. Prove @thm:afg-helly for closed intervals of $\mathbb{R}$ directly.
2. Let $\mathcal{F}$ be an infinite family of compact convex sets in $\mathbb{R}^n$, each $n + 1$ of which meet. Prove that all sets of $\mathcal{F}$ have a common point.
3. Show that part 2 fails for the closed sets $[k, \infty)$, $k = 1, 2, 3, \dots$ of $\mathbb{R}$.
:::

::: exercise exr:afg-f2-bijections {level=3}
In $\mathbb{F}_2^n$ each line has exactly two points, so each bijection maps lines onto lines.

1. Show that each bijection of $\mathbb{F}_2^2$ is affine.
2. Show that the bijection of $\mathbb{F}_2^3$ that swaps $(0, 0, 0)$ and $(1, 0, 0)$ and fixes the other six points is not affine.
3. Which step of the proof of @thm:afg-fundamental fails over $\mathbb{F}_2$? Show that the bijection of part 2 does not map each plane onto a plane.
:::

::: exercise exr:afg-helly-discs {level=3 compute=true}
Write a program that draws $m$ random discs and decides whether each three of them and all $m$ have a common point. Run it many times, and check @thm:afg-helly.
:::

::: exercise exr:afg-mobius-areas {level=4 source=mobius1827}
Let $X_1$, $X_2$, $X_3$ have the barycentric coordinates $(x_i, y_i, z_i)$ with respect to the triangle $ABC$.

1. Prove that the signed area of $X_1 X_2 X_3$ is $\det [x_i \ y_i \ z_i]$ times the signed area of $ABC$.
2. Let $P$, $Q$, $R$ be the points of the sides $BC$, $CA$, $AB$ with $\overline{BP}/\overline{PC} = \overline{CQ}/\overline{QA} = \overline{AR}/\overline{RB} = 2$. Prove that the cevians $AP$, $BQ$, $CR$ bound a triangle with one seventh of the area of $ABC$.
:::

::: exercise exr:afg-helly-sharp {level=4 source=helly1923}
Show that the number $n + 1$ in @thm:afg-helly cannot be made smaller: find $n + 1$ convex sets in $\mathbb{R}^n$, each $n$ of which meet, with no common point to all of them.
:::

::: exercise exr:afg-radon-sharp {level=4 source=radon1921}
Show that the number $n + 2$ is the least possible: $n + 1$ affinely independent points of $\mathbb{R}^n$ have no Radon partition. Then show that four points in the plane, no three on one line, have exactly one Radon partition, and that it has the form (a) or (b) of @fig:afg-radon.
:::

## Talk about it

- Which facts of school geometry survive in affine geometry, and which need a distance?
- The fundamental theorem is true over $\mathbb{R}$ and $\mathbb{Q}$, false over $\mathbb{C}$ and $\mathbb{F}_2$, and almost true over other fields. What does each failure say about the field?
- Project: draw the images of a regular hexagon under random affine maps. Which properties of the hexagon survive?
