---
title: Equations with a sine and a cosine
---

The equation
$$ a\sin x + b\cos x = c $$
contains the sine and the cosine of the same angle, both to the first power. We solve it in two ways: with the form $R\sin(x + \varphi)$ of Chapter 9, and with the substitution $t = \tan\frac{x}{2}$ of Chapter 10.

## One wave

By @thm:afm-harmonic, $a\sin x + b\cos x = R\sin(x + \varphi)$ with $R = \sqrt{a^2 + b^2}$. So the equation becomes the basic equation $\sin(x + \varphi) = \frac{c}{R}$.

::: example ex:teq-harmonic (The equation $\sin x + \sqrt3\cos x = 1$)
Here $R = \sqrt{1 + 3} = 2$, with $\cos\varphi = \frac12$ and $\sin\varphi = \frac{\sqrt3}{2}$, so $\varphi = \frac{\pi}{3}$. The equation is $2\sin\left(x + \frac{\pi}{3}\right) = 1$, so $\sin\left(x + \frac{\pi}{3}\right) = \frac12$. By @thm:teq-sine,
$$ x + \frac{\pi}{3} = \frac{\pi}{6} + 2k\pi \qquad \text{or} \qquad x + \frac{\pi}{3} = \frac{5\pi}{6} + 2k\pi . $$
So $x = -\frac{\pi}{6} + 2k\pi$ or $x = \frac{\pi}{2} + 2k\pi$. In $[0, 2\pi)$ the solutions are $\frac{\pi}{2}$ and $\frac{11\pi}{6}$, as @fig:teq-harmonic shows.
:::

::: figure fig:teq-harmonic {fig=s19-teq-harmonic width=0.85}
The graph of $y = \sin x + \sqrt3\cos x$, which is $y = 2\sin\left(x + \frac{\pi}{3}\right)$, and the line $y = 1$. They meet at $x = \frac{\pi}{2}$ and $x = \frac{11\pi}{6}$.
:::

The wave $R\sin(x + \varphi)$ takes every value from $-R$ to $R$ and no other value. This tells us at once when the equation has a solution.

::: proposition prop:teq-solvable (When the equation has a solution)
Let $a$ and $b$ be numbers, not both 0. The equation $a\sin x + b\cos x = c$ has a solution exactly when $c^2 \le a^2 + b^2$.
:::

::: proof
By @thm:afm-harmonic, the equation is $\sin(x + \varphi) = \frac{c}{R}$ with $R = \sqrt{a^2 + b^2}$. By @thm:teq-sine it has a solution exactly when $-1 \le \frac{c}{R} \le 1$, that is, when $c^2 \le R^2$.
:::

For example, $3\sin x + 4\cos x = 6$ has no solution, since $36 > 9 + 16$. The largest value of $3\sin x + 4\cos x$ is 5.

## The half angle substitution

By @thm:dha-t, $\sin x = \frac{2t}{1 + t^2}$ and $\cos x = \frac{1 - t^2}{1 + t^2}$ with $t = \tan\frac{x}{2}$. Then the equation becomes an equation in $t$ without the sine and the cosine.

::: example ex:teq-half-angle (The equation $2\sin x - \cos x = 1$)
With $t = \tan\frac{x}{2}$, multiply by $1 + t^2$:
$$ 4t - (1 - t^2) = 1 + t^2 , $$
so $4t = 2$ and $t = \frac12$. Then $\frac{x}{2} = \arctan\frac12 + k\pi$, and $x = 2\arctan\frac12 + 2k\pi \approx 0.9273 + 2k\pi$.

The value $x = \pi$ has no $t$, so we test it on its own (@pit:dha-lost-pi): $2\sin\pi - \cos\pi = 0 + 1 = 1$. So $x = \pi + 2k\pi$ are solutions too. The general solution is $x = 2\arctan\frac12 + 2k\pi$ or $x = \pi + 2k\pi$.
:::

In this example the equation in $t$ had degree 1, because the terms $t^2$ cancelled. They cancel exactly when $x = \pi$ is a solution. In general the equation in $t$ has degree 2, and then it has 0, 1 or 2 roots.

::: pitfall pit:teq-lost-pi (Test the angle that $t$ misses)
The substitution $t = \tan\frac{x}{2}$ loses every solution of the form $x = \pi + 2k\pi$. Test $x = \pi$ in the equation before or after the substitution.
:::

## Which method?

The form $R\sin(x + \varphi)$ shows the shape of the graph and the number of solutions, and it works well when $\varphi$ is an angle of Chapter 2. The substitution needs no angle $\varphi$, and it turns the equation into algebra. Both methods give the same solutions. In @ex:teq-half-angle, $2\arctan\frac12$ is the angle with the tangent $\frac43$, as in Chapter 11.

::: check chk:teq-harmonic
1. Solve $\sin x - \cos x = 1$ with the form $R\sin(x + \varphi)$.
2. For which numbers $c$ has $5\sin x + 12\cos x = c$ a solution?
3. Solve $\sin x + \cos x = -1$ with $t = \tan\frac{x}{2}$. Do not forget $x = \pi$.
:::
