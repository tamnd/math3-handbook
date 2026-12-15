---
title: "Using identities"
---

Identities are tools. With them we can write an expression in a shorter form, and find the largest and the smallest values of a function. They also turn a description of a curve with a parameter into an equation in $x$ and $y$. In this section we do each of these.

## Simplifying

To simplify an expression, write it with as few trigonometric functions as possible, and use the identities that we know. The rules of @prop:rad-symmetry remove the numbers $-x$, $\pi - x$, $\frac{\pi}{2} - x$ and so on from inside the functions.

::: example ex:idn-simplify (Three simplifications)
(a) For $\cos x \ne 0$: $\dfrac{1 - \sin^2 x}{\cos x} = \dfrac{\cos^2 x}{\cos x} = \cos x$.

(b) For every $x$: $\sin(\pi - x)\sin x + \cos(-x)\cos(2\pi - x) = \sin x \cdot \sin x + \cos x \cdot \cos x = 1$. Here $\sin(\pi - x) = \sin x$, $\cos(-x) = \cos x$ and $\cos(2\pi - x) = \cos(-x) = \cos x$.

(c) For $\cos x \ne 0$: $\cos^2 x\,(1 + \tan^2 x) = \cos^2 x \cdot \dfrac{1}{\cos^2 x} = 1$, by @eq:idn-tangent.
:::

## The range of a function

::: proposition prop:idn-fourth (The sum of fourth powers)
For every $x$,
$$ \sin^4 x + \cos^4 x = 1 - 2\sin^2 x\cos^2 x , $$
and the values of $\sin^4 x + \cos^4 x$ lie between $\frac12$ and 1. The value $\frac12$ is reached at $x = \frac{\pi}{4}$ and the value 1 at $x = 0$.
:::

::: proof
Square the Pythagorean identity:
$$ 1 = (\sin^2 x + \cos^2 x)^2 = \sin^4 x + 2\sin^2 x\cos^2 x + \cos^4 x . $$
This gives the formula. Now let $s = \sin^2 x$, so $\cos^2 x = 1 - s$ with $0 \le s \le 1$. Then $\sin^2 x\cos^2 x = s(1 - s)$. This is not negative, and
$$ \frac14 - s(1 - s) = s^2 - s + \frac14 = \left(s - \frac12\right)^2 \ge 0 . $$
So $0 \le \sin^2 x\cos^2 x \le \frac14$, and $\frac12 \le 1 - 2\sin^2 x\cos^2 x \le 1$. At $x = \frac{\pi}{4}$, $s = \frac12$ and the value is $\frac12$. At $x = 0$, $s = 0$ and the value is 1.
:::

@fig:idn-fourth shows the graph. It is a wave between $\frac12$ and 1, with the period $\frac{\pi}{2}$. With the formulas of Chapter 10 it becomes the sinusoid $\frac34 + \frac14\cos 4x$.

::: figure fig:idn-fourth {fig=s19-idn-fourth width=0.75}
The graph of $y = \sin^4 x + \cos^4 x$. It stays between the dashed lines $y = \frac12$ and $y = 1$.
:::

## Removing a parameter

A point that moves in the plane can be described by two functions of the time $t$: $x = f(t)$ and $y = g(t)$. The variable $t$ is a parameter. Often an identity removes $t$ and gives one equation in $x$ and $y$ for the path.

::: example ex:idn-ellipse (An oval path)
A point moves so that at the time $t$ it is at $(3\cos t, 2\sin t)$. Find an equation for its path.

We have $\frac{x}{3} = \cos t$ and $\frac{y}{2} = \sin t$. By @eq:idn-pythagorean,
$$ \frac{x^2}{9} + \frac{y^2}{4} = \cos^2 t + \sin^2 t = 1 . $$
Conversely, let $(x, y)$ satisfy this equation. Then $\left(\frac{x}{3}\right)^2 + \left(\frac{y}{2}\right)^2 = 1$, and @prop:idn-converse gives a $t$ with $\frac{x}{3} = \cos t$ and $\frac{y}{2} = \sin t$. So the path is exactly the set of points with $\frac{x^2}{9} + \frac{y^2}{4} = 1$. It is the unit circle stretched by 3 in the direction of the $x$-axis and by 2 in the direction of the $y$-axis, as in @fig:idn-ellipse. This curve is an ellipse, which you meet again in the study of conic sections.
:::

::: figure fig:idn-ellipse {fig=s19-idn-ellipse width=0.55}
The path of the point $(3\cos t, 2\sin t)$, with the unit circle inside it.
:::

## A first equation

Identities also turn an equation with two functions into an equation with one. Chapter 12 studies trigonometric equations in general. Here is one example.

::: example ex:idn-equation (One function instead of two)
Find all $x$ with $0 \le x < 2\pi$ and $2\sin^2 x + \cos x = 1$.

Replace $\sin^2 x$ by $1 - \cos^2 x$: $2 - 2\cos^2 x + \cos x = 1$, that is, $2\cos^2 x - \cos x - 1 = 0$. With $c = \cos x$ this is $(2c + 1)(c - 1) = 0$, so $\cos x = 1$ or $\cos x = -\frac12$. In $[0, 2\pi)$, $\cos x = 1$ only at $x = 0$, by @prop:wav-zeros. The cosine is $-\frac12$ at the two points of the circle with the first coordinate $-\frac12$: $x = \frac{2\pi}{3}$ and $x = \frac{4\pi}{3}$. So the solutions are 0, $\frac{2\pi}{3}$ and $\frac{4\pi}{3}$.
:::

::: check chk:idn-simplify
1. Simplify $\dfrac{\sin^2 x}{1 - \cos x}$ for $\cos x \ne 1$.
2. Simplify $\cos\left(\frac{\pi}{2} - x\right)\sin x - \cos(\pi - x)\cos x$.
3. A point is at $(\cos t, 5\sin t)$ at the time $t$. Find an equation for its path.
:::
