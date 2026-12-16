---
title: "The directrices of the ellipse and the hyperbola"
---

@thm:fdx-eccentricity started from a focus and a directrix and found an ellipse or a hyperbola. This section goes the other way. It starts from the ellipses and hyperbolas of Chapter 4, in their standard positions, and finds their eccentricities and directrices. By symmetry each of them has two foci, so each has two directrices.

## The ellipse

Take the ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ with $a > b > 0$, its foci $F_1 = (-c, 0)$ and $F_2 = (c, 0)$, and $c^2 = a^2 - b^2$. Let $e = \frac{c}{a}$. Since $0 < c < a$, the number $e$ is between 0 and 1.

::: theorem thm:fdx-ellipse-directrix (Directrices of an ellipse)
The ellipse $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ is the set of points $P$ with $PF_2 = e \cdot d(P, \ell_2)$, where $\ell_2$ is the line $x = \frac{a}{e}$. In the same way it is the set of points with $PF_1 = e \cdot d(P, \ell_1)$, where $\ell_1$ is the line $x = -\frac{a}{e}$. So its eccentricity is $e = \frac{c}{a}$ and its directrices are the lines $x = \pm\frac{a}{e} = \pm\frac{a^2}{c}$.
:::

::: proof
The condition $PF_2 = e\left|x - \frac{a}{e}\right| = |ex - a|$ is equivalent to its square, $(x - c)^2 + y^2 = (ex - a)^2$. Expand both sides, using $ea = c$ and $e^2 = \frac{c^2}{a^2}$:
$$ x^2 - 2cx + c^2 + y^2 = \frac{c^2}{a^2}x^2 - 2cx + a^2. $$
The terms $-2cx$ cancel. Collect: $x^2\left(1 - \frac{c^2}{a^2}\right) + y^2 = a^2 - c^2$, that is, $\frac{b^2}{a^2}x^2 + y^2 = b^2$. Divide by $b^2$ to get $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$. Each step can be reversed. The left focus and directrix follow by the reflection $x \mapsto -x$, which maps the ellipse to itself.
:::

The proof matches @thm:con-ellipse-equation, which gave $PF_2 = a - \frac{c}{a}x = a - ex$ for every point of the ellipse. Written as $PF_2 = e\left(\frac{a}{e} - x\right)$, it says that the focal distance is $e$ times the distance to the line $x = \frac{a}{e}$. Since $e < 1$, the directrix $x = \frac{a}{e}$ is beyond the vertex $(a, 0)$: the directrices of an ellipse lie outside it.

::: example ex:fdx-ellipse-numbers (The ellipse $\frac{x^2}{25} + \frac{y^2}{9} = 1$)
Here $a = 5$, $b = 3$ and $c = 4$, so $e = \frac{4}{5}$ and the directrices are $x = \pm\frac{25}{4}$. Take the point $P = \left(3, \frac{12}{5}\right)$ of the ellipse, shown in @fig:fdx-ellipse-dir. Its distance to $F_2 = (4, 0)$ is $\sqrt{1 + 5.76} = 2.6$. Its distance to the right directrix is $PQ = 6.25 - 3 = 3.25$, and indeed $0.8 \times 3.25 = 2.6$.
:::

::: figure fig:fdx-ellipse-dir {fig=s24-fdx-ellipse-dir width=0.75}
The ellipse $\frac{x^2}{25} + \frac{y^2}{9} = 1$ with $e = 0.8$ and its directrices $x = \pm 6.25$. For the point $P$, the distance $PF_2 = 2.6$ is $0.8$ times the distance $PQ = 3.25$ to the right directrix.
:::

## The hyperbola

Take the hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ with the foci $(\pm c, 0)$ and $c^2 = a^2 + b^2$. Let $e = \frac{c}{a}$; now $c > a$, so $e > 1$.

::: proposition prop:fdx-hyperbola-directrix (Directrices of a hyperbola)
The hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ is the set of points $P$ with $PF_2 = e \cdot d(P, \ell_2)$, where $\ell_2$ is the line $x = \frac{a}{e}$, and also the set of points with $PF_1 = e \cdot d(P, \ell_1)$, where $\ell_1$ is the line $x = -\frac{a}{e}$. Its eccentricity is $e = \frac{c}{a} > 1$.
:::

::: proof
The algebra is the same as for the ellipse. Square $PF_2 = |ex - a|$ and expand, with $ea = c$:
$$ x^2 - 2cx + c^2 + y^2 = \frac{c^2}{a^2}x^2 - 2cx + a^2. $$
Collect: $x^2\left(1 - \frac{c^2}{a^2}\right) + y^2 = a^2 - c^2$. Now $a^2 - c^2 = -b^2$, so this is $-\frac{b^2}{a^2}x^2 + y^2 = -b^2$. Divide by $-b^2$ to get $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. The left focus and directrix follow by symmetry.
:::

This matches the formula $PF_2 = \left|\frac{c}{a}x - a\right|$ of @thm:con-hyperbola-equation. Since $e > 1$, the directrix $x = \frac{a}{e}$ lies between the centre and the vertex $(a, 0)$: the directrices of a hyperbola lie between its branches.

::: example ex:fdx-hyperbola-numbers (The hyperbola $\frac{x^2}{16} - \frac{y^2}{9} = 1$)
Here $a = 4$, $b = 3$ and $c = 5$, so $e = \frac{5}{4}$ and the directrices are $x = \pm\frac{16}{5} = \pm 3.2$. The point $P = \left(5, \frac{9}{4}\right)$ is on the hyperbola, since $\frac{25}{16} - \frac{81}{144} = \frac{25}{16} - \frac{9}{16} = 1$. It is straight above $F_2 = (5, 0)$, so $PF_2 = 2.25$. Its distance to the right directrix is $PQ = 5 - 3.2 = 1.8$, and $1.25 \times 1.8 = 2.25$. @fig:fdx-hyperbola-dir shows it.
:::

::: figure fig:fdx-hyperbola-dir {fig=s24-fdx-hyperbola-dir width=0.75}
The hyperbola $\frac{x^2}{16} - \frac{y^2}{9} = 1$ with $e = 1.25$ and its directrices $x = \pm 3.2$, between the branches. For the point $P$, the distance $PF_2 = 2.25$ is $1.25$ times the distance $PQ = 1.8$.
:::

::: pitfall pit:fdx-ae (Foci at $\pm ae$, directrices at $\pm\frac{a}{e}$)
The foci of both curves are at $x = \pm c = \pm ae$, and the directrices at $x = \pm\frac{a}{e}$. The two are easy to swap. One way to remember: the product of their distances from the centre is $ae \cdot \frac{a}{e} = a^2$, so the vertex $(a, 0)$ lies between the right focus and the right directrix, for both curves.
:::

## Reading the shape from $e$

The eccentricity fixes the ratio $\frac{b}{a}$, which is the shape. For an ellipse, $b^2 = a^2 - c^2 = a^2(1 - e^2)$, and for a hyperbola, $b^2 = c^2 - a^2 = a^2(e^2 - 1)$, so
$$ \frac{b}{a} = \sqrt{1 - e^2} \quad\text{(ellipse)}, \qquad \frac{b}{a} = \sqrt{e^2 - 1} \quad\text{(hyperbola)}. $$
So the ratio $\frac{b}{a}$ fixes $e$ and $e$ fixes $\frac{b}{a}$. This proves the converse of @prop:fdx-same-shape: similar ellipses have the same ratio $\frac{b}{a}$, so the same $e$. The table shows how an ellipse flattens as $e$ grows.

| $e$ | 0 | 0.3 | 0.6 | 0.8 | 0.95 | 0.99 |
|---|---|---|---|---|---|---|
| $\frac{b}{a}$ | 1 | 0.954 | 0.8 | 0.6 | 0.312 | 0.141 |

An ellipse with $e = 0.3$ is hard to tell from a circle, since it is less than 5% narrower than it is long. The flattening becomes visible only for $e$ above about 0.6. For a hyperbola, $e = \sqrt{2}$ gives $b = a$, with the asymptotes $y = \pm x$ at right angles: this is the shape of $xy = 1$ from Chapter 4.

::: example ex:fdx-from-directrix (An ellipse from a focus and a directrix)
Find the conic with the focus $(2, 0)$, the directrix $x = 8$ and $e = \frac{1}{2}$. The condition is $(x - 2)^2 + y^2 = \frac{1}{4}(x - 8)^2$. Multiply by 4 and expand: $4x^2 - 16x + 16 + 4y^2 = x^2 - 16x + 64$. The terms in $x$ cancel, and $3x^2 + 4y^2 = 48$, or $\frac{x^2}{16} + \frac{y^2}{12} = 1$. Check: $a = 4$, $c = \sqrt{16 - 12} = 2$, $e = \frac{2}{4}$, and $\frac{a}{e} = 8$.
:::

::: check chk:fdx-ellipse-hyperbola
1. Find the eccentricity and the directrices of $\frac{x^2}{100} + \frac{y^2}{36} = 1$.
2. Find the eccentricity and the directrices of $\frac{x^2}{9} - \frac{y^2}{16} = 1$.
3. An ellipse has $a = 10$ and $e = 0.6$. Find $b$, the foci and the directrices.
4. Can a directrix of an ellipse cross the ellipse? Can a directrix of a hyperbola cross the hyperbola?
:::
