---
title: Conics in the plane
---

School defines the [[ellipse]] by two foci, the [[parabola]] by a focus and a directrix, and the [[hyperbola]] by two foci again. One definition covers all three. It uses a point, a line and a ratio.

::: definition def:cnq-conic-focus (Conic by focus and directrix)
Let $F$ be a point of the plane, let $d$ be a line that does not contain $F$, and let $e > 0$. The set of the points $P$ with
$$ |PF| = e \cdot \operatorname{dist}(P, d) $$
is the conic with the focus $F$, the directrix $d$ and the eccentricity $e$.
:::

::: definition def:cnq-eccentricity (Eccentricity and type)
The conic of @def:cnq-conic-focus is an ellipse when $e < 1$, a parabola when $e = 1$ and a hyperbola when $e > 1$. The number $e$ is its [[eccentricity]].
:::

@fig:cnq-focus-directrix shows one conic of each type with the same focus and directrix. The eccentricity measures how far the curve is from a circle: a small $e$ gives an almost round ellipse, and a large $e$ gives a hyperbola with almost straight branches.

::: figure fig:cnq-focus-directrix {fig=g2-cnq-focus-directrix}
Three conics with the focus $F$ and the directrix $d$. (a) The ellipse with $e = 1/2$. (b) The parabola with $e = 1$. (c) The hyperbola with $e = 2$, with both branches. At each marked point $P$ the segment $PF$ has $e$ times the length of the segment from $P$ to $d$.
:::

## The equations

Put the focus at $F = (0, 0)$ and the directrix at $x = -p$ with $p > 0$. Squaring the condition gives $x^2 + y^2 = e^2 (x + p)^2$, or
$$ (1 - e^2) x^2 - 2 e^2 p x + y^2 = e^2 p^2 . $$ {#eq:cnq-focus-equation}
For $e = 1$ this is $y^2 = 2p(x + p/2)$, a parabola with its vertex at $(-p/2, 0)$, halfway between the focus and the directrix. For $e \ne 1$ complete the square in $x$. With $x_0 = e^2 p / (1 - e^2)$ and $a = e p / |1 - e^2|$, the equation becomes
$$ \frac{(x - x_0)^2}{a^2} + \frac{y^2}{a^2 (1 - e^2)} = 1 . $$
If $e < 1$, put $b^2 = a^2 (1 - e^2)$. Then the conic is the ellipse $X^2/a^2 + y^2/b^2 = 1$ in the coordinate $X = x - x_0$. If $e > 1$, put $b^2 = a^2 (e^2 - 1)$. Then the conic is the hyperbola $X^2/a^2 - y^2/b^2 = 1$.

In the coordinate $X$ the focus is the point $X = -x_0$, at the distance $|x_0| = e a$ from the centre, and the directrix is the line at the distance $|x_0 + p| = a / e$. The equations are symmetric under $X \mapsto -X$, so the reflection gives a second focus and a second directrix. So we have the standard forms:

- the ellipse $x^2/a^2 + y^2/b^2 = 1$ with $a > b > 0$ has $e = \sqrt{1 - b^2/a^2}$, the foci $(\pm e a, 0)$ and the directrices $x = \pm a / e$;
- the hyperbola $x^2/a^2 - y^2/b^2 = 1$ has $e = \sqrt{1 + b^2/a^2}$, the foci $(\pm e a, 0)$ and the directrices $x = \pm a / e$;
- the parabola $y^2 = 2 p x$ has $e = 1$, the focus $(p/2, 0)$ and the directrix $x = -p/2$.

Each step can be reversed, so each curve in this list is the conic of @def:cnq-conic-focus with these data. A circle is the limit $e \to 0$, with the directrix far away. It is not a conic in the sense of @def:cnq-conic-focus, but it is an ellipse in the sense of the next sections.

## Two foci

::: theorem thm:cnq-two-foci (Two-focus definitions)
Let $F_1 \ne F_2$ be points with $|F_1 F_2| = 2c$, and let $a > 0$.

1. If $a > c$, the set of the points $P$ with $|PF_1| + |PF_2| = 2a$ is the ellipse with the foci $F_1$, $F_2$ and the eccentricity $c/a$.
2. If $a < c$, the set of the points $P$ with $\bigl| |PF_1| - |PF_2| \bigr| = 2a$ is the hyperbola with the foci $F_1$, $F_2$ and the eccentricity $c/a$.
:::

::: proof
Take $F_1 = (c, 0)$ and $F_2 = (-c, 0)$, and let $e = c/a$. For any point $P = (x, y)$,
$$ |PF_2|^2 - |PF_1|^2 = (x + c)^2 - (x - c)^2 = 4 c x . $$
In part 1 let $|PF_1| + |PF_2| = 2a$. Dividing by the sum gives $|PF_2| - |PF_1| = 2 c x / a = 2 e x$, so $|PF_1| = a - e x$. Square this:
$$ x^2 - 2 c x + c^2 + y^2 = a^2 - 2 a e x + e^2 x^2 . $$
Since $a e = c$, the terms in $x$ cancel, and $(1 - e^2) x^2 + y^2 = a^2 - c^2$. This is $x^2/a^2 + y^2/b^2 = 1$ with $b^2 = a^2 - c^2$. Conversely, a point of this ellipse has $|x| \le a < a/e$, so its distance from the directrix $x = a/e$ is $a/e - x$. Hence $|PF_1| = e (a/e - x) = a - e x$, and in the same way $|PF_2| = a + e x$. The sum is $2a$.

Part 2 is the same computation with $|PF_1| = |e x - a|$ and $|PF_2| = |e x + a|$, and with $b^2 = c^2 - a^2$.
:::

## Dandelin spheres

Let $K$ be the double cone $x^2 + y^2 = z^2 \tan^2 \alpha$ in $\mathbb{R}^3$, with the apex $V = 0$, the $z$-axis as its axis and the half-angle $\alpha$, $0 < \alpha < \pi/2$. Let $\Pi$ be a plane that does not contain $V$, and let $\beta \in [0, \pi/2]$ be the angle between $\Pi$ and the axis. A **Dandelin sphere** of $K$ and $\Pi$ is a sphere that touches $K$ along a circle and touches $\Pi$ in a point.

::: theorem thm:cnq-dandelin (Dandelin's theorem)
There is a Dandelin sphere $S$ of $K$ and $\Pi$. Let it touch $\Pi$ at $F$ and touch $K$ along a circle in the plane $\sigma$.

1. If $\beta = \pi/2$, the section $\Pi \cap K$ is a circle with the centre $F$.
2. If $\beta < \pi/2$, the section $\Pi \cap K$ is the conic with the focus $F$, the directrix $d = \Pi \cap \sigma$ and the eccentricity $e = \cos\beta / \cos\alpha$.
:::

::: proof
Let the centre of $S$ be $O = (0, 0, t)$. The lines of the cone through $V$ make the angle $\alpha$ with the axis, so a sphere with the centre $O$ touches $K$ exactly when its radius is $r = |t| \sin\alpha$. Write $\Pi$ as $n \cdot x = h$, with a unit normal $n$ and $h > 0$. Then $n \cdot (0, 0, 1) = \pm \sin\beta$, and we may turn the picture upside down to make it $+\sin\beta$. The distance from $O$ to $\Pi$ is $|t \sin\beta - h|$, and $t = h / (\sin\alpha + \sin\beta) > 0$ makes it equal to $t \sin\alpha = r$. So $S$ exists.

The sphere touches the cone at the points at the distance $t \cos\alpha$ from $V$ on the lines of $K$, so $\sigma$ is the plane $z = t \cos^2\alpha$. For any point $P = (x, y, z)$,
$$ |PO|^2 - r^2 - \frac{(z - t\cos^2\alpha)^2}{\cos^2\alpha} = x^2 + y^2 - z^2 \tan^2\alpha , $$ {#eq:cnq-dandelin-identity}
since the terms in $tz$ and in $t^2$ cancel. So $P \in K$ exactly when $|PO|^2 - r^2 = h_P^2 / \cos^2\alpha$, where $h_P = |z - t \cos^2\alpha|$ is the distance from $P$ to $\sigma$.

Now let $P \in \Pi$. The segment $OF$ is at right angles to $\Pi$, so $|PO|^2 - r^2 = |PO|^2 - |OF|^2 = |PF|^2$. If $\beta = \pi/2$, the plane $\Pi$ is parallel to $\sigma$, and $h_P$ is the same for all $P \in \Pi$. So $\Pi \cap K$ is a circle with the centre $F$. If $\beta < \pi/2$, the planes $\Pi$ and $\sigma$ meet in the line $d$ at the angle $\pi/2 - \beta$, since $\sigma$ is at right angles to the axis. So $h_P = \operatorname{dist}(P, d) \cos\beta$, and $P \in K$ exactly when $|PF| = (\cos\beta / \cos\alpha) \operatorname{dist}(P, d)$.
:::

@fig:cnq-dandelin shows the picture behind the proof. For $P \in \Pi \cap K$, the line $VP$ of the cone touches $S$ at a point $Q$ of the circle in $\sigma$. The segments $PF$ and $PQ$ are two tangent segments from $P$ to $S$, so they have the same length. That is the identity @eq:cnq-dandelin-identity in words.

::: figure fig:cnq-dandelin {fig=g2-cnq-dandelin width=0.62}
A Dandelin sphere. The sphere touches the cone along a circle in the plane $\sigma$, and touches the cutting plane at the focus $F$. The line $d$ where the two planes meet is the directrix. For a point $P$ of the section, the tangent segments $PF$ and $PQ$ have the same length.
:::

The eccentricity $\cos\beta / \cos\alpha$ is less than $1$ when the plane is less steep than the lines of the cone ($\beta > \alpha$), and then $\Pi$ cuts only one half of $K$ in an ellipse. It is $1$ when $\Pi$ is parallel to a line of the cone, and greater than $1$ when $\Pi$ is steeper. This is the pattern of @fig:cnq-opening. For an ellipse there is a second Dandelin sphere on the other side of $\Pi$, and it gives the second focus (@exr:cnq-two-spheres).

## The reflective property

A tangent line of a conic is a line that meets it in a double point. @sec:cnq-five-points makes this precise (@def:cnq-tangent). Here we use one fact: if $q$ is a polynomial of degree $2$ with the conic as its zero set, and the values of $q$ on a line through a point $P$ of the conic are positive except at $P$, then the line is the tangent at $P$. Indeed, $t \mapsto q(P + t v)$ is a polynomial of degree at most $2$ that is $0$ at $t = 0$ and positive elsewhere, so $t = 0$ is a double root.

::: proposition prop:cnq-reflective (Reflective property)
1. Let $P$ be a point of an ellipse with the foci $F_1$ and $F_2$. The tangent at $P$ makes equal angles with $PF_1$ and $PF_2$.
2. Let $P$ be a point of a parabola with the focus $F$ and the directrix $d$, and let $D$ be the foot of the perpendicular from $P$ to $d$. The tangent at $P$ bisects the angle $FPD$.
:::

::: proof
For part 1, let $\ell$ be the line through $P$ that makes equal angles with $PF_1$ and $PF_2$ and lies outside the angle $F_1 P F_2$. Let $F_2'$ be the mirror image of $F_2$ in $\ell$. Then $F_1$, $P$, $F_2'$ lie on one line, as in the law of reflection. For $X \in \ell$ with $X \ne P$,
$$ |XF_1| + |XF_2| = |XF_1| + |XF_2'| > |F_1 F_2'| = |PF_1| + |PF_2| = 2a $$
by the triangle inequality. Now let $g(X) = x^2/a^2 + y^2/b^2 - 1$ in standard coordinates. If $g(X) \le 0$, the ray from $F_1$ through $X$ leaves the convex region $g \le 0$ at a point $Y$ of the ellipse, with $X$ on the segment $F_1 Y$. Then $|XF_1| + |XF_2| \le |XF_1| + |XY| + |YF_2| = 2a$. So $g > 0$ on $\ell$ except at $P$, and $\ell$ is the tangent at $P$.

For part 2, let $\ell$ be the bisector of the angle $FPD$. Since $|PF| = |PD|$, the reflection in $\ell$ swaps $F$ and $D$. For $X \in \ell$ with $X \ne P$, we get $|XF| = |XD| > \operatorname{dist}(X, d)$, since $XD$ is not at right angles to $d$. So $q(X) = |XF|^2 - \operatorname{dist}(X, d)^2$, a polynomial of degree $2$, is positive on $\ell$ except at $P$.
:::

So a ray of light from one focus of an elliptic mirror goes to the other focus, and rays parallel to the axis of a parabolic mirror meet at the focus. @fig:cnq-reflective shows both. This is why a dish antenna has the shape of a paraboloid, the surface swept out by a parabola that turns about its axis. The hyperbola has a reflective property too (@exr:cnq-hyperbola-reflect).

::: figure fig:cnq-reflective {fig=g2-cnq-reflective}
The reflective property. (a) Rays from the focus $F_1$ of an ellipse meet the curve and go on to the focus $F_2$. (b) Rays parallel to the axis of a parabola meet the curve and go on to the focus $F$. At one point $P$ the tangent is drawn.
:::

::: check chk:cnq-conics
1. Find the eccentricity, the foci and the directrices of the ellipse $x^2/25 + y^2/9 = 1$.
2. A plane makes the angle $60°$ with the axis of a cone of half-angle $45°$. What is the type of the section?
3. Find the equation of the hyperbola with the foci $(\pm 5, 0)$ and $\bigl| |PF_1| - |PF_2| \bigr| = 6$.
:::
