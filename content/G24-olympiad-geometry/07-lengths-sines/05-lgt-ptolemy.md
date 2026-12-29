---
title: Ptolemy's theorem
---

A quadrilateral $ABCD$ in a circle has four sides and two diagonals. For a square of side $1$ the two products of opposite sides add up to $2$, which is the product $\sqrt2 \cdot \sqrt2$ of the diagonals. Ptolemy's theorem says that this holds for every quadrilateral in a circle. For any four different points the sum is at least the product of the diagonals, and the theorem says exactly when the two are equal.

## Four points in order

Four different points $A$, $B$, $C$, $D$ of a circle are in the cyclic order $A, B, C, D$ when we can write them as $O + R\,\mathbf{e}(\theta)$, with $\mathbf{e}(\theta) = (\cos\theta, \sin\theta)$ as in @sec:lgt-isogonal, and $\theta_A < \theta_B < \theta_C < \theta_D < \theta_A + 360^\circ$. We say that $A$ and $C$ *separate* $B$ and $D$ when the order is $A, B, C, D$ or $A, D, C, B$. Then also $B$ and $D$ separate $A$ and $C$. Four different points of a line are in the same relation when exactly one of $B$ and $D$ lies between $A$ and $C$.

For points of a circle there is a test with sides. Turn the axes so that $\theta_A = -\varphi$ and $\theta_C = \varphi$ with $0^\circ < \varphi < 180^\circ$. Then the line $AC$ is $x = R \cos \varphi$ in axes with the origin $O$. A point with $-180^\circ < \theta \le 180^\circ$ has $x > R \cos\varphi$ exactly when $\lvert \theta \rvert < \varphi$. So $A$ and $C$ separate $B$ and $D$ exactly when $B$ and $D$ lie on opposite sides of the line $AC$.

## The theorem

::: theorem thm:lgt-ptolemy (Ptolemy's theorem) {lean="none: G24 writes no Lean; the proof uses the pedal triangle and an identity of sines"}
For four different points $A$, $B$, $C$, $D$ of the plane,
$$ \lvert AB \rvert \cdot \lvert CD \rvert + \lvert BC \rvert \cdot \lvert DA \rvert \ge \lvert AC \rvert \cdot \lvert BD \rvert . $$ {#eq:lgt-ptolemy}
Equality holds exactly when the four points lie on a circle or on a line, and $A$ and $C$ separate $B$ and $D$.
:::

The equality for a quadrilateral in a circle is **Ptolemy's theorem**, and @eq:lgt-ptolemy is Ptolemy's inequality. The statement does not change when we exchange $B$ and $D$. @fig:lgt-ptolemy shows a quadrilateral in a circle and the triangle of feet that proves the inequality.

::: figure fig:lgt-ptolemy {fig=g24-lgt-ptolemy width=1.0}
(a) Four points of a circle in the order $A, B, C, D$, with the two diagonals. (b) A point $D$ off the circumcircle of $ABC$ and its feet $D_a$, $D_b$, $D_c$ on the side lines. The three sides of the triangle of feet are the three products of @eq:lgt-ptolemy, divided by $2R$.
:::

::: proof
*The inequality.* Suppose first that $A$, $B$, $C$ are not collinear, and let $D_a$, $D_b$, $D_c$ be the feet of the perpendiculars from $D$ to $BC$, $CA$, $AB$. By @prop:tcc-pedal-sides, $\lvert D_c D_a \rvert = b \lvert DB \rvert / (2R)$, $\lvert D_b D_c \rvert = a \lvert DA \rvert / (2R)$ and $\lvert D_a D_b \rvert = c \lvert DC \rvert / (2R)$. The triangle inequality $\lvert D_c D_a \rvert \le \lvert D_c D_b \rvert + \lvert D_b D_a \rvert$ becomes @eq:lgt-ptolemy after we multiply by $2R$. Equality holds only when $D_b$ is on the segment $D_c D_a$. Then the feet are collinear, and $D$ is on the circumcircle of $ABC$ (@thm:tcc-simson). If $A$, $B$, $C$ are collinear but not all four points are, then $A$, $D$, $C$ are not collinear, and we exchange $B$ and $D$.

*Four points of a line.* Give them the coordinates $a$, $b$, $c$, $d$ on the line. Then
$$ (a - c)(b - d) = (a - b)(c - d) + (a - d)(b - c) . $$
So @eq:lgt-ptolemy holds, with equality exactly when the two products on the right have the same sign. Their product is $\bigl((a - b)(b - c)\bigr) \cdot \bigl((a - d)(c - d)\bigr)$. The first factor is positive exactly when $b$ is between $a$ and $c$, and the second is positive exactly when $d$ is not. So the signs agree exactly when one of $b$ and $d$ lies between $a$ and $c$.

*Four points of a circle in order.* Let the order be $A, B, C, D$, and put $2u = \theta_B - \theta_A$, $2v = \theta_C - \theta_B$, $2w = \theta_D - \theta_C$. Then $u$, $v$, $w$ are positive and $u + v + w < 180^\circ$. By @thm:afm-addition and @thm:dha-double, two points of the circle at the angles $x$ and $y$ have the distance $2R \lvert \sin \tfrac12(x - y) \rvert$, since
$$ \lvert R\,\mathbf{e}(x) - R\,\mathbf{e}(y) \rvert^2 = 2R^2 - 2R^2 \cos(x - y) = 4R^2 \sin^2 \tfrac12 (x - y) . $$
So the six distances are $2R$ times $\sin u$, $\sin v$, $\sin w$, $\sin(u + v + w)$ for the sides and $\sin(u + v)$, $\sin(v + w)$ for the diagonals. By @eq:lgt-product,
$$ \begin{aligned} &2\sin u \sin w + 2\sin v \sin(u + v + w) \\ &\qquad = \cos(u - w) - \cos(u + w) + \cos(u + w) - \cos(u + 2v + w) \\ &\qquad = 2 \sin(u + v) \sin(v + w) . \end{aligned} $$
This is the equality in @eq:lgt-ptolemy.

*The case of equality.* If the points lie on a line, the second step decides. If not, the first step puts them on one circle. Write them in the order of their angles, starting from $A$. If $C$ is not the third point, the order is $A, C, B, D$ or $A, C, D, B$, or one of these read backwards. The third step for this order gives a second equation. We add it to the equality of @eq:lgt-ptolemy. For the order $A, C, B, D$ we get $2 \lvert BC \rvert \lvert DA \rvert = 0$, and for $A, C, D, B$ we get $2 \lvert AB \rvert \lvert CD \rvert = 0$. Both are false, so $C$ is the third point, and $A$ and $C$ separate $B$ and $D$. Conversely, the third step gives equality on a circle, and the second step on a line.
:::

## A point and an equilateral triangle

::: corollary cor:lgt-equilateral (The equilateral triangle) {lean="none: G24 writes no Lean; the corollary is Ptolemy's theorem for one quadrilateral"}
Let $ABC$ be an equilateral triangle with the circumcircle $\Gamma$. For every point $P$, $\lvert PA \rvert \le \lvert PB \rvert + \lvert PC \rvert$. Equality holds exactly when $P$ is on the arc $BC$ of $\Gamma$ that does not contain $A$. That is, $P = B$, $P = C$, or $P$ is on $\Gamma$ on the other side of $BC$ from $A$.
:::

*How the figure leads to the idea.* In @fig:lgt-equilateral the point $P$, the vertex $A$ and the segment $BC$ form a quadrilateral $PBAC$ with the diagonals $PA$ and $BC$. Its sides are $PB$, $PC$ and two sides of the triangle.

::: figure fig:lgt-equilateral {fig=g24-lgt-equilateral width=0.55}
The equilateral triangle $ABC$ and a point $P$ on the arc $BC$ that does not contain $A$. Here $\lvert PA \rvert = \lvert PB \rvert + \lvert PC \rvert$.
:::

::: proof
For $P = B$ and $P = C$ both sides are $a$. For $P = A$ the left side is $0 < 2a$. Otherwise the points $P$, $B$, $A$, $C$ are different, and @thm:lgt-ptolemy gives
$$ \lvert PB \rvert \cdot \lvert AC \rvert + \lvert BA \rvert \cdot \lvert CP \rvert \ge \lvert PA \rvert \cdot \lvert BC \rvert . $$
Divide by $a$. Equality holds exactly when $P$, $B$, $A$, $C$ lie on a circle or a line, and $P$ and $A$ separate $B$ and $C$. Then also $B$ and $C$ separate $P$ and $A$. They are not on a line, so the circle is $\Gamma$, and by the test with sides $P$ and $A$ lie on opposite sides of $BC$.
:::

::: check chk:lgt-ptolemy
1. A rectangle has the sides $p$ and $q$. What does Ptolemy's theorem say for its four vertices?
2. On a line, $A$, $B$, $C$, $D$ have the coordinates $0$, $1$, $3$, $4$. Compute both sides of @eq:lgt-ptolemy, and then for the order $0$, $3$, $1$, $4$.
3. The points $A$, $B$, $C$ lie on a line, and $D$ does not. Can equality hold in @eq:lgt-ptolemy?
:::
