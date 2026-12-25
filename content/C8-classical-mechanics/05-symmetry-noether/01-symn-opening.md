---
title: Integrals from symmetry
---

Why does a field that does not change under shifts along $z$ keep the $z$ part of the momentum? In Newton's form the answer is short. The force along $z$ is $-\partial U/\partial z = 0$, so $mz'' = 0$. The Lagrangian form of this argument works for every coordinate, also for an angle [@landau1976, §7; @arnold1989, Chapter 3].

## Cyclic coordinates

Let $(Q, L)$ be a [[lagrangian-system|Lagrangian system]] and $q = (q^1, \dots, q^n)$ a chart of $Q$, with the natural chart $(q, v)$ of $TQ$. The function
$$ p_i = \frac{\partial L}{\partial v^i} $$ {#eq:symn-momentum}
is the generalized momentum of the coordinate $q^i$. For a point of mass $m$ with $L = \frac12m\lvert\mathbf{v}\rvert^2 - U(\mathbf{x})$ and Cartesian coordinates, $p_i = mv^i$ is a component of the usual momentum.

::: definition def:symn-cyclic (Cyclic coordinate)
The coordinate $q^1$ of a chart is a **cyclic coordinate** of $L$ if $\partial L/\partial q^1 = 0$ in the natural chart. It is also called an ignorable coordinate. The velocity $v^1$ may still occur in $L$.
:::

::: lean def:symn-cyclic
:::

::: proposition prop:symn-cyclic (The momentum of a cyclic coordinate)
Let $q^1$ be a cyclic coordinate of $L$. Then $p_1$ is constant along each motion, as long as the motion stays in the chart. Conversely, let $L$ not depend on $t$, let the matrix $W = (\partial^2L/\partial v^i\partial v^j)$ be invertible on $TQ$, and let $p_1$ be constant along each motion in the chart. Then $q^1$ is cyclic.
:::

::: proof
Along a motion, Lagrange's equation @eq:lagm-lagrange for $i = 1$ is
$$ \frac{dp_1}{dt} = \frac{\partial L}{\partial q^1}(q, q', t) . $$ {#eq:symn-p-rate}
If $q^1$ is cyclic, the right side is $0$. For the converse, take any point $(q_0, v_0)$ of the natural chart. By @prop:lagm-second-order-field a motion starts there. For it the left side of @eq:symn-p-rate is $0$ at the start, so $\partial L/\partial q^1 = 0$ at $(q_0, v_0)$.
:::

::: lean prop:symn-cyclic
:::

When $W$ is invertible, the motions are the integral curves of a field $Z$ on $TQ$ (@prop:lagm-second-order-field). Then a function on $TQ$ that is constant along each motion is a [[first-integral|first integral]] of $Z$ in the sense of @def:exu-first-integral. We often say integral for short, also for functions that depend on $t$.

## Shifts and rotations

Shifts. Let $L = \frac12m\lvert\mathbf{v}\rvert^2 - U(\mathbf{x})$, and let $U$ not change under shifts along $z$. Then $z$ is cyclic, and $p_z = mz'$ is constant. If $U$ does not change under all shifts in the $(y, z)$ plane, two momentum components are constant.

Rotations. Take polar coordinates $x = r\cos\theta$, $y = r\sin\theta$ in the plane, and a potential energy $U(r)$. By @eq:nwtn-polar-velocity,
$$ L = \tfrac12m\bigl( r'^2 + r^2\theta'^2 \bigr) - U(r) , \qquad p_\theta = mr^2\theta' . $$ {#eq:symn-polar}
The field does not change under rotations about the origin, so the angle $\theta$ is cyclic. Its momentum $p_\theta$ is the angular momentum $M$ of @eq:nwtn-m-polar. @fig:symn-cyclic shows a motion in both charts.

::: figure fig:symn-cyclic {fig=c8-symn-cyclic width=1.0}
A motion in the central field $U = \frac12r^2$, for $m = 1$. (a) In the plane, with some of its positions at equal times. (b) The same motion in the polar chart. A vertical shift of the curve in (b) gives another motion, since $\theta$ does not occur in $L$. The angle grows slowly where $r$ is large, and $r^2\theta'$ is constant.
:::

So the momentum of an angle is an angular momentum, and the momentum of a length is an ordinary momentum. Both laws are one law, seen in two charts. The choice of the chart matters: in Cartesian coordinates neither $x$ nor $y$ is cyclic in @eq:symn-polar, and the same symmetry is hard to see.

::: example ex:symn-two-shifts (Two bodies on a line)
Let two points on a line attract each other, with $L = \frac12m_1v_1^2 + \frac12m_2v_2^2 - U(x_1 - x_2)$. No coordinate is cyclic. Use the relative position $x = x_1 - x_2$ and $X = x_2$. The velocities are $v_1 = x' + X'$ and $v_2 = X'$, so $X$ does not occur in $L$, and
$$ p_X = m_1(x' + X') + m_2X' = m_1v_1 + m_2v_2 . $$
The total momentum is constant. The new coordinate $X$ moves both points together, and this is the symmetry of the system.
:::

::: pitfall pit:symn-momentum (The momentum is not always $mv$)
For a charge in the magnetic field $\mathbf{B} = B\mathbf{e}_3$, take $\mathbf{A} = B(0, x, 0)$ in @eq:lagm-charge-l and no electric field. Then $L = \frac12m\lvert\mathbf{v}\rvert^2 + eBxv_y$, and $y$ and $z$ are cyclic. The constant that belongs to $y$ is $p_y = my' + eBx$, and $my'$ changes. Compute $\partial L/\partial v^i$ each time.
:::

The method needs a chart in which the symmetry shifts one coordinate. For a small part of $Q$ there is often such a chart, but it can be hard to find, and it seldom covers all of $Q$. The next sections remove the chart. They start with the maps, and not with the coordinates.

::: check chk:symn-opening
1. Let $L = \frac12m(x'^2 + y'^2 + z'^2) - U(x^2 + y^2)$. Which coordinates are cyclic in the chart $(x, y, z)$, and which in cylindrical coordinates $(r, \theta, z)$?
2. Let $L = \frac12(1 + q_1^2)v_2^2 + \frac12v_1^2$. Find the cyclic coordinate and its momentum. Is $v_2$ constant?
3. A body falls with $L = \frac12mz'^2 - mgz$. Is $z$ cyclic? How does $p_z$ change?
:::
