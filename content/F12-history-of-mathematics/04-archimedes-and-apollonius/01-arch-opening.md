---
title: A segment of a parabola
---

Cut the parabola $y = x^2$ by a chord. The chord and the arc under it bound a *segment*. In Heath's translation, Proposition 24 of Archimedes' Quadrature of the Parabola reads [@heath1897, p. 251]:

> Every segment bounded by a parabola and a chord Qq is equal to four-thirds of the triangle which has the same base as the segment and equal height.

The triangle has the chord as base. Its third vertex is the point of the arc farthest from the chord, which is the point where the tangent is parallel to the chord.

## A check with an integral

Let the chord join $(a, a^2)$ and $(b, b^2)$ with $a < b$. The chord is the line $y = (a + b)x - ab$, and on $[a, b]$ it lies above the parabola, since $(a + b)x - ab - x^2 = (x - a)(b - x) \ge 0$. By the fundamental theorem of calculus (@thm:ftc-second), the segment has the area
$$ S = \int_a^b (x - a)(b - x)\, dx = \frac{(b - a)^3}{6}. $$ {#eq:arch-segment-integral}
The tangent $y = 2mx - m^2$ at $x = m$ is parallel to the chord when $2m = a + b$. So the third vertex is $P = (m, m^2)$ with $m = (a + b)/2$. The vertical distance from $P$ up to the chord is $(m - a)(b - m) = (b - a)^2/4$. A triangle is half the product of this vertical distance and the horizontal width $b - a$, so
$$ T = \frac{1}{2}(b - a) \cdot \frac{(b - a)^2}{4} = \frac{(b - a)^3}{8}, \qquad \frac{S}{T} = \frac{8}{6} = \frac{4}{3}. $$
For the chord on $y = 1$ we have $a = -1$ and $b = 1$, so $T = 1$ and $S = 4/3$. @fig:arch-parabola-segment shows this case.

## Two questions

The integral gives the answer in a few lines, but Archimedes had no integral. So we ask two questions, and Archimedes himself keeps them apart. How did he find the ratio $4/3$? How did he prove it?

His answer to the first question is in a letter to Eratosthenes, the Method. There he weighs thin slices of the segment against slices of a triangle on a lever. He then says that this way of finding did not count as a proof (@sec:arch-method). His answer to the second is the proof of Proposition 24. It fills the segment with triangles, adds a finite sum and excludes "more" and "less" by exhaustion (@sec:arch-quadrature).

The chapter reads Archimedes in this way, with a guess and a proof for each result. @sec:arch-texts says how his works reached us. @sec:arch-circle treats the circle and the number $\pi$, and @sec:arch-spiral the spiral and the trisection. @sec:arch-apollonius and @sec:arch-tools turn to Apollonius and the conics, and @sec:arch-transmission asks what the survival of the texts lets us say.

::: check chk:arch-opening

1. Find the area of the segment of $y = x^2$ cut off by the chord from $(0, 0)$ to $(2, 4)$, and the area of its triangle.
2. Why is the farthest point of the arc from the chord the point where the tangent is parallel to the chord?
3. Show that $(a + b)x - ab - x^2 = (x - a)(b - x)$.
:::
