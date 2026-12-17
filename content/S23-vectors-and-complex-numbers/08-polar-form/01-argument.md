---
title: The argument
---

A point of the plane has two coordinates. We can also find it from its distance to the origin and its direction from the origin. For a complex number $z = a + bi$ the distance to $0$ is the [[modulus|modulus]] $|z| = \sqrt{a^2 + b^2}$ of Chapter 7. In this section we measure the direction.

We measure an angle from the positive real axis, counterclockwise, in radians. A negative angle turns clockwise. The angle $\theta$ gives the point $\cos\theta + i\sin\theta$ on the unit circle. When $z \ne 0$, the number $z/|z|$ has modulus $1$, so it also lies on the unit circle. It is the point where the ray from $0$ through $z$ meets the circle.

::: definition def:polar-argument (Argument)
Let $z = a + bi$ be a complex number with $z \ne 0$. An **argument** of $z$ is a real number $\theta$ such that
$$ \cos\theta = \frac{a}{|z|} \quad\text{and}\quad \sin\theta = \frac{b}{|z|}. $$
:::

::: lean def:polar-argument
:::

So $\theta$ is an argument of $z$ when the ray from $0$ at the angle $\theta$ passes through $z$. Each $z \ne 0$ has an argument, because $z/|z|$ is a point of the unit circle, and each point of the unit circle is $\cos\theta + i\sin\theta$ for some angle $\theta$. The number $0$ has no argument: it has no direction.

An argument is not unique. The sine and the cosine do not change when we add $2\pi$ to the angle, so with $\theta$ the numbers $\theta + 2\pi$, $\theta - 2\pi$, $\theta + 4\pi$, and so on, are arguments too (@fig:polar-argument). Conversely, two angles with the same sine and the same cosine give the same point of the unit circle, so they differ by an integer number of full turns. So the arguments of $z$ are exactly the numbers $\theta + 2\pi k$, where $k$ is an integer.

::: figure fig:polar-argument {fig=s23-polar-argument width=0.95}
Three arguments of $z = -1 + \sqrt{3}\,i$. (a) The turn through $2\pi/3$. (b) One full turn more, $2\pi/3 + 2\pi$. (c) The clockwise turn $-4\pi/3$. All three turns end on the same ray.
:::

## The principal argument

To have one number for each $z$, we choose one argument.

::: definition def:polar-principal-argument (Principal argument)
Let $z \ne 0$. The **principal argument** of $z$, written $\arg z$, is the argument $\theta$ of $z$ with $-\pi < \theta \le \pi$.
:::

::: lean def:polar-principal-argument
:::

There is exactly one such argument. The arguments of $z$ are spaced $2\pi$ apart, and the interval $(-\pi, \pi]$ has the length $2\pi$ and contains only one of its two ends. The upper half plane gives the principal arguments from $0$ to $\pi$, and the lower half plane gives those between $-\pi$ and $0$. On the negative real axis the principal argument is $\pi$, not $-\pi$.

::: example ex:polar-four-quadrants
The four numbers on the axes have $\arg 1 = 0$, $\arg i = \pi/2$, $\arg(-1) = \pi$ and $\arg(-i) = -\pi/2$.

The four numbers $\pm 2 \pm 2i$ have modulus $2\sqrt{2}$, and each lies on a diagonal of the axes (@fig:polar-quadrants). So $\arg(2 + 2i) = \pi/4$ and $\arg(-2 + 2i) = 3\pi/4$. In the lower half plane we turn clockwise: $\arg(-2 - 2i) = -3\pi/4$ and $\arg(2 - 2i) = -\pi/4$.
:::

::: figure fig:polar-quadrants {fig=s23-polar-quadrants width=0.55}
The principal arguments of $\pm 2 \pm 2i$. Above the real axis they are positive, below it they are negative. On the negative real axis, drawn in colour, the principal argument is $\pi$.
:::

## Computing the principal argument

For $z = a + bi$ with $a \ne 0$, an argument $\theta$ has $\tan\theta = \sin\theta / \cos\theta = b/a$. The arctangent gives one angle with this tangent, between $-\pi/2$ and $\pi/2$. It is the right angle only when $z$ lies to the right of the imaginary axis.

::: proposition prop:polar-arg-formula (The principal argument from the arctangent)
Let $z = a + bi$ with $z \ne 0$. Then
$$ \arg z = \begin{cases} \arctan(b/a) & \text{if } a > 0, \\ \arctan(b/a) + \pi & \text{if } a < 0 \text{ and } b \ge 0, \\ \arctan(b/a) - \pi & \text{if } a < 0 \text{ and } b < 0, \\ \pi/2 & \text{if } a = 0 \text{ and } b > 0, \\ -\pi/2 & \text{if } a = 0 \text{ and } b < 0. \end{cases} $$ {#eq:polar-arg-formula}
:::

::: lean prop:polar-arg-formula
:::

The plan of the proof: first show the case $a > 0$ with the identity $1 + \tan^2\theta = 1/\cos^2\theta$. Then get the case $a < 0$ from $-z$, which lies to the right.

::: proof
Let $a > 0$ and $\theta = \arctan(b/a)$. Then $-\pi/2 < \theta < \pi/2$, so $\cos\theta > 0$, and
$$ \cos\theta = \frac{1}{\sqrt{1 + \tan^2\theta}} = \frac{1}{\sqrt{1 + b^2/a^2}} = \frac{a}{\sqrt{a^2 + b^2}} = \frac{a}{|z|}. $$
Also $\sin\theta = \tan\theta\cos\theta = (b/a)(a/|z|) = b/|z|$. So $\theta$ is an argument of $z$, and it lies in $(-\pi, \pi]$.

Let $a < 0$. The number $-z = -a - bi$ has the positive real part $-a$, and $(-b)/(-a) = b/a$. By the first case, $\theta = \arctan(b/a)$ is an argument of $-z$. Since $\cos(\theta \pm \pi) = -\cos\theta$ and $\sin(\theta \pm \pi) = -\sin\theta$, both $\theta + \pi$ and $\theta - \pi$ are arguments of $z$. If $b \ge 0$, then $b/a \le 0$, so $-\pi/2 < \theta \le 0$ and $\theta + \pi$ lies in $(\pi/2, \pi]$. If $b < 0$, then $b/a > 0$, so $0 < \theta < \pi/2$ and $\theta - \pi$ lies in $(-\pi, -\pi/2)$.

Let $a = 0$. Then $z = bi$, and $\cos\theta = 0$ with $\sin\theta = b/|b|$ gives $\theta = \pi/2$ for $b > 0$ and $\theta = -\pi/2$ for $b < 0$.
:::

::: example ex:polar-arg-compute
For $z = -3 + 4i$ we have $a < 0$ and $b \ge 0$, so $\arg z = \arctan(-4/3) + \pi \approx -0.927 + 3.142 = 2.214$, about $126.9^\circ$. For $z = -3 - 4i$ we have $a < 0$ and $b < 0$, so $\arg z = \arctan(4/3) - \pi \approx 0.927 - 3.142 = -2.214$.
:::

::: pitfall pit:polar-arg-range (The range of the argument)
Three errors come from the range $(-\pi, \pi]$.

1. Some books and calculators use the range $[0, 2\pi)$ instead. There $\arg(-i) = 3\pi/2$, and in this book $\arg(-i) = -\pi/2$. Both angles give the same ray. Always say which range you use.
2. The arctangent gives only angles between $-\pi/2$ and $\pi/2$. For $-1 - i$ we have $b/a = 1$ and $\arctan 1 = \pi/4$, but $-1 - i$ lies in the third quadrant, and $\arg(-1 - i) = -3\pi/4$ (@fig:polar-arctan). Find the quadrant first, then use @eq:polar-arg-formula.
3. The sum $\arg z + \arg w$ can leave the range. Then it is not $\arg(zw)$, although it is an argument of $zw$. @rem:polar-arg-product in Section 3 gives an example and the correct rule.
:::

::: figure fig:polar-arctan {fig=s23-polar-arctan width=0.5}
The numbers $1 + i$ and $-1 - i$ lie on one line through $0$, so $b/a = 1$ for both. The arctangent gives $\pi/4$ for both, but $\arg(-1 - i) = -3\pi/4$.
:::

::: check chk:polar-argument
1. Find $\arg(3i)$, $\arg(-5)$ and $\arg(1 - i)$.
2. Find $\arg(-1 + \sqrt{3}\,i)$.
3. A friend writes $\arg(-2) = -\pi$. Is this correct?
4. Give three different arguments of $i$.
:::
