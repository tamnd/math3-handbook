---
title: "The hyperbola"
---

Two microphones stand 2 kilometres apart. A firework bursts somewhere, and its bang reaches the first microphone 3 seconds before the second. Sound travels about 340 metres a second, so the firework is 1020 metres closer to the first microphone than to the second. That does not fix the point, but it fixes a curve: the points whose distances to the two microphones differ by 1020 metres. The ellipse came from a sum of two distances. This curve comes from a difference.

## The definition

::: definition def:con-hyperbola (Hyperbola)
Let $F_1$ and $F_2$ be two points of the plane at the distance $2c$ apart, and let $0 < a < c$. The **hyperbola** with the foci $F_1$ and $F_2$ and the constant $2a$ is the set of points $P$ with
$$ |PF_1 - PF_2| = 2a. $$
:::

Here the condition is $a < c$, the other way round from the ellipse. The triangle inequality gives $|PF_1 - PF_2| \le F_1F_2 = 2c$, so there are no points with a difference larger than $2c$. The points with $PF_1 - PF_2 = 2a$ form one branch, nearer to $F_2$. The points with $PF_2 - PF_1 = 2a$ form the other branch, nearer to $F_1$.

::: theorem thm:con-hyperbola-equation (The equation of a hyperbola)
Let $0 < a < c$ and $b = \sqrt{c^2 - a^2}$. The hyperbola with the foci $(\pm c, 0)$ and the constant $2a$ is the curve
$$ \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1. $$
For a point $(x, y)$ of it, the distances to the foci are $PF_1 = \left|\frac{c}{a}x + a\right|$ and $PF_2 = \left|\frac{c}{a}x - a\right|$.
:::

::: proof
As for the ellipse, $r_1 = PF_1$ and $r_2 = PF_2$ satisfy $r_1^2 - r_2^2 = 4cx$. Let $P$ be on the branch with $r_1 - r_2 = 2a$. Then $r_1 + r_2 = \frac{4cx}{2a} = \frac{2c}{a}x$, so $r_1 = \frac{c}{a}x + a$ and $r_2 = \frac{c}{a}x - a$. Squaring the first,
$$ (x + c)^2 + y^2 = \frac{c^2}{a^2}x^2 + 2cx + a^2, $$
and after the terms $2cx$ cancel, $x^2\left(\frac{c^2}{a^2} - 1\right) - y^2 = c^2 - a^2$. This is $\frac{b^2}{a^2}x^2 - y^2 = b^2$, and dividing by $b^2$ gives the equation. The other branch, with $r_2 - r_1 = 2a$, gives the same equation by the same steps.

Conversely, let $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. Then $y^2 = \frac{b^2}{a^2}x^2 - b^2$, and with $b^2 = c^2 - a^2$,
$$ r_1^2 = x^2 + 2cx + c^2 + \frac{c^2 - a^2}{a^2}x^2 - c^2 + a^2 = \frac{c^2}{a^2}x^2 + 2cx + a^2 = \left(\frac{c}{a}x + a\right)^2. $$
So $r_1 = \left|\frac{c}{a}x + a\right|$, and in the same way $r_2 = \left|\frac{c}{a}x - a\right|$. The equation forces $x^2 \ge a^2$. If $x \ge a$, then $\frac{c}{a}x \ge c > a$, both expressions are positive, and $r_1 - r_2 = 2a$. If $x \le -a$, both are negative, $r_1 = -\frac{c}{a}x - a$ and $r_2 = -\frac{c}{a}x + a$, and $r_2 - r_1 = 2a$.
:::

The hyperbola has the same symmetries as the ellipse: in both axes and in the centre $(0, 0)$. It meets the $x$-axis at the vertices $(\pm a, 0)$, but it never meets the $y$-axis, since $x = 0$ would need $y^2 = -b^2$. The segment between the vertices is the transverse axis, of length $2a$. For the hyperbola the three numbers are tied by $c^2 = a^2 + b^2$, so now $c$ is the largest.

## The asymptotes

@fig:con-hyperbola suggests that far from the centre the branches run close to two lines, the diagonals of the box with the corners $(\pm a, \pm b)$. These are the lines $y = \pm\frac{b}{a}x$.

::: figure fig:con-hyperbola {fig=s24-con-hyperbola width=0.85}
The hyperbola $\frac{x^2}{4} - \frac{y^2}{9/4} = 1$, with $a = 2$, $b = \frac{3}{2}$ and the foci $(\pm\frac{5}{2}, 0)$. The asymptotes $y = \pm\frac{3}{4}x$ are the diagonals of the dashed box with the corners $(\pm a, \pm b)$. For the point $P$, $PF_1 - PF_2 = 4$.
:::

::: proposition prop:con-asymptotes (The asymptotes of a hyperbola)
The hyperbola $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ has the asymptotes $y = \frac{b}{a}x$ and $y = -\frac{b}{a}x$. More precisely, for the point $\left(x, \frac{b}{a}\sqrt{x^2 - a^2}\right)$ of the upper right part, with $x \ge a$,
$$ 0 < \frac{b}{a}x - \frac{b}{a}\sqrt{x^2 - a^2} \le \frac{ab}{x}. $$
:::

::: proof
Multiply and divide by $x + \sqrt{x^2 - a^2}$, which is positive:
$$ x - \sqrt{x^2 - a^2} = \frac{x^2 - (x^2 - a^2)}{x + \sqrt{x^2 - a^2}} = \frac{a^2}{x + \sqrt{x^2 - a^2}}. $$
The fraction is positive, and its bottom is at least $x$, so it is at most $\frac{a^2}{x}$. Multiply by $\frac{b}{a}$. The other three parts of the curve follow by symmetry.
:::

As $x$ grows, $\frac{ab}{x}$ shrinks toward 0, and the curve comes as close to the line as we like without touching it. This is the [[slant-asymptote|slant asymptote]] of S17, with a curve that is not the graph of a single function. A good sketch of a hyperbola starts with the box and its diagonals. Then the branches go through the vertices and hug the diagonals.

::: example ex:con-hyperbola-read (Reading a hyperbola)
Sketch $9x^2 - 16y^2 = 144$. Divide by 144: $\frac{x^2}{16} - \frac{y^2}{9} = 1$. So $a = 4$, $b = 3$, and $c^2 = 16 + 9 = 25$. The vertices are $(\pm 4, 0)$, the foci $(\pm 5, 0)$, and the asymptotes $y = \pm\frac{3}{4}x$. The box has the corners $(\pm 4, \pm 3)$. At $x = 8$ the curve has $y = \frac{3}{4}\sqrt{48} \approx 5.20$, while the asymptote has $y = 6$: the gap is $0.80$, below the bound $\frac{ab}{x} = 1.5$.
:::

::: pitfall pit:con-hyperbola-axis (Which way does it open?)
The hyperbola opens along the axis of the positive square. So $\frac{y^2}{9} - \frac{x^2}{16} = 1$ opens up and down, with the vertices $(0, \pm 3)$ and the foci $(0, \pm 5)$, even though 16 is the larger number. For the ellipse the larger denominator decides the direction. For the hyperbola the sign decides it.
:::

::: example ex:con-microphones (Locating a sound)
Back to the microphones of the opening. Put them at $(-1, 0)$ and $(1, 0)$, in kilometres, so $c = 1$. The firework is $1.02$ km closer to the first microphone, so it lies on the branch near $(-1, 0)$ with $2a = 1.02$, that is, $a = 0.51$. Then $b^2 = 1 - 0.2601 = 0.7399$, and the firework lies on
$$ \frac{x^2}{0.2601} - \frac{y^2}{0.7399} = 1, \qquad x < 0. $$
A third microphone gives a second hyperbola, and the firework is where the two curves cross. Ships used this idea to find their position from radio signals in the twentieth century.
:::

## The curve $y = \frac{1}{x}$

S17 called the graph of $y = \frac{1}{x}$ a hyperbola. It has the coordinate axes as asymptotes, and it is not of the form $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. It is a hyperbola all the same, turned by $45^\circ$, as @fig:con-xy shows.

::: figure fig:con-xy {fig=s24-con-xy width=0.5}
The curve $xy = 1$ is a hyperbola with the vertices $(1, 1)$ and $(-1, -1)$ on the line $y = x$, the foci $\left(\pm\sqrt{2}, \pm\sqrt{2}\right)$, and the coordinate axes as asymptotes.
:::

::: example ex:con-xy (The hyperbola $xy = 1$)
Measure the position of a point along the line $y = x$ and across it, with the new coordinates $u = \frac{x + y}{\sqrt{2}}$ and $v = \frac{y - x}{\sqrt{2}}$. These are the coordinates in axes turned by $45^\circ$, a [[rotation-about-a-point|rotation]] about the origin, so distances are kept. Then
$$ u^2 - v^2 = \frac{(x + y)^2 - (y - x)^2}{2} = \frac{4xy}{2} = 2xy. $$
So $xy = 1$ becomes $u^2 - v^2 = 2$, that is, $\frac{u^2}{2} - \frac{v^2}{2} = 1$. This is a hyperbola with $a = b = \sqrt{2}$ and $c = 2$. Its vertices are at $u = \pm\sqrt{2}$, $v = 0$, which are the points $(1, 1)$ and $(-1, -1)$. Its foci are at $u = \pm 2$ on the line $y = x$, which are $\left(\sqrt{2}, \sqrt{2}\right)$ and $\left(-\sqrt{2}, -\sqrt{2}\right)$.
:::

A hyperbola with $a = b$ has asymptotes at right angles to each other, and it is called rectangular. Every graph $y = \frac{k}{x}$ with $k > 0$ is a rectangular hyperbola.

::: check chk:con-hyperbola
1. Find the vertices, the foci and the asymptotes of $\frac{x^2}{9} - \frac{y^2}{16} = 1$.
2. Find the equation of the hyperbola with the foci $(\pm 13, 0)$ and the vertices $(\pm 5, 0)$.
3. Which way does $y^2 - 4x^2 = 4$ open? Find its foci.
4. Find the vertices and the foci of the hyperbola $xy = 8$.
:::
