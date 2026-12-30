---
title: One angle and one distance
---

A satellite moves on a circular orbit of radius $1$ with the angular speed $\omega$. A station on the ground follows it, and the station can measure one number at each time. Which number should it measure, if it wants to know the whole deviation of the satellite from its planned path?

## The equations

We use coordinates that turn with the orbit, as in @fig:obsv-satellite. Let $r$ be the error of the radius and $s$ the error of the angle. For small errors and no push, the equations of motion are
$$ r'' = 3 \omega^2 r + 2 \omega s' , \qquad s'' = -2 \omega r' , $$ {#eq:obsv-hill}
where the prime is the derivative with respect to the time $t$. Put $\tau = \omega t$. Then $d/dt = \omega \, d/d\tau$, so each derivative with respect to $t$ is $\omega$ times the derivative with respect to $\tau$. Divide the equations by $\omega^2$. With the derivatives in $\tau$ they become
$$ r'' = 3r + 2s' , \qquad s'' = -2r' . $$
These are the equations of @ex:ctrb-satellite with $u = 0$. In the unit of time $1/\omega$ one orbit takes the time $2\pi$. From now on we use this unit. With the state $x = (r, r', s, s')$ the system is $x' = Ax$ with
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 3 & 0 & 0 & 2 \\ 0 & 0 & 0 & 1 \\ 0 & -2 & 0 & 0 \end{bmatrix} . $$

The second equation integrates once. The number $k = s' + 2r$ has the derivative $s'' + 2r' = 0$, so it is constant. Then $r'' = 3r + 2(k - 2r) = -r + 2k$, and
$$ r(t) = 2k + (r_0 - 2k) \cos t + r_0' \sin t , \qquad k = s_0' + 2 r_0 , $$ {#eq:obsv-hill-radius}
where $r_0$, $r_0'$, $s_0$ and $s_0'$ are the values at $t = 0$. From $s' = k - 2r$ we get
$$ s(t) = s_0 - 3kt - 2(r_0 - 2k) \sin t + 2 r_0' (\cos t - 1) . $$

## The station that measures the angle

Let the output be $y = s$. Then $y' = s'$, $y'' = -2r'$, and $y''' = -2r'' = -6r - 4s'$. So the values of $y$, $y'$, $y''$ and $y'''$ at $t = 0$ give
$$ \begin{aligned} s_0 &= y(0) , & s_0' &= y'(0) , \\ r_0' &= -\tfrac{1}{2} y''(0) , & r_0 &= -\tfrac{1}{6} \bigl( y'''(0) + 4 y'(0) \bigr) . \end{aligned} $$
The angle on any short interval of time tells the whole state. In matrix form, these four derivatives are $C x^0$, $CA x^0$, $CA^2 x^0$ and $CA^3 x^0$ with $C = e_3^{\mathsf T}$. The four rows are
$$ \begin{bmatrix} C \\ CA \\ CA^2 \\ CA^3 \end{bmatrix} = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & -2 & 0 & 0 \\ -6 & 0 & 0 & -4 \end{bmatrix} , $$
and this matrix has the determinant $-12$ and the rank $4$.

## The station that measures the distance

Let the output be $y = r$, so $C = e_1^{\mathsf T}$. By @eq:obsv-hill-radius the output depends on $r_0$, $r_0'$ and $s_0'$, but not on $s_0$. Two starts that differ only in $s_0$ give the same output for all times. The state $(0, 0, 1, 0)$ is the satellite on the same circle, ahead of the planned position by the angle $1$. It stays there, with $r = 0$ for all $t$, and the radius shows no error at all. @fig:obsv-same-output shows two such motions.

The same four rows now are
$$ \begin{bmatrix} C \\ CA \\ CA^2 \\ CA^3 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 3 & 0 & 0 & 2 \\ 0 & -1 & 0 & 0 \end{bmatrix} . $$
The third column is $0$, the rank is $3$, and the kernel is the span of $e_3$. The kernel is exactly the set of the states that the station cannot tell from $0$.

::: figure fig:obsv-same-output {fig=c24-obsv-same-output width=0.9}
Two motions with the same radius. (a) The paths in the plane of $s$ and $r$ for the starts $(0.1, 0, 0, -0.2)$ and $(0.1, 0, 0.3, -0.2)$, two ellipses that differ by a shift of $0.3$ in $s$. The dots show both motions at the time $t = 1$, at the same height. (b) The common output $r(t) = 0.1 \cos t$ for $0 \le t \le 4\pi$.
:::

::: example ex:obsv-satellite (The two stations)
Take the start $x^0 = (0.1, 0, 0, -0.2)$. Then $k = -0.2 + 0.2 = 0$, so $r(t) = 0.1 \cos t$ and $s(t) = -0.2 \sin t$. The satellite moves on a small ellipse about its planned position, and it returns after each orbit. The start $x^0 + 0.3 e_3$ gives the same $r$ and the angle $0.3 - 0.2 \sin t$. The station that measures the angle sees the shift of $0.3$ at once. The station that measures the distance sees the same function $0.1 \cos t$ for both starts. These are the two motions of @fig:obsv-same-output.
:::

The pattern is the same for each linear system. The derivatives of the output at $t = 0$ are $C x^0$, $CA x^0$, $CA^2 x^0$, and so on. The station sees the whole state when these rows have the rank $n$. The next section proves this, and it shows that the length of the record does not matter.

::: check chk:obsv-opening
1. The station that measures the distance cannot compute $s_0$. Can it compute $r_0$, $r_0'$ and $s_0'$ from the output?
2. A third station measures $s'$, the speed of the angle. Compute the four rows $C$, $CA$, $CA^2$, $CA^3$ and their rank.
3. Take the start $(0.1, 0, 0, 0)$. Compute $k$ and $r(t)$. Does the satellite return to its planned position?
:::
