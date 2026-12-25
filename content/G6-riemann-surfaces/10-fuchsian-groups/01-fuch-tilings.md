---
title: Tilings of the disc
---

By Section 9.6 each compact Riemann surface of genus $g \geq 2$ is $\mathbb{D}/\Gamma$ for a group $\Gamma$ of automorphisms of $\mathbb{D}$. The proof does not produce a single group. This section looks for groups in pictures. A tiling of the disc by copies of one polygon gives a surface: keep one copy and glue its sides.

## The area of a polygon

We use the disc and the half-plane with the metrics of @prop:unfm-hyperbolic-metric. The *points at infinity* are the points of the unit circle, or of $\mathbb{R} \cup \{ \infty \}$ for $H$. A set is *convex* if it contains the geodesic segment between any two of its points. A *geodesic polygon* with $n$ vertices is a closed convex set bounded by $n$ geodesic sides, which meet in order at $n$ vertices. A vertex may be a point at infinity, and then its angle is $0$, since both sides are orthogonal to the boundary there. We also allow a vertex with the angle $\pi$ inside a straight side. A *geodesic triangle* has three vertices that are not on one geodesic.

::: proposition prop:fuch-triangle-area (Area of a triangle) {lean="none: Mathlib has the hyperbolic distance on the upper half-plane but no hyperbolic area and no geodesic triangles"}
A geodesic triangle with the angles $\alpha$, $\beta$, $\gamma$ has the area $\pi - \alpha - \beta - \gamma$. Vertices at infinity, with the angle $0$, are allowed.
:::

::: proof
Let first one vertex be at infinity. By an automorphism of $H$ we move it to $\infty$. The other two vertices are then on a half circle with centre on $\mathbb{R}$, and after $z \mapsto \lambda z + b$ it is the unit circle. The triangle lies above this circle, between the vertical lines through $e^{i(\pi - \alpha)}$ and $e^{i \beta}$ (@fig:fuch-octagon (a)). The radius to $e^{i\beta}$ makes the angle $\beta$ with $\mathbb{R}$, so the circle makes the angle $\beta$ with the vertical line, and in the same way for $\alpha$. By @prop:unfm-area the area is
$$ \int_{- \cos \alpha}^{\cos \beta} \int_{\sqrt{1 - x^2}}^\infty \frac{dy \, dx}{y^2} = \int_{- \cos \alpha}^{\cos \beta} \frac{dx}{\sqrt{1 - x^2}} = (\pi - \alpha) - \beta . $$
Now let $A$, $B$, $C$ be in $H$. Extend the side from $A$ through $B$ to its point $E$ at infinity, and let $\delta$ be the angle at $C$ of the triangle $BEC$. Then $AEC$ has the angles $\alpha$, $0$, $\gamma + \delta$, and $BEC$ has the angles $\pi - \beta$, $0$, $\delta$. The triangle $ABC$ is the difference, with the area
$$ (\pi - \alpha - \gamma - \delta) - (\pi - (\pi - \beta) - \delta) = \pi - \alpha - \beta - \gamma . $$
:::

::: corollary cor:fuch-polygon-area (Area of a polygon) {lean="none: the proof uses the area of a hyperbolic triangle, and Mathlib has no hyperbolic area"}
A geodesic polygon with $n \geq 3$ vertices and the angles $\alpha_1, \dots, \alpha_n$ has the area $(n - 2) \pi - (\alpha_1 + \dots + \alpha_n)$.
:::

::: proof
A vertex with the angle $\pi$ adds $\pi$ to both terms, so we may leave it out. Then the diagonals from one vertex cut the convex polygon into $n - 2$ triangles, whose angles add up to the angles of the polygon.
:::

In the plane the angles always add to $(n - 2)\pi$ and say nothing about the area. Here larger polygons have smaller angles.

## An octagon for genus 2

The surface $M_2$ of genus $2$ is an octagon with its sides glued by the word $a b a^{-1} b^{-1} c d c^{-1} d^{-1}$, and all eight vertices become one point (@prop:svk-surfaces). For a flat octagon this point is singular. The angles add to $6 \pi$, but round a point of a surface there is room for $2 \pi$. In the disc we can choose the angles.

::: example ex:fuch-octagon (The regular octagon with angles π/4)
Take the eight circles with the centres $c \, e^{i k \pi/4}$, $0 \leq k \leq 7$, and the radius $s = \sqrt{c^2 - 1}$, for some $c > 1$. They are orthogonal to the unit circle, so they are geodesics. The points of $\mathbb{D}$ outside of all eight form a regular octagon if neighbouring circles meet. Let $v$ be the common point of two neighbours in $\mathbb{D}$. The radii to $v$ make the angle $\pi - \alpha$, where $\alpha$ is the angle of the octagon. Half of the triangle formed by $v$ and the two centres gives
$$ c \sin \frac{\pi}{8} = s \cos \frac{\alpha}{2} . $$
For $\alpha = \frac{\pi}{4}$ we find $c^2 \sin^2 \frac{\pi}{8} = (c^2 - 1) \cos^2 \frac{\pi}{8}$, so $c^2 = \cos^2 \frac{\pi}{8} / \cos \frac{\pi}{4} = \frac{1 + \sqrt{2}}{2}$ and $c = 1.0987$, $s = 0.4551$. The area is $6 \pi - 8 \cdot \frac{\pi}{4} = 4 \pi = 2 \pi (2 \cdot 2 - 2)$.
:::

::: figure fig:fuch-octagon {fig=g6-fuch-octagon width=1.0}
(a) A triangle with a vertex at $\infty$ and the angles $\alpha$ and $\beta$. (b) The regular octagon with the angles $\frac{\pi}{4}$. Sides with the same letter are glued so that the arrows match. (c) The result is a surface of genus $2$, and the sides become four loops through one point.
:::

The eight angles now add to $2 \pi$. For two sides with the same letter there is one automorphism of $\mathbb{D}$ that moves the first side to the second as the arrows say and puts the octagon on the other side of it. The four automorphisms $g_a, g_b, g_c, g_d$ generate a group $\Gamma$, and we expect that the images of the octagon under $\Gamma$ fill the disc without overlaps, as in @fig:fuch-opening. Eight octagons meet at each corner. Section 10.4 proves this, and that $\mathbb{D}/\Gamma$ is a Riemann surface of genus $2$. @fig:fuch-octagon (b) shows the gluing.

## A tiling by heptagons

Three heptagons fit at a corner if their angles are $\frac{2 \pi}{3}$. Such a regular heptagon exists by the computation of the example, with $\frac{\pi}{7}$ in place of $\frac{\pi}{8}$ and $\alpha = \frac{2 \pi}{3}$. Its area is $5 \pi - 7 \cdot \frac{2 \pi}{3} = \frac{\pi}{3}$. The tiling of @fig:fuch-klein by these heptagons is named $\{ 7, 3 \}$. Twenty-four of them have the area
$$ 24 \cdot \frac{\pi}{3} = 8 \pi = 2 \pi (2 \cdot 3 - 2) , $$
which is right for a surface of genus $3$. The Klein quartic has genus $3$, and it is glued from $24$ heptagons [@klein1879; @levy1999]. Section 10.5 builds a surface of genus $3$ from them.

::: figure fig:fuch-klein {fig=g6-fuch-klein width=0.75}
The tiling $\{ 7, 3 \}$ of the disc. The shaded part consists of $24$ heptagons: one in the middle, the $7$ next to it, $14$ of the $21$ in the next ring, and $2$ in the ring after that. Each heptagon of the tiling can be moved to exactly one shaded heptagon by the group of the surface.
:::

So we ask which groups of automorphisms belong to tilings, how to find a tile for a given group, and which polygons are tiles. The next three sections answer these questions.

::: check chk:fuch-tilings
1. Find the area of the triangle with the vertices $0$, $1$ and $\infty$ in $H$.
2. A regular polygon with $4g$ sides is to be glued to a surface of genus $g \geq 2$ with one vertex. What are its angles and its area?
3. Why is there no geodesic quadrilateral with four right angles?
:::
