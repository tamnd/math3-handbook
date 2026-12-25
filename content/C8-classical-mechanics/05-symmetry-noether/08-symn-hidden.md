---
title: A hidden symmetry
---

The Kepler problem has the symmetry group $SO(3)$, and the momentum map gives $\mathbf{M}$. Time gives $E$. Chapter 1 found one more constant, the Runge-Lenz vector $\mathbf{A} = \mathbf{x}' \times \mathbf{M} - k\mathbf{x}/\lvert\mathbf{x}\rvert$ (@def:nwtn-runge-lenz, @thm:nwtn-runge-lenz). Which symmetry does it come from?

## No map of space gives it

::: proposition prop:symn-not-from-space (The Runge-Lenz vector is not a Noether integral of space)
Let $L = \frac12m\lvert\mathbf{v}\rvert^2 + k/\lvert\mathbf{x}\rvert$ on $Q = \mathbb{R}^3 \setminus \{\mathbf{0}\}$ with $k > 0$, and let $\mathbf{w} \ne \mathbf{0}$. There are no smooth vector field $X$ and no smooth function $f$ on $Q$ with $\mathbf{A} \cdot \mathbf{w} = I_X - f$ on $TQ$.
:::

::: proof
Here $I_X - f = m\mathbf{v} \cdot X(\mathbf{x}) - f(\mathbf{x})$. For fixed $\mathbf{x}$ this is a polynomial of degree at most $1$ in $\mathbf{v}$. By the rule for a double cross product,
$$ \mathbf{A} \cdot \mathbf{w} = m\bigl( \lvert\mathbf{v}\rvert^2(\mathbf{x} \cdot \mathbf{w}) - (\mathbf{x} \cdot \mathbf{v})(\mathbf{v} \cdot \mathbf{w}) \bigr) - \frac{k\,\mathbf{x} \cdot \mathbf{w}}{\lvert\mathbf{x}\rvert} . $$ {#eq:symn-a-quadratic}
Put $\mathbf{x} = \mathbf{w}$ and let $\mathbf{v} = s\mathbf{n}$ with a unit vector $\mathbf{n}$ orthogonal to $\mathbf{w}$. The right side is $ms^2\lvert\mathbf{w}\rvert^2 - k\lvert\mathbf{w}\rvert$, which has degree $2$ in $s$. So the two functions are different.
:::

::: lean prop:symn-not-from-space
:::

The function $f$ in the statement also covers fields that keep $L$ up to a time derivative, as in @prop:symn-up-to-derivative. There $X$ and $f$ may also depend on $t$, and the same proof holds at each fixed time. The proposition speaks only of fields on $Q$. The symmetry of $\mathbf{A}$ mixes positions and velocities, and Chapter 7 builds the tools for it. Chapter 8 shows that $\mathbf{M}$ and $\mathbf{A}$ close under the Poisson bracket, as the generators of a larger group do.

## Orbits of one energy

We can see the effect of the hidden symmetry without these tools. A rotation of space keeps the shape of an orbit. In the Kepler problem orbits of different shape belong together too.

::: proposition prop:symn-same-axis (Orbits of one energy)
Consider motions of the Kepler problem with $\mathbf{M} \ne \mathbf{0}$ and a fixed energy $E < 0$. All their orbits have the same semi-major axis $a = -k/(2E)$ and the same period. Every eccentricity $0 \le e < 1$ occurs. For $\mathbf{D} = \sqrt{m/(-2E)}\,\mathbf{A}$ we have
$$ \mathbf{M} \cdot \mathbf{D} = 0 , \qquad \lvert\mathbf{M}\rvert^2 + \lvert\mathbf{D}\rvert^2 = \frac{mk^2}{-2E} . $$ {#eq:symn-spheres}
:::

::: proof
The axis is given in @thm:nwtn-kepler-orbit, and the period $2\pi\sqrt{ma^3/k}$ in @prop:nwtn-third-law depends only on $a$. For $0 \le e < 1$, a start at the distance $r = a(1 - e)$ with a velocity orthogonal to $\mathbf{x}$ and $\frac12mv^2 = E + k/r$ is possible, since $E + k/r = \frac{k(1 + e)}{2a(1 - e)} > 0$. Then $M^2 = m^2r^2v^2 = mka(1 - e^2)$, and @eq:nwtn-p-e gives the eccentricity $e$. The vectors $\mathbf{A}$ and $\mathbf{M}$ are orthogonal by @thm:nwtn-runge-lenz. By @cor:nwtn-orbit-from-a and @eq:nwtn-p-e, $\lvert\mathbf{A}\rvert^2 = k^2e^2 = k^2 + 2E\lvert\mathbf{M}\rvert^2/m$. Multiply this by $m/(-2E)$.
:::

::: lean prop:symn-same-axis
:::

A family of such orbits is in @fig:symn-same-axis.

::: figure fig:symn-same-axis {fig=c8-symn-same-axis width=0.8}
Four Kepler orbits of the energy $-0.28$ around the same sun, for $m = k = 1$. Their eccentricities are $0$, $0.272$, $0.44$ and $0.72$. All have the semi-major axis $1.785714$ and the period $14.993321$.
:::

By @eq:symn-spheres the vectors $\mathbf{M} + \mathbf{D}$ and $\mathbf{M} - \mathbf{D}$ have the same length, which depends only on $E$. The rotations of space turn both vectors together. A symmetry that turns them one by one changes the shape of an orbit and keeps its energy. This picture belongs to the group of rotations of a space with four dimensions.

::: check chk:symn-hidden
1. Is $\mathbf{M} \cdot \mathbf{w}$ a polynomial of degree $1$ in $\mathbf{v}$? Which field on $Q$ gives it?
2. Two satellites pass the same point with the same speed, in different directions, and stay on ellipses. Do they come back to it after the same time?
3. For the running orbit compute $\lvert\mathbf{M}\rvert^2$, $\lvert\mathbf{D}\rvert^2$ and check @eq:symn-spheres.
:::
