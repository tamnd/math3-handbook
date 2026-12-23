---
title: A random rotation
---

Each rotation of $\mathbb{R}^3$ is a turn $R(\mathbf{n}, \theta)$ about a unit vector $\mathbf{n}$ by an angle $\theta \in [0, \pi]$. We want to choose a rotation at random. The choice should be fair: if a friend multiplies each result by one fixed rotation $h$, the statistics of the results stay the same.

**A first try.** Choose $\mathbf{n}$ uniformly on the sphere $S^2$, and $\theta$ uniformly on $[0, \pi]$. An angle of at most $10^\circ$ then has the probability $1/18 \approx 0.0556$. Now let $h$ be the turn by $90^\circ$ about the vertical axis, and look at the products $hg$. The product $hg$ has an angle of at most $10^\circ$ exactly if $g$ is $h^{-1}$ times a turn by at most $10^\circ$. So $g$ must be close to $h^{-1}$, with an angle between $80^\circ$ and $100^\circ$ and an axis near the vertical one. For this the axis must be in a small part of the sphere, and the probability is only about $0.00028$. The multiplication by $h$ changes the statistics, and the choice is not fair.

**A fair choice.** We go to the unit quaternions. By @thm:lgp-su2-so3 there is a homomorphism $\rho$ from $S^3$ onto $SO(3)$, and
$$ \rho(q) = R(\mathbf{n}, \theta) \qquad \text{for } q = \cos\tfrac{\theta}{2} + \sin\tfrac{\theta}{2} \, \mathbf{n} . $$ {#eq:lhaa-quaternion}
Choose $q$ uniformly on $S^3$, that is, by the surface measure $\sigma$ of the sphere divided by its total mass $2\pi^2$. For a unit quaternion $p$ the map $q \mapsto pq$ is linear on $\mathbb{R}^4$ and preserves the length. So it preserves $\sigma$ (@thm:cvar-polar). Hence $pq$ has the same law as $q$, and $\rho(p)\rho(q)$ has the same law as $\rho(q)$. Each $h \in SO(3)$ is some $\rho(p)$, so this choice is fair.

::: example ex:lhaa-angle (The angle of a random rotation)
Which law does the angle have? Let $\psi = \theta/2$. The points $q = \cos\psi + \sin\psi \, \mathbf{n}$ of $S^3$ with a fixed $\psi \in (0, \pi)$ form a sphere of radius $\sin\psi$ and of area $4\pi\sin^2\psi$. The curves with a fixed $\mathbf{n}$ cross these spheres at a right angle with speed $1$. So the part of $S^3$ between $\psi$ and $\psi + d\psi$ has the measure $4\pi\sin^2\psi \, d\psi$, and the density of $\psi$ is $\frac{2}{\pi}\sin^2\psi$ on $[0, \pi]$.

If $2\psi > \pi$, then the turn by $2\psi$ about $\mathbf{n}$ is the turn by $2\pi - 2\psi$ about $-\mathbf{n}$. So the angle $\theta \in [0, \pi]$ comes from $\psi = \theta/2$ and from $\psi = \pi - \theta/2$. Its density is
$$ 2 \cdot \tfrac12 \cdot \tfrac{2}{\pi}\sin^2\tfrac{\theta}{2} = \frac{1 - \cos\theta}{\pi} , \qquad 0 \le \theta \le \pi . $$ {#eq:lhaa-angle}
Hence the angle is at most $t$ with the probability $(t - \sin t)/\pi$. For $t = 10^\circ = 0.174533$ this is $0.000282$, and not $0.0556$. The mean angle is
$$ \frac{1}{\pi}\int_0^\pi \theta(1 - \cos\theta) \, d\theta = \frac{\pi}{2} + \frac{2}{\pi} \approx 2.2074 , $$
which is $126.48^\circ$.
:::

By the symmetry of the formula in $\mathbf{n}$ the axis is uniform on the sphere, and the axis and the angle are independent. So the first try had the correct axis and a wrong angle. The group $SO(3)$ has more room at large angles, as a sphere of radius $\theta$ in $\mathbb{R}^3$ has more room if $\theta$ is large.

Is there another fair law? The next section shows that there is only one, and it finds such a measure on each Lie group. We need two tools from earlier volumes. A differential form of top degree that is invariant gives the measure, and Fubini's theorem gives the uniqueness.

::: check chk:lhaa-opening
1. With the fair law, is an angle larger than $90^\circ$ more likely than a smaller one? Find the probability.
2. Which random points $q \in S^3$ give a rotation with an angle of at most $10^\circ$?
3. Let the friend multiply from the right, $gh$ in place of $hg$. Is the choice by $S^3$ still fair?
:::
