---
title: Tangent and arctangent
---

The tangent is the slope of the line from the origin to the point $(\cos t, \sin t)$ of the circle. It is defined where the cosine is not zero.

::: definition def:tan (Tangent)
The **tangent** is the function $\tan x = \dfrac{\sin x}{\cos x}$, for all real $x$ with $\cos x \ne 0$, that is $x \ne \pi/2 + k\pi$.
:::

::: lean def:tan
:::

By @eq:elem-periodic, $\tan(x + \pi) = (-\sin x)/(-\cos x) = \tan x$, so the tangent has the period $\pi$. We study it on one period, $(-\pi/2, \pi/2)$. By the quotient rule and @prop:sin-sq-add-cos-sq,
$$ \tan' x = \frac{\cos x \cos x - \sin x \cdot (-\sin x)}{\cos^2 x} = \frac{1}{\cos^2 x} = 1 + \tan^2 x . $$ {#eq:elem-tan-derivative}
So $\tan' > 0$, and the tangent is strictly increasing on $(-\pi/2, \pi/2)$. As $x \to \pi/2$ from the left, $\sin x \to 1$ and $\cos x \to 0$ through positive values, so $\tan x \to \infty$; in the same way $\tan x \to -\infty$ as $x \to -\pi/2$ from the right. By @thm:intermediate-value the image of $(-\pi/2, \pi/2)$ is all of $\mathbb{R}$.

At $\pi/4$ the sine and the cosine agree: $\sin(\pi/4) = \cos(\pi/4 - \pi/2) = \cos(-\pi/4) = \cos(\pi/4)$, by @eq:elem-quarter-turn. So $\tan(\pi/4) = 1$, and with @prop:sin-sq-add-cos-sq, $\sin(\pi/4) = \cos(\pi/4) = 1/\sqrt 2$.

::: definition def:arctan (Arctangent)
The **arctangent** $\arctan : \mathbb{R} \to (-\pi/2, \pi/2)$ is the inverse of the tangent on $(-\pi/2, \pi/2)$: $\arctan y$ is the unique $x \in (-\pi/2, \pi/2)$ with $\tan x = y$.
:::

::: lean def:arctan
:::

By @thm:continuous-inverse the arctangent is continuous and strictly increasing, and by @thm:inverse-derivative and @eq:elem-tan-derivative,
$$ \arctan' y = \frac{1}{\tan'(\arctan y)} = \frac{1}{1 + y^2} . $$ {#eq:elem-arctan-derivative}
The arctangent is built from the series of $\sin$ and $\cos$, through a quotient and an inverse, yet its derivative is a simple rational function. Since $\arctan 0 = 0$, @thm:ftc-second gives
$$ \arctan x = \int_0^x \frac{dt}{1 + t^2} . $$ {#eq:elem-arctan-integral}
In particular $\arctan 1 = \pi/4$, so $\pi = 4 \int_0^1 dt/(1 + t^2)$. @fig:elem-tan-arctan shows the two functions. The arctangent tends to $\pm \pi/2$ at $\pm\infty$, because the tangent tends to $\pm\infty$ at $\pm \pi/2$.

::: figure fig:elem-tan-arctan {fig=n1-tan-arctan width=1}
(a) The tangent on $(-\pi/2, \pi/2)$, with the vertical asymptotes $x = \pm\pi/2$ dashed. (b) Its inverse, the arctangent, on $[-6, 6]$, with the horizontal asymptotes $y = \pm\pi/2$ dashed. Each graph is the mirror image of the other in the line $y = x$.
:::

## A series for pi

The integral @eq:elem-arctan-integral gives a series for $\pi$. The finite geometric sum $1 - q + q^2 - \dots + (-q)^{n-1} = (1 - (-q)^n)/(1 + q)$, with $q = t^2$, gives
$$ \frac{1}{1 + t^2} = \sum_{k=0}^{n-1} (-1)^k t^{2k} + \frac{(-1)^n t^{2n}}{1 + t^2} . $$ {#eq:elem-geometric-remainder}
This is exact, for each $n$ and each $t$; no infinite series is involved.

::: proposition prop:leibniz-pi (The series of Leibniz)
$$ \frac{\pi}{4} = 1 - \frac13 + \frac15 - \frac17 + \cdots = \sum_{k=0}^\infty \frac{(-1)^k}{2k + 1} . $$
More precisely, the partial sum $S_n = \sum_{k=0}^{n-1} (-1)^k/(2k + 1)$ satisfies $|\pi/4 - S_n| \le 1/(2n + 1)$.
:::

::: proof
Integrate @eq:elem-geometric-remainder from 0 to 1. By @eq:elem-arctan-integral and $\int_0^1 t^{2k}\,dt = 1/(2k + 1)$,
$$ \frac\pi4 = S_n + (-1)^n \int_0^1 \frac{t^{2n}}{1 + t^2}\,dt . $$
On $[0, 1]$ the integrand lies between 0 and $t^{2n}$, so by @thm:integral-properties the integral lies between 0 and $\int_0^1 t^{2n}\,dt = 1/(2n + 1)$. This tends to 0 as $n \to \infty$.
:::

::: lean prop:leibniz-pi
:::

The series is of little use for computing. Its error after $n$ terms is about $1/(4n)$ in $\pi/4$, so about $1/n$ in $\pi$, and each new digit of $\pi$ costs ten times as many terms. @fig:elem-leibniz-partial-sums shows the slow zigzag. The numbers $4 S_n$ are:

| $n$ | 1 | 2 | 3 | 4 | 10 | 100 | 1000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $4 S_n$ | 4 | 2.66667 | 3.46667 | 2.89524 | 3.04184 | 3.13159 | 3.14059 |
| $\pi - 4 S_n$ | $-0.858$ | $0.475$ | $-0.325$ | $0.246$ | $0.0998$ | $0.0100$ | $0.00100$ |

::: figure fig:elem-leibniz-partial-sums {fig=n1-leibniz-partial-sums width=0.8}
The numbers $4 S_n$ for $n = 1, \dots, 30$ (points). They lie above and below $\pi$ (dashed) in turn, inside the curves $\pi \pm 4/(2n + 1)$ of @prop:leibniz-pi, and the gap shrinks like $1/n$.
:::

The same integral with $x$ in place of 1 gives $\arctan x = x - x^3/3 + x^5/5 - \cdots$ for $|x| \le 1$, and for small $x$ this converges fast. Since $\tan$ has an addition formula, $\pi/4$ is a sum of arctangents of small numbers. For example $\arctan \tfrac12 + \arctan \tfrac13 = \pi/4$, by @exr:elem-tan-addition. Machin's formula $\pi/4 = 4 \arctan \tfrac15 - \arctan \tfrac1{239}$ of @alg:machin gains more than one digit per term.

::: check chk:elem-tan
1. Find the derivative of $\arctan(1/x)$ for $x > 0$, and explain the result with $\arctan(1/x) = \pi/2 - \arctan x$.
2. How many terms of the series of Leibniz does @prop:leibniz-pi need for an error below $10^{-4}$ in $\pi/4$?
3. Compute $\arctan \tfrac12 \approx \tfrac12 - \tfrac1{24} + \tfrac1{160}$, and bound the error.
:::
