---
title: The two-body problem
---

The sun is not a fixed center. It is pulled by each planet as the planet is pulled by it, and both bodies move. This section shows that the motion of two bodies splits into a uniform motion of their center of mass and the motion of one body in a fixed central field [@arnold1989, §§2, 8], [@landau1976, §13].

## The equations

The **two-body problem** is the motion of two points of masses $m_1, m_2 > 0$ at $\mathbf{x}_1$ and $\mathbf{x}_2$, with a potential energy $U(\lvert \mathbf{x}_1 - \mathbf{x}_2 \rvert)$ of class $C^2$ on $r > 0$. By @prop:nwtn-galilean-invariance this is the general form of a closed system of two points whose forces have a potential that depends only on the positions. Newton's equations read
$$ m_1 \mathbf{x}_1'' = -U'(r) \frac{\mathbf{x}_1 - \mathbf{x}_2}{r} , \qquad m_2 \mathbf{x}_2'' = -U'(r) \frac{\mathbf{x}_2 - \mathbf{x}_1}{r} , \qquad r = \lvert \mathbf{x}_1 - \mathbf{x}_2 \rvert . $$ {#eq:nwtn-two-body}
The forces are equal and opposite, as Newton's third law says.

::: definition def:nwtn-reduced-mass (Reduced mass)
The **reduced mass** of two points with the masses $m_1$ and $m_2$ is
$$ \mu = \frac{m_1 m_2}{m_1 + m_2} . $$
Equivalently, $1/\mu = 1/m_1 + 1/m_2$.
:::

The reduced mass is smaller than both masses. When $m_2$ is much smaller than $m_1$, as for a planet and the sun, $\mu$ is close to $m_2$.

::: theorem thm:nwtn-two-body (Reduction of the two-body problem)
Let $m = m_1 + m_2$, let $\mathbf{X} = (m_1\mathbf{x}_1 + m_2\mathbf{x}_2)/m$ be the center of mass, and let $\mathbf{x} = \mathbf{x}_1 - \mathbf{x}_2$ be the relative position. Then $(\mathbf{x}_1, \mathbf{x}_2)$ solves @eq:nwtn-two-body exactly when
$$ \mathbf{X}'' = \mathbf{0} \qquad \text{and} \qquad \mu \, \mathbf{x}'' = -U'(\lvert \mathbf{x} \rvert) \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert} . $$ {#eq:nwtn-relative}
So the center of mass moves uniformly, and $\mathbf{x}$ moves as one point of mass $\mu$ in the central field with the potential energy $U$. The bodies are at
$$ \mathbf{x}_1 = \mathbf{X} + \frac{m_2}{m} \mathbf{x} , \qquad \mathbf{x}_2 = \mathbf{X} - \frac{m_1}{m} \mathbf{x} . $$ {#eq:nwtn-bodies}
The energy and the angular momentum split as
$$ E = \frac12 m \lvert \mathbf{X}' \rvert^2 + \frac12 \mu \lvert \mathbf{x}' \rvert^2 + U(\lvert \mathbf{x} \rvert) , \qquad \mathbf{M} = m \, \mathbf{X} \times \mathbf{X}' + \mu \, \mathbf{x} \times \mathbf{x}' . $$
:::

::: proof
The map $(\mathbf{x}_1, \mathbf{x}_2) \mapsto (\mathbf{X}, \mathbf{x})$ is linear, and @eq:nwtn-bodies is its inverse: $\mathbf{X} + (m_2/m)\mathbf{x} = (m_1\mathbf{x}_1 + m_2\mathbf{x}_2 + m_2\mathbf{x}_1 - m_2\mathbf{x}_2)/m = \mathbf{x}_1$, and in the same way for $\mathbf{x}_2$. Let $\mathbf{G} = -U'(r)\mathbf{x}/r$ with $r = \lvert \mathbf{x} \rvert$. Then @eq:nwtn-two-body says $m_1\mathbf{x}_1'' = \mathbf{G}$ and $m_2\mathbf{x}_2'' = -\mathbf{G}$.

If these hold, then $m\mathbf{X}'' = \mathbf{G} - \mathbf{G} = \mathbf{0}$, and $\mathbf{x}'' = \mathbf{G}/m_1 + \mathbf{G}/m_2 = \mathbf{G}/\mu$. Conversely, if @eq:nwtn-relative holds, then by @eq:nwtn-bodies $m_1\mathbf{x}_1'' = m_1 (m_2/m) \mathbf{x}'' = \mu\mathbf{x}'' = \mathbf{G}$, and in the same way $m_2\mathbf{x}_2'' = -\mu\mathbf{x}'' = -\mathbf{G}$.

For the energy, put $\mathbf{x}_i'$ from @eq:nwtn-bodies into $\frac12 m_1\lvert\mathbf{x}_1'\rvert^2 + \frac12 m_2\lvert\mathbf{x}_2'\rvert^2$. The mixed terms are $m_1 (m_2/m) \mathbf{X}' \cdot \mathbf{x}' - m_2 (m_1/m) \mathbf{X}' \cdot \mathbf{x}' = 0$. The square terms give $\frac12 m \lvert\mathbf{X}'\rvert^2$ and $\frac12 (m_1 m_2^2 + m_2 m_1^2)/m^2 \, \lvert\mathbf{x}'\rvert^2 = \frac12 \mu \lvert\mathbf{x}'\rvert^2$. The same computation with the cross product in place of the dot product gives $\mathbf{M}$.
:::

In the frame of the center of mass, $\mathbf{X} = \mathbf{0}$, and @eq:nwtn-bodies shows that the two bodies sit on opposite sides of the center of mass. Their distances from it are in the ratio $m_2 : m_1$. Each body runs on a copy of the relative orbit, scaled by $m_2/m$ or by $-m_1/m$. So every result on central fields of @sec:nwtn-central holds for $\mathbf{x}$, with $\mu$ in place of $m$.

## Gravitation

For gravitation $U = -G m_1 m_2/r$, and @eq:nwtn-relative becomes
$$ \mathbf{x}'' = -\frac{G m_1 m_2}{\mu} \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert^3} = -G(m_1 + m_2) \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert^3} . $$ {#eq:nwtn-relative-gravity}
The relative position moves as a body in the field of a fixed center of the mass $m_1 + m_2$. So the Kepler problem of @sec:nwtn-kepler, the motion of one point in the potential $-k/r$, solves the two-body problem of gravitation.

::: example ex:nwtn-two-body (Two bodies of mass ratio 3)
Let $G = 1$, $m_1 = 3/4$ and $m_2 = 1/4$. Then $m = 1$, $\mu = 3/16$ and $G(m_1 + m_2) = 1$. So $\mathbf{x}$ obeys $\mathbf{x}'' = -\mathbf{x}/\lvert\mathbf{x}\rvert^3$, the equation of the running orbit. Start with $\mathbf{x} = (1, 0)$ and $\mathbf{x}' = (0, 1.2)$, and with the center of mass at rest at $\mathbf{0}$. Then $\mathbf{x}$ runs on the running ellipse, and by @eq:nwtn-bodies
$$ \mathbf{x}_1 = \tfrac14 \mathbf{x} , \qquad \mathbf{x}_2 = -\tfrac34 \mathbf{x} . $$
The heavy body runs on an ellipse a quarter of the size of the relative orbit, and the light body on one three quarters of its size, turned by the angle $\pi$. Both ellipses have a focus at the center of mass. @fig:nwtn-two-body shows them.
:::

::: figure fig:nwtn-two-body {fig=c8-nwtn-two-body width=0.85}
Two bodies with $m_1 = 3/4$ and $m_2 = 1/4$ around their center of mass (cross), with $G = 1$. The heavy body runs on the small ellipse and the light body on the large one, three times as big. The segments join the bodies at five equal times and pass through the center of mass. The program integrates both bodies and checks that the center of mass stays at $\mathbf{0}$ to $10^{-12}$ and that $\mathbf{x}_1 - \mathbf{x}_2$ runs on the running ellipse to $10^{-6}$.
:::

::: pitfall pit:nwtn-two-body-sun (The sun moves too)
The two-body reduction is exact only for two bodies. In the solar system each planet also pulls on the others, and the sun moves around the center of mass of the whole system. The reduction gives the main term, and the pull of the other planets is a small correction.
:::

::: check chk:nwtn-two-body
1. Find the reduced mass of two equal masses $m_1 = m_2 = 1$, and the positions of the bodies in terms of $\mathbf{x}$ when $\mathbf{X} = \mathbf{0}$.
2. In @ex:nwtn-two-body, what is the largest distance of the light body from the center of mass?
3. Two bodies with $m_1 = m_2 = 1$ attract each other with $U = -1/r$. Write the equation for $\mathbf{x}$. How does it change when $m_1$ is doubled and $U$ stays the same?
:::
