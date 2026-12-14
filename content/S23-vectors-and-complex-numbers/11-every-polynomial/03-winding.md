---
title: Why it is true
---

This section explains why every polynomial has a root, with an idea that many modern books use. Walk around a circle, and watch where the polynomial takes the walk. The explanation uses two facts that later volumes prove, and we say where they come in.

## Circles and their images

Take $p(z) = z^3 - z + 1$ again. Let $z$ walk once counterclockwise around the circle $|z| = r$. The point $w = p(z)$ then walks along a closed curve in a second plane, the image of the circle. @fig:fta-circles shows three circles, and @fig:fta-winding shows their images.

::: figure fig:fta-circles {fig=s23-fta-circles width=0.5}
The circles $|z| = 0.5$, $|z| = 1$ and $|z| = 2$, and the three roots of $z^3 - z + 1$. The small circle has no root inside it, the middle circle has two, and the large circle has three.
:::

::: figure fig:fta-winding {fig=s23-fta-winding width=1.0}
The images $p(z)$ of the three circles of @fig:fta-circles under $p(z) = z^3 - z + 1$, each panel at its own scale. The dot on the curve is the start $p(r)$, and the arrow shows the direction. The curve goes around $0$ zero times in (a), twice in (b) and three times in (c).
:::

Count how many times each curve goes around the point $0$. The small image in (a) stays near $p(0) = 1$, and it does not go around $0$. The large image in (c) goes around $0$ three times, like the image of $z^3$. Between them, the count changes. In @fig:fta-circles the circle $|z| = 1$ has two roots inside, and the curve (b) goes around $0$ twice.

The number of turns around $0$ is the [winding number]{.idx}. To measure it, follow the argument of $w = p(z)$ along the walk. Do not jump back by $2\pi$ when the [[argument]] passes $\pi$; let it grow or shrink continuously. At the end of the walk $w$ is back at the start, so the total change of the argument is a whole multiple of $2\pi$. The winding number is
$$ \frac{\text{total change of the argument of } p(z)}{2\pi}. $$ {#eq:fta-winding}
It is defined only if the curve does not pass through $0$, because $0$ has no argument. The figures in this section were made in this way: the computer adds the small changes of the argument between 720 points of the curve.

Two cases need no computer. If $w = z^n$ and $z = r(\cos t + i\sin t)$, then by De Moivre's formula $w = r^n(\cos nt + i\sin nt)$. While $t$ goes from $0$ to $2\pi$, the argument $nt$ of $w$ grows by $2\pi n$. So $z^n$ winds $n$ times around $0$, and so does $a_n z^n$ for $a_n \ne 0$. If $w$ stays inside a disc that does not contain $0$, the argument of $w$ cannot make a full turn, and the winding number is $0$.

## Small circles

Let $p(z) = a_n z^n + \dots + a_1 z + a_0$ have degree $n \ge 1$. If $a_0 = 0$, then $p(0) = 0$ and $0$ is a root. So let $a_0 \ne 0$.

::: lemma lem:fta-small (Small circles)
Let $a_0 \ne 0$, let $L = |a_1| + |a_2| + \dots + |a_n|$, and let $0 < r \le 1$ with $r L < |a_0|$. On the circle $|z| = r$ the image $p(z)$ stays inside the disc with the centre $a_0$ and the radius $|a_0|$. So the winding number of the image is $0$.
:::

::: proof
For $|z| = r \le 1$ we have $|z^k| = r^k \le r$ for $k \ge 1$. By the triangle inequality for complex numbers,
$$ |p(z) - a_0| = |a_n z^n + \dots + a_1 z| \le |a_n|\,r + \dots + |a_1|\,r = rL < |a_0|. $$
So $p(z)$ is inside the disc. The point $0$ is at the distance $|a_0|$ from the centre, so it is not inside the disc.
:::

::: lean lem:fta-small
:::

## Large circles

For a large circle, the term $a_n z^n$ is larger than all other terms together.

::: lemma lem:fta-large (Large circles)
Let $M = |a_0| + |a_1| + \dots + |a_{n - 1}|$, and let $R > 1$ with $R > \frac{M}{|a_n|}$. Then on the circle $|z| = R$,
$$ |p(z) - a_n z^n| < |a_n z^n|, $$ {#eq:fta-leash}
and the image $p(z)$ winds $n$ times around $0$.
:::

::: proof
For $|z| = R > 1$ and $k \le n - 1$ we have $|z^k| = R^k \le R^{n - 1}$. So
$$ |p(z) - a_n z^n| \le |a_{n - 1}|\,R^{n - 1} + \dots + |a_0|\,R^{n - 1} = M R^{n - 1} < |a_n|\,R \cdot R^{n - 1} = |a_n z^n|. $$
For the winding number, let $u = a_n z^n$ and $w = p(z)$, and let $q = \frac{w}{u}$. By @eq:fta-leash, $|q - 1| < 1$, so $q$ stays in the disc with the centre $1$ and the radius $1$. This disc does not contain $0$, so the winding number of $q$ is $0$. The argument of $w = u\,q$ is the argument of $u$ plus the argument of $q$. Along the walk the first one changes by $2\pi n$ and the second one by $0$. So $w$ winds $n$ times around $0$.
:::

::: lean lem:fta-large
:::

@fig:fta-leash shows the lemma for $z^3 - z + 1$ and $R = 2$. Think of a person who walks three times around a tree on the circle of radius $8$, with a dog on a leash of length at most $3$. The dog stays in the ring between the radii $5$ and $11$. It cannot pass the tree, so it also goes around the tree three times.

::: figure fig:fta-leash {fig=s23-fta-leash width=0.5}
On $|z| = 2$, the point $z^3$ walks three times around the dashed circle of radius $8$. The point $p(z) = z^3 - z + 1$ stays within the distance $|1 - z| \le 3$ of it, inside the tinted ring, so it also winds three times around $0$.
:::

## From zero to n

Now suppose that $p$ has degree $n \ge 1$ and no root at all. Then no image curve passes through $0$, and the winding number $W(r)$ of the image of $|z| = r$ is defined for every $r > 0$. By @lem:fta-small, $W(r) = 0$ for small $r$. By @lem:fta-large, $W(r) = n \ge 1$ for large $r$. So $W(r)$ changes somewhere between them.

But the winding number cannot change while the curve stays away from $0$. A small change of $r$ moves every point of the curve a little. If every point moves by less than its distance to $0$, then the new point $w'$ and the old point $w$ satisfy $|w' - w| < |w|$. This is the leash of @lem:fta-large again, with $w$ in the place of $a_n z^n$, so the two curves have the same winding number. A whole number that cannot jump stays the same. This contradiction shows that $p$ has a root, and it proves @thm:fta-fundamental.

@fig:fta-jump shows where the count changes for $z^3 - z + 1$. For $r$ a little smaller than $0.869$ the curve passes to the right of $0$. At $r = 0.869$ it goes through $0$: the circle passes through the two roots that are not real. For larger $r$ the curve passes to the left of $0$, and the winding number has changed from $0$ to $2$.

::: figure fig:fta-jump {fig=s23-fta-jump width=1.0}
The image of $|z| = r$ under $z^3 - z + 1$, in a small window about $0$. (a) For $r = 0.8$ the point $0$ is outside the loops. (b) For $r = 0.869$, the modulus of the two roots that are not real, the curve passes through $0$. (c) For $r = 0.95$ the curve winds twice around $0$.
:::

::: remark rem:fta-gaps (What the proof leaves to later volumes)
The argument above has two gaps. First, it needs a continuous choice of the argument along a closed curve that avoids $0$, so that the winding number is defined. Second, "every point moves by less than its distance to $0$" needs a positive smallest distance from the curve to $0$, the same for all points. A continuous function on a circle with positive values has a positive minimum, but the proof of this needs the theory of limits. N3 Real Analysis proves the minimum, and N2 Multivariable Calculus and N5 Complex Analysis define the winding number with care.
:::

The pictures suggest more than the theorem. In @fig:fta-winding the winding number is the number of roots inside the circle: $0$, $2$ and $3$. This is true for every polynomial and every circle that does not pass through a root. It is a case of the argument principle of N5 Complex Analysis.

::: check chk:fta-winding
1. Use @lem:fta-large to give a radius $R$ such that the image of $|z| = R$ under $z^2 - 3z + 1$ winds twice around $0$.
2. What is the winding number of the image of $|z| = 1$ under $p(z) = z^2 + 3$? Use @lem:fta-small.
3. The image of $|z| = 2$ under a polynomial $p$ winds $4$ times around $0$, and the image of $|z| = 1$ winds once. How many roots of $p$ have a modulus between $1$ and $2$?
:::
