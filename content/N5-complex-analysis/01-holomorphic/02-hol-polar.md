---
title: Polar form and roots
---

A nonzero complex number $z$ has the modulus $|z|$ and a direction $z/|z|$ on the unit circle. N1 describes each point of the unit circle by an angle (@prop:elem-circle). With an angle the product of complex numbers gets a picture: moduli multiply and angles add.

## The argument

::: definition def:hol-argument (Argument)
Let $z \neq 0$. A real number $\theta$ with
$$ z = |z| (\cos\theta + i \sin\theta) $$ {#eq:hol-polar}
is an **argument of a complex number** $z$. We write $\arg z$ for the set of all arguments of $z$. The form @eq:hol-polar is the polar form of $z$.
:::

::: lean def:hol-argument
:::

By @prop:elem-circle the point $z/|z|$ of the unit circle is $\cos\theta + i \sin\theta$ for exactly one $\theta \in [0, 2\pi)$. Since the sine and the cosine have the period $2\pi$ and no smaller one, the set $\arg z$ is $\theta + 2\pi\mathbb{Z}$. So the argument is a set of angles, not one angle. The number $0$ has no argument. In the [[polar-coordinates]] of N2, $|z|$ is the radius $r$ and each argument is an angle $\theta$ with $z = (r\cos\theta, r\sin\theta)$.

::: definition def:hol-principal-arg (Principal argument)
The **principal argument** $\operatorname{Arg} z$ of $z \neq 0$ is the argument of $z$ in the interval $(-\pi, \pi]$.
:::

::: lean def:hol-principal-arg
:::

For example $\operatorname{Arg} i = \pi/2$, $\operatorname{Arg}(-1) = \pi$ and $\operatorname{Arg}(1 - i) = -\pi/4$, and $\arg(1 - i) = -\pi/4 + 2\pi\mathbb{Z}$.

## Products and powers

::: proposition prop:hol-polar-product (Products in polar form)
Let $z = |z|(\cos\theta + i\sin\theta)$ and $w = |w|(\cos\varphi + i\sin\varphi)$. Then
$$ zw = |z||w| \big( \cos(\theta + \varphi) + i \sin(\theta + \varphi) \big) . $$
So $\theta + \varphi$ is an argument of $zw$, and $\arg(zw) = \arg z + \arg w$ as sets.
:::

::: proof
Multiply out with @eq:hol-product. The real part of $(\cos\theta + i\sin\theta)(\cos\varphi + i\sin\varphi)$ is $\cos\theta\cos\varphi - \sin\theta\sin\varphi = \cos(\theta + \varphi)$, and the imaginary part is $\sin\theta\cos\varphi + \cos\theta\sin\varphi = \sin(\theta + \varphi)$, by the addition formulas (@prop:elem-addition).
:::

::: lean prop:hol-polar-product
:::

Multiplication by a fixed $w \neq 0$ is a map of the plane. By @prop:hol-polar-product it turns each point about $0$ by an argument of $w$ and scales its distance from $0$ by $|w|$. @fig:hol-multiplication shows the map for $w = 1 + i$. In the language of A1, multiplication by $w = c + di$ is the linear map of $\mathbb{R}^2$ with the matrix
$$ \begin{pmatrix} c & -d \\ d & c \end{pmatrix} = |w| \begin{pmatrix} \cos\varphi & -\sin\varphi \\ \sin\varphi & \cos\varphi \end{pmatrix} , $$ {#eq:hol-rotation-matrix}
a rotation followed by a scaling. These matrices come back in @sec:hol-cauchy-riemann.

::: figure fig:hol-multiplication {fig=n5-hol-multiplication width=0.45}
Multiplication by $w = 1 + i$ turns the plane by $\pi/4$ about $0$ and scales it by $|w| = \sqrt2$. The triangle with corners $0$, $1$ and $z = 0.5 + 0.75i$ goes to the triangle with corners $0$, $w$ and $wz = -0.25 + 1.25i$. Each side is multiplied by $\sqrt 2$.
:::

Induction on $n$ in @prop:hol-polar-product gives the formula of de Moivre: for each integer $n \ge 0$,
$$ (\cos\theta + i \sin\theta)^n = \cos n\theta + i \sin n\theta . $$ {#eq:hol-de-moivre}
It holds for negative $n$ too, since $(\cos\theta + i\sin\theta)^{-1} = \cos\theta - i\sin\theta$ by @eq:hol-inverse.

## Roots

::: proposition prop:hol-roots (n-th roots)
Let $w = |w|(\cos\varphi + i\sin\varphi) \neq 0$ and $n \ge 1$. The equation $z^n = w$ has exactly $n$ solutions,
$$ z_k = |w|^{1/n} \Big( \cos\frac{\varphi + 2\pi k}{n} + i \sin\frac{\varphi + 2\pi k}{n} \Big), \qquad k = 0, 1, \dots, n - 1 . $$ {#eq:hol-roots}
:::

::: proof
Each $z_k$ solves the equation by @eq:hol-de-moivre. The arguments $(\varphi + 2\pi k)/n$ for $k = 0, \dots, n - 1$ differ by less than $2\pi$, so the $z_k$ are distinct. Conversely, let $z^n = w$ and write $z = |z|(\cos\theta + i\sin\theta)$. Then $|z|^n = |w|$, and $n\theta$ is an argument of $w$, so $n\theta = \varphi + 2\pi m$ for an integer $m$. Write $m = qn + k$ with $0 \le k < n$. Then $\theta$ and $(\varphi + 2\pi k)/n$ differ by $2\pi q$, and $z = z_k$.
:::

::: lean prop:hol-roots
:::

The roots lie on the circle of radius $|w|^{1/n}$ about $0$, at the corners of a regular polygon with $n$ sides. @fig:hol-roots shows the fifth roots of $1 + i$. For $w = 1$ the roots $e_k = \cos(2\pi k/n) + i\sin(2\pi k/n)$ are the $n$-th roots of unity, and the roots of any $w$ are $z_0 e_k$.

::: figure fig:hol-roots {fig=n5-hol-roots width=0.4}
The five fifth roots $z_0, \dots, z_4$ of $1 + i$. They lie on the circle of radius $2^{1/10} = 1.072$ at the angles $\pi/20 + 2\pi k/5$ and form a regular pentagon. The number $1 + i$ has the argument $\pi/4 = 5 \cdot \pi/20$.
:::

## The jump of the principal argument

The principal argument picks one argument of each $z \neq 0$, but it pays for the choice with a jump. @fig:hol-principal-arg shows two points $z = -1 + 0.25i$ and $\bar z$ near the negative real axis. They are close to each other, but $\operatorname{Arg} z$ is near $\pi$ and $\operatorname{Arg} \bar z$ is near $-\pi$.

::: figure fig:hol-principal-arg {fig=n5-hol-principal-arg width=0.45}
The principal argument jumps on the negative real axis, drawn thick. For $z = -1 + 0.25i$ we have $\operatorname{Arg} z = \pi - \arctan\tfrac14 = 2.897$, and $\operatorname{Arg} \bar z = -2.897$. The arcs run from the positive real axis to the two points.
:::

::: proposition prop:hol-arg-continuous (Where the principal argument is continuous)
The function $\operatorname{Arg}$ is continuous on $\mathbb{C} \setminus (-\infty, 0]$. It is not continuous at any point of $(-\infty, 0)$, and no continuous function $\theta$ on $\mathbb{C} \setminus \{0\}$ has $\theta(z) \in \arg z$ for all $z$.
:::

::: proof
On the right half plane $\operatorname{Re} z > 0$ we have $\operatorname{Arg} z = \arctan(\operatorname{Im} z / \operatorname{Re} z)$, a continuous function. On the upper half plane $\operatorname{Im} z > 0$ we have $\operatorname{Arg} z = \arccos(\operatorname{Re} z / |z|)$, since this number lies in $(0, \pi)$ and has the right cosine and a positive sine. On the lower half plane $\operatorname{Arg} z = -\arccos(\operatorname{Re} z / |z|)$. These three open sets cover $\mathbb{C} \setminus (-\infty, 0]$, so $\operatorname{Arg}$ is continuous there. At $x < 0$, the points $x + i/n$ have $\operatorname{Arg} \to \pi$ and the points $x - i/n$ have $\operatorname{Arg} \to -\pi$.

Suppose that $\theta$ is continuous on $\mathbb{C} \setminus \{0\}$ with $\theta(z) \in \arg z$. The function $g(t) = (\theta(\cos t + i \sin t) - t)/2\pi$ on $[0, 2\pi]$ is continuous and takes integer values, so it is constant by the intermediate value theorem. But $\cos t + i\sin t$ is the same point for $t = 0$ and $t = 2\pi$, so $g(2\pi) = g(0) - 1$, which is a contradiction.
:::

::: lean prop:hol-arg-continuous
:::

The second part of the proof is the winding number of N2 in a new form: an angle that follows a point once around $0$ grows by $2\pi$ (@def:winding-number). Chapter 2 meets the same obstacle for the logarithm, and Chapter 3 turns it into an integral.

::: check chk:hol-polar
1. Find the polar form and the principal argument of $-\sqrt3 + i$, $-2i$ and $-1 - i$.
2. Find the three cube roots of $-8$.
3. Show that the $n$-th roots of unity have the sum $0$ for $n \ge 2$.
:::
