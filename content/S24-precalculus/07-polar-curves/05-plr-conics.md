---
title: "Conics with a focus at the pole"
---

In Chapter 5 a conic was the set of the points $P$ with $PF = e \cdot d(P, \ell)$, for a focus $F$, a directrix $\ell$ and the eccentricity $e > 0$ (@def:fdx-conic). The distance $PF$ is a polar coordinate if the pole is put at $F$. @sec:fdx-eccentricity found the equation $r = \frac{ep}{1 - e\cos\theta}$. Now that $r$ may be negative, we can say exactly which points it gives.

## One equation for three curves

::: theorem thm:plr-conic (The polar equation of a conic)
Let the focus be the pole $O$, let the directrix be the line $x = -p$ with $p > 0$, and let $e > 0$. The conic with this focus, directrix and eccentricity is the polar curve
$$ r = \frac{ep}{1 - e\cos\theta}, $$
for the angles $\theta$ with $e\cos\theta \neq 1$. If $e \le 1$, the radius $r$ is positive for all these angles. If $e > 1$, the points with $r > 0$ form the branch of the hyperbola on the side of the focus, and the points with $r < 0$ form the other branch.
:::

::: proof
Let $P = (x, y)$, and let $(s, \varphi)$ be any name of $P$. Then $PF = |s|$ and $x = s\cos\varphi$, and the distance from $P$ to the directrix is $|x + p|$. The name satisfies the equation exactly when $s(1 - e\cos\varphi) = ep$, that is, when
$$ s = e(s\cos\varphi + p) = e(x + p). $$
If this holds, then $PF = |s| = e|x + p|$, so $P$ lies on the conic. Conversely, let $P$ lie on the conic, so that $|s| = e|x + p|$. The focus is not on the conic, so $s \neq 0$, and then $x + p \neq 0$. The two names $(s, \varphi)$ and $(-s, \varphi + \pi)$ of $P$ give the same $x$, and one of them has its radius of the same sign as $x + p$. That name satisfies $s = e(x + p)$, so it satisfies the equation.

The proof also shows that the sign of $r$ is the sign of $x + p$. So a point with $r > 0$ lies on the side $x > -p$ of the directrix, where the focus is, and a point with $r < 0$ on the other side. Let $e \le 1$, and suppose that a point of the conic had $x + p < 0$. Then $x < -p < 0$, and
$$ PF = e|x + p| \le |x + p| = -x - p < -x \le PF, $$
which is impossible. So for $e \le 1$ every point has $r > 0$. For $e > 1$, both signs occur, at $\theta = \pi$ and at $\theta = 0$. By @thm:fdx-eccentricity the conic is a hyperbola, and its two branches lie on the two sides of the directrix.
:::

@fig:plr-conic-derive shows the two distances of the proof for a point of an ellipse.

::: figure fig:plr-conic-derive {fig=s24-plr-conic-derive width=0.6}
The ellipse $r = \frac{3/2}{1 - \frac{1}{2}\cos\theta}$, with the focus $F$ at the pole and the directrix $x = -3$. The point $P$ at $\theta = \frac{\pi}{3}$ has $PF = r = 2$, and its distance to the directrix is $r\cos\theta + p = 1 + 3 = 4$, twice as large.
:::

::: example ex:plr-half (The ellipse of Chapter 5)
In @ex:fdx-half the focus was $(0, 0)$, the directrix $x = -3$ and $e = \frac{1}{2}$. So $ep = \frac{3}{2}$, and the ellipse is
$$ r = \frac{3/2}{1 - \frac{1}{2}\cos\theta} = \frac{3}{2 - \cos\theta}. $$
At $\theta = 0$, $r = 3$, and at $\theta = \pi$, $r = 1$: the vertices are $(3, 0)$ and $(-1, 0)$, so $2a = 4$, as found there. At $\theta = \frac{\pi}{2}$, $r = \frac{3}{2}$: the chord through the focus at right angles to the axis has the length $2ep = 3$.
:::

The equation contains all three conics. @fig:plr-conics draws them for one directrix. The bottom $1 - e\cos\theta$ is at least $1 - e$. For $e < 1$ it is never 0, so $r$ stays between $\frac{ep}{1 + e}$ and $\frac{ep}{1 - e}$, and the curve is closed. For $e = 1$ the bottom is 0 at $\theta = 0$ only, and the parabola runs off to the right. For $e > 1$ the bottom is 0 at the two angles with $\cos\theta = \frac{1}{e}$. Near them $|r|$ grows without bound, and @exr:plr-asymptotes shows that these two angles give the directions of the asymptotes.

::: figure fig:plr-conics {fig=s24-plr-conics width=0.95}
The conics $r = \frac{ep}{1 - e\cos\theta}$ with the focus $F$ at the pole and the directrix $x = -1$. (a) The ellipse with $e = \frac{1}{2}$ and the parabola with $e = 1$. (b) The hyperbola with $e = 2$. The branch around $F$ comes from $r > 0$, and the darker branch from $r < 0$, for $-\frac{\pi}{3} < \theta < \frac{\pi}{3}$. The dashed lines are the asymptotes.
:::

::: pitfall pit:plr-directrix-side (Where is the directrix?)
Many books put the directrix on the right, $x = p$, and then the equation is $r = \frac{ep}{1 + e\cos\theta}$. A directrix $y = \pm p$ gives $\sin\theta$ in place of $\cos\theta$. Before you use a formula, check it at one angle. In our form, $\theta = \pi$ gives the vertex between the focus and the directrix.
:::

## Orbits

By Kepler's first law, a planet moves on an ellipse with the Sun at a focus. Put the Sun at the pole, and write the orbit with its semi-major axis $a$ and its eccentricity $e$.

::: proposition prop:plr-orbit (The polar equation of an orbit)
The ellipse with the semi-major axis $a$, the eccentricity $e < 1$, a focus at the pole and its directrix on the left is
$$ r = \frac{a(1 - e^2)}{1 - e\cos\theta}. $$
The distance from the focus is smallest at $\theta = \pi$, where it is $a(1 - e)$, and largest at $\theta = 0$, where it is $a(1 + e)$.
:::

::: proof
By @thm:plr-conic the ellipse is $r = \frac{ep}{1 - e\cos\theta}$, and $r$ is smallest when $\cos\theta$ is smallest, at $\theta = \pi$, and largest at $\theta = 0$. These two points are the vertices on the axis, on the two sides of the focus, so the length of the axis is
$$ 2a = \frac{ep}{1 + e} + \frac{ep}{1 - e} = \frac{2ep}{1 - e^2}. $$
Hence $ep = a(1 - e^2)$, and the two distances are $\frac{a(1 - e^2)}{1 + e} = a(1 - e)$ and $\frac{a(1 - e^2)}{1 - e} = a(1 + e)$.
:::

::: example ex:plr-halley (When is Halley's comet near the Sun?)
Halley's comet has $a = 17.8$ au and $e = 0.967$, so $a(1 - e^2) \approx 17.8 \times 0.0649 \approx 1.155$, and its orbit is
$$ r = \frac{1.155}{1 - 0.967\cos\theta}. $$
The comet is nearer to the Sun than the Earth, at 1 au, when $r < 1$, that is, when $1 - 0.967\cos\theta > 1.155$, or $\cos\theta < -0.160$. This holds for $99.2^\circ < \theta < 260.8^\circ$. So the comet is inside the orbit of the Earth while it turns through about $162^\circ$ around the Sun, almost half of its turn. Yet it spends less than three months of its 75 years there.
:::

The last remark comes from Kepler's second law: the segment from the Sun to the planet sweeps out equal areas in equal times. In a short time the planet turns through a small angle $\Delta\theta$, and the segment sweeps a thin sector of the area about $\frac{1}{2}r^2\Delta\theta$. If the areas are equal, the angle is small where $r$ is large. So a planet turns fastest around the Sun when it is nearest, as in @fig:plr-kepler. The Earth, with $e = 0.0167$, turns faster in early January than in early July by the factor $\left(\frac{1 + e}{1 - e}\right)^2 \approx 1.07$.

::: figure fig:plr-kepler {fig=s24-plr-kepler width=0.45}
Kepler's second law for an orbit with $e = \frac{1}{2}$, the Sun $S$ at the pole. The two shaded sectors have the same area, so the planet crosses them in the same time. Near the Sun the sector is short and wide, and far from it, long and narrow.
:::

::: check chk:plr-conics
1. Write $r = \frac{6}{2 - \cos\theta}$ in the form of @thm:plr-conic. Find $e$ and $p$, and name the conic.
2. Find the vertices of the hyperbola $r = \frac{4}{1 - 3\cos\theta}$ in Cartesian coordinates. Which of them has a negative $r$?
3. Mars has $a = 227.9$ million km and $e = 0.093$. Write its orbit in the form of @prop:plr-orbit.
:::
