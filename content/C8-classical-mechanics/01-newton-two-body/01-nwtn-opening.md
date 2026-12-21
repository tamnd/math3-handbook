---
title: Motion as a curve
---

A motion of a point is a curve $t \mapsto \mathbf{x}(t)$ in $\mathbb{R}^3$, and a motion of $N$ points is a curve in $(\mathbb{R}^3)^N$. To say which curves occur in nature we need two things: a description of space and time that all observers share, and a law that picks the motions among all curves. This section gives both, following Arnold [@arnold1989, §§1-2].

## Space, time and the Galilean group

An event is a point $(t, \mathbf{x})$ of $\mathbb{R} \times \mathbb{R}^3$: a time and a place. Two events are simultaneous when they have the same time. Observers agree on two measurements: the time interval $t_2 - t_1$ between two events, and the distance $\lvert \mathbf{x}_2 - \mathbf{x}_1 \rvert$ between two simultaneous events. They do not agree on the distance between events at different times. A passenger who drinks coffee on a train puts the cup down at the same place in the train, but at different places on the ground.

::: definition def:nwtn-galilean-group (The Galilean group)
A Galilean transformation is an affine bijection $g$ of $\mathbb{R} \times \mathbb{R}^3$ that keeps the time interval between each two events and the distance between each two simultaneous events. The Galilean transformations form a group under composition, the **Galilean group**.
:::

The inverse of such a map and the composite of two of them keep the same two measurements, so they do form a group. Three kinds of Galilean transformations are easy to see. Let $\mathbf{u}, \mathbf{b} \in \mathbb{R}^3$, $s \in \mathbb{R}$ and $R \in O(3)$, an orthogonal matrix.

1. The uniform motion $g_1(t, \mathbf{x}) = (t, \mathbf{x} + \mathbf{u} t)$, the view from a frame that moves with the velocity $-\mathbf{u}$.
2. The shift $g_2(t, \mathbf{x}) = (t + s, \mathbf{x} + \mathbf{b})$ in time and space.
3. The rotation $g_3(t, \mathbf{x}) = (t, R\mathbf{x})$, which may also reflect.

::: proposition prop:nwtn-galilean-structure (The form of a Galilean transformation)
A map $g \colon \mathbb{R} \times \mathbb{R}^3 \to \mathbb{R} \times \mathbb{R}^3$ is a Galilean transformation exactly when there are $s \in \mathbb{R}$, $\mathbf{u}, \mathbf{b} \in \mathbb{R}^3$ and $R \in O(3)$ with
$$ g(t, \mathbf{x}) = (t + s, \ R\mathbf{x} + \mathbf{u} t + \mathbf{b}) . $$ {#eq:nwtn-galilean}
These four parameters are unique. So each Galilean transformation is, in exactly one way, a product $g_1 \circ g_2 \circ g_3$ of a uniform motion, a shift and a rotation.
:::

::: proof
A map of the form @eq:nwtn-galilean is affine. Its time part changes all times by $s$, so it keeps time intervals. For two simultaneous events at the time $t$ the difference of the images is $R(\mathbf{x}_2 - \mathbf{x}_1)$, which has the length $\lvert \mathbf{x}_2 - \mathbf{x}_1 \rvert$. It is a bijection, with the inverse $(t, \mathbf{x}) \mapsto (t - s, R^{\mathsf T}(\mathbf{x} - \mathbf{u}(t - s) - \mathbf{b}))$.

Conversely, let $g$ be Galilean. An affine map has the form $g(t, \mathbf{x}) = (\alpha t + \mathbf{a} \cdot \mathbf{x} + s, \ B\mathbf{x} + \mathbf{u} t + \mathbf{b})$ with numbers $\alpha, s$, vectors $\mathbf{a}, \mathbf{u}, \mathbf{b}$ and a $3 \times 3$ matrix $B$. The time interval between the images of $(t_1, \mathbf{x}_1)$ and $(t_2, \mathbf{x}_2)$ is $\alpha(t_2 - t_1) + \mathbf{a} \cdot (\mathbf{x}_2 - \mathbf{x}_1)$. It equals $t_2 - t_1$ for all events, so $\alpha = 1$ and $\mathbf{a} = \mathbf{0}$. For simultaneous events the images are simultaneous, and their distance is $\lvert B(\mathbf{x}_2 - \mathbf{x}_1) \rvert$. So $\lvert B\mathbf{w} \rvert = \lvert \mathbf{w} \rvert$ for every $\mathbf{w}$, and $B$ is orthogonal.

The parameters are unique: $s$ is the time of $g(0, \mathbf{0})$, $\mathbf{b}$ its place, $\mathbf{u} t + \mathbf{b}$ the place of $g(t, \mathbf{0})$, and $R\mathbf{x} + \mathbf{b}$ the place of $g(0, \mathbf{x})$. Finally, $g_1 \circ g_2 \circ g_3 (t, \mathbf{x}) = (t + s, R\mathbf{x} + \mathbf{b} + \mathbf{u}(t + s))$. This is $g$ when the shift $g_2$ uses $\mathbf{b} - \mathbf{u} s$ in place of $\mathbf{b}$, and by uniqueness only this choice works.
:::

The group is a manifold of dimension $1 + 3 + 3 + 3 = 10$, as @exr:nwtn-galilean-dimension shows. Its subgroup of shifts and rotations is the group of Euclidean motions of space, together with the shifts of time.

## Inertial frames

A frame is a choice of the coordinates $(t, \mathbf{x})$ of space and time. A Galilean transformation turns one frame into another one. Galileo described the cabin of a ship in calm water: inside, no experiment shows whether the ship moves. The next definition turns this experience into a rule.

::: definition def:nwtn-inertial-frame (Inertial frame)
Galileo's principle of relativity says that there are frames, the **inertial frames**, with two properties.

1. Every frame that a Galilean transformation makes from an inertial frame is inertial.
2. The laws of motion of a closed system have the same form in every inertial frame.

A closed system is a system of points that nothing outside it acts on.
:::

The principle is a fact of experience, not a theorem. It holds to high accuracy in a frame tied to the distant stars, and it fails on a turning carousel, where objects seem to move sideways with no cause. @fig:nwtn-galilean shows one motion in two inertial frames. The paths differ, but the accelerations agree.

::: figure fig:nwtn-galilean {fig=c8-nwtn-galilean width=1.0}
A stone with $\mathbf{x}(t) = (t, 2t - t^2/2)$ in the frame $K$, at the times $0, 0.5, \dots, 4$. The frame $K'$ moves with the velocity $(1.5, 0)$, and there the stone has $\mathbf{x}'(t) = (-0.5 t, 2t - t^2/2)$. The two arches differ, but the arrows, the acceleration $(0, -1)$, are the same in both frames.
:::

## Newton's equations

Newton's principle of determinacy is the second fact of experience. The positions and the velocities of all points of a system at one time fix the whole motion. In particular they fix the accelerations, so there is a function $\mathbf{F}$ with $\mathbf{x}'' = \mathbf{F}(\mathbf{x}, \mathbf{x}', t)$ along every motion.

For a system of $N$ points with the positions $\mathbf{x}_1, \dots, \mathbf{x}_N$ and the masses $m_1, \dots, m_N > 0$, we write $\mathbf{x} = (\mathbf{x}_1, \dots, \mathbf{x}_N) \in (\mathbb{R}^3)^N$. The equations
$$ m_i \, \mathbf{x}_i'' = \mathbf{F}_i(\mathbf{x}, \mathbf{x}', t), \qquad i = 1, \dots, N , $$ {#eq:nwtn-newton}
are **Newton's equations** of the system, and $\mathbf{F}_i$ is the force on the point $i$. Physics finds the force by experiment, as the law of gravitation. Mathematics takes it as given.

With the velocity $\mathbf{v} = \mathbf{x}'$ as a new unknown, @eq:nwtn-newton becomes the system of first order $\mathbf{x}' = \mathbf{v}$, $\mathbf{v}_i' = \mathbf{F}_i(\mathbf{x}, \mathbf{v}, t)/m_i$ in $\mathbb{R}^{6N}$. When the forces are continuous and locally Lipschitz in $(\mathbf{x}, \mathbf{v})$, the theorem of Picard and Lindelöf (@thm:exu-picard-lindelof) gives exactly one solution for each initial time, position and velocity, on some interval around the initial time. So the mathematics agrees with the principle of determinacy. From here on the forces are of class $C^1$, which makes them locally Lipschitz.

## What relativity says about the forces

Let the forces $\mathbf{F}_i$ of a closed system be defined for all $(\mathbf{x}, \mathbf{v}, t)$ and of class $C^1$. A Galilean transformation $g$ acts on a motion of $N$ points: it moves each event $(t, \mathbf{x}_i(t))$ to $g(t, \mathbf{x}_i(t))$. Part 2 of @def:nwtn-inertial-frame says that the image of each motion is again a motion. In other words, the solutions of @eq:nwtn-newton form a set that every Galilean transformation maps to itself.

::: proposition prop:nwtn-galilean-invariance (Galilean invariance of the forces)
Let the set of the solutions of @eq:nwtn-newton be invariant under the Galilean group. Then:

1. the forces do not depend on $t$;
2. they depend on the positions and the velocities only through the differences $\mathbf{x}_i - \mathbf{x}_j$ and $\mathbf{x}_i' - \mathbf{x}_j'$;
3. for every $R \in O(3)$, $\mathbf{F}_i(R\mathbf{x}, R\mathbf{v}) = R \, \mathbf{F}_i(\mathbf{x}, \mathbf{v})$, where $R$ acts on each point.
:::

::: proof
Let $g$ have the parameters $s, \mathbf{u}, \mathbf{b}, R$ of @eq:nwtn-galilean, and let $\mathbf{x}$ be a solution. The image of its graph is the graph of $\mathbf{y}_i(\tau) = R\mathbf{x}_i(\tau - s) + \mathbf{u}(\tau - s) + \mathbf{b}$, with the new time $\tau = t + s$. Then $\mathbf{y}_i' = R\mathbf{x}_i' + \mathbf{u}$ and $\mathbf{y}_i'' = R\mathbf{x}_i''$. Since $\mathbf{y}$ is a solution,
$$ R \, \mathbf{F}_i(\mathbf{x}, \mathbf{x}', t) = \mathbf{F}_i(R\mathbf{x} + \mathbf{u} t + \mathbf{b}, \ R\mathbf{x}' + \mathbf{u}, \ t + s) $$
at each time $t$, where $R$, $\mathbf{u}$ and $\mathbf{b}$ act on each point. By the theorem of Picard and Lindelöf, a solution passes through each given $(\mathbf{x}, \mathbf{v})$ at each given time $t$. So this identity holds for all $(\mathbf{x}, \mathbf{v}, t)$.

Take $R = I$ and $\mathbf{u} = \mathbf{b} = \mathbf{0}$: then $\mathbf{F}_i(\mathbf{x}, \mathbf{v}, t) = \mathbf{F}_i(\mathbf{x}, \mathbf{v}, t + s)$ for every $s$, which is part 1. Take $R = I$, $s = 0$, $\mathbf{u} = \mathbf{0}$ and $\mathbf{b} = -\mathbf{x}_1$. Then $\mathbf{F}_i(\mathbf{x}, \mathbf{v})$ equals its value at the points $\mathbf{x}_j - \mathbf{x}_1$. With $\mathbf{b} = \mathbf{0}$, $t = 0$ and $\mathbf{u} = -\mathbf{v}_1$ the same holds for the velocities, which is part 2. Part 3 is the case $s = 0$, $\mathbf{u} = \mathbf{b} = \mathbf{0}$.
:::

::: example ex:nwtn-inertia (One point alone in the world)
For a closed system of one point there are no differences, so by part 2 the force $\mathbf{F}$ is a constant vector. By part 3, $R\mathbf{F} = \mathbf{F}$ for every orthogonal $R$, and $R = -I$ gives $\mathbf{F} = \mathbf{0}$. So $\mathbf{x}'' = \mathbf{0}$, and the point moves on a line at a constant speed. This is Galileo's law of inertia, and Newton's first law.
:::

For two points the same argument shows that the force on each point is a function of $\mathbf{x}_1 - \mathbf{x}_2$ and $\mathbf{x}_1' - \mathbf{x}_2'$ that turns with the rotations. Gravity is such a force, and @sec:nwtn-two-body solves its motion.

::: pitfall pit:nwtn-frame-earth (The earth is not quite an inertial frame)
The ground turns once a day, so a frame tied to it is not inertial. On short and slow motions the error is small, and the problems of this chapter use inertial frames. A large pendulum swung for hours shows the turning of the earth. Chapter 2 treats such a frame.
:::

::: check chk:nwtn-opening
1. Is $(t, \mathbf{x}) \mapsto (2t, \mathbf{x})$ a Galilean transformation? Is $(t, \mathbf{x}) \mapsto (t, \mathbf{x} + (t^2, 0, 0))$?
2. Write the composite of $(t, \mathbf{x}) \mapsto (t + 1, \mathbf{x})$ and $(t, \mathbf{x}) \mapsto (t, \mathbf{x} + \mathbf{u} t)$ in both orders in the form @eq:nwtn-galilean. Do the two maps commute?
3. Can a closed system of one point feel the force $\mathbf{F} = -\mathbf{x}$ in every inertial frame?
:::
