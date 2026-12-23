---
title: The two-body problem
---

The sun is not a fixed center: each planet pulls it as it pulls the planet. This section splits the motion of two bodies into a uniform motion of their center of mass and the motion of one body in a fixed central field [@arnold1989, §10], [@landau1976, §13].

The **two-body problem** is the motion of two points of masses $m_1, m_2 > 0$ with a potential energy $U(r)$ of class $C^2$, where $r = \lvert \mathbf{x}_1 - \mathbf{x}_2 \rvert > 0$:
$$ m_1 \mathbf{x}_1'' = -U'(r) \frac{\mathbf{x}_1 - \mathbf{x}_2}{r} , \qquad m_2 \mathbf{x}_2'' = -U'(r) \frac{\mathbf{x}_2 - \mathbf{x}_1}{r} . $$ {#eq:nwtn-two-body}
The forces are equal and opposite, as Newton's third law says.

::: definition def:nwtn-reduced-mass (Reduced mass)
The **reduced mass** of two points with the masses $m_1$ and $m_2$ is $\mu = m_1 m_2/(m_1 + m_2)$, so that $1/\mu = 1/m_1 + 1/m_2$.
:::

::: lean def:nwtn-reduced-mass
:::

The reduced mass is smaller than both masses. For a planet and the sun, $\mu$ is close to the mass of the planet.

::: theorem thm:nwtn-two-body (Reduction of the two-body problem)
Let $m = m_1 + m_2$, let $\mathbf{X} = (m_1\mathbf{x}_1 + m_2\mathbf{x}_2)/m$ and $\mathbf{x} = \mathbf{x}_1 - \mathbf{x}_2$. Then $(\mathbf{x}_1, \mathbf{x}_2)$ solves @eq:nwtn-two-body exactly when
$$ \mathbf{X}'' = \mathbf{0} \qquad \text{and} \qquad \mu \, \mathbf{x}'' = -U'(\lvert \mathbf{x} \rvert) \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert} . $$ {#eq:nwtn-relative}
So the center of mass moves uniformly, and $\mathbf{x}$ moves as one point of mass $\mu$ in the central field with the potential energy $U$. The bodies are at
$$ \mathbf{x}_1 = \mathbf{X} + \frac{m_2}{m} \mathbf{x} , \qquad \mathbf{x}_2 = \mathbf{X} - \frac{m_1}{m} \mathbf{x} , $$ {#eq:nwtn-bodies}
and the energy is $E = \frac12 m \lvert \mathbf{X}' \rvert^2 + \frac12 \mu \lvert \mathbf{x}' \rvert^2 + U(\lvert \mathbf{x} \rvert)$.
:::

::: proof
A direct computation checks @eq:nwtn-bodies. Let $\mathbf{G} = -U'(r)\mathbf{x}/r$, so that @eq:nwtn-two-body says $m_1\mathbf{x}_1'' = \mathbf{G}$ and $m_2\mathbf{x}_2'' = -\mathbf{G}$. If these hold, then $m\mathbf{X}'' = \mathbf{G} - \mathbf{G} = \mathbf{0}$ and $\mathbf{x}'' = \mathbf{G}/m_1 + \mathbf{G}/m_2 = \mathbf{G}/\mu$. Conversely, if @eq:nwtn-relative holds, then by @eq:nwtn-bodies $m_1\mathbf{x}_1'' = (m_1 m_2/m) \mathbf{x}'' = \mathbf{G}$ and $m_2\mathbf{x}_2'' = -\mu\mathbf{x}'' = -\mathbf{G}$.

For the energy, put @eq:nwtn-bodies into $\frac12 m_1\lvert\mathbf{x}_1'\rvert^2 + \frac12 m_2\lvert\mathbf{x}_2'\rvert^2$. The mixed terms $\pm (m_1 m_2/m) \mathbf{X}' \cdot \mathbf{x}'$ cancel, and $(m_1 m_2^2 + m_2 m_1^2)/m^2 = \mu$.
:::

::: lean thm:nwtn-two-body
:::

In the frame of the center of mass, $\mathbf{X} = \mathbf{0}$, and the two bodies run on copies of the relative orbit, scaled by $m_2/m$ and by $-m_1/m$. So the results of @sec:nwtn-central hold for $\mathbf{x}$, with $\mu$ in place of $m$.

For gravitation, $U = -G m_1 m_2/r$, and @eq:nwtn-relative becomes
$$ \mathbf{x}'' = -G(m_1 + m_2) \frac{\mathbf{x}}{\lvert \mathbf{x} \rvert^3} . $$ {#eq:nwtn-relative-gravity}
The relative position moves as a body in the field of a fixed center of the mass $m_1 + m_2$. This is the Kepler problem of @sec:nwtn-kepler.

::: example ex:nwtn-two-body (Two bodies of mass ratio 3)
Let $G = 1$, $m_1 = 3/4$ and $m_2 = 1/4$. Then $\mu = 3/16$ and $G(m_1 + m_2) = 1$, so $\mathbf{x}$ obeys the equation of the running orbit. Start with $\mathbf{x} = (1, 0)$, $\mathbf{x}' = (0, 1.2)$ and the center of mass at rest at $\mathbf{0}$. Then $\mathbf{x}$ runs on the running ellipse, and $\mathbf{x}_1 = \frac14 \mathbf{x}$, $\mathbf{x}_2 = -\frac34 \mathbf{x}$. The heavy body runs on an ellipse a third of the size of the ellipse of the light body, on the other side. Both have a focus at the center of mass, as @fig:nwtn-two-body shows.
:::

::: figure fig:nwtn-two-body {fig=c8-nwtn-two-body width=0.85}
Two bodies with $m_1 = 3/4$ and $m_2 = 1/4$ around their center of mass (cross). The segments join the bodies at five equal times and pass through the center of mass. In a Runge-Kutta run the center of mass stays at $\mathbf{0}$ to $10^{-12}$, and $\mathbf{x}_1 - \mathbf{x}_2$ stays on the running ellipse to $10^{-6}$.
:::

::: pitfall pit:nwtn-two-body-sun (Two bodies, not more)
The reduction is exact only for two bodies. In the solar system the planets also pull on each other, and the sun moves around the center of mass of the whole system. The two-body orbit is the main term, and the other planets add a small correction.
:::

::: check chk:nwtn-two-body
1. Find the reduced mass of two unit masses, and their positions in terms of $\mathbf{x}$ when $\mathbf{X} = \mathbf{0}$.
2. In @ex:nwtn-two-body, what is the largest distance of the light body from the center of mass?
3. Two unit masses attract each other with $U = -1/r$. Write the equation for $\mathbf{x}$. How does it change when $m_1$ is doubled and $U$ stays the same?
:::
