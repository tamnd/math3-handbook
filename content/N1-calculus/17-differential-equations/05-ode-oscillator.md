---
title: The equation of a spring
---

A mass $m$ hangs on a spring. Let $y(x)$ be its distance from the rest position at the time $x$. The spring pulls it back with the force $-\kappa y$, where $\kappa > 0$ measures the stiffness of the spring, so Newton's law gives $m y'' = -\kappa y$. With units in which $m = \kappa = 1$ this is
$$ y'' + y = 0 . $$ {#eq:ode-oscillator}
This equation has order 2. A solution needs two numbers at the start, the position $y(0)$ and the speed $y'(0)$. By @thm:sin-cos-derivatives, $\sin'' = -\sin$ and $\cos'' = -\cos$, so $a \cos x + b \sin x$ solves @eq:ode-oscillator for all real $a$ and $b$. There are no other solutions.

::: theorem thm:sin-cos-ode (The solutions of y'' + y = 0)
Let $y : \mathbb{R} \to \mathbb{R}$ be twice differentiable with $y'' + y = 0$ on $\mathbb{R}$. Then
$$ y(x) = a \cos x + b \sin x, \qquad a = y(0), \quad b = y'(0) . $$
So for given $y(0)$ and $y'(0)$ the equation has exactly one solution on $\mathbb{R}$.
:::

::: proof
Let $z = y - a \cos - b \sin$. Then $z'' + z = 0$, $z(0) = y(0) - a = 0$ and $z'(0) = y'(0) - b = 0$. Let $E = z^2 + (z')^2$. Then
$$ E' = 2 z z' + 2 z' z'' = 2 z' (z + z'') = 0 , $$
so $E$ is constant by @prop:zero-derivative-constant, and $E = E(0) = 0$. A sum of two squares is 0 only if both are 0, so $z = 0$ and $y = a \cos + b \sin$.
:::

::: lean thm:sin-cos-ode
:::

The function $E$ of the proof is the energy of the spring. For each solution $y$ the sum $y^2 + (y')^2$ is constant: the energy in the spring plus the energy of the motion does not change. So the point $(y(x), y'(x))$ moves on a circle about the origin, as @fig:ode-harmonic-oscillator shows.

::: figure fig:ode-harmonic-oscillator {fig=n1-harmonic-oscillator width=0.5}
Solutions of $y'' + y = 0$ in the plane with the coordinates $(y, y')$. Each solution runs clockwise on a circle about the origin, with the radius $\sqrt{a^2 + b^2}$, and goes once round in the time $2\pi$. The marked points show the solution with $y(0) = 1$, $y'(0) = 0$ (that is, $\cos$) at the times $x = k\pi/4$.
:::

The theorem gives a third description of the sine and the cosine, after the series and the circle of Chapter 16. The sine is the only function with $y'' = -y$, $y(0) = 0$ and $y'(0) = 1$, and the cosine is the only one with $y'' = -y$, $y(0) = 1$ and $y'(0) = 0$. Uniqueness also proves identities. Fix $c$ and let $y(x) = \sin(x + c)$. Then $y'' + y = 0$, $y(0) = \sin c$ and $y'(0) = \cos c$, so by @thm:sin-cos-ode
$$ \sin(x + c) = \sin c \cos x + \cos c \sin x . $$
This is the addition formula of @prop:elem-addition, with a new proof.

Each solution can be written as $a \cos x + b \sin x = R \cos(x - \varphi)$, where $R = \sqrt{a^2 + b^2}$ is the amplitude and the phase $\varphi$ satisfies $\cos \varphi = a/R$, $\sin \varphi = b/R$. The addition formula for the cosine shows this. All solutions have the period $2\pi$. For a spring with mass $m$ and stiffness $\kappa$, the solutions of $my'' + \kappa y = 0$ are $a\cos \omega x + b \sin \omega x$ with $\omega = \sqrt{\kappa/m}$ (@exr:ode-oscillator), so the period is $2\pi\sqrt{m/\kappa}$. A heavier mass swings more slowly, and a stiffer spring faster.

::: check chk:ode-oscillator
1. Solve $y'' + y = 0$ with $y(0) = 2$, $y'(0) = -1$.
2. Write $\cos x + \sin x$ in the form $R \cos(x - \varphi)$.
3. Show that $\sin 2x$ does not solve $y'' + y = 0$. Which equation of the form $y'' + cy = 0$ does it solve?
:::
