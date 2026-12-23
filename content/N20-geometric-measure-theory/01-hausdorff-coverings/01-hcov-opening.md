---
title: How cheaply can small sets cover a disc?
---

## Four shapes

Let $D$ be a disc of area $1$. Lay a grid of squares with side $h$ over it, and keep the squares that meet $D$. Each has the diameter $\sqrt2 \, h$, so its squared diameter is $2h^2$, twice its area. The kept squares lie within the distance $\sqrt2 \, h$ of $D$, and their total area tends to $1$ as $h \to 0$. So the sum of the squared diameters tends to $2$.

The same count works for every shape that tiles the plane. A tile of area $a$ and diameter $d$ gives the limit $d^2/a$. For discs the number $d^2/a$ is $4/\pi$, but discs do not tile the plane. They leave gaps, and we fill the gaps with smaller discs.

::: example ex:hcov-four-numbers (Four numbers)
| Shape | Diameter | Area | Limit $d^2/a$ |
| --- | --- | --- | --- |
| equilateral triangle, side $h$ | $h$ | $\frac{\sqrt3}{4} h^2$ | $\frac{4}{\sqrt3} = 2.309$ |
| square, side $h$ | $\sqrt2 \, h$ | $h^2$ | $2$ |
| regular hexagon, side $h$ | $2h$ | $\frac{3\sqrt3}{2} h^2$ | $\frac{8}{3\sqrt3} = 1.540$ |
| disc, radius $h$ | $2h$ | $\pi h^2$ | $\frac{4}{\pi} = 1.273$ |

The last line needs a proof that disjoint discs can fill $D$ up to a null set $Z$. The set $Z$ costs nothing: for each $\varepsilon > 0$ small squares of total area $\varepsilon$ cover it, and their squared diameters add up to $2\varepsilon$. So the sum can be as near to $4/\pi$ as we like.
:::

@fig:hcov-opening shows three of the four covers. Rounder pieces are cheaper. Can another shape beat the disc? The set must have a large area for its diameter. A set of diameter $1$ can be different from a disc and still have diameter $1$ in every direction, as the triangle of Reuleaux in @sec:hcov-isodiametric shows. So the answer is not clear from the picture.

## The plan

Sections 1.2 to 1.4 answer the question in all dimensions. No set of diameter $d$ has more volume than a ball of diameter $d$. So $4/\pi$ is the least possible number in the plane, and with the right constant in front the Hausdorff measure $\mathcal{H}^n$ is the volume.

Sections 1.5 and 1.6 replace volume by any Radon measure. Vitali's lemma enlarges balls, and then the mass of the larger ball is out of control. Besicovitch found a covering theorem that keeps the balls as they are. It gives the derivative of a measure. Section 1.7 combines both halves: the mass of small balls decides how a measure compares with $\mathcal{H}^s$. Section 1.8 treats measures with values in $\mathbb{R}^N$ and their limits.

::: check chk:hcov-opening
1. Overlapping discs of radius $h$ can cover the plane if each of them contains a regular hexagon with side $h$ of the tiling. Which limit do you get for the sum of the squared diameters of these discs?
2. Rectangles with sides $h$ and $kh$ tile the plane. Which limit do they give, and what happens for large $k$?
3. Why does the sum of the first powers of the diameters tend to infinity for each of the four shapes?
:::
