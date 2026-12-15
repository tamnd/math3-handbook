---
title: Exercises
---

::: exercise exr:atr-values {level=1}
Find the exact values.

(a) $\arcsin\frac{\sqrt2}{2}$ (b) $\arccos\left(-\frac{\sqrt2}{2}\right)$ (c) $\arctan\frac{1}{\sqrt3}$ (d) $\arcsin\left(-\frac{\sqrt3}{2}\right)$ (e) $\arccos(-1)$ (f) $\arctan 0$
:::

::: exercise exr:atr-calculator {level=1}
(a) Use a calculator to find $\arcsin 0.3$, $\arccos(-0.8)$ and $\arctan 4$ in radians and in degrees.

(b) Find all the angles $x$ with $0^\circ \le x < 360^\circ$ and $\sin x = 0.3$. Which of them does the calculator give?
:::

::: exercise exr:atr-domain {level=1}
Which of these numbers exist? Give a reason.

(a) $\arcsin 1.2$ (b) $\arccos\sqrt2$ (c) $\arcsin\frac{\pi}{4}$ (d) $\arctan 1000$
:::

::: exercise exr:atr-cancel {level=1}
Find the values.

(a) $\sin(\arcsin 0.4)$ (b) $\arcsin\left(\sin\frac{\pi}{7}\right)$ (c) $\arcsin\left(\sin\frac{6\pi}{7}\right)$ (d) $\arccos\left(\cos\left(-\frac{\pi}{3}\right)\right)$ (e) $\arctan\left(\tan\frac{3\pi}{4}\right)$
:::

::: exercise exr:atr-compose {level=1}
Find the exact values.

(a) $\sin\left(\arccos\frac{5}{13}\right)$ (b) $\tan\left(\arcsin\frac35\right)$ (c) $\cos(\arctan 2)$ (d) $\sin\left(\arctan\left(-\frac34\right)\right)$
:::

::: exercise exr:atr-ramp {level=1}
(a) A ramp for wheelchairs rises 1 m on each 12 m of horizontal distance. Find its angle with the horizontal in degrees.

(b) A road has the slope $8\%$. Find its angle with the horizontal.

(c) A ladder 4 m long stands with its foot 1.5 m from a wall. Find the angle between the ladder and the ground.
:::

::: exercise exr:atr-reciprocal-pair {level=2}
Prove @eq:atr-reciprocal without a triangle: let $a = \arctan x$ for $x > 0$, and show that $\frac{\pi}{2} - a$ is the arctangent of $\frac1x$. Then show that the sum is $-\frac{\pi}{2}$ for $x < 0$.
:::

::: exercise exr:atr-double {level=2}
(a) Show that $\cos(2\arcsin x) = 1 - 2x^2$ for $-1 \le x \le 1$.

(b) Show that $\sin(2\arctan x) = \frac{2x}{1 + x^2}$ for every $x$.

(c) Find $\tan\left(2\arctan\frac13\right)$.
:::

::: exercise exr:atr-two-sums {level=2}
Show that $\arctan\frac12 + \arctan\frac15 + \arctan\frac18 = \frac{\pi}{4}$. First add two of the arctangents.
:::

::: exercise exr:atr-graph-sketch {level=2}
Sketch the graphs and give the domain and the range of each function.

(a) $y = \arcsin\frac{x}{2}$ (b) $y = \arccos x - \frac{\pi}{2}$ (c) $y = 2\arctan x$

In (b), compare the graph with the graph of the arcsine. Explain the result with @thm:atr-complement.
:::

::: exercise exr:atr-solve {level=2}
Solve the equations, or show that they have no solution.

(a) $\arcsin x = \frac{\pi}{3}$ (b) $\arccos(2x - 1) = \frac{\pi}{3}$ (c) $\arctan x = 1.5$ (d) $\arctan x = 2$ (e) $\arcsin x = 2$
:::

::: exercise exr:atr-sin-sin {level=2}
(a) Show that $\arcsin(\sin x) = \pi - x$ for $\frac{\pi}{2} \le x \le \frac{3\pi}{2}$.

(b) Sketch the graph of $y = \arcsin(\sin x)$ for $-\frac{\pi}{2} \le x \le \frac{5\pi}{2}$. What shape does it have?

(c) Sketch the graph of $y = \sin(\arcsin x)$. Where is it defined?
:::

::: exercise exr:atr-arccos-arctan {level=2}
Show that $\arccos x = \arctan\frac{\sqrt{1 - x^2}}{x}$ for $0 < x \le 1$. What is the correct rule for $-1 \le x < 0$?
:::

::: exercise exr:atr-inclination {level=2}
Find the angle of inclination, in radians and in degrees, of the lines with the slopes $1$, $-1$, $\sqrt3$ and $-2$.
:::

::: exercise exr:atr-three-squares-again {level=3}
In Chapter 9, @exr:afm-three-squares shows with three squares in a row that $\arctan 1 + \arctan\frac12 + \arctan\frac13 = \frac{\pi}{2}$.

(a) Prove this again with @thm:atr-arctan-sum.

(b) Show that $\arctan 1 + \arctan 2 + \arctan 3 = \pi$. Use (a) and @eq:atr-reciprocal.
:::

::: exercise exr:atr-half-seventh {level=3}
Show that $\frac{\pi}{4} = 2\arctan\frac12 - \arctan\frac17$. Check the condition of @thm:atr-arctan-sum at each step.
:::

::: exercise exr:atr-one-seventh {level=3}
Show that $\frac{\pi}{4} = 2\arctan\frac13 + \arctan\frac17$.
:::

::: exercise exr:atr-arcsin-sum {level=3}
Show that $\arcsin\frac35 + \arcsin\frac{5}{13} = \arcsin\frac{56}{65}$.
:::

::: exercise exr:atr-arctan-sum-cases {level=3}
Let $x > 0$ and $y > 0$.

(a) Show that $\arctan x + \arctan y = \frac{\pi}{2}$ if $xy = 1$.

(b) Show that $\arctan x + \arctan y = \pi + \arctan\frac{x + y}{1 - xy}$ if $xy > 1$.

(c) Use (b) to find $\arctan 2 + \arctan 3$.
:::

::: exercise exr:atr-telescoping {level=4}
(a) Show that $\arctan\frac1n - \arctan\frac{1}{n + 1} = \arctan\frac{1}{n^2 + n + 1}$ for every whole number $n \ge 1$.

(b) Find the sum
$$ \arctan\frac13 + \arctan\frac17 + \arctan\frac{1}{13} + \cdots + \arctan\frac{1}{N^2 + N + 1} . $$

(c) What number does the sum come close to when $N$ becomes large?
:::

## Talk about it

1. A friend says that $\sin^{-1} 0.5 = \frac{1}{\sin 0.5}$. Explain the two meanings of the exponent $-1$, and why the book writes $\arcsin$.
2. The arcsine uses the interval $\left[-\frac{\pi}{2}, \frac{\pi}{2}\right]$, but the arccosine uses $[0, \pi]$. Why can the arccosine not use the same interval as the arcsine?
3. The rule $\sin(\arcsin x) = x$ holds for every $x$ in its domain, but $\arcsin(\sin x) = x$ does not. Explain the difference with the graphs of @exr:atr-sin-sin.
4. Project. Find all the pairs of whole numbers $1 \le a < b$ with $\arctan\frac1a + \arctan\frac1b = \frac{\pi}{4}$. Then look for triples $a < b < c$ with $\arctan\frac1a + \arctan\frac1b + \arctan\frac1c = \frac{\pi}{4}$, as in @exr:atr-two-sums.
