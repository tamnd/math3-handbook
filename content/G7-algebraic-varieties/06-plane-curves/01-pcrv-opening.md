---
title: Crossings and corners
---

## Looking closer

Take the curve $y^2 = x^3 + x^2$ and look at the origin through a stronger and stronger magnifying glass. A point $(x, y)$ of the picture is the point $(tx, ty)$ of the curve, where $t$ is small. So the picture shows the curve
$$ (ty)^2 = (tx)^3 + (tx)^2 , \qquad \text{that is} \qquad y^2 = x^2 + t x^3 . $$
For $t \to 0$ the term $tx^3$ goes away. What remains is $y^2 = x^2$, two lines that cross. Over $\mathbb{R}$ we see how the curve approaches these lines (@fig:pcrv-lowest).

::: figure fig:pcrv-lowest {fig=g7-pcrv-lowest width=0.95}
The curve $y^2 = x^3 + x^2$ near the origin, enlarged by the factors $1$, $4$ and $16$. The dashed lines are the zeros of the lowest part $y^2 - x^2$. The last picture shows almost only these lines.
:::

This needs no limit: we sorted the terms by degree and kept the lowest ones. That is possible over every field, and so we shall define tangent lines at singular points. Here are the lowest parts for the six curves of the opening figure.

| Curve | Lowest part at the origin | Zeros of the lowest part |
| --- | --- | --- |
| $y^2 = x^3 + x^2$ | $y^2 - x^2$ | the lines $y = x$ and $y = -x$ |
| $y^2 = x^3 - x^2$ | $y^2 + x^2$ | the lines $y = ix$ and $y = -ix$, where $i^2 = -1$ |
| $y^2 = x^3$ | $y^2$ | the line $y = 0$, twice |
| $y^2 - y^3 = x^4$ | $y^2$ | the line $y = 0$, twice |
| $(x^2 + y^2)^2 + 3x^2y = y^3$ | $3x^2y - y^3$ | the lines $y = 0$ and $y = \pm\sqrt{3}\,x$ |
| $y^3 = x^4$ | $y^3$ | the line $y = 0$, three times |

## What a real picture hides

A real picture can mislead us in three ways.

- *Missing branches.* The isolated real point of the second curve is a crossing over $\mathbb{C}$, but its two tangent lines are not real.
- *Missing corners.* The real points of $y^3 = x^4$ form the graph of $y = x^{4/3}$, which has a derivative at $0$. But the lowest part has degree $3$.
- *Missing points.* A real picture shows an affine part of the curve, and points at infinity can be singular as well.

So we work with equations over an algebraically closed field. The pictures in this chapter are real, and we say what they leave out.

## Two questions

1. Does the lowest part depend on the coordinates? A curve in $\mathbb{P}^2$ has no preferred affine part. This is the topic of @sec:pcrv-multiplicity.
2. When do two singular points look the same? The third and the fourth curve have the same lowest part $y^2$. In @sec:pcrv-double we find out which of the next terms matter.

::: example ex:pcrv-hidden (The next terms)
Let $\operatorname{char} k \ne 2$ and $f = y^2 - 2x^2y + x^4 + y^3$. The lowest part is $y^2$. The next terms on the $x$-axis seem to be $x^4$, as for $y^2 + x^4$, where two branches touch: $y^2 + x^4 = (y - ix^2)(y + ix^2)$ with $i^2 = -1$. But $f = (y - x^2)^2 + y^3$. With $u = y - x^2$ we get $f = u^2 + (x^2 + u)^3 = u^2 + x^6 + \cdots$. So the two branches are close to $u = \pm ix^3$. Both follow the parabola $y = x^2$, and they touch each other more closely than those of $y^2 + x^4 = 0$.
:::

So before we read off a term, we must choose the right coordinates, here $x$ and $u$. In general $u$ is $y$ minus a power series in $x$, and Hensel's lemma will find it.

::: check chk:pcrv-opening
1. Find the lowest part of $x^3 + y^3 - 3xy$ at the origin, and at the point $(1, 1)$ the lowest part of $x^2 + y^2 - 2$. Let $k = \mathbb{C}$.
2. Enlarge the curve $y = x^2 + x^3$ at the origin by the factor $1/t$, as above. Which line do you see for small $t$?
3. Why does the real picture of $x^2 + y^2 = 0$ hide a crossing?
:::
