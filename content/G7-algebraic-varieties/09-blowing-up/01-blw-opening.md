---
title: Pulling a crossing apart
---

## The slope as a new coordinate

Let $\operatorname{char} k \ne 2$, and let $C$ be the node $y^2 = x^3 + x^2$. Near the origin its equation is almost $y^2 = x^2$, so $C$ has two branches there, one with the slope $1$ and one with the slope $-1$. The slope of the line from the origin to a point $(x, y)$ with $x \ne 0$ is $y/x$. We take it as a new coordinate $y_1$, so $y = xy_1$. The equation of $C$ becomes
$$ x^2y_1^2 = x^3 + x^2 , \qquad \text{that is,} \qquad x^2(y_1^2 - x - 1) = 0 . $$ {#eq:blw-node}
The factor $x^2$ says that $x = 0$ is a solution for every $y_1$. The other factor is the smooth parabola $x = y_1^2 - 1$. It meets the line $x = 0$ in the two points with $y_1 = 1$ and $y_1 = -1$. The crossing has come apart, as in @fig:blw-opening.

The map $(x, y_1) \mapsto (x, xy_1)$ from the new plane to the old one is the map of @ex:vdim-crush. It is bijective outside the lines $x = 0$, and it sends the line $x = 0$ of the new plane to the origin. But the vertical line $x = 0$ of the old plane has the slope $\infty$, and its points outside the origin have no preimage. The curve $xy = x^3 + y^3$ has a branch at the origin with this tangent line, and the new plane shows only its other branch. The coordinate $x_1 = x/y$ would show it. To treat all directions alike we take both charts together. The set of all slopes is then $k$ with one more point, a projective line $\mathbb{P}^1$.

## Three questions

This small calculation raises questions that lead through the chapter.

*Is there always a last step?* For the tacnode $y^2 = x^4$ we find $x^2(y_1^2 - x^2) = 0$. The factor $y_1^2 - x^2$ still has a crossing at the origin, and we need a second step.

*What do we lose with the factor $x^2$?* Its exponent is the multiplicity of the origin on $C$. These exponents determine numbers of common points and the genus.

*What are the new surfaces?* The two charts together are a surface that maps to the plane. It is not affine (@exr:blw-not-affine). If we start with $\mathbb{P}^2$, we get projective surfaces, and we shall count common points of curves on them.

::: check chk:blw-opening
1. Put $y = xy_1$ in the equation of the cusp $y^2 = x^3$. What is the new curve, and in which points does it meet the line $x = 0$?
2. Which points $(x, y)$ are not in the image of the map $(x, y_1) \mapsto (x, xy_1)$?
3. How do the lines $y = cx$ with $c \in k$ look in the coordinates $(x, y_1)$?
:::
