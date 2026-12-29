---
title: Exercises
---

::: exercise exr:isym-boxes {level=1}
Show without @thm:isym-isoperimetric that among the rectangles with perimeter $L$ the square has the largest area, and that among the boxes in space with surface area $S$ the cube has the largest volume.
:::

::: exercise exr:isym-cylinder {level=1}
A cylinder of radius $r$ and height $h$ has $S = 2\pi r^2 + 2\pi r h$ and $V = \pi r^2 h$. Show that the quotient $S^3/(36\pi V^2)$ is smallest for $h = 2r$, and that its value is then $1.5$.
:::

::: exercise exr:isym-corner {level=1}
Two walls meet at a right angle along the positive axes of the plane, and a rope of length $\ell$ has one end on each wall. Take the regions $K = \{(x, y) : 0 \le x \le a, \ 0 \le y \le f(x)\}$, where $f \ge 0$ is concave, continuous and nonincreasing on $[0, a]$ with $f(0) > 0$. The rope is the graph of $f$ together with the vertical segment at $x = a$. Show that the area of $K$ is at most $\ell^2/\pi$, with equality only for a quarter disc.
:::

::: exercise exr:isym-parallel {level=1}
Let $K$ be a plane convex body with perimeter $L$ and area $A$. Show that $K + tB$ has the perimeter $L + 2\pi t$ and the area $A + Lt + \pi t^2$, and that $L^2 - 4\pi A$ does not change when $K$ is replaced by $K + tB$.
:::

::: exercise exr:isym-two-ropes {level=1}
A rope of length $\ell$ is cut into two pieces, and each piece encloses a convex field. Show that the total area is less than $\ell^2/(4\pi)$ when both pieces have a positive length.
:::

::: exercise exr:isym-polygons {level=2 compute=true}
Show that the regular $m$-gon has $L^2/(4\pi A) = m \tan(\pi/m)/\pi$. Compute these numbers for $m = 3, \dots, 8$ with a program, and prove that they decrease to $1$.
:::

::: exercise exr:isym-ellipse {level=2}
Show that the Steiner symmetral of an ellipse in each direction is an ellipse with the same area.
:::

::: exercise exr:isym-cauchy {level=2}
Use @eq:mixv-mean-shadow to give a second proof of part 4 of @prop:isym-surface-area.
:::

::: exercise exr:isym-lean-rectangle {level=2 lean=true}
Prove in Lean that $16ab \le (2a + 2b)^2$ for all real numbers $a$ and $b$. For $a, b > 0$ this is the isoperimetric inequality for rectangles with the constant $16$ in place of $4\pi$. Use `four_mul_le_sq_add`.
:::

::: exercise exr:isym-triangle {level=2}
Show with Heron's formula that among the triangles with perimeter $L$ the equilateral triangle has the largest area $L^2/(12\sqrt3)$.
:::

::: exercise exr:isym-nonconvex {level=2}
Let $A \subseteq \mathbb{R}^2$ be a compact set whose boundary is a closed polygonal path with the edges $e_1, \dots, e_k$. Show that $\sum_j |e_j| \ge \operatorname{per}(\operatorname{conv} A)$. Use the lengths of the projections of the edges to lines.
:::

::: exercise exr:isym-urysohn-flat {level=2}
Let $K$ be a convex body without interior points. Show that equality holds in @eq:isym-urysohn if and only if $K$ is a point.
:::

::: exercise exr:isym-shadow {level=2}
Let $K \subseteq \mathbb{R}^n$ be a convex body and $u$ a unit vector. Show that $S(K) \ge 2 |K | u^\perp|_{n-1}$.
:::

::: exercise exr:isym-quadrilateral {level=3}
Let $a, b, c, d > 0$. Show that each convex quadrilateral with the sides $a, b, c, d$ in this order has an area $A$ with
$$ 16 A^2 \le (-a + b + c + d)(a - b + c + d)(a + b - c + d)(a + b + c - d) , $$
and that equality holds if and only if its corners lie on a circle.
:::

::: exercise exr:isym-hurwitz {level=3}
For a continuous $f : \mathbb{R} \to \mathbb{C}$ with the period $2\pi$ let $\hat f_n = \frac{1}{2\pi} \int_0^{2\pi} f(s) e^{-ins} \, ds$. (a) Use @cor:sw-trigonometric to prove Parseval's identity $\frac{1}{2\pi} \int_0^{2\pi} |f|^2 \, ds = \sum_n |\hat f_n|^2$. (b) Let $z = x + iy$ be of class $C^1$ with the period $2\pi$ and $|z'| = 1$, and let $F = \int_0^{2\pi} x y' \, ds$. Show that $F \le \pi$, with equality if and only if $z(s) = c + e^{i(s + s_0)}$ for some $c \in \mathbb{C}$ and $s_0 \in \mathbb{R}$. (c) Let $K$ be a plane convex body with interior points, with the perimeter $L$ and the area $A$. Let $\gamma : \mathbb{R} \to \mathbb{R}^2$ be of class $C^1$ with $|\gamma'| = 1$ and the period $\ell > 0$, and let $\gamma$ map $[0, \ell)$ one to one onto $\partial K$. Deduce $L^2 \ge 4\pi A$ from (b) and @thm:green-elementary.
:::

::: exercise exr:isym-bonnesen-r {level=3}
Let $K$ be a plane convex body. Show that $L^2 - 4\pi A \ge (L - 2\pi r)^2$ and $L^2 - 4\pi A \ge (2\pi R - L)^2$, and deduce @eq:isym-bonnesen from these two bounds. Which of the three bounds is best for the unit square?
:::

::: exercise exr:isym-tetrahedra {level=3}
(a) Show that all tetrahedra with the same four facet normals are homothetic, and that each of them has $S^3/V^2 = 216\sqrt3 = 374.12$ if one of them is regular. (b) Show that each parallelepiped has $S^3 \ge 216 V^2$, with equality only for cubes.
:::

::: exercise exr:isym-honeycomb {level=4 source=hales2001}
(a) Show that the regular $m$-gon of area $1$ has the perimeter $2\sqrt{m \tan(\pi/m)}$, and that this decreases in $m$. (b) In the tilings of the plane by regular triangles, squares and regular hexagons of area $1$, find the length of the edges per cell. (c) Use @thm:isym-lindelof in the plane and the convexity of $\tan$ to show that among the convex $m$-gons of area $1$ the regular one has the least perimeter. (d) Explain why (a) to (c) do not prove the honeycomb theorem of Hales.
:::

## Talk about it

1. The isoperimetric inequality compares a size of the boundary with a size of the inside. Which other pairs of sizes of a body would you compare?
2. Steiner symmetrization gives a proof without a case of equality, and the Brunn-Minkowski inequality gives one with it. What does a proof need to give the case of equality?
3. Lindelöf fixes the directions of the facets. What would change if we fixed the number of facets in place of their directions?
