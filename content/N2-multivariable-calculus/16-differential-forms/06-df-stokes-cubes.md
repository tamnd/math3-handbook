---
title: Stokes's theorem for cubes
---

To integrate a $k$-form we need a set of dimension $k$ with a direction. The simplest such sets are images of the cube $[0, 1]^k$.

## Cubes and their integrals

::: definition def:singular-cube (Singular cube)
Let $k \ge 1$. A **singular cube** of dimension $k$ in $U$, or a singular $k$-cube, is a smooth map $c \colon [0, 1]^k \to U$. Smooth means that $c$ extends to a smooth map on an open set that contains $[0, 1]^k$. A singular $0$-cube is a point of $U$. A **chain of cubes** is a formal sum $m_1 c_1 + \dots + m_r c_r$ of singular $k$-cubes with integer coefficients.
:::

::: lean def:singular-cube
:::

The word singular says that $c$ need not be one to one: the image can be a curve, or a point. A curve on $[0, 1]$ is a singular 1-cube, and a surface patch on the unit square is a singular 2-cube. The identity map $I^k$ of $[0, 1]^k$ is a singular $k$-cube in $\mathbb{R}^k$.

::: definition def:integral-form-cube (Integral of a form over a cube)
Let $k \ge 1$, let $\omega$ be a continuous $k$-form on $U$, and let $c$ be a singular $k$-cube in $U$. The pullback $c^{*} \omega$ is a form of degree $k$ on $[0, 1]^k$, and the integral of $\omega$ over $c$ is
$$ \int_c \omega = \int_{[0, 1]^k} c^{*} \omega , $$ {#eq:df-integral-cube}
with the right side as in @eq:df-integral-top. For a singular 0-cube, a point $\mathbf{p}$, and a function $f$, the integral is $f(\mathbf{p})$. Over a chain, $\int_{m_1 c_1 + \dots + m_r c_r} \omega = m_1 \int_{c_1} \omega + \dots + m_r \int_{c_r} \omega$.
:::

::: lean def:integral-form-cube
:::

For $k = 1$ this is the line integral of @eq:df-line-integral along the curve $c$. For $k = 2$ in $\mathbb{R}^3$, let $\omega$ be the flux form of $\mathbf{F}$. By @eq:df-pullback-value and @eq:df-two-form-flux, $c^{*} \omega = \mathbf{F}(c) \cdot (c_u \times c_v) \, du \wedge dv$. So $\int_c \omega$ is the flux of $\mathbf{F}$ through the patch $c$ with the normal $c_u \times c_v$, as in @def:flux-integral.

## The boundary

The boundary of a cube is a chain of cubes of one dimension less. For $1 \le i \le k$ and $\alpha \in \{0, 1\}$, the face $(i, \alpha)$ of $c$ is the singular $(k - 1)$-cube
$$ c_{(i, \alpha)}(t_1, \dots, t_{k-1}) = c(t_1, \dots, t_{i-1}, \alpha, t_i, \dots, t_{k-1}) , $$ {#eq:df-face}
where we put $\alpha$ in the place $i$. The boundary of $c$ is the chain
$$ \partial c = \sum_{i=1}^{k} \sum_{\alpha = 0, 1} (-1)^{i + \alpha} \, c_{(i, \alpha)} . $$ {#eq:df-cube-boundary}
For a 1-cube, $\partial c = c(1) - c(0)$, the end point minus the start point. For the square $I^2$ the four faces with their signs are the four sides, run counterclockwise (@fig:df-cube-boundary).

::: figure fig:df-cube-boundary {fig=n2-cube-boundary width=0.6}
The unit square $I^2$ and its four faces. The face $(i, \alpha)$ fixes the coordinate $t_i$ at $\alpha$, runs in the direction of the other coordinate, and carries the sign $(-1)^{i + \alpha}$. With the signs, the bottom and the right side run forward and the top and the left side run backward, so the boundary runs counterclockwise.
:::

## The theorem

::: theorem thm:stokes-cube (Stokes's theorem for cubes) {lean="none: the statement uses the boundary of a singular cube, which this library has not defined yet"}
Let $k \ge 1$, let $\omega$ be a $(k - 1)$-form of class $C^1$ on $U$, and let $c$ be a singular $k$-cube in $U$. Then
$$ \int_c d\omega = \int_{\partial c} \omega . $$ {#eq:df-stokes-cube}
:::

::: proof
First let $c = I^k$, the identity cube in $\mathbb{R}^k$. A $(k - 1)$-form on $\mathbb{R}^k$ is a sum of terms $f \, dx_1 \wedge \dots \wedge \widehat{dx_i} \wedge \dots \wedge dx_k$, where the hat means that the factor $dx_i$ is left out. Both sides of @eq:df-stokes-cube are linear in $\omega$, so take $\omega$ equal to one such term. In $d\omega = \sum_j f_{x_j} \, dx_j \wedge dx_1 \wedge \dots \wedge \widehat{dx_i} \wedge \dots \wedge dx_k$ only $j = i$ survives, and moving $dx_i$ to the place $i$ passes $i - 1$ factors. With Fubini's theorem (@thm:fubini-box), integrating first in $x_i$, and the fundamental theorem of calculus (@thm:ftc-second), we get
$$ \int_{I^k} d\omega = (-1)^{i-1} \int_{[0, 1]^k} f_{x_i} = (-1)^{i-1} \int_{[0, 1]^{k-1}} \big( f(\dots, 1, \dots) - f(\dots, 0, \dots) \big) , $$
where $f(\dots, \alpha, \dots)$ has $\alpha$ in the place $i$ and $t_1, \dots, t_{k-1}$ in the other places. Now the boundary. On the face $(j, \alpha)$ the coordinate $x_j$ is the constant $\alpha$, so the pullback of $dx_j$ is 0. For $j \ne i$ the form $\omega$ contains $dx_j$, and its pullback to the face is 0. For $j = i$ the face takes $x_1, \dots, \widehat{x_i}, \dots, x_k$ to $t_1, \dots, t_{k-1}$, and the pullback of $\omega$ is $f(\dots, \alpha, \dots) \, dt_1 \wedge \dots \wedge dt_{k-1}$. With the signs $(-1)^{i+1}$ for $\alpha = 1$ and $(-1)^i$ for $\alpha = 0$,
$$ \int_{\partial I^k} \omega = (-1)^{i+1} \int_{[0, 1]^{k-1}} f(\dots, 1, \dots) + (-1)^{i} \int_{[0, 1]^{k-1}} f(\dots, 0, \dots) , $$
which is the same number.

Now let $c$ be a singular $k$-cube. By @thm:pullback-commutes-d and the first step,
$$ \int_c d\omega = \int_{I^k} c^{*}(d\omega) = \int_{I^k} d(c^{*} \omega) = \int_{\partial I^k} c^{*} \omega . $$
The face $(i, \alpha)$ of $c$ is $c \circ I^k_{(i, \alpha)}$, so $\int_{I^k_{(i, \alpha)}} c^{*} \omega = \int_{[0, 1]^{k-1}} (c \circ I^k_{(i, \alpha)})^{*} \omega = \int_{c_{(i, \alpha)}} \omega$. Sum over the faces with their signs to get $\int_{\partial c} \omega$.
:::

## The four theorems again

The theorem contains the four theorems of @eq:df-four-theorems for cubes, as in @fig:df-stokes-unified.

- For $k = 1$, a 0-form $f$ and a curve $c$, the theorem is $\int_c df = f(c(1)) - f(c(0))$, the gradient theorem.
- For $k = 2$ in $\mathbb{R}^2$ and $\omega = P \, dx + Q \, dy$, we have $d\omega = (Q_x - P_y) \, dx \wedge dy$. If $c$ is a diffeomorphism onto $D = c([0, 1]^2)$ with $\det Dc > 0$, then @eq:df-cov-forms turns the left side into $\iint_D (Q_x - P_y) \, dA$, and the right side is the line integral around $\partial D$, counterclockwise. This is Green's theorem for $D$.
- For $k = 2$ in $\mathbb{R}^3$ and the work form $\omega$ of $\mathbf{F}$, $d\omega$ is the flux form of $\operatorname{curl} \mathbf{F}$, and the theorem is Stokes's theorem for the patch $c$ on the unit square (@thm:stokes-patch).
- For $k = 3$, the box $c(\mathbf{t}) = (a_1 + (b_1 - a_1) t_1, \ a_2 + (b_2 - a_2) t_2, \ a_3 + (b_3 - a_3) t_3)$ and the flux form $\omega$ of $\mathbf{F}$, $d\omega = \operatorname{div} \mathbf{F} \, dx \wedge dy \wedge dz$. The face $(1, 0)$ lies in the plane $x = a_1$, its normal $c_{t_2} \times c_{t_3}$ points along $+\mathbf{e}_1$, and its sign is $-1$. So it counts with the outward normal $-\mathbf{e}_1$, and the same holds on the other five faces. This is Gauss's theorem for the box (@thm:gauss-box).

::: check chk:df-stokes-cube
1. Check @thm:stokes-cube for $c = I^2$ and $\omega = x \, dy$: compute both sides.
2. How many faces does a singular 3-cube have? Write the signs of the faces $(1, 0)$, $(2, 1)$ and $(3, 1)$.
:::
