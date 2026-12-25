---
title: The Riemann sphere
---

The function $1/z$ is not defined at $0$, and $|1/z|$ grows without bound as $z \to 0$. It is useful to give this behaviour a value. We add one point $\infty$ to the plane and make the result a compact metric space, a sphere.

## The extended plane

::: definition def:hol-extended-plane (Extended plane)
The **extended complex plane** is the set $\hat{\mathbb{C}} = \mathbb{C} \cup \{ \infty \}$, where $\infty$ is a new point.
:::

::: lean def:hol-extended-plane
:::

We use the rules $z + \infty = \infty$ for $z \in \mathbb{C}$, $z \cdot \infty = \infty$ and $z / 0 = \infty$ for $z \neq 0$, and $z / \infty = 0$ for $z \in \mathbb{C}$. The expressions $\infty + \infty$, $0 \cdot \infty$, $0/0$ and $\infty/\infty$ stay undefined. There is one point $\infty$, not a point $+\infty$ and a point $-\infty$: in the plane every direction leads to the same point at infinity.

## Stereographic projection

Let $S = \{ X \in \mathbb{R}^3 : X_1^2 + X_2^2 + X_3^2 = 1 \}$ be the unit sphere, and let $N = (0, 0, 1)$ be its north pole. We place $\mathbb{C}$ in $\mathbb{R}^3$ as the plane $X_3 = 0$, with $z = x + iy$ at the point $(x, y, 0)$. The line through $N$ and $(x, y, 0)$ meets $S$ in one more point. @fig:hol-stereographic shows this in a section through $N$ and the real axis.

::: figure fig:hol-stereographic {fig=n5-hol-stereographic width=0.55}
A section of the sphere through $N$ and the real axis. The line from $N$ through the point $2$ meets the sphere at $(0.8, 0.6)$, in the upper half; the line through $\tfrac12$ meets it at $(0.8, -0.6)$, in the lower half. Points outside the unit circle go to the upper half of the sphere, points inside to the lower half.
:::

::: definition def:hol-stereographic (Stereographic projection)
The **stereographic projection** is the map $P \colon \hat{\mathbb{C}} \to S$ with $P(\infty) = N$ and
$$ P(z) = \frac{1}{|z|^2 + 1} \big( 2x, \; 2y, \; |z|^2 - 1 \big) \qquad \text{for } z = x + iy \in \mathbb{C} . $$ {#eq:hol-stereographic}
:::

::: lean def:hol-stereographic
:::

The formula comes from the line $N + t((x, y, 0) - N) = (tx, ty, 1 - t)$, which lies on $S$ when $t^2|z|^2 + (1 - t)^2 = 1$, that is for $t = 0$ and for $t = 2/(|z|^2 + 1)$. The map $P$ is a bijection from $\hat{\mathbb{C}}$ onto $S$. Its inverse sends $N$ to $\infty$ and a point $X \neq N$ of $S$ to
$$ P^{-1}(X) = \frac{X_1 + i X_2}{1 - X_3} . $$ {#eq:hol-stereographic-inverse}
The unit circle stays fixed, the disc $\mathbb{D}$ goes to the lower half of $S$, and $0$ goes to the south pole.

::: definition def:hol-riemann-sphere (Riemann sphere)
The **Riemann sphere** is the extended plane $\hat{\mathbb{C}}$ with the distance $\chi(z, w) = |P(z) - P(w)|$, the Euclidean distance of the images on $S$. The distance $\chi$ is the **chordal distance**.
:::

::: lean def:hol-riemann-sphere
:::

The chordal distance is a metric, since $P$ is injective and the Euclidean distance is a metric. A computation with @eq:hol-stereographic gives
$$ \chi(z, w) = \frac{2 |z - w|}{\sqrt{1 + |z|^2} \sqrt{1 + |w|^2}}, \qquad \chi(z, \infty) = \frac{2}{\sqrt{1 + |z|^2}} . $$ {#eq:hol-chordal}
So $\chi(z, w) \le 2|z - w|$, and on each bounded set of $\mathbb{C}$ the chordal distance and the distance $|z - w|$ have the same convergent sequences. A sequence $z_n$ of $\mathbb{C}$ tends to $\infty$ in the chordal distance exactly when $|z_n| \to \infty$.

::: proposition prop:hol-sphere-compact (The Riemann sphere is compact)
The metric space $(\hat{\mathbb{C}}, \chi)$ is compact.
:::

::: proof
By definition $P$ is an [[isometry]] from $(\hat{\mathbb{C}}, \chi)$ onto $S$ with the Euclidean distance. The sphere $S$ is closed and bounded in $\mathbb{R}^3$, so it is compact by the Heine-Borel theorem (@thm:cpt-heine-borel). Compactness is kept by isometries.
:::

::: lean prop:hol-sphere-compact
:::

So each sequence of complex numbers has a subsequence that converges in $\hat{\mathbb{C}}$, to a complex number or to $\infty$. A limit $f(z) \to L$ as $z \to \infty$ means $f(1/w) \to L$ as $w \to 0$, and $f(z) \to \infty$ means $|f(z)| \to \infty$.

## Circles go to circles

A circle on $S$ is the set where $S$ meets a plane at a distance less than $1$ from the center $0$. We count lines in $\mathbb{C}$ as circles through $\infty$, so a line $L$ stands for $L \cup \{\infty\}$. @fig:hol-sphere-circles shows a line and a circle of the plane and their images on $S$.

::: figure fig:hol-sphere-circles {fig=n5-hol-sphere-circles width=0.6}
The sphere $S$ above the plane $X_3 = 0$. The line $x = \tfrac12$ goes to a circle on $S$ through $N$; it lies on the plane $X_1 + X_3/2 = \tfrac12$. The circle $|z - \tfrac32| = \tfrac12$ goes to a circle that misses $N$. Parts behind the sphere are dashed.
:::

::: theorem thm:hol-stereographic-circles (Circles and lines go to circles)
The stereographic projection maps each circle of $\mathbb{C}$ onto a circle on $S$ that misses $N$, and each line of $\mathbb{C}$, with $\infty$, onto a circle on $S$ through $N$. Each circle on $S$ arises in one of these ways.
:::

::: proof
Let $\Pi$ be the plane $a_1 X_1 + a_2 X_2 + a_3 X_3 = a_0$ with $(a_1, a_2, a_3) \neq 0$. For $z = x + iy \in \mathbb{C}$, put @eq:hol-stereographic into the equation of $\Pi$ and multiply by $|z|^2 + 1$. Then $P(z) \in \Pi$ exactly when
$$ (a_3 - a_0)(x^2 + y^2) + 2a_1 x + 2a_2 y - (a_3 + a_0) = 0 . $$ {#eq:hol-circle-equation}
If $a_3 \neq a_0$, so that $N \notin \Pi$, this is the equation of a circle, a point or the empty set. If $a_3 = a_0$, so that $N \in \Pi$, it is the equation of a line, since $(a_1, a_2) \neq 0$ in that case (otherwise $\Pi$ would be $X_3 = 1$, which meets $S$ only at $N$). So the image under $P^{-1}$ of the circle $\Pi \cap S$ is a circle or a line of $\mathbb{C}$; it is not a point or empty, since $P^{-1}$ is a bijection and $\Pi \cap S$ is infinite.

Conversely, a circle $|z - c|^2 = \rho^2$ with $c = c_1 + ic_2$ and $\rho > 0$ has the equation $x^2 + y^2 - 2c_1 x - 2c_2 y + |c|^2 - \rho^2 = 0$. It is @eq:hol-circle-equation for $a_1 = -c_1$, $a_2 = -c_2$, and $a_3, a_0$ with $a_3 - a_0 = 1$ and $a_3 + a_0 = \rho^2 - |c|^2$. A line $2a_1 x + 2a_2 y = 2a_0$ is @eq:hol-circle-equation with $a_3 = a_0$. In both cases $P$ maps the curve into $\Pi \cap S$, and by the first part $P^{-1}(\Pi \cap S)$ is a circle or line with the same equation, so the image is all of $\Pi \cap S$.
:::

::: lean thm:hol-stereographic-circles
:::

Chapter 9 uses @thm:hol-stereographic-circles to treat circles and lines as one family. On the sphere, the inversion $z \mapsto 1/z$ is a rotation by the angle $\pi$ about the real axis (@exr:hol-inversion-sphere).

::: check chk:hol-riemann-sphere
1. Compute $P(i)$, $P(1 + i)$ and $P^{-1}(0, -\tfrac35, \tfrac45)$.
2. Compute $\chi(0, \infty)$, $\chi(1, -1)$ and $\chi(1, i)$.
3. Which set of $\mathbb{C}$ goes to the equator of $S$, and which to the circle $X_1 = 0$?
:::
