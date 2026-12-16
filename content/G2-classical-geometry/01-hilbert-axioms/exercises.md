---
title: Exercises
---

::: exercise exr:hax-four-point {level=1}
Show that the four-point model of @ex:hax-small-models is an affine plane. Split its six lines into classes of parallel lines.
:::

::: exercise exr:hax-two-lines {level=1}
Prove from I1 that two distinct lines of an incidence geometry have at most one common point.
:::

::: exercise exr:hax-point-two-lines {level=1}
Prove that in an incidence geometry each point lies on at least two lines.
:::

::: exercise exr:hax-f3-plane {level=1}
In the affine plane over $\mathbb{F}_3$, list the four lines through $(0, 0)$ with their points. Find the line through $(1, 1)$ and $(2, 0)$.
:::

::: exercise exr:hax-seven-points {level=2}
An incidence geometry has these two properties: each line has exactly three points, and any two lines meet. Prove that it has exactly seven points and seven lines.
:::

::: exercise exr:hax-isosceles-converse {level=2}
In a Hilbert plane, let $ABC$ be a triangle whose angles at $B$ and $C$ are congruent. Prove that $AB \cong AC$. Use ASA for the triangles $ABC$ and $ACB$.
:::

::: exercise exr:hax-summit-angles {level=2}
Prove that the summit angles of a Saccheri quadrilateral $ABCD$ are congruent. Use SAS for the triangles $DAB$ and $CBA$, and then SSS.
:::

::: exercise exr:hax-taxicab-circle {level=2}
1. Draw the set of the points $P$ with $d_T(O, P) = 1$, for $O = (0, 0)$. Show that it is a square, and find its corners.
2. Find two such taxicab circles of radius $1$, with different centres, that have infinitely many common points.
:::

::: exercise exr:hax-n-squared {level=2}
Prove part 3 of @prop:hax-finite-affine-counts: an affine plane of order $n$ has $n^2$ points. Count the points on the lines through one point.
:::

::: exercise exr:hax-crossbar-proof {level=3}
Prove @thm:hax-crossbar. Take a point $E$ with $A$ between $C$ and $E$, and apply Pasch's axiom to the triangle $EBC$ and the line $AD$.
:::

::: exercise exr:hax-summit-obtuse {level=3}
In a Hilbert plane with a degree measure, prove that the summit angles of a Saccheri quadrilateral are not obtuse. Assume that the diagonal $AC$ lies in the interior of the angles at $A$ and $C$.
:::

::: exercise exr:hax-rectangle {level=3}
Work in a Hilbert plane with a degree measure.

1. Assume that each triangle has the angle sum $180$. Prove that each Saccheri quadrilateral is a rectangle.
2. Assume that there is a rectangle. Prove that each triangle has the angle sum $180$. Use @thm:hax-saccheri-legendre and the fact quoted before @thm:hax-parallel-equivalents.
:::

::: exercise exr:hax-pasch-independent {level=3}
This exercise shows that Pasch's axiom does not follow from I1 to I3 and B1 to B3. Take the points and lines of $\mathbb{R}^2$. On the line $m$ of the points $P(s) = (s, 1 - s)$, let $P(s)$ be between $P(r)$ and $P(u)$ when $\varphi(s)$ is strictly between $\varphi(r)$ and $\varphi(u)$, where $\varphi$ exchanges $1$ and $3$ and fixes each other real number. On each other line keep the usual betweenness.

1. Show that I1 to I3 and B1 to B3 hold.
2. Let $A = (0, 1)$, $B = (0, -1)$, $C = (2, -1)$, and let $\ell$ be the $x$-axis. Show that $\ell$ meets the segment $AB$ and neither $AC$ nor $BC$.
:::

::: exercise exr:hax-separation-collinear {level=3}
Finish the proof of @thm:hax-plane-separation. Let $A$, $B$, $C$ be distinct points of a line $m$, none of them on $\ell$, such that $\ell$ meets the segments $AB$ and $BC$. Prove that $\ell$ does not meet the segment $AC$. Use a point $E$ off $m$, as in the proof of transitivity.
:::

::: exercise exr:hax-affine-search {level=3 compute=true}
Write a program that finds all affine planes of order $3$ on the points $0, 1, \dots, 8$, and decide how many there are up to isomorphism. Then do the same for order $4$. Use the counts of @prop:hax-finite-affine-counts to cut the search, and fix as many lines as you can before it starts.
:::

::: exercise exr:hax-pasch-interior {level=4 source=pasch1882}
In a Hilbert plane, let $D$ be a point in the interior of each angle of the triangle $ABC$. Prove that each line through $D$ that passes through no corner meets exactly two sides of the triangle.
:::

::: exercise exr:hax-saccheri-acute {level=4 source=saccheri1733}
In a Hilbert plane, let $ABCD$ be a Saccheri quadrilateral with acute summit angles. Prove that the summit $CD$ is longer than the base $AB$, that is, $AB$ is congruent to a part of $CD$. Use the midpoints $M$ of $AB$ and $N$ of $CD$, and show first that the line $MN$ is perpendicular to both.
:::

::: exercise exr:hax-non-archimedean {level=4 source=hilbert1902}
Hilbert built an ordered field $\Omega(t)$ of functions of $t$, in which $t$ is greater than each natural number and $\sqrt{1 + \omega^2}$ exists for each $\omega$. The plane $\Omega(t)^2$, with the definitions of @thm:hax-cartesian-model, is a Hilbert plane [@hilbert1902, Section 12].

1. Show that the axiom of Archimedes fails for the segments from $(0, 0)$ to $(1, 0)$ and from $(0, 0)$ to $(t, 0)$.
2. Let $\alpha$ be the angle at $(0, 0)$ between the rays through $(1, 0)$ and $(t, 1)$, with the tangent $u = 1/t$. Take as known that an angle with the tangent $s$ and $\alpha$ laid off next to it give an angle with the tangent $(s + u)/(1 - su)$. Show that $k$ copies of $\alpha$ laid off side by side give an angle with a tangent of at most $2k/t$, for each $k$.
3. Deduce that this plane has no degree measure.
:::

## Talk about it

- Hilbert made SAS an axiom, while Euclid proved it by moving a triangle. What would an axiom about moving figures have to say? Compare your answer with the isometries of Chapter 2.
- Nobody doubted Pasch's axiom before 1882, yet it was missing from Euclid's list. Why can a statement that everyone uses go missing from a list of axioms?
- Project: list all bijections of the seven points of the Fano plane that map lines to lines, by hand with a clever order or by a program. How many are there, and how many fix one given point?
