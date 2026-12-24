---
title: Motion as a curve
---

A motion of $N$ points is a curve in $(\mathbb{R}^3)^N$. To say which curves occur in nature we need a description of space and time that all observers share, and a law that picks the motions. This section gives both [@arnold1989, §§1-2].

## Space, time and the Galilean group

An event is a point $(t, \mathbf{x})$ of $\mathbb{R} \times \mathbb{R}^3$: a time and a place. Observers agree on the time interval $t_2 - t_1$ between two events, and on the distance $\lvert \mathbf{x}_2 - \mathbf{x}_1 \rvert$ between two simultaneous events. They do not agree on the distance between events at different times: a passenger on a train puts a cup down at one place in the train, but at two places on the ground.

::: definition def:nwtn-galilean-group (The Galilean group)
A Galilean transformation is an affine bijection of $\mathbb{R} \times \mathbb{R}^3$ that keeps the time interval between each two events and the distance between each two simultaneous events. These maps form a group under composition, the **Galilean group**.
:::

::: lean def:nwtn-galilean-group
:::

Three kinds are easy to see. Let $\mathbf{u}, \mathbf{b} \in \mathbb{R}^3$, $s \in \mathbb{R}$ and $R \in O(3)$. The uniform motion is $g_1(t, \mathbf{x}) = (t, \mathbf{x} + \mathbf{u} t)$, the shift is $g_2(t, \mathbf{x}) = (t + s, \mathbf{x} + \mathbf{b})$, and the rotation is $g_3(t, \mathbf{x}) = (t, R\mathbf{x})$, which may also reflect.

::: proposition prop:nwtn-galilean-structure (The form of a Galilean transformation)
A map $g$ of $\mathbb{R} \times \mathbb{R}^3$ is a Galilean transformation exactly when there are unique $s \in \mathbb{R}$, $\mathbf{u}, \mathbf{b} \in \mathbb{R}^3$ and $R \in O(3)$ with
$$ g(t, \mathbf{x}) = (t + s, \ R\mathbf{x} + \mathbf{u} t + \mathbf{b}) . $$ {#eq:nwtn-galilean}
So each Galilean transformation is, in exactly one way, a product $g_1 \circ g_2 \circ g_3$ of a uniform motion, a shift and a rotation.
:::

::: proof
A map of the form @eq:nwtn-galilean is affine and keeps time intervals. For two events at the time $t$ the images differ by $R(\mathbf{x}_2 - \mathbf{x}_1)$, which has the length $\lvert \mathbf{x}_2 - \mathbf{x}_1 \rvert$. Its inverse is $(t, \mathbf{x}) \mapsto (t - s, R^{\mathsf T}(\mathbf{x} - \mathbf{u}(t - s) - \mathbf{b}))$.

Conversely, an affine map has the form $g(t, \mathbf{x}) = (\alpha t + \mathbf{a} \cdot \mathbf{x} + s, \ B\mathbf{x} + \mathbf{u} t + \mathbf{b})$ with a $3 \times 3$ matrix $B$. If $g$ is Galilean, then $\alpha(t_2 - t_1) + \mathbf{a} \cdot (\mathbf{x}_2 - \mathbf{x}_1) = t_2 - t_1$ for all events, so $\alpha = 1$ and $\mathbf{a} = \mathbf{0}$. For simultaneous events the images are simultaneous at the distance $\lvert B(\mathbf{x}_2 - \mathbf{x}_1) \rvert$. So $\lvert B\mathbf{w} \rvert = \lvert \mathbf{w} \rvert$ for every $\mathbf{w}$, and $B$ is orthogonal.

The parameters are unique: $g(0, \mathbf{0}) = (s, \mathbf{b})$, $g(t, \mathbf{0})$ has the place $\mathbf{u} t + \mathbf{b}$, and $g(0, \mathbf{x})$ the place $R\mathbf{x} + \mathbf{b}$. Finally, $g_1 \circ g_2 \circ g_3 (t, \mathbf{x}) = (t + s, R\mathbf{x} + \mathbf{b} + \mathbf{u}(t + s))$. This is $g$ exactly when the shift uses $\mathbf{b} - \mathbf{u} s$ in place of $\mathbf{b}$.
:::

::: lean prop:nwtn-galilean-structure
:::

So the group has $1 + 3 + 3 + 3 = 10$ parameters, and @exr:nwtn-galilean-dimension shows that it is a manifold of dimension 10.

## Inertial frames

A frame is a choice of the coordinates $(t, \mathbf{x})$. Galileo described the cabin of a ship in calm water: inside it, no experiment shows whether the ship moves.

::: definition def:nwtn-inertial-frame (Inertial frame) {lean="none: it is a principle about nature and not a definition inside mathematics"}
Galileo's principle of relativity says that there are frames, the **inertial frames**, such that every Galilean transformation of an inertial frame is inertial. The laws of motion of a closed system have the same form in every inertial frame. A closed system is a system of points that nothing outside it acts on.
:::

The principle is a fact of experience, not a theorem. It fails on a turning carousel, where objects seem to move sideways with no cause. @fig:nwtn-galilean shows one motion in two inertial frames. The paths differ, but the accelerations agree.

::: figure fig:nwtn-galilean {fig=c8-nwtn-galilean width=1.0}
A stone at $(t, 2t - t^2/2)$ in the frame $K$, at the times $0, 0.5, \dots, 4$. In the frame $K'$, which moves with the velocity $(1.5, 0)$, it is at $(-0.5 t, 2t - t^2/2)$. The arches differ, but the acceleration $(0, -1)$ (arrows) is the same.
:::

## Newton's equations

Newton's principle of determinacy says that the positions and the velocities of all points at one time fix the whole motion. So they fix the accelerations. For $N$ points with the masses $m_i > 0$ and $\mathbf{x} = (\mathbf{x}_1, \dots, \mathbf{x}_N)$, the equations
$$ m_i \, \mathbf{x}_i'' = \mathbf{F}_i(\mathbf{x}, \mathbf{x}', t), \qquad i = 1, \dots, N , $$ {#eq:nwtn-newton}
are **Newton's equations**, and $\mathbf{F}_i$ is the force on the point $i$. Physics finds the forces by experiment, as the law of gravitation. Mathematics takes them as given.

With $\mathbf{v} = \mathbf{x}'$, @eq:nwtn-newton becomes the system $\mathbf{x}' = \mathbf{v}$, $\mathbf{v}_i' = \mathbf{F}_i/m_i$ of first order in $\mathbb{R}^{6N}$. From here on the forces are of class $C^1$, so they are locally Lipschitz. Then the theorem of Picard and Lindelöf (@thm:exu-picard-lindelof) gives exactly one solution for each initial time, position and velocity. The mathematics agrees with the principle of determinacy.

## What relativity says about the forces

Let the forces of a closed system be defined on a set of $(\mathbf{x}, \mathbf{v}, t)$ that every Galilean transformation maps to itself, with $\mathbf{x}$ and $\mathbf{v}$ for all the points together. Gravitation is defined where no two points meet. A Galilean transformation $g$ moves each event $(t, \mathbf{x}_i(t))$ of a motion to $g(t, \mathbf{x}_i(t))$. By @def:nwtn-inertial-frame the image of each motion is again a motion.

::: proposition prop:nwtn-galilean-invariance (Galilean invariance of the forces)
Let every Galilean transformation map the solutions of @eq:nwtn-newton to solutions. Then:

1. the forces do not depend on $t$;
2. they depend on the positions and the velocities only through the differences $\mathbf{x}_i - \mathbf{x}_j$ and $\mathbf{x}_i' - \mathbf{x}_j'$;
3. $\mathbf{F}_i(R\mathbf{x}, R\mathbf{v}) = R \, \mathbf{F}_i(\mathbf{x}, \mathbf{v})$ for every $R \in O(3)$, where $R$ acts on each point.
:::

::: proof
Let $g$ have the parameters of @eq:nwtn-galilean. The image of a solution is $\mathbf{y}_i(t + s) = R\mathbf{x}_i(t) + \mathbf{u} t + \mathbf{b}$. Then $\mathbf{y}_i' = R\mathbf{x}_i' + \mathbf{u}$ and $\mathbf{y}_i'' = R\mathbf{x}_i''$. Since $\mathbf{y}$ is a solution,
$$ R \, \mathbf{F}_i(\mathbf{x}, \mathbf{x}', t) = \mathbf{F}_i(R\mathbf{x} + \mathbf{u} t + \mathbf{b}, \ R\mathbf{x}' + \mathbf{u}, \ t + s) . $$
By @thm:exu-picard-lindelof a solution passes through each $(\mathbf{x}, \mathbf{v})$ at each time $t$, so this holds on the whole set. With $R = I$ and $\mathbf{u} = \mathbf{b} = \mathbf{0}$ we get part 1. With $R = I$, $s = 0$, $\mathbf{u} = \mathbf{0}$ and $\mathbf{b} = -\mathbf{x}_1$, the forces equal their values at the points $\mathbf{x}_j - \mathbf{x}_1$. With $t = 0$, $\mathbf{b} = \mathbf{0}$ and $\mathbf{u} = -\mathbf{v}_1$ the same holds for the velocities. This is part 2. Part 3 is the case $s = 0$, $\mathbf{u} = \mathbf{b} = \mathbf{0}$.
:::

::: lean prop:nwtn-galilean-invariance
:::

::: example ex:nwtn-inertia (One point in empty space)
For one point there are no differences, so the force $\mathbf{F}$ is a constant vector. By part 3 with $R = -I$, $-\mathbf{F} = \mathbf{F}$, so $\mathbf{F} = \mathbf{0}$. The point moves on a line at a constant speed. This is Galileo's law of inertia, Newton's first law.
:::

::: pitfall pit:nwtn-frame-earth (The earth is not an exact inertial frame)
The ground turns once a day, so a frame tied to it is not inertial. For short and slow motions the error is small. This chapter uses inertial frames only.
:::

::: check chk:nwtn-opening
1. Is $(t, \mathbf{x}) \mapsto (2t, \mathbf{x})$ a Galilean transformation? Is $(t, \mathbf{x}) \mapsto (t, \mathbf{x} + (t^2, 0, 0))$?
2. Do the maps $(t, \mathbf{x}) \mapsto (t + 1, \mathbf{x})$ and $(t, \mathbf{x}) \mapsto (t, \mathbf{x} + \mathbf{u} t)$ commute?
3. Can a single point feel the force $-\mathbf{x}$ in every inertial frame?
:::
