---
title: The Runge-Lenz vector
---

In the Kepler problem the nearest point of the orbit stays fixed. A vector that points to it is a new constant of motion, and it gives the orbit with no integration [@goldsteinpoolesafko2002, Ch. 3].

## The vector and its constancy

::: definition def:nwtn-runge-lenz (Runge-Lenz vector)
For a motion of the Kepler problem with the angular momentum $\mathbf{M} = m\,\mathbf{x} \times \mathbf{x}'$, the **Runge-Lenz vector** is
$$ \mathbf{A} = \mathbf{x}' \times \mathbf{M} - k \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert} . $$
It is also called the Laplace-Runge-Lenz vector, and, divided by $k$, the eccentricity vector.
:::

::: lean def:nwtn-runge-lenz
:::

::: theorem thm:nwtn-runge-lenz (The Runge-Lenz vector is constant)
Along every motion of the Kepler problem:

1. the vector $\mathbf{A}$ is constant;
2. $\mathbf{A} \cdot \mathbf{M} = 0$, so for $\mathbf{M} \ne \mathbf{0}$ the vector $\mathbf{A}$ lies in the plane of the orbit.
:::

::: proof
Part 1 is @exr:nwtn-runge-lenz. For part 2, $(\mathbf{x}' \times \mathbf{M}) \cdot \mathbf{M} = 0$ by @prop:cross-orthogonal, and $\mathbf{x} \cdot \mathbf{M} = m\,\mathbf{x} \cdot (\mathbf{x} \times \mathbf{x}') = 0$ for the same reason.
:::

::: lean thm:nwtn-runge-lenz
:::

::: corollary cor:nwtn-orbit-from-a (The orbit from the Runge-Lenz vector)
Let $M > 0$, and let $p$ and $e$ be as in @eq:nwtn-p-e. Then:

1. $\mathbf{A} \cdot \mathbf{x} = M^2/m - k\lvert\mathbf{x}\rvert$ along the motion;
2. $\lvert \mathbf{A} \rvert = k e$;
3. if $e > 0$, then $\mathbf{A}$ points from the center to the nearest point of the orbit, and with the angle $\theta$ measured from $\mathbf{A}$ the orbit is $r = p/(1 + e\cos\theta)$.
:::

::: proof
1. By @prop:triple-product, $(\mathbf{x}' \times \mathbf{M}) \cdot \mathbf{x} = \mathbf{M} \cdot (\mathbf{x} \times \mathbf{x}') = \mathbf{M} \cdot \mathbf{M}/m$. Also $\mathbf{x} \cdot \mathbf{x}/\lvert\mathbf{x}\rvert = \lvert\mathbf{x}\rvert$.

2 and 3. If $\mathbf{A} = \mathbf{0}$, part 1 gives the circle $r = p$, and $e = 0$ by @thm:nwtn-kepler-orbit. If $\mathbf{A} \ne \mathbf{0}$, let $\theta$ be the angle from $\mathbf{A}$ to $\mathbf{x}$ in the plane of the orbit. Part 1 reads $\lvert\mathbf{A}\rvert r\cos\theta = M^2/m - kr$, so
$$ r = \frac{p}{1 + (\lvert\mathbf{A}\rvert/k)\cos\theta} . $$
By @thm:nwtn-kepler-orbit also $r = p/(1 + e\cos(\theta - \theta_0))$. So $e\cos(\theta - \theta_0) = (\lvert\mathbf{A}\rvert/k)\cos\theta$ on an interval of angles. Two trigonometric polynomials of degree 1 that agree on an interval agree everywhere, so $e = \lvert\mathbf{A}\rvert/k$, and $\theta_0 = 0$ since $e > 0$. Then $r$ is least at $\theta = 0$, in the direction of $\mathbf{A}$.
:::

::: lean cor:nwtn-orbit-from-a
:::

So $\lvert\mathbf{A}\rvert^2 = k^2 + 2EM^2/m$ by @eq:nwtn-p-e, and the seven constants $E$, $\mathbf{M}$, $\mathbf{A}$ are not independent.

::: example ex:nwtn-orbit-from-a (The running orbit in two lines)
For the running orbit, $\mathbf{x}_0' \times \mathbf{M} = (0, 1.2, 0) \times (0, 0, 1.2) = (1.44, 0, 0)$, so $\mathbf{A} = (0.44, 0, 0)$. Then part 1 of @cor:nwtn-orbit-from-a reads $0.44\,r\cos\theta = 1.44 - r$, that is $r = 1.44/(1 + 0.44\cos\theta)$, with the nearest point on the positive $x$-axis.
:::

@fig:nwtn-runge-lenz draws $\mathbf{A}$ at eight times on the running orbit.

::: figure fig:nwtn-runge-lenz {fig=c8-nwtn-runge-lenz width=0.8}
The Runge-Lenz vector on the running orbit, drawn from the moving point at eight equal times (accent). It is always $(0.44, 0)$ and points toward the nearest point. At one point the two terms $\mathbf{x}' \times \mathbf{M}$ and $-\mathbf{x}/\lvert\mathbf{x}\rvert$ are drawn in gray. The program checks that $\mathbf{A}$ stays constant to $10^{-8}$ along a Runge-Kutta run.
:::

## Orbit elements from one state

The Go package `kepler` writes the field as $-\mathrm{gm}\,\mathbf{x}/\lvert\mathbf{x}\rvert^3$ per unit mass, so $k = \mathrm{gm} \cdot m$.

::: algorithm alg:nwtn-orbit-elements (Orbit elements from a state)
1. input: the constants $\mathrm{gm} > 0$ and $m > 0$, a position $\mathbf{x}$ and a velocity $\mathbf{v}$ with $\mathbf{x} \times \mathbf{v} \ne \mathbf{0}$
2. set $r = \lvert\mathbf{x}\rvert$, $k = \mathrm{gm} \cdot m$ and $E = \frac12 m\lvert\mathbf{v}\rvert^2 - k/r$
3. set $\mathbf{M} = m\,\mathbf{x} \times \mathbf{v}$ and $\mathbf{A} = \mathbf{v} \times \mathbf{M} - k\,\mathbf{x}/r$
4. set $p = \lvert\mathbf{M}\rvert^2/(mk)$, $e = \lvert\mathbf{A}\rvert/k$ and $r_{\min} = p/(1 + e)$
5. if $E < 0$:
6. $\quad$ set $a = -k/(2E)$, $T = 2\pi\sqrt{a^3/\mathrm{gm}}$ and $r_{\max} = p/(1 - e)$
7. return $E$, $\mathbf{M}$, $\mathbf{A}$, $p$, $e$, $r_{\min}$, and for $E < 0$ also $a$, $T$ and $r_{\max}$
:::

The steps follow @thm:nwtn-kepler-orbit, @cor:nwtn-orbit-from-a and @prop:nwtn-third-law. Step 4 uses $\lvert\mathbf{A}\rvert/k$, since near $e = 0$ the square root in @eq:nwtn-p-e loses digits. These lines of `OrbitElements` carry out steps 2 to 6.

```go file=examples/C8/kepler/kepler.go region=elements
r := x.Norm()
var el Elements
el.E = m*v.Dot(v)/2 - gm*m/r
el.M = x.Cross(v).Scale(m)
el.A = v.Cross(el.M).Add(x.Scale(-gm * m / r))
el.P = el.M.Dot(el.M) / (gm * m * m)
el.Ecc = el.A.Norm() / (gm * m)
el.RMin = el.P / (1 + el.Ecc)
if el.E < 0 {
    el.Axis = -gm * m / (2 * el.E)
    el.Period = 2 * math.Pi * math.Sqrt(el.Axis*el.Axis*el.Axis/gm)
    el.RMax = el.P / (1 - el.Ecc)
}
```

On the running orbit the program returns $E = -0.28$, $e = 0.44$, $a = 1.785714$, $T = 14.993321$, $r_{\min} = 1$ and $r_{\max} = 2.571429$. The package also has the Runge-Kutta step of @alg:foe-rk4, which @exr:nwtn-compute uses.

## Bertrand's theorem

In a general central field, let a bounded orbit have two turning points $r_{\min} < r_{\max}$ as in @sec:nwtn-central. Then $r$ swings between them, and the angle grows by some $\Phi$ in one swing. The orbit closes only when $\Phi$ is a rational multiple of $2\pi$. In the field of @fig:nwtn-rosette, $\Phi = 2\pi\sqrt{72/67}$ by @exr:nwtn-rosette, an irrational multiple of $2\pi$, so the orbit never closes.

::: figure fig:nwtn-rosette {fig=c8-nwtn-rosette width=1.0}
(a) The orbit of a unit mass in $U = -1/r - 0.05/r^2$ from $(1, 0)$ with the velocity $(0, 1.2)$, up to the time $70$. It winds between the circles $r = 1$ and $r = 67/33$, and its nearest point turns by $0.230229$ in each turn, as @exr:nwtn-rosette shows. (b) The running Kepler orbit from the same start, which closes after one period.
:::

Two fields close every bounded orbit with $\mathbf{M} \ne \mathbf{0}$: the Kepler field and the field of a spring, $U = ar^2$, whose orbits are ellipses with the center at the origin. Bertrand proved that there are no others [@bertrand1873].

::: theorem thm:nwtn-bertrand (Bertrand's theorem) {lean="none: the book states the theorem without a proof, and Mathlib does not have it"}
Let $U$ be a smooth function on $r > 0$, and suppose that the central field with the potential energy $U$ has bounded orbits with $\mathbf{M} \ne \mathbf{0}$. If all of these are closed, then, up to an additive constant, $U = ar^2$ with $a > 0$ or $U = -k/r$ with $k > 0$.
:::

This is **Bertrand's theorem**, stated without proof. @exr:nwtn-bertrand follows the hints of [@arnold1989, §8].

::: pitfall pit:nwtn-a-other-fields (The vector is special to 1/r)
The vector $\mathbf{A}$ is constant only for the potential $-k/r$. In the field of @fig:nwtn-rosette it turns with the nearest point, by $0.230229$ in each turn.
:::

::: check chk:nwtn-runge-lenz
1. Compute $\mathbf{A}$ for a unit mass with $k = 1$ at $(1, 0, 0)$ with the velocity $(0, 1, 0)$. What is the orbit?
2. Compute $\mathbf{A}$ for the start $(1, 0, 0)$ and the velocity $(0, 1.6, 0)$ with $m = k = 1$, and read off $e$.
3. For the field $U = r^2$ with $m = 1$, is $\mathbf{x}' \times \mathbf{M} - k\mathbf{x}/\lvert\mathbf{x}\rvert$ constant for some $k$?
:::
