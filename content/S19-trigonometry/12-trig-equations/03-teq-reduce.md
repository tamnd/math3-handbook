---
title: Reduction to basic equations
---

Many trigonometric equations become basic equations after some algebra. The aim is always the same: reach one or more equations of the form $\sin u = a$, $\cos u = a$ or $\tan u = a$. In this section we use three tools: a substitution, an identity and a factorisation.

## Equations of degree 2

::: example ex:teq-quadratic (A quadratic in the sine)
Solve $2\sin^2 x - \sin x - 1 = 0$.

Let $s = \sin x$. Then $2s^2 - s - 1 = 0$, so $(2s + 1)(s - 1) = 0$, and $s = 1$ or $s = -\frac12$. Now we solve two basic equations. From $\sin x = 1$ we get $x = \frac{\pi}{2} + 2k\pi$. From $\sin x = -\frac12$ we get $x = -\frac{\pi}{6} + 2k\pi$ or $x = \frac{7\pi}{6} + 2k\pi$. In $[0, 2\pi)$ the solutions are $\frac{\pi}{2}$, $\frac{7\pi}{6}$ and $\frac{11\pi}{6}$.
:::

A root $s$ of the quadratic gives solutions $x$ only if $-1 \le s \le 1$. For example, $\sin^2 x + \sin x - 2 = 0$ gives $(s + 2)(s - 1) = 0$. The root $s = -2$ gives nothing, and the solutions are $x = \frac{\pi}{2} + 2k\pi$.

If an equation contains two of the functions, an identity can remove one of them. Chapter 8 solved one such equation in @ex:idn-equation. The rule $\cos^2 x = 1 - \sin^2 x$ and the three forms of $\cos 2x$ in @eq:dha-double are the usual tools.

::: example ex:teq-cos2x (The equation $\cos 2x = \sin x$)
Write $\cos 2x = 1 - 2\sin^2 x$. With $s = \sin x$ the equation becomes $1 - 2s^2 = s$, that is, $2s^2 + s - 1 = 0$. So $(2s - 1)(s + 1) = 0$, and $s = \frac12$ or $s = -1$. The general solution is
$$ x = \frac{\pi}{6} + 2k\pi , \qquad x = \frac{5\pi}{6} + 2k\pi \qquad \text{or} \qquad x = -\frac{\pi}{2} + 2k\pi . $$
:::

## Factorisation, and the danger of division

::: example ex:teq-factor (The equation $\sin 2x = \sin x$)
By the double angle formula, $2\sin x\cos x = \sin x$. Move all terms to one side and take out the common factor:
$$ \sin x\,(2\cos x - 1) = 0 . $$
A product is 0 exactly when one of its factors is 0. So $\sin x = 0$ or $\cos x = \frac12$. The general solution is $x = k\pi$ or $x = \pm\frac{\pi}{3} + 2k\pi$. In $[0, 2\pi)$ there are four solutions: $0$, $\frac{\pi}{3}$, $\pi$ and $\frac{5\pi}{3}$.
:::

::: pitfall pit:teq-divide (Division can lose solutions)
In @ex:teq-factor it is tempting to divide $2\sin x\cos x = \sin x$ by $\sin x$. This gives $\cos x = \frac12$, and the solutions $x = k\pi$, where $\sin x = 0$, are lost. Divide by an expression only when you know it is not 0, or treat the case where it is 0 on its own.
:::

Sometimes the division is allowed after a check.

::: example ex:teq-homogeneous (Division by $\cos^2 x$)
Solve $\sin^2 x - 3\sin x\cos x + 2\cos^2 x = 0$.

If $\cos x = 0$, then $\sin^2 x = 1$, and the left side is 1, not 0. So no solution has $\cos x = 0$, and we may divide by $\cos^2 x$. This gives $\tan^2 x - 3\tan x + 2 = 0$, so $(\tan x - 1)(\tan x - 2) = 0$. The general solution is $x = \frac{\pi}{4} + k\pi$ or $x = \arctan 2 + k\pi$.
:::

## Squaring can add solutions

Squaring both sides of an equation is allowed, but the new equation can have more solutions than the old one. Each solution must then be tested in the old equation.

::: example ex:teq-square (Squaring and testing)
Solve $\sin x + \cos x = 1$.

Square both sides: $\sin^2 x + 2\sin x\cos x + \cos^2 x = 1$, so $1 + \sin 2x = 1$ and $\sin 2x = 0$. This gives $2x = k\pi$, that is, $x = \frac{k\pi}{2}$. In $[0, 2\pi)$ these are $0$, $\frac{\pi}{2}$, $\pi$ and $\frac{3\pi}{2}$. Test them in the old equation. For $0$ and $\frac{\pi}{2}$ the left side is 1, but for $\pi$ and $\frac{3\pi}{2}$ it is $-1$. So the solutions are $x = 2k\pi$ and $x = \frac{\pi}{2} + 2k\pi$.
:::

::: pitfall pit:teq-square (A squared equation has more solutions)
The equations $u = 1$ and $u = -1$ have the same square. After squaring, test every solution in the equation that you started with.
:::

::: check chk:teq-reduce
1. Solve $2\cos^2 x + \cos x - 1 = 0$.
2. Solve $\sin 2x = \cos x$. Do not divide by $\cos x$.
3. Solve $2\sin^2 x = 3\cos x$. Use $\sin^2 x = 1 - \cos^2 x$.
:::
