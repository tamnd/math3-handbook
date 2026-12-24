---
title: The perimeter of a picture
---

A screen shows an open disc $D$ of radius $r$ with square pixels of the side $h$. The center of the disc is a corner of the pixels. A pixel is black if its center lies in $D$. Let $E_h$ be the union of the black closed pixels. @fig:fper-opening shows $D$ and two sets $E_h$.

How long is the boundary of $E_h$? The black pixels of one column form one block, because the disc is convex. So each column with a black pixel gives two horizontal sides of length $h$, and each such row gives two vertical sides. If $N(h)$ columns have a black pixel, then so have $N(h)$ rows, and the length is $4h N(h)$. The column at the distance $(k + \frac12)h$ from the center has a black pixel if and only if $(k + \frac12)^2 h^2 + \frac{h^2}{4} < r^2$. So $h N(h)$ differs from $2r$ by less than a constant times $h$, and
$$ \lim_{h \to 0} 4h N(h) = 8r . $$ {#eq:fper-pixel-length}
If $r$ is a multiple of $h$, the length is $8r$ exactly. The table is for $r = 1$.

| $h$ | black pixels | area of $E_h$ | length of the boundary |
| --- | --- | --- | --- |
| $1/4$ | $52$ | $3.2500$ | $8$ |
| $1/8$ | $208$ | $3.2500$ | $8$ |
| $1/16$ | $812$ | $3.1719$ | $8$ |
| $1/32$ | $3228$ | $3.1523$ | $8$ |
| $1/64$ | $12892$ | $3.1475$ | $8$ |

The area is right in the limit. In fact $E_h$ and $D$ differ only at points whose distance from the circle is at most $\frac{h}{\sqrt2}$, half the diagonal of a pixel. So $|E_h \Delta D| \to 0$. But the length stays at $8r$, and the circle has the length $2\pi r$. The quotient is $\frac{8r}{2\pi r} = \frac4\pi = 1.273$. A finer screen does not help.

*Can the error go in the other direction?* Could sets that tend to the disc have a boundary that is much shorter than $2\pi r$? Take a smooth vector field $X$ on the plane with $|X| \le 1$ everywhere. For a bounded set $E$ with a piecewise smooth boundary and the outer unit normal $\nu$, the divergence theorem gives
$$ \int_E \operatorname{div} X \, dx = \int_{\partial E} X \cdot \nu \, d\mathcal{H}^1 \le \mathcal{H}^1(\partial E) . $$ {#eq:fper-field-bound}
The left side sees only the area measure. If $|E_h \Delta D| \to 0$, then it tends to $\int_D \operatorname{div} X$. So the lower limit of the lengths is at least $\int_D \operatorname{div} X$. Now choose $X$ equal to the outer normal $\frac{x}{|x|}$ near the circle, and smaller near the center. Then $\int_D \operatorname{div} X = 2\pi r$. A limit can lose length, as here it loses $8r - 2\pi r$. It can never gain length.

*Which definition works for every set?* A good definition should ignore a set of area $0$, since a picture does. It should agree with the length for a set with a smooth boundary. And it should have the property that we found: the perimeter of a limit is at most the limit of the perimeters. The Hausdorff measure of the topological boundary fails the first test. Add to $D$ the points of a large square with rational coordinates. The area does not change, but the boundary now contains the whole square outside $D$.

The inequality @eq:fper-field-bound shows the way. The left side has a meaning for every measurable set. We take its supremum over all fields $X$ as the *definition* of the perimeter. The rest of the chapter finds what such a set looks like. A set of finite perimeter can have a topological boundary of positive area. But it has a smaller boundary with a normal at each point, and the area of this one is the perimeter. Up to a null set it is made of pieces of surfaces of class $C^1$.

::: check chk:fper-opening
1. What is the limit of the length for a square with sides parallel to the pixels, and for the same square turned by $45°$?
2. The sets $E_h$ of a disc satisfy $\mathcal{H}^1(\partial E_h) \to 8r$. Why does this not contradict @eq:fper-field-bound?
3. Where does the argument with $X$ use that $X$ is bounded by $1$, and where that it is the same for all $h$?
:::
