---
title: The twisted cubic and points in general position
---

## The twisted cubic

The conic of rank $3$ is the image of $[s : t] \mapsto [s^2 : st : t^2]$. Take one degree more, and the line bends out of every plane.

::: definition def:pvar-twisted-cubic (Twisted cubic)
The **twisted cubic** is the set
$$ C = \{ [s^3 : s^2t : st^2 : t^3] : [s : t] \in \mathbb{P}^1 \} \subset \mathbb{P}^3 . $$
The image of $C$ under a projective map of $\mathbb{P}^3$ is also called a twisted cubic.
:::

::: lean def:pvar-twisted-cubic
:::

A factor $\lambda$ on $s$ and $t$ gives the factor $\lambda^3$ on the four coordinates, and they are not all $0$. In the piece $x_0 \ne 0$ we take $s = 1$, and $C$ is the affine curve $(t, t^2, t^3)$ of @ex:pvar-extra-line. The only other point is $[0 : 0 : 0 : 1]$, for $s = 0$ (@fig:pvar-twisted).

::: figure fig:pvar-twisted {fig=g7-pvar-twisted width=0.55}
The real points of the twisted cubic in the piece $x_0 = 1$, the curve $(t, t^2, t^3)$ for $-1 \le t \le 1$, inside a box. The grey curves are its shadows on two walls and the floor: $x_2 = x_1^2$, $x_3 = x_1^3$ and $x_3^2 = x_2^3$.
:::

The points of $C$ satisfy three equations of degree $2$:
$$ Q_1 = x_0x_2 - x_1^2 , \qquad Q_2 = x_0x_3 - x_1x_2 , \qquad Q_3 = x_1x_3 - x_2^2 . $$ {#eq:pvar-three-quadrics}

::: proposition prop:pvar-twisted-cubic (Equations of the twisted cubic) {lean="none: Mathlib has no projective closure, and the ideal of the twisted cubic needs a computation with polynomial ideals that Mathlib does not give"}
1. $C = V(Q_1, Q_2, Q_3)$, so $C$ is a projective variety.
2. $C$ is the projective closure of the affine curve $\{ (t, t^2, t^3) : t \in k \}$.
3. $I(C) = (Q_1, Q_2, Q_3)$.
:::

::: proof
1. Put $x_i = s^{3 - i}t^i$. All three forms become $0$, so $C \subseteq V(Q_1, Q_2, Q_3)$. Conversely let $p = [a_0 : a_1 : a_2 : a_3]$ be a common zero. If $a_0 \ne 0$, we may take $a_0 = 1$. Then $a_2 = a_1^2$ and $a_3 = a_1a_2 = a_1^3$, so $p$ is the point of $C$ with $[s : t] = [1 : a_1]$. If $a_0 = 0$, then $Q_1$ gives $a_1 = 0$, and $Q_3$ gives $a_2 = 0$. So $p = [0 : 0 : 0 : 1]$, which is the point with $s = 0$.
2. Let $X$ be the affine curve. The set $C$ is closed by part 1 and contains $X$, so $\overline{X} \subseteq C$. The set $C$ has one point more than $X$. Let $F$ be a form of degree $d$ that vanishes on $X$. Then $F(s^3, s^2t, st^2, t^3)$ is a form in $s$ and $t$ that vanishes at all $[1 : t]$. These are infinitely many zeros, so it is the zero polynomial (@prop:pvar-line-hypersurface). Thus $F$ vanishes at the last point too, and $C \subseteq \overline{X}$.
3. This is @exr:pvar-cubic-ideal.
:::

::: example ex:pvar-planes-cubic (Planes meet the cubic in at most three points)
A plane $c_0x_0 + c_1x_1 + c_2x_2 + c_3x_3 = 0$ meets $C$ where $c_0s^3 + c_1s^2t + c_2st^2 + c_3t^3 = 0$. This is a nonzero form of degree $3$ in two variables, so by @prop:pvar-line-hypersurface it has at least one and at most three zeros. The plane $x_3 = x_1$ gives $t^3 - s^2t = t(t - s)(t + s)$, so it meets $C$ in the points with $t/s = 0$, $1$ and $-1$.
:::

A line in $\mathbb{P}^3$ is cut out by two equations. But no two of our three quadrics are enough, and @fig:pvar-two-quadrics shows what the first and the third have in common.

::: proposition prop:pvar-two-quadrics (Two of the three quadrics) {lean="none: the zero sets of two of the three quadrics are a computation with points of P^3 that Mathlib does not give as a short proof"}
$$ V(Q_1, Q_2) = C \cup \{ x_0 = x_1 = 0 \} , \quad V(Q_1, Q_3) = C \cup \{ x_1 = x_2 = 0 \} , \quad V(Q_2, Q_3) = C \cup \{ x_2 = x_3 = 0 \} . $$
None of the three lines is contained in $C$.
:::

::: proof
By part 1 of @prop:pvar-twisted-cubic, $C$ is contained in each of the three sets, and each line is too, as we see from the equations. A line that lies in $C$ lies in a plane, against @ex:pvar-planes-cubic. Now take a common zero $a$ of the two forms.

- Let $Q_1(a) = Q_2(a) = 0$. If $a_0 \ne 0$, then $a \in C$ as in the proof of @prop:pvar-twisted-cubic, which used only these two forms. If $a_0 = 0$, then $a_1^2 = 0$, and $a$ is on the line.
- Let $Q_1(a) = Q_3(a) = 0$. Then $a_1^2a_2^2 = a_0a_2 \cdot a_1a_3$, so $a_1a_2(a_1a_2 - a_0a_3) = 0$. If $a_1a_2 \ne 0$, then $Q_2(a) = 0$ and $a \in C$. If $a_1 = 0$, then $Q_3$ gives $a_2 = 0$. If $a_2 = 0$, then $Q_1$ gives $a_1 = 0$. In both cases $a$ is on the line.
- The case $Q_2(a) = Q_3(a) = 0$ is the first one after the change of coordinates $x_i \mapsto x_{3 - i}$, which exchanges $Q_1$ and $Q_3$ and keeps $Q_2$ and $C$.
:::

::: figure fig:pvar-two-quadrics {fig=g7-pvar-two-quadrics width=0.55}
The quadrics $x_2 = x_1^2$ and $x_1x_3 = x_2^2$ in the piece $x_0 = 1$. They meet in the twisted cubic, drawn thick, and in the vertical line $x_1 = x_2 = 0$. The first surface is a cylinder over a parabola, and the second is a cone with its vertex at the origin.
:::

Two polynomials $f, g \in I(C)$ never generate $I(C)$. This ideal is homogeneous. It contains no nonzero constant, and by @ex:pvar-planes-cubic no nonzero form of degree $1$, so all parts of $f$ and $g$ have degree at least $2$. The part of degree $2$ of $af + bg$ is $a(0)f_2 + b(0)g_2$. These forms span a space of dimension at most $2$, and $Q_1, Q_2, Q_3$ are independent.

## Points in general linear position

::: definition def:pvar-general-position (General linear position)
Let $n \ge 1$. A finite set of $m \ge n + 1$ points of $\mathbb{P}^n$ consists of **points in general linear position** if no $n + 1$ of them lie in a hyperplane. In other words, any $n + 1$ of their coordinate vectors are a basis of $k^{n + 1}$.
:::

::: lean def:pvar-general-position
:::

On $\mathbb{P}^1$ this says that the points are different. In $\mathbb{P}^2$ it says that no three of them are on a line. By @ex:pvar-planes-cubic any set of at least four points of the twisted cubic is in general linear position in $\mathbb{P}^3$.

::: proposition prop:pvar-frames (Moving points) {lean="none: Mathlib has no projective maps of P^n, so the unique map that moves n + 2 points in general position has no statement there"}
Let $n \ge 1$, and let $p_0, \dots, p_{n + 1}$ and $q_0, \dots, q_{n + 1}$ be two lists of $n + 2$ points of $\mathbb{P}^n$ in general linear position. There is exactly one projective map $T$ with $T(p_i) = q_i$ for all $i$.
:::

::: proof
@exr:pvar-frames proves that there is at most one such map. We construct one. Let $e_0, \dots, e_n$ be the standard basis and $u = e_0 + \dots + e_n$. It is enough to find a projective map that carries $[e_0], \dots, [e_n], [u]$ to $p_0, \dots, p_{n + 1}$. Then we do the same for the $q_i$, and compose the second map with the inverse of the first.

Choose vectors $a_i$ with $p_i = [a_i]$. The vectors $a_0, \dots, a_n$ are a basis, so $a_{n + 1} = c_0a_0 + \dots + c_na_n$ with $c_i \in k$. If some $c_i$ is $0$, then $a_{n + 1}$ and the $n$ vectors $a_j$ with $j \le n$ and $j \ne i$ are dependent, against the hypothesis. So all $c_i \ne 0$. The matrix $A$ with the columns $c_0a_0, \dots, c_na_n$ is invertible, and $Ae_i = c_ia_i$, $Au = a_{n + 1}$. So $[e_i] \mapsto p_i$ and $[u] \mapsto p_{n + 1}$.
:::

On $\mathbb{P}^1$ the proposition says that any three different points can be moved to any other three.

## The conic through five points

A form of degree $2$ in $x, y, z$ has six coefficients, and one condition $Q(p) = 0$ is one linear equation for them. So five points should fix a conic. They do, with one exception.

::: proposition prop:pvar-five-points (Conic through five points) {lean="none: Mathlib has no count of the conditions that five points put on a conic, which needs the linear algebra of the space of quadratic forms in three variables"}
Let $p_1, \dots, p_5$ be five different points of $\mathbb{P}^2$, no four of them on a line. Then there is exactly one conic through the five points: up to a constant factor there is exactly one nonzero form $Q$ of degree $2$ with $Q(p_i) = 0$ for all $i$. If no three of the points are on a line, then $Q$ is irreducible.
:::

::: proof
The forms of degree $2$ are a space of dimension $6$ by @eq:pvar-dim-forms. Five linear equations leave a space of dimension at least $1$, so a form $Q \ne 0$ exists.

*Three points on a line.* Let $p_1, p_2, p_3$ be on the line $\ell = 0$, and let $Q$ be any nonzero form of degree $2$ that vanishes at the five points. On this line $Q$ has at least three zeros, more than its degree, so it vanishes on the whole line. In coordinates with $\ell = x$, a form that vanishes for $x = 0$ is divisible by $x$. So $Q = \ell m$ with a linear form $m$. The points $p_4$ and $p_5$ are not on $\ell = 0$, because no four points are on a line. Hence $m$ vanishes at $p_4$ and $p_5$, and it is the equation of the line through them, up to a factor. So $Q$ is unique up to a factor.

*No three points on a line.* Suppose that $Q$ and $Q'$ vanish at the five points and are not proportional. Let $\ell = 0$ be the line through $p_1$ and $p_2$, and choose a third point $p$ on it. The condition $aQ(p) + bQ'(p) = 0$ is one linear equation for $(a, b)$, where we compute with a fixed coordinate vector of $p$. It has a solution $(a, b) \ne (0, 0)$. The form $R = aQ + bQ'$ is not $0$, and it has the three zeros $p_1, p_2, p$ on the line. As before, $R = \ell m$. The points $p_3, p_4, p_5$ are not on $\ell = 0$, so they are on the line $m = 0$. But no three of the points are on a line, a contradiction.

If $Q$ is a product of two linear forms, then the five points are on two lines, and three of them are on one of the two. So if no three points are on a line, $Q$ is irreducible.
:::

The hypothesis is sharp. If $p_1, \dots, p_4$ are on the line $\ell = 0$, then every conic $\ell m = 0$ with $m(p_5) = 0$ passes through the five points, and there are infinitely many such lines $m$.

::: example ex:pvar-five-points (A conic through five points)
Take $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$, $[1 : 1 : 1]$ and $[1 : 2 : 3]$. The first three points say that $x^2$, $y^2$ and $z^2$ have the coefficient $0$. So $Q = axy + byz + cxz$, and the other two points give
$$ a + b + c = 0 , \qquad 2a + 6b + 3c = 0 . $$
Put $c = -a - b$ into the second equation: $-a + 3b = 0$. With $b = 1$ we get $a = 3$ and $c = -4$, so
$$ Q = 3xy + yz - 4xz . $$ {#eq:pvar-five}
In the piece $z = 1$ the conic is $y = 4x/(3x + 1)$, a hyperbola that passes through $(0, 0)$, $(1, 1)$ and $(\tfrac13, \tfrac23)$. Its two points at infinity are the first two points of the list (@fig:pvar-five).
:::

::: figure fig:pvar-five {fig=g7-pvar-five width=0.95}
The conic $3xy + yz - 4xz = 0$ through five points. (a) The piece $z = 1$: three of the points are visible, and the other two are at infinity in the directions of the axes. (b) The point $[x : y : z]$ is drawn at the centre of mass of the masses $x, y, z$ at the corners $A, B, C$ of a triangle, and all five points are visible.
:::

In (b) the centre of mass does not change when we multiply all three masses by one number, so it depends only on the point $[x : y : z]$. A mass may be negative, and then the point is outside the triangle. The line at infinity of this picture is $x + y + z = 0$.

::: check chk:pvar-twisted-cubic
1. In which points does the plane $x_0 = x_3$ meet the twisted cubic over $\mathbb{C}$?
2. Are the points $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[1 : 1 : 0]$ and $[0 : 0 : 1]$ in general linear position in $\mathbb{P}^2$?
3. Find the conic through $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[1 : 1 : 0]$, $[0 : 0 : 1]$ and $[1 : 1 : 1]$.
:::
