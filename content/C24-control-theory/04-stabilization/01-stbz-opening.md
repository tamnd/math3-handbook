---
title: Four numbers that hold a broom
---

In Chapter 1 a hand held a broom upright, and only the angle mattered. Now put the broom on a cart, as in @fig:stbz-cart. The cart moves on a straight rail, and we want both the broom upright and the cart back at its place on the rail. The control $u$ is the acceleration of the cart, as the acceleration of the hand was in Chapter 1.

::: figure fig:stbz-cart {fig=c24-stbz-cart width=0.6}
The cart at the position $z$ on its rail, with the speed $z'$ and the acceleration $u$. The broom of length $\ell$ turns about an axis on the cart, and $\theta$ is its angle from the vertical, with the rate $\theta'$.
:::

## The model

Let $z$ be the position of the cart and $\theta$ the angle of the broom, with $\ell = 1$ m and $g = 9.81 \text{ m/s}^2$ as in @eq:fbck-broom, so that $\lambda^2 = g / \ell = 9.81$ per square second. The cart obeys $z'' = u$. In Chapter 1 the broom on a hand with the acceleration $a$ obeyed $\theta'' = \lambda^2 \theta - a / \ell$ for small angles, and here $a = u$. With the state $x = (z, z', \theta, \theta')$ the linear model is $x' = Ax + bu$ with
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & \lambda^2 & 0 \end{bmatrix} , \qquad b = \begin{bmatrix} 0 \\ 1 \\ 0 \\ -1 \end{bmatrix} . $$ {#eq:stbz-cart}
Here we used $\ell = 1$. The eigenvalues of $A$ are $0$, $0$, $\lambda$ and $-\lambda$, with $\lambda = 3.132$ per second.

## The law of Chapter 1 forgets the cart

The law $u = (\lambda^2 + 4) \theta + 4 \theta'$ of Chapter 1 holds the broom: it gives $\theta'' = -4 \theta - 4 \theta'$, so with $\theta'(0) = 0$ the angle is $\theta(t) = \theta_0 (1 + 2t) e^{-2t}$. But $z'' = u = \lambda^2 \theta - \theta''$, and $\int_0^\infty (1 + 2t) e^{-2t} \, dt = 1$. So the speed of the cart tends to $z'(0) + \lambda^2 \theta_0$. For $z'(0) = 0$ and $\theta_0 = 0.1$ rad the cart leaves at $0.981$ m/s and does not come back. A law that also looks at $z$ and $z'$ must do better.

## Four gains

Take the law
$$ u = k_1 z + k_2 z' + k_3 \theta + k_4 \theta' = Kx , \qquad K = \begin{bmatrix} k_1 & k_2 & k_3 & k_4 \end{bmatrix} . $$
The closed loop is $x' = (A + bK) x$, and we ask for $A + bK$ to be a [[hurwitz-matrix|Hurwitz matrix]]. Expand $\det(sI - A - bK)$ along its first column. A short computation, which the program of this chapter repeats in exact numbers, gives
$$ \det(sI - A - bK) = s^4 + (k_4 - k_2) s^3 + (k_3 - k_1 - \lambda^2) s^2 + \lambda^2 k_2 \, s + \lambda^2 k_1 . $$ {#eq:stbz-cart-poly}
Each coefficient is free: the last one fixes $k_1$, the one before fixes $k_2$, and then the first two fix $k_4$ and $k_3$. So we can make the closed loop have any four roots that we like, and the gains are unique.

::: example ex:stbz-cart-gains (Gains for two choices of roots)
For the roots $-1, -1, -2, -2$ we need $(s + 1)^2 (s + 2)^2 = s^4 + 6 s^3 + 13 s^2 + 12 s + 4$. For the root $-3$ four times we need $(s + 3)^4 = s^4 + 12 s^3 + 54 s^2 + 108 s + 81$. Matching the coefficients of @eq:stbz-cart-poly with $\lambda^2 = 9.81$ gives these gains, rounded to four decimals:

| Roots | $k_1$ | $k_2$ | $k_3$ | $k_4$ |
|---|---|---|---|---|
| $-1, -1, -2, -2$ | $0.4077$ | $1.2232$ | $23.2177$ | $7.2232$ |
| $-3, -3, -3, -3$ | $8.2569$ | $11.0092$ | $72.0669$ | $23.0092$ |

For example, $k_1 = 4 / 9.81$ and $k_3 = 13 + k_1 + 9.81$ in the first row. The gains $k_1$ and $k_2$ are positive. To bring the cart back to $z = 0$ from $z > 0$, the law first pushes the cart further out, so that the broom leans toward the goal, and then it follows the broom.
:::

The faster roots cost larger gains. Moving all roots from $-1, -1, -2, -2$ to $-3$ makes $k_1$ twenty times larger, and @sec:stbz-pole-placement returns to this price.

## What this chapter asks

The example raises the questions of the chapter. For which pairs $(A, B)$ can a law $u = Kx$ give each characteristic polynomial, and how do we find $K$ without a special computation like @eq:stbz-cart-poly? If not every polynomial is possible, when can we at least make $A + BK$ Hurwitz? And what can we do when we measure only $y = Cx$, as a camera that sees the angle but not its rate?

In this volume the law is $u = Kx$, so the closed loop is $A + BK$. Many books write $u = -Kx$ and $A - BK$, and their formulas for $K$ change the sign.

::: check chk:stbz-opening
1. Find the gains of @eq:stbz-cart-poly for the roots $-2$, $-2$, $-2$, $-2$.
2. Show that no law $u = k_3 \theta + k_4 \theta'$, which ignores the cart, makes $A + bK$ Hurwitz.
:::
