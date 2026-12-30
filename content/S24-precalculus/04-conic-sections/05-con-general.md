---
title: "Which conic is it?"
---

The equations of this chapter, written out with no fractions, all have the form
$$ Ax^2 + Cy^2 + Dx + Ey + F = 0 $$
with numbers $A$, $C$, $D$, $E$ and $F$, and $A$ and $C$ not both 0. A circle, an ellipse or a hyperbola with its centre at $(h, k)$, or a parabola with its vertex there, gives such an equation once the squares are multiplied out. This section goes the other way: given the equation, it finds the curve.

## Completing the squares

The method is the one of S15, used twice. Group the terms in $x$ and the terms in $y$, and [[completing-the-square|complete the square]] in each.

::: example ex:con-general-ellipse (An ellipse in disguise)
Find the curve $4x^2 + 9y^2 - 16x + 18y - 11 = 0$. Group and take out the leading numbers:
$$ 4\left(x^2 - 4x\right) + 9\left(y^2 + 2y\right) = 11. $$
Complete the squares inside the brackets: $x^2 - 4x = (x - 2)^2 - 4$ and $y^2 + 2y = (y + 1)^2 - 1$. Then
$$ 4(x - 2)^2 - 16 + 9(y + 1)^2 - 9 = 11, \quad\text{so}\quad 4(x - 2)^2 + 9(y + 1)^2 = 36. $$
Divide by 36: $\frac{(x - 2)^2}{9} + \frac{(y + 1)^2}{4} = 1$. This is an ellipse as in @ex:con-ellipse-read, but with the semi-axes 3 and 2, and shifted so that its centre is $(2, -1)$. Its vertices are $(2 \pm 3, -1)$, that is, $(-1, -1)$ and $(5, -1)$, and with $c = \sqrt{9 - 4} = \sqrt{5}$ its foci are $\left(2 \pm \sqrt{5}, -1\right)$.
:::

::: example ex:con-general-hyperbola (A hyperbola in disguise)
Find the curve $x^2 - 4y^2 - 2x - 8y - 7 = 0$. Group: $\left(x^2 - 2x\right) - 4\left(y^2 + 2y\right) = 7$. Complete the squares:
$$ (x - 1)^2 - 1 - 4(y + 1)^2 + 4 = 7, \quad\text{so}\quad (x - 1)^2 - 4(y + 1)^2 = 4. $$
Divide by 4: $\frac{(x - 1)^2}{4} - (y + 1)^2 = 1$. This is a hyperbola with the centre $(1, -1)$, $a = 2$ and $b = 1$. It opens left and right, with the vertices $(-1, -1)$ and $(3, -1)$. Since $c = \sqrt{5}$, the foci are $\left(1 \pm \sqrt{5}, -1\right)$. The asymptotes are the shifted lines $y + 1 = \pm\frac{1}{2}(x - 1)$.
:::

@fig:con-general shows both curves. With one square only, the result is a parabola.

::: figure fig:con-general {fig=s24-con-general width=0.9}
(a) The ellipse $4x^2 + 9y^2 - 16x + 18y - 11 = 0$ of @ex:con-general-ellipse, with the centre $(2, -1)$. (b) The hyperbola $x^2 - 4y^2 - 2x - 8y - 7 = 0$ of @ex:con-general-hyperbola, with the centre $(1, -1)$, the vertices and the asymptotes.
:::

::: example ex:con-general-parabola (A parabola in disguise)
Find the curve $y^2 - 4y - 8x + 28 = 0$. There is no $x^2$, so complete the square in $y$ only: $(y - 2)^2 - 4 = 8x - 28$, that is, $(y - 2)^2 = 8(x - 3)$. This is the parabola $y^2 = 8x$ shifted by 3 to the right and 2 up. Its vertex is $(3, 2)$, it opens to the right, and its axis is the line $y = 2$. By @ex:con-parabola-family with $4f = 8$, its focus is $(3 + 2, 2) = (5, 2)$.
:::

## The sign test

In the three examples, the kind of curve could be read off before any work: from the signs of $A$ and $C$.

::: proposition prop:con-sign-test (The sign test)
Let $A$ and $C$ not both be 0. The curve $Ax^2 + Cy^2 + Dx + Ey + F = 0$ is

1. an ellipse, a circle, a single point or no point at all, if $AC > 0$;
2. a hyperbola or two crossing lines, if $AC < 0$;
3. a parabola, a pair of parallel lines, one line or no point at all, if $AC = 0$.
:::

::: proof
If $A \ne 0$ and $C \ne 0$, complete both squares:
$$ A(x - h)^2 + C(y - k)^2 = G, \qquad h = -\frac{D}{2A},\quad k = -\frac{E}{2C}, $$
with some number $G$. If $AC > 0$, multiply by $-1$ if needed so that $A$ and $C$ are positive. For $G > 0$ dividing by $G$ gives an ellipse, which is a circle when $A = C$. For $G = 0$ the only point is $(h, k)$, and for $G < 0$ there is none. If $AC < 0$, say $A > 0 > C$, the equation is $A(x - h)^2 - |C|(y - k)^2 = G$. For $G \ne 0$ dividing by $G$ gives a hyperbola, opening left and right if $G > 0$ and up and down if $G < 0$. For $G = 0$ it factors into two lines through $(h, k)$:
$$ \left(\sqrt{A}(x - h) - \sqrt{|C|}(y - k)\right)\left(\sqrt{A}(x - h) + \sqrt{|C|}(y - k)\right) = 0. $$
If $AC = 0$, say $C = 0$ and $A \ne 0$, complete the square in $x$: $A(x - h)^2 + Ey + G = 0$. If $E \ne 0$, this is $y = -\frac{A}{E}(x - h)^2 - \frac{G}{E}$, a parabola. If $E = 0$, then $(x - h)^2 = -\frac{G}{A}$, which gives two parallel lines $x = h \pm \sqrt{-G/A}$, one line, or nothing, by the sign of $-\frac{G}{A}$. The case $A = 0$ is the same with $x$ and $y$ swapped.
:::

The cases with points, lines and no points are the degenerate conics. The first two kinds of lines are the cuts through the vertex of @prop:con-degenerate. The parallel lines are the cut of a cylinder, which is a cone with its vertex sent off to infinity.

::: example ex:con-degenerate (Three degenerate equations)
(a) $x^2 - y^2 = 0$ has $AC < 0$, and it factors as $(x - y)(x + y) = 0$: the two lines $y = x$ and $y = -x$. (b) $x^2 + 2y^2 + 1 = 0$ has $AC > 0$, but the left side is at least 1, so no point satisfies it. (c) $x^2 + y^2 - 2x + 1 = 0$ is $(x - 1)^2 + y^2 = 0$, the single point $(1, 0)$: a circle of radius 0.
:::

::: pitfall pit:con-constant (Keep track of the constant)
When you complete the square inside a bracket with a factor in front, the number you add is multiplied by that factor. In @ex:con-general-ellipse, $9\left(y^2 + 2y\right)$ is $9(y + 1)^2 - 9$, not $9(y + 1)^2 - 1$. A slip here changes $G$, and a wrong sign of $G$ turns an ellipse into nothing at all, or a hyperbola into one that opens the other way.
:::

## The term $xy$

The general equation of the second degree has one more term, $Bxy$. The curve $xy = 1$ of @ex:con-xy shows what it does: it turns the conic, so that its axes are no longer parallel to the coordinate axes. A rotation of the axes by a suitable angle removes the term $Bxy$, and then the sign test applies. We do not prove the rule for the general case here, but it is short to state. The curve $Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0$ is an ellipse (or degenerate) when $B^2 - 4AC < 0$, a hyperbola (or degenerate) when $B^2 - 4AC > 0$, and a parabola (or degenerate) when $B^2 - 4AC = 0$. For $xy = 1$ we have $B = 1$ and $A = C = 0$, so $B^2 - 4AC = 1 > 0$: a hyperbola, as we found. For $B = 0$ the rule is the sign test, since $-4AC$ has the sign opposite to $AC$.

::: check chk:con-general
1. Find the centre and the semi-axes of $x^2 + 4y^2 + 6x - 8y + 9 = 0$.
2. Find the centre, the vertices and the asymptotes of $4x^2 - y^2 - 8x - 4y - 4 = 0$.
3. Find the vertex and the axis of $x^2 + 6x - 4y + 1 = 0$.
4. Without completing squares, say which kind of curve $3x^2 - 5y^2 + x - y + 7 = 0$ can be.
:::
