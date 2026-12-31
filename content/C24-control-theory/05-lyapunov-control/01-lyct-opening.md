---
title: A motor that is too weak
---

A rod hangs from a pivot on a cart, as in the broom of Section 4.1, and the control is the acceleration $u$ of the cart. In units with $g / \ell = 1$ the angle $\theta$ of the rod from the upright position satisfies
$$ \theta'' = \sin \theta - u \cos \theta . $$ {#eq:lyct-pendulum}
The rod hangs at rest at the bottom, at $\theta = \pi$. The motor of the cart is weak: it gives only $|u| \le 0.2$. Can it lift the rod to the top and hold it there? Section 4.7 gave the law $u = 2 \theta + 2 \theta'$, which holds the rod near the top. At the bottom this law asks for $u = 2\pi$, much more than the motor gives.

## A constant push

The first idea is to push hard in one direction. It fails for each constant, not only for small ones.

::: proposition prop:lyct-constant (A constant push does not lift the rod) {lean="none: a one-line computation with a derivative; no Lean tie is planned"}
Let $u$ be a real constant, and let $\theta$ be a solution of @eq:lyct-pendulum on an interval $J \ni 0$ with $\theta(0) = \pi$ and $\theta'(0) = 0$. Then $\cos \theta(t) \ne 1$ for all $t \in J$. So the rod never reaches the upright position, not even with a nonzero speed.
:::

::: proof
Put $H = \frac12 \theta'^2 + \cos \theta + u \sin \theta$. Along the solution, by @eq:lyct-pendulum,
$$ H' = \theta' \theta'' - \theta' \sin \theta + u \theta' \cos \theta = \theta' (\sin \theta - u \cos \theta) - \theta' \sin \theta + u \theta' \cos \theta = 0 . $$
So $H$ is constant, and its value at $t = 0$ is $0 + \cos \pi + u \sin \pi = -1$. At a time with $\cos \theta = 1$ we have $\sin \theta = 0$, so $H = \frac12 \theta'^2 + 1 \ge 1$. This value is not $-1$.
:::

A constant push only moves the point of balance. The rod swings about the new point and comes back to its start.

## The energy

Put
$$ E = \tfrac12 \theta'^2 + \cos \theta - 1 . $$ {#eq:lyct-energy}
This is the energy of the free rod ($u = 0$), shifted so that $E = -2$ at rest at the bottom and $E = 0$ at rest at the top. Along a solution of @eq:lyct-pendulum,
$$ E' = \theta' \theta'' - \theta' \sin \theta = -u \, \theta' \cos \theta . $$ {#eq:lyct-energy-rate}
A child on a swing knows what to do with this formula: push in the right direction at each pass. If $E < 0$ and we choose $u$ with the sign of $-\theta' \cos \theta$, then $E$ increases. The law
$$ u = k E \theta' \cos \theta \qquad (k > 0) $$ {#eq:lyct-swing-law}
gives $E' = -k E (\theta' \cos \theta)^2$. This is $\ge 0$ while $E < 0$, and it is $0$ when $E = 0$. The factor $E$ stops the pumping at the right level.

::: example ex:lyct-swings
How many swings does the weak motor need? By @eq:lyct-energy-rate and $|u| \le 0.2$,
$$ |E(t_1) - E(t_0)| \le \int_{t_0}^{t_1} 0.2 \, |\theta'(t)| \, dt . $$
The integral of $|\theta'|$ is the total angle through which the rod turns. The energy must rise from $-2$ to $0$, so the rod must turn through at least $2 / 0.2 = 10$ radians. While $E < 0$ we have $\cos \theta < 1$ by @eq:lyct-energy, so the rod cannot pass the top, and $\theta$ stays in the interval $(0, 2\pi)$. One swing from one side to the other covers less than $2\pi \approx 6.28$ radians. So the rod must make at least two swings before $E$ reaches $0$.
:::

## A law that pushes too long

Drop the factor $E$ and take $u = -k \theta' \cos \theta$ with $k > 0$. Then $E' = k (\theta' \cos \theta)^2 \ge 0$, so the energy never decreases. Suppose that $E(t_0) = 0$ at some time $t_0$ with $\theta'(t_0) \cos \theta(t_0) \ne 0$. Then $E'(t_0) > 0$, so $E(t) > 0$ for all $t > t_0$, because $E$ does not decrease. Rest at the top has $E = 0$. So after $t_0$ the solution never comes to the rest at the top, and it does not converge to it either: a limit would have $E = 0$, but $E(t) \ge E(t_0 + 1) > 0$ for $t \ge t_0 + 1$. The rod turns over and over. The law must stop pumping at the right level.

## The questions of this chapter

The law @eq:lyct-swing-law is one function of the state, and it came from one function $E$ that we want to bring to a value. Can a function of the state always tell the motor what to do? Section 5.2 asks when a Lyapunov function of N4 proves convergence from every start, not only from starts near the equilibrium. Section 5.3 shows that a Lyapunov function exists when the linear part is stable, and that it measures how much error of the model the loop can take. Section 5.4 lets an input act on the system. Section 5.5 builds a law from a function $V$ that asks for a control, and Section 5.6 builds such functions step by step, with the swing-up as an example. Section 5.7 shows that some systems have no continuous stabilizing law at all. Section 5.8 asks for a set that the state must never leave.

::: check chk:lyct-opening
1. Check @eq:lyct-energy-rate from @eq:lyct-pendulum and @eq:lyct-energy.
2. Find $E$ at rest at the bottom, at rest at the top, and at the bottom with the speed $\theta' = 2$. What is special about the last state?
3. Let $u = 0.2$ be constant and start at rest at the bottom. Find the angle $\theta_* \in (0, 2\pi)$ of the new point of balance, where $\sin \theta = 0.2 \cos \theta$ and the rod hangs below the pivot.
:::
