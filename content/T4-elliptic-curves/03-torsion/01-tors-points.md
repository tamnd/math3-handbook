---
title: Points of finite order
---

Each point of an elliptic curve generates a cyclic subgroup of $E(K)$. When that subgroup is finite, the point is a torsion point. This section names these points and finds the ones of order 2 and 3.

## Torsion points

::: definition def:tors-torsion-point (Torsion point)
Let $E$ be an elliptic curve over a field $K$ (@def:glaw-elliptic-curve). A point $P \in E(K)$ is a **torsion point** when $nP = O$ for some integer $n \geq 1$. The least such $n$ is the [[order-of-element|order]] of $P$. The torsion points form the torsion subgroup $E(K)_{\mathrm{tors}}$ of $E(K)$ (@def:fab-torsion). For $n \geq 1$, the group $E[n]$ is the set of points $P$ with $nP = O$ and coordinates in an algebraic closure $\overline{K}$.
:::

A torsion point is also called a point of finite order. For $K = \mathbb{Q}$ the group $E[n]$ lives in $E(\overline{\mathbb{Q}})$, and $E(\mathbb{Q})_{\mathrm{tors}}$ is the union of the groups $E[n] \cap E(\mathbb{Q})$.

On $y^2 = x^3 + 1$ the six points of @prop:glaw-e1-z6 are torsion points, with orders 1, 6, 3, 2, 3, 6 for $O$, $P$, $2P$, $3P$, $4P$, $5P$. @sec:tors-nagell-lutz shows that $E(\mathbb{Q})$ has no other torsion points. On $y^2 = x^3 - 2$ the point $(3, 5)$ is not a torsion point, as @exr:tors-x3-minus-2 shows.

Chapter 4 proves that $E(\mathbb{Q})$ is finitely generated, so its torsion subgroup is finite by @thm:fab-structure. This chapter does not need that theorem. The Nagell-Lutz theorem gives finiteness directly, with an explicit list of candidates.

## Points of order 2

From now on, a short form means $y^2 = f(x)$ with $f(x) = x^3 + ax + b$, over a field $K$ with $2 \neq 0$. Its discriminant is $\Delta = -16(4a^3 + 27b^2)$, which is 16 times the discriminant of $f$. So $\Delta \neq 0$ exactly when $f$ has three distinct roots in $\overline{K}$.

::: proposition prop:tors-order-two (Points of order 2)
Let $E : y^2 = f(x)$ be a short form over a field $K$ with $2 \neq 0$ and $\Delta \neq 0$. A point $P = (x, y) \in E(K)$ has order 2 if and only if $y = 0$ and $f(x) = 0$. The group $E[2]$ has four elements and is isomorphic to $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$. The group $E(K)[2] = E[2] \cap E(K)$ has 1, 2 or 4 elements, as $f$ has 0, 1 or 3 roots in $K$.
:::

::: proof
On the short form $-(x, y) = (x, -y)$. A point $P \neq O$ has order 2 when $P = -P$, that is, $y = -y$. Since $2 \neq 0$ this means $y = 0$, and then $f(x) = 0$.

Over $\overline{K}$ the cubic $f$ has three distinct roots $e_1$, $e_2$, $e_3$, so $E[2] = \{O, (e_1, 0), (e_2, 0), (e_3, 0)\}$. A group of order 4 in which every element $P$ has $2P = O$ is not cyclic, so it is $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$. Finally $f$ cannot have exactly two roots in $K$, since the sum of the three roots is $0 \in K$.
:::

On $y^2 = x^3 - x$ all three roots $0$, $1$, $-1$ are rational, so $E(\mathbb{Q})[2]$ has four elements. On $y^2 = x^3 + 1$ only the root $-1$ is rational, and $E(\mathbb{Q})[2] = \{O, (-1, 0)\}$ (@fig:tors-order-two-three). The other two points of $E[2]$ have $x = (1 \pm \sqrt{-3})/2$.

::: figure fig:tors-order-two-three {fig=t4-tors-order-two-three width=0.95}
Left: the three points of order 2 on $y^2 = x^3 - x$, where the tangent is vertical. Right: the two points of order 3 on $y^2 = x^3 + 1$, the flexes $(0, \pm 1)$, where the tangent meets the curve three times.
:::

## Points of order 3

A point of order 2 has a vertical tangent. A point of order 3 has a tangent that touches the curve to third order, by the next proposition. It also appears as @exr:glaw-flex-order-three.

::: proposition prop:tors-order-three-flex (Points of order 3 are flexes)
Let $E$ be an elliptic curve over a field $K$ and $P \in E(K)$ with $P \neq O$. Then $3P = O$ if and only if $P$ is a flex of $E$ (@def:cubc-flex). If $2 \neq 0$ in $K$ and $E$ is the short form $y^2 = x^3 + ax + b$, then $P = (x, y)$ has order 3 exactly when $\psi_3(x) = 0$, where
$$ \psi_3(x) = 3x^4 + 6ax^2 + 12bx - a^2 . $$ {#eq:tors-psi3}
:::

::: proof
Let $T$ be the tangent at $P$, and $P * P$ its third point. By @exr:glaw-collinear-sum, $P * P = -2P$. So $3P = O$ means $2P = -P$, which means $P * P = P$. That says that $T$ meets $E$ at $P$ with multiplicity 3, that is, $P$ is a flex.

Now take the short form. The tangent formula of @eq:glaw-short-add, with slope $\lambda = (3x^2 + a)/(2y)$, gives for $y \neq 0$
$$ x(2P) = \lambda^2 - 2x = \frac{x^4 - 2ax^2 - 8bx + a^2}{4y^2} . $$ {#eq:tors-double-x}
Let $P$ have order 3. Then $y \neq 0$, since $P$ does not have order 2, and $2P = -P$ gives $x(2P) = x$. With $y^2 = x^3 + ax + b$ this becomes $x^4 - 2ax^2 - 8bx + a^2 = 4x(x^3 + ax + b)$, that is, $-\psi_3(x) = 0$.

Conversely let $\psi_3(x) = 0$. A direct expansion gives $\psi_3 = 2ff'' - f'^2$. If $y = 0$, then $f(x) = 0$ and $\psi_3(x) = -f'(x)^2 \neq 0$, since the roots of $f$ are simple. So $y \neq 0$, and the computation above gives $x(2P) = x$. Then $2P = \pm P$, and $2P = P$ would give $P = O$. So $2P = -P$ and $3P = O$.
:::

On $y^2 = x^3 + 1$, $\psi_3 = 3x^4 + 12x = 3x(x^3 + 4)$. The root $x = 0$ gives the two points $(0, \pm 1)$ of order 3. The other three roots have $x^3 = -4$ and $y^2 = -3$, so their six points are not real. In all, $E[3]$ has $2 + 6 = 8$ points besides $O$, and $E(\mathbb{Q})[3] = \{O, (0, 1), (0, -1)\}$.

The count $9 = 3^2$ is no accident. The next section shows that $E[n]$ has $n^2$ points over $\mathbb{C}$, and $\psi_3$ is the first of a family of polynomials $\psi_n$ that find them.

::: check chk:tors-points
1. What is the order of $(-1, 0)$ on $y^2 = x^3 + 1$?
2. How many points of order 2 does $y^2 = x^3 - 2$ have over $\mathbb{Q}$, and how many over $\mathbb{R}$?
3. Compute $\psi_3$ for $y^2 = x^3 - x$.
:::
