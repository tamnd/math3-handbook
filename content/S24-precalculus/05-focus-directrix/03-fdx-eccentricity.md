---
title: "One definition for all three curves"
---

The parabola is the set of points as far from a focus as from a directrix. What if the two distances are not equal but in a fixed ratio? A point twice as far from the focus as from the line, or half as far, traces another curve. This section shows that the curves we get are the ellipses and the hyperbolas of Chapter 4, so one definition covers all three conics.

## The ratio $e$

::: definition def:fdx-conic (Conic by focus and directrix)
Let $F$ be a point, $\ell$ a line that does not pass through $F$, and $e > 0$ a number. The conic with the focus $F$, the directrix $\ell$ and the **eccentricity** $e$ is the set of points $P$ with
$$ PF = e \cdot d(P, \ell). $$
:::

For $e = 1$ this is the parabola of @def:fdx-parabola. For $e = \frac{1}{2}$, each point is half as far from $F$ as from $\ell$, so the curve stays near $F$. For $e = 2$, each point is twice as far from $F$ as from $\ell$, and the curve can come close to $\ell$ while it is still far from $F$. @fig:fdx-family shows four curves with the same focus and directrix.

::: figure fig:fdx-family {fig=s24-fdx-family width=0.6}
The conics with the focus $F = (0, 0)$, the directrix $\ell$ given by $x = -1$, and the eccentricities $0.5$, $0.8$, $1$ and $1.5$. The first two are ellipses, the third is a parabola, and the last is the near branch of a hyperbola.
:::

::: theorem thm:fdx-eccentricity (The three kinds of conic)
The conic with the eccentricity $e$ is an ellipse if $e < 1$, a parabola if $e = 1$ and a hyperbola if $e > 1$. For $e \neq 1$, the point $F$ is one of its foci, and $e = \frac{c}{a}$, where $a$ is half the distance between the vertices and $c$ is the distance from the centre to a focus.
:::

::: proof
Turn and shift the plane so that $F = (0, 0)$ and $\ell$ is the line $x = -p$ with $p > 0$; this does not change distances. For $P = (x, y)$, $PF = \sqrt{x^2 + y^2}$ and $d(P, \ell) = |x + p|$, and as both sides are at least 0 the condition is equivalent to its square:
$$ x^2 + y^2 = e^2(x + p)^2, \qquad\text{or}\qquad (1 - e^2)x^2 - 2e^2px + y^2 = e^2p^2. $$
If $e = 1$, this is $y^2 = 2px + p^2$, a parabola. Let $e \neq 1$ and $x_0 = \frac{e^2p}{1 - e^2}$. [[completing-the-square|Completing the square]] in $x$ gives
$$ (1 - e^2)(x - x_0)^2 + y^2 = e^2p^2 + \frac{e^4p^2}{1 - e^2} = \frac{e^2p^2}{1 - e^2}. $$
If $e < 1$, both coefficients on the left and the right side are positive. Divide by the right side:
$$ \frac{(x - x_0)^2}{a^2} + \frac{y^2}{b^2} = 1, \qquad a = \frac{ep}{1 - e^2}, \quad b = \frac{ep}{\sqrt{1 - e^2}}. $$
This is an ellipse with the centre $(x_0, 0)$. Since $a^2 - b^2 = \frac{e^2p^2}{(1 - e^2)^2}\left(1 - (1 - e^2)\right) = \frac{e^4p^2}{(1 - e^2)^2}$, its foci are at the distance $c = \frac{e^2p}{1 - e^2} = x_0$ from the centre. So the left focus is $(x_0 - c, 0) = (0, 0) = F$, and $\frac{c}{a} = e$.

If $e > 1$, then $1 - e^2 < 0$, and $x_0 = -\frac{e^2p}{e^2 - 1}$ is negative. Multiply by $-1$ and divide:
$$ \frac{(x - x_0)^2}{a^2} - \frac{y^2}{b^2} = 1, \qquad a = \frac{ep}{e^2 - 1}, \quad b = \frac{ep}{\sqrt{e^2 - 1}}. $$
This is a hyperbola with the centre $(x_0, 0)$. Here $a^2 + b^2 = \frac{e^2p^2}{(e^2 - 1)^2}\left(1 + (e^2 - 1)\right)$, so $c = \frac{e^2p}{e^2 - 1} = -x_0$. The right focus is $(x_0 + c, 0) = F$, and again $\frac{c}{a} = e$.
:::

The curves of Chapter 4 were defined by two foci, and the equations in the proof are exactly the standard forms of @thm:con-ellipse-equation and @thm:con-hyperbola-equation, moved so that the centre is $(x_0, 0)$. So the focus-directrix conics are the same curves. The proof also explains the name of the number $e$. For an ellipse, $e = \frac{c}{a}$ measures how far the foci are off centre: a circle has its foci at the centre, $c = 0$, and $e$ near 0 means an ellipse that is nearly round.

::: example ex:fdx-half (An ellipse from $e = \frac{1}{2}$)
Take $F = (0, 0)$, the directrix $x = -3$ and $e = \frac{1}{2}$. The condition is $x^2 + y^2 = \frac{1}{4}(x + 3)^2$. Multiply by 4: $4x^2 + 4y^2 = x^2 + 6x + 9$, so $3x^2 - 6x + 4y^2 = 9$. Complete the square: $3(x - 1)^2 + 4y^2 = 12$, or
$$ \frac{(x - 1)^2}{4} + \frac{y^2}{3} = 1. $$
So $a = 2$, $b = \sqrt{3}$ and $c = \sqrt{4 - 3} = 1$. The centre is $(1, 0)$, the foci are $(0, 0)$ and $(2, 0)$, and $\frac{c}{a} = \frac{1}{2} = e$, as @thm:fdx-eccentricity says.
:::

::: pitfall pit:fdx-ratio (A ratio, not a difference)
The eccentricity compares the two distances by division: $PF = e \cdot d(P, \ell)$, so $e = \frac{PF}{d(P, \ell)}$ for every point of the curve. If the difference $PF - d(P, \ell)$ is fixed and not 0, the ratio changes from point to point, and the curve has no such $e$ for this $F$ and this $\ell$. For example, $F = (0, 0)$, the directrix $x = -1$ and the difference $\frac{1}{2}$ give the curve $y^2 = 3x + \frac{9}{4}$. It is a parabola with the focus $F$, but its directrix is the line $x = -\frac{3}{2}$.
:::

## The eccentricity decides the shape

Chapter 4 showed that all parabolas are similar, @prop:con-parabolas-similar, while ellipses come in many shapes. The eccentricity explains both facts.

::: proposition prop:fdx-same-shape (Same eccentricity, same shape)
Two conics with the same eccentricity are similar figures.
:::

::: proof
Move each conic so that its focus is $(0, 0)$ and its directrix is $x = -p$, with its own $p > 0$. It is then the curve $x^2 + y^2 = e^2(x + p)^2$. The enlargement $(x, y) \mapsto (kx, ky)$ with $k > 0$ takes it to $X^2 + Y^2 = e^2(X + kp)^2$, since every term gains the factor $k^2$. So the conic with $e$ and $p$ is an enlargement of the conic with $e$ and $1$, by the factor $p$. Two conics with the same $e$ are both enlargements of the same curve.
:::

All parabolas have $e = 1$, so they are all similar; this is @prop:con-parabolas-similar again. @sec:fdx-ellipse-hyperbola shows the converse: the eccentricity can be read from the shape, as the ratio $\frac{b}{a}$.

## A look ahead: one equation in polar form

The proof also gives the conic in terms of the distance $r = PF$ and the angle $\theta$ from the positive $x$-axis to $FP$. Then $x = r\cos\theta$, and the condition $r = e(x + p)$ becomes $r = e(r\cos\theta + p)$. Solve for $r$:
$$ r = \frac{ep}{1 - e\cos\theta}. $$
One equation gives the ellipse, the parabola and the hyperbola, according to $e$. For $e < 1$ the bottom is never 0 and $r$ stays bounded; for $e \geq 1$ the bottom reaches 0 and the curve runs off to infinity. This is how @fig:fdx-family was drawn, and Chapter 7 returns to it with polar coordinates.

::: check chk:fdx-eccentricity
1. Find the conic with the focus $(0, 0)$, the directrix $x = -1$ and $e = 1$, and name it.
2. Find the conic with the focus $(0, 0)$, the directrix $x = -4$ and $e = \frac{1}{2}$, its centre, and its other focus.
3. A conic has $PF = 3\,d(P, \ell)$ for all its points. Which kind is it?
4. Two ellipses have the eccentricity 0.6, and the distance from focus to directrix is 2 for one and 5 for the other. How are they related?
:::
