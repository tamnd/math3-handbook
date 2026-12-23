---
title: A formula for areas
---

The length of a curve is the supremum of the lengths of its inscribed polygons (@def:arc-length). For a surface one would like to use inscribed polyhedra in the same way. Schwarz found that this fails for a cylinder.

::: example ex:arco-lantern (The areas of the lanterns)
Take the cylinder of radius $1$ and height $1$. The [[schwarz-lantern|lantern]] with $m$ sides and $n$ bands has $m$ corners on each of $n + 1$ circles at equal distances. Each circle is turned against the one below by half a step, the angle $\frac{\pi}{m}$. Between two circles lie $2m$ equal triangles. Each has the base $2 \sin \frac\pi m$ and the height $\sqrt{ n^{-2} + (1 - \cos \frac\pi m)^2 }$. So the area is
$$ A(m, n) = 2m \sin \tfrac\pi m \, \sqrt{ 1 + n^2 \big( 1 - \cos \tfrac\pi m \big)^2 } , $$ {#eq:arco-lantern}
as in @prop:schwarz-lantern. With $m = 10$ sides we get $A(10, 10) = 6.88$ and $A(10, 100) = 30.87$. The cylinder has the area $2\pi = 6.28$ (all rounded).

For fixed $m$ the area tends to $\infty$ with $n$. No point of the lantern is farther from the cylinder than $1 - \cos \frac\pi m$. So a polyhedron can be as close to the cylinder as we like and have an area as large as we like.
:::

What goes wrong? With many bands the triangles are nearly horizontal, and the cylinder is vertical. The points of the polyhedron are close to those of the cylinder, but its tangent planes are not. A definition of area must see tangent planes, so it must use a derivative.

Hausdorff measure gives a second definition of area. It uses only distances, and no map at all. The main theorem of this chapter says that both agree. For a Lipschitz map $f$ from $\mathbb{R}^m$ into a space of dimension at least $m$, the measure $\mathcal{H}^m$ of the image is the integral of a factor $Jf$ that comes from $Df$. There is one condition: $f$ must be injective.

## Points that are hit twice

Let $f(z) = z^2$ on the unit disc $D$ of the plane $\mathbb{C} = \mathbb{R}^2$. The image is $D$ again, with the area $\pi$. But each $y \ne 0$ in $D$ has two square roots in $D$. If we cut $D$ into small pieces and add the areas of their images, we count each point of the image twice, and the sum is $2\pi$.

So the integral of the local factor cannot be the area of the image. It is the area *with multiplicity*,
$$ \int \big( \text{number of points of } A \text{ above } y \big) \, d\mathcal{H}^m(y) . $$ {#eq:arco-multiplicity}
This is what the area formula says for every measurable set $A$ and every Lipschitz map. We do not ask that $f$ is injective, or smooth, or that $Df$ is injective.

In @eq:arco-multiplicity the inner number is $\mathcal{H}^0(A \cap f^{-1}(y))$. If the target has a dimension $k$ smaller than $n$, the dimension of the domain, then $A \cap f^{-1}(y)$ is in general a set of dimension $n - k$. The coarea formula has the same form, with $\mathcal{H}^{n-k}$ in place of $\mathcal{H}^0$.

::: check chk:arco-opening
1. Let $m = n$ in @eq:arco-lantern. What is the limit of $A(n, n)$ for $n \to \infty$?
2. Why can no inscribed polygon of a curve be longer than the curve?
3. For $f(z) = z^3$ on the unit disc, what is the value of @eq:arco-multiplicity with $A = D$?
:::
