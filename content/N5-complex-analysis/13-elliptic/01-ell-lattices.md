---
title: Lattices and periods
---

A function $f$ on $\mathbb{C}$ has the period $\omega$ if $f(z + \omega) = f(z)$ for all $z$. The exponential function has the period $2\pi i$, and all its periods are the multiples $2\pi i n$. This section describes the sets of periods that a function can have when the periods point in two directions, and the surface on which such a function lives.

## Lattices

::: definition def:ell-lattice (Lattice)
Let $\omega_1, \omega_2 \in \mathbb{C}$ be linearly independent over $\mathbb{R}$, that is, $\omega_1 \ne 0$ and $\omega_2 / \omega_1 \notin \mathbb{R}$. The **lattice** spanned by $\omega_1$ and $\omega_2$ is the set
$$ \Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2 = \{ m \omega_1 + n \omega_2 : m, n \in \mathbb{Z} \} . $$ {#eq:ell-lattice}
The pair $(\omega_1, \omega_2)$ is a basis of $\Lambda$.
:::

A lattice is a subgroup of the additive group $\mathbb{C}$. The condition on $\omega_2 / \omega_1$ excludes sets like $\mathbb{Z} + \mathbb{Z} \sqrt2$, whose points lie on the real line and come arbitrarily close to $0$. The points of a lattice keep a distance from each other, and the next lemma makes this precise. We write
$$ A = |\operatorname{Im}(\bar\omega_1 \omega_2)| , \qquad h = \frac{A}{\max(|\omega_1|, |\omega_2|)} . $$ {#eq:ell-height}
The number $A$ is the area of the parallelogram with sides $\omega_1$ and $\omega_2$, and $A > 0$ by the independence.

::: lemma lem:ell-lattice-bound (Lattice points stay apart)
For all integers $m, n$,
$$ |m \omega_1 + n \omega_2| \ge h \max(|m|, |n|) . $$ {#eq:ell-lattice-bound}
In particular, a bounded set contains only finitely many points of $\Lambda$, and $|\omega| \ge h$ for $\omega \in \Lambda \setminus \{ 0 \}$.
:::

::: proof
The distance from $m \omega_1 + n \omega_2$ to the line $\mathbb{R} \omega_1$ is the height of a parallelogram with base $|\omega_1|$ and area $|n| A$, so it is $|n| A / |\omega_1|$. In the same way the distance to the line $\mathbb{R} \omega_2$ is $|m| A / |\omega_2|$. The modulus of a point is at least its distance to any line through $0$, so $|m \omega_1 + n \omega_2| \ge \max(|n| A / |\omega_1|, |m| A / |\omega_2|) \ge h \max(|m|, |n|)$. A disc of radius $R$ can contain $m \omega_1 + n \omega_2$ only if $\max(|m|, |n|) \le R / h$, which allows finitely many pairs.
:::

Different bases can span the same lattice. The pair $(\omega_1 + \omega_2, \omega_2)$ spans the same lattice as $(\omega_1, \omega_2)$, but $(2\omega_1, \omega_2)$ spans a smaller one. @sec:ell-modular describes all bases of a lattice.

Lattices are the only sets of periods in two directions. Let $f$ be a nonconstant meromorphic function on $\mathbb{C}$. Its periods form a subgroup of $\mathbb{C}$, and this subgroup is discrete. If periods $\omega_k \ne 0$ tended to $0$, then $f(z_0 + \omega_k) = f(z_0)$ at a point $z_0$ where $f$ is holomorphic, and $f$ would be constant by the identity theorem (@thm:cif-identity). A discrete subgroup of $\mathbb{C}$ is $\{ 0 \}$, a group $\mathbb{Z} \omega$, or a lattice. @exr:ell-period-group asks for the proof.

## Elliptic functions

::: definition def:ell-elliptic-function (Elliptic function)
Let $\Lambda$ be a lattice. An **elliptic function** for $\Lambda$ is a meromorphic function $f$ on $\mathbb{C}$ with $f(z + \omega) = f(z)$ for all $z \in \mathbb{C}$ and all $\omega \in \Lambda$.
:::

It is enough to check the two periods $\omega_1$ and $\omega_2$ of a basis, since every lattice point is a sum of these and their negatives. Sums, products and quotients of elliptic functions for $\Lambda$ are elliptic for $\Lambda$, as long as the denominator is not the zero function. So the elliptic functions for $\Lambda$ form a field, which contains the constants. The derivative of an elliptic function is elliptic: differentiate $f(z + \omega) = f(z)$. The name elliptic function is also used for a [doubly periodic function]{.idx} in the same sense.

A change of scale moves elliptic functions from one lattice to another. If $f$ is elliptic for $\Lambda$ and $c \ne 0$, then $g(z) = f(z / c)$ is elliptic for the lattice $c \Lambda$, since $g(z + c \omega) = f(z/c + \omega) = g(z)$.

Up to now we do not know a single nonconstant elliptic function. @sec:ell-liouville shows that such a function needs poles, and @sec:ell-weierstrass-p constructs one with a double pole at each lattice point.

## Fundamental parallelograms

::: definition def:ell-fundamental-parallelogram (Fundamental parallelogram)
Let $(\omega_1, \omega_2)$ be a basis of $\Lambda$ and $a \in \mathbb{C}$. The **fundamental parallelogram** with corner $a$ is
$$ P_a = \{ a + s \omega_1 + t \omega_2 : 0 \le s < 1 , \ 0 \le t < 1 \} . $$ {#eq:ell-parallelogram}
:::

@fig:ell-opening shows $P_0$ for a lattice with a slanted basis. Each point $z$ of the plane can be written as $z = a + s \omega_1 + t \omega_2$ with real $s, t$, since $\omega_1$ and $\omega_2$ form a basis of $\mathbb{C}$ over $\mathbb{R}$. With $m = \lfloor s \rfloor$ and $n = \lfloor t \rfloor$ the point $z - m \omega_1 - n \omega_2$ lies in $P_a$. It is the only point of $P_a$ that differs from $z$ by a lattice point, since two points of $P_a$ differ by $s \omega_1 + t \omega_2$ with $|s|, |t| < 1$. So the translates $P_a + \omega$, $\omega \in \Lambda$, cover the plane without overlaps.

So an elliptic function is fixed by its values on one fundamental parallelogram. Its values on the closure $\bar P_a$ are the values on $P_a$, since a point of the boundary of $\bar P_a$ that is not in $P_a$ differs from a point of $P_a$ by a period.

## The torus

Two points $z, w \in \mathbb{C}$ are congruent modulo $\Lambda$, written $z \equiv w$, if $z - w \in \Lambda$. This is an equivalence relation, since $\Lambda$ is a group.

::: definition def:ell-torus (Complex torus)
The **complex torus** of the lattice $\Lambda$ is the set $\mathbb{C} / \Lambda$ of congruence classes $[z] = z + \Lambda$. We give it the metric $d([z], [w]) = \min_{\omega \in \Lambda} |z - w - \omega|$.
:::

The minimum exists, since only finitely many $\omega$ come near $z - w$ by @lem:ell-lattice-bound. Each class meets $P_a$ in exactly one point, so the torus is the closed parallelogram $\bar P_a$ with opposite sides identified. The bottom side is glued to the top side by the translation by $\omega_2$, and the left side to the right side by the translation by $\omega_1$. @fig:ell-torus shows the gluing and the surface it gives.

::: figure fig:ell-torus {fig=n5-ell-torus width=1}
Left: a fundamental parallelogram whose sides with equal arrows are identified. Right: the surface that the gluing gives. The bottom side becomes the outer circle, the left side becomes a small circle around the tube, and the four corners become one point.
:::

The projection $z \mapsto [z]$ is continuous, and it maps the compact set $\bar P_a$ onto the torus, so the torus is compact. An elliptic function $f$ for $\Lambda$ defines a function $[z] \mapsto f(z)$ on the torus, with values in $\mathbb{C} \cup \{ \infty \}$. Near each point the projection is a bijection from a small disc onto a neighbourhood in the torus. Through these discs the torus becomes a Riemann surface, and the elliptic functions for $\Lambda$ are the meromorphic functions on it. We do not need this language. We need its consequence: an elliptic function behaves like a function on a compact set.

The arithmetic of the torus comes from $\mathbb{C}$. The sum $[z] + [w] = [z + w]$ does not depend on the choice of the points in the classes, so $\mathbb{C} / \Lambda$ is an abelian group. @sec:ell-curves finds this group law again on a cubic curve.

::: check chk:ell-lattices
(a) Is $\mathbb{Z} (1 + i) + \mathbb{Z} (1 - i)$ equal to the lattice $\mathbb{Z} + \mathbb{Z} i$? (b) Find the area $A$ and the number $h$ of @eq:ell-height for the basis $\omega_1 = 2$, $\omega_2 = 1 + 3i$. (c) Which point of $P_0$ for the basis $1, i$ is congruent to $\frac52 - \frac{7}{3} i$?
:::
