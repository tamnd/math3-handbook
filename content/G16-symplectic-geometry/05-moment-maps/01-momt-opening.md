---
title: Height on a turning sphere
---

In *On the Sphere and Cylinder* Archimedes finds the area of a cap of a sphere. It is the area of a circle whose radius is the straight line from the top of the cap to the edge [@heath1897, Book I, Propositions 42 and 43]. On the unit sphere a cap of height $a$ has an edge at the height $1 - a$, and there the distance from the axis is $\sqrt{1 - (1 - a)^2}$. So the square of the straight line is $a^2 + 1 - (1 - a)^2 = 2a$, and the area of the cap is $2\pi a$. A zone is the difference of two caps. If its height is $\Delta h$, its area is $2\pi\,\Delta h$.

## The Hamiltonian of the turning

With the angle $\theta$ and the height $h$ the area form is $\sigma = d\theta \wedge dh$ (@eq:darb-sphere-area). By @ex:hflw-sphere-height the field $\partial_\theta$ of the rotation around the vertical axis is the Hamiltonian field of $h$.

::: example ex:momt-sphere (Area from a Hamiltonian)
Let $H = 2\pi h$. Its field is $2\pi\,\partial_\theta$, so its flow is a rotation with the period $1$. It is an action of the circle $\mathbb{R}/\mathbb{Z}$. The values of $H$ fill the interval $[-2\pi, 2\pi]$. Write $\sigma = \frac{d\theta}{2\pi} \wedge dH$ and integrate over $\theta$ first. For $c < c'$ the area of the set $\{ c \le H \le c' \}$ is
$$ \int_{\{c \le H \le c'\}} \sigma = c' - c . $$ {#eq:momt-zone}
This is the theorem of Archimedes. In particular the total area $4\pi$ is the length of the image of $H$.
:::

The only property that we used is the period $1$. If each level of a Hamiltonian on a surface is one orbit with the period $1$, then the strip between two nearby levels has the area $dH$. So the interval $[-2\pi, 2\pi]$ knows the area of the sphere. The ends of the interval are the values at the two poles, which do not move.

## Three axes and one map

The sphere has more symmetries. For $a \in \mathbb{R}^3$ let $h_a(u) = a \cdot u$. The rotation around the axis $a$ has the field $u \mapsto a \times u$. By symmetry it is the Hamiltonian field of $h_a$, first for a unit vector $a$ and then for each $a$, because both sides are linear in $a$. At $u$ the form is $\sigma_u(v, w) = u \cdot (v \times w)$, since $u$ is the outer normal. So
$$ \{h_a, h_b\}(u) = u \cdot \bigl( (a \times u) \times (b \times u) \bigr) = u \cdot (a \times b) = h_{a \times b}(u) . $$ {#eq:momt-sphere-bracket}
The group $SO(3)$ has the Lie algebra $\mathbb{R}^3$ with the cross product (@prop:lgp-so3-cross). Each element $a$ gives a function, and the bracket of the Lie algebra goes to the Poisson bracket. We can put the functions together. The three numbers $h_{e_1}(u), h_{e_2}(u), h_{e_3}(u)$ are the coordinates of $u$. So the map from the sphere to $\mathbb{R}^3$ that contains all functions $h_a$ is the inclusion of the sphere.

This is the pattern of the chapter. A group $G$ acts on a symplectic manifold $M$ and keeps the form. Each direction in the group gives a function on $M$. All these functions together are one map from $M$ to the dual space of the Lie algebra. For the rotations around one axis the image is an interval, and for all rotations it is a sphere.

::: example ex:momt-two-spheres (Two spheres that turn)
Let $T^2$ act on $S^2 \times S^2$ with the form $\sigma \oplus \sigma$, such that each circle turns one sphere as in @ex:momt-sphere. The two functions are $2\pi h_1$ and $2\pi h_2$. The image of $(2\pi h_1, 2\pi h_2)$ is a square with the side $4\pi$. Its area $16\pi^2$ is the volume of $S^2 \times S^2$. The four corners are the values at the four fixed points. Now let one circle turn both spheres at the same speed. Its function is $2\pi(h_1 + h_2)$, and the image is the interval $[-4\pi, 4\pi]$. The value $0$ belongs to the two fixed points where one sphere is at its top and the other at its bottom.
:::

In the first case the image is a square, and in the second case it is, up to a factor, its shadow on a diagonal. In both cases it is the convex hull of the values at the fixed points. Is this an accident? We ask the question again in @sec:momt-image, with a cloud of points for which the answer is not visible in a formula.

::: check chk:momt-opening
1. A horizontal plane divides the unit sphere into two parts, and one of them has twice the area of the other. At which heights can the plane be?
2. The circle turns the sphere twice in the time $1$. What is its Hamiltonian, and why is the area no longer the length of the image?
:::
