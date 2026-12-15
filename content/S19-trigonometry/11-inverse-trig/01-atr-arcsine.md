---
title: The arcsine
---

The sine is not one-to-one: many angles have the same sine. By the horizontal line test of S17 (@thm:finv-horizontal-line), it has no inverse on all of $\mathbb{R}$. We do what S17 did with $x^2$ (@prop:finv-quadratic): we keep only a part of the domain on which the function is one-to-one.

## A part of the domain

We want a part that is an interval, that contains the small positive angles, and on which the sine takes each value from $-1$ to 1 once. The interval $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ does this. On it the sine increases from $-1$ to 1 (@prop:wav-increasing), as the coloured part of @fig:atr-opening shows. So each number $y$ in $[-1, 1]$ is the sine of exactly one angle in this interval.

::: definition def:atr-arcsine (Arcsine)
Let $y$ be a number with $-1 \le y \le 1$. The **arcsine** of $y$, written $\arcsin y$, is the angle $x$ with
$$ -\frac{\pi}{2} \le x \le \frac{\pi}{2} \qquad \text{and} \qquad \sin x = y . $$
The function $\arcsin$ has the domain $[-1, 1]$ and the range $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. It is the inverse of the sine restricted to $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$.
:::

The equation $\sin x = y$ has infinitely many solutions, and $\arcsin y$ is one of them. It is the **principal value**: the solution that we choose by a fixed rule, here the rule to take the solution in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. Chapter 12 finds all the other solutions from the principal value.

::: example ex:atr-values (Exact values)
$\arcsin\frac12 = \frac{\pi}{6}$, since $\sin\frac{\pi}{6} = \frac12$ and $\frac{\pi}{6}$ lies in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. The angle $\frac{5\pi}{6}$ also has the sine $\frac12$, but it is not in the interval.

$\arcsin\left(-\frac{\sqrt2}{2}\right) = -\frac{\pi}{4}$, since $\sin\left(-\frac{\pi}{4}\right) = -\frac{\sqrt2}{2}$. The answer is negative. The angle $\frac{5\pi}{4}$ has the same sine, but it is not in the interval.

$\arcsin 1 = \frac{\pi}{2}$, $\arcsin 0 = 0$ and $\arcsin(-1) = -\frac{\pi}{2}$. The number $\arcsin 2$ does not exist, since no sine is larger than 1.
:::

## The calculator button

On most calculators the button for the arcsine has the label $\sin^{-1}$. Here the $-1$ means the inverse function, not a power. In this book we write $\arcsin$, and we read the label $\sin^{-1}$ only on calculator buttons.

::: example ex:atr-calculator (The ladder)
For the ladder of the opening, $\arcsin 0.8 \approx 0.9273$ in radians, or $53.13^\circ$ in degrees. Set the mode of the calculator first. The answer of the calculator always lies between $-90^\circ$ and $90^\circ$, or between $-\frac{\pi}{2}$ and $\frac{\pi}{2}$ in radians.
:::

::: pitfall pit:atr-reciprocal (An inverse is not a reciprocal)
The function $\arcsin$ is not $\frac{1}{\sin}$. Test with one number: $\arcsin 1 = \frac{\pi}{2} \approx 1.57$, but $\frac{1}{\sin 1} \approx 1.19$. The exponent in $\sin^2 x$ is a power, and so $\sin^{-1} x$ looks like $(\sin x)^{-1}$. This is the reason the book writes $\arcsin x$.
:::

## The graph

By @thm:finv-mirror, the graph of an inverse is the mirror image of the graph of the function in the line $y = x$. @fig:atr-arcsine shows the two graphs.

::: figure fig:atr-arcsine {fig=s19-atr-arcsine width=0.6}
The graph of the sine on $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ and its mirror image in the dashed line $y = x$, the graph of $\arcsin$. The arcsine increases from $-\frac{\pi}{2}$ at $x = -1$ to $\frac{\pi}{2}$ at $x = 1$.
:::

The graph of the arcsine is symmetric about the origin. This is the next rule.

::: proposition prop:atr-arcsine-odd (The arcsine is odd)
For every $y$ in $[-1, 1]$, $\arcsin(-y) = -\arcsin y$.
:::

::: proof
Let $x = \arcsin y$. Then $-x$ lies in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$ too, and $\sin(-x) = -\sin x = -y$. So $-x$ is the angle of the definition for $-y$, and $\arcsin(-y) = -x$.
:::

## The cancel rules

By @prop:finv-cancel, a function and its inverse undo each other. For the arcsine this says:
$$ \sin(\arcsin y) = y \quad \text{for } -1 \le y \le 1 , \qquad \arcsin(\sin x) = x \quad \text{for } -\frac{\pi}{2} \le x \le \frac{\pi}{2} . $$ {#eq:atr-cancel}
The first rule holds for every $y$ for which $\arcsin y$ exists. The second rule holds only on the restricted domain.

::: example ex:atr-outside (Outside the interval)
Find $\arcsin\left(\sin\frac{5\pi}{6}\right)$.

The angle $\frac{5\pi}{6}$ is not in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, so the answer is not $\frac{5\pi}{6}$. We have $\sin\frac{5\pi}{6} = \frac12$, and $\arcsin\frac12 = \frac{\pi}{6}$. So $\arcsin\left(\sin\frac{5\pi}{6}\right) = \frac{\pi}{6}$.
:::

::: pitfall pit:atr-cancel (The arcsine does not always undo the sine)
The rule $\arcsin(\sin x) = x$ holds only for $x$ in $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$. For other $x$, the value $\arcsin(\sin x)$ is the angle in this interval with the same sine as $x$.
:::

::: check chk:atr-arcsine
1. Find $\arcsin\frac{\sqrt3}{2}$, $\arcsin\left(-\frac12\right)$ and $\arcsin\left(-1\right)$.
2. Find $\sin\left(\arcsin 0.3\right)$ and $\arcsin\left(\sin\frac{2\pi}{3}\right)$.
3. Use a calculator to find $\arcsin 0.25$ in degrees and in radians.
:::
