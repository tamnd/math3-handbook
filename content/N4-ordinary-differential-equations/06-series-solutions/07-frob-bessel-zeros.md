---
title: Zeros and size of Bessel functions
---

The positive zeros of $J_\nu$ decide the tones of a drum and the modes of a wave in a pipe. This section shows that there are infinitely many of them, that the zeros of neighbouring orders alternate, and how far apart they are. It also states the form of $J_\nu$ for large $x$ and uses it for the drum.

## Infinitely many zeros

The term $x y'$ in Bessel's equation can be removed. By @exr:lvar-normal-form the function $u = \sqrt{x} \, J_\nu(x)$ solves
$$ u'' + \Big( 1 + \frac{\frac14 - \nu^2}{x^2} \Big) u = 0 , \qquad x > 0 . $$ {#eq:frob-bessel-normal}
The factor $\sqrt{x}$ has no zero, so $u$ and $J_\nu$ have the same positive zeros. For large $x$ the coefficient is close to $1$, and the equation is close to $u'' + u = 0$, whose solutions $\sin(x - \varphi)$ have zeros at the distance $\pi$. Sturm's comparison theorem, which Chapter 8 proves, makes this precise:

> If $u'' + Q_1 u = 0$ and $v'' + Q_2 v = 0$ on an interval with continuous $Q_2 \ge Q_1$, and $u$ is a solution, not $0$, with zeros at $a < b$, then every solution $v$ has a zero in $[a, b]$.

So a larger coefficient means more oscillation. For @eq:frob-bessel-normal, let $0 < \kappa < 1$ and choose $X$ so large that $1 + (\frac14 - \nu^2)/x^2 \ge \kappa^2$ for $x \ge X$. The function $\sin(\kappa(x - a))$ solves $v'' + \kappa^2 v = 0$ and has the zeros $a$ and $a + \pi/\kappa$. For each $a \ge X$ the comparison theorem with $Q_1 = \kappa^2$ gives a zero of $u$ in $[a, a + \pi/\kappa]$. Hence $J_\nu$ has infinitely many positive zeros $j_{\nu,1} < j_{\nu,2} < \cdots$, and for large $k$ their distance is at most $\pi/\kappa$, for each $\kappa < 1$.

The comparison the other way gives a lower bound. If $\nu > \frac12$, the coefficient of @eq:frob-bessel-normal is less than $1$, and between two zeros of $u$ the function $\sin(x - a)$ has a zero for each $a$. So consecutive zeros of $J_\nu$ are at least $\pi$ apart. If $0 \le \nu < \frac12$, the same argument with the roles exchanged shows that they are at most $\pi$ apart. For $\nu = \frac12$ the distance is exactly $\pi$, by @prop:frob-bessel-half. In all cases the distance tends to $\pi$.

## The zeros alternate

::: example ex:frob-interlace (Interlacing of the zeros)
Between two consecutive positive zeros of $J_\nu$ there is exactly one zero of $J_{\nu + 1}$, for $\nu \ge 0$. By @eq:frob-bessel-derivative, $(x^{-\nu} J_\nu)' = -x^{-\nu} J_{\nu+1}$. If $a < b$ are consecutive zeros of $J_\nu$, they are zeros of $x^{-\nu} J_\nu$, and by Rolle's theorem its derivative has a zero in $(a, b)$, which is a zero of $J_{\nu + 1}$. In the same way $(x^{\nu+1} J_{\nu+1})' = x^{\nu+1} J_\nu$ gives a zero of $J_\nu$ between two zeros of $J_{\nu + 1}$. If $J_{\nu+1}$ had two zeros in $(a, b)$, then $J_\nu$ would have a zero between them, which is not the case. Finally, $J_{\nu+1}$ has no zero in $(0, j_{\nu,1})$: such a zero $c$ would give a zero of $J_\nu$ in $(0, c)$, by Rolle's theorem applied to $x^{\nu+1} J_{\nu+1}$ on $[0, c]$.
:::

The first zeros, computed by bisection with the function `BesselJ` of @alg:frob-bessel, are in the table. Each column alternates with the next one, as the example proves.

| $k$ | $j_{0,k}$ | $j_{1,k}$ | $j_{2,k}$ | $j_{3,k}$ |
|---|---|---|---|---|
| 1 | 2.40483 | 3.83171 | 5.13562 | 6.38016 |
| 2 | 5.52008 | 7.01559 | 8.41724 | 9.76102 |
| 3 | 8.65373 | 10.17347 | 11.61984 | 13.01520 |
| 4 | 11.79153 | 13.32369 | 14.79595 | 16.22347 |

## The size for large $x$

The comparison theorem gives the spacing of the zeros but not their position. The position needs the phase of $J_\nu$ for large $x$, which comes from an integral formula for $J_\nu$ and the methods of N23. We state the result [@olver2026, 10.17.3]: as $x \to \infty$,
$$ J_\nu(x) = \sqrt{\frac{2}{\pi x}} \Big( \cos\Big( x - \frac{\nu\pi}{2} - \frac{\pi}{4} \Big) + O\Big( \frac1x \Big) \Big) , $$ {#eq:frob-bessel-asymptotic}
and $Y_\nu$ has the same form with $\sin$ in place of $\cos$. For $\nu = \frac12$ this is exact, by @prop:frob-bessel-half. The amplitude $\sqrt{2/(\pi x)}$ is what @eq:frob-bessel-normal predicts: $u = \sqrt{x} J_\nu$ is close to a solution of $u'' + u = 0$, with a constant amplitude. @fig:frob-bessel-asymptotic compares $J_0$ with its form.

::: figure fig:frob-bessel-asymptotic {fig=n4-frob-bessel-asymptotic width=1.0}
Left: $J_0$ (solid) and $\sqrt{2/(\pi x)} \cos(x - \pi/4)$ (dashed) for $0 < x \le 12$. The two curves differ visibly only for $x < 3$. Right: the difference of the two for $3 \le x \le 30$. It is at most $0.0025$ for $x \ge 10$ and at most $0.0007$ for $x \ge 25$, and it decreases like $x^{-3/2}$, the size of the term $O(1/x)$ in @eq:frob-bessel-asymptotic times $\sqrt{2/(\pi x)}$.
:::

The zeros of the cosine in @eq:frob-bessel-asymptotic give the approximation
$$ j_{\nu,k} \approx \Big( k + \frac{\nu}{2} - \frac14 \Big) \pi . $$
For $\nu = 0$ it gives $2.356$, $5.498$, $8.639$, $11.781$ against the values $2.405$, $5.520$, $8.654$, $11.792$ of the table. The error decreases like $1/k$.

## The vibrating drum

A drum is a membrane stretched over a circle of radius $a$ and fixed at the rim. Its displacement $w(r, \theta, t)$ in polar coordinates satisfies the wave equation $w_{tt} = c^2 \Delta w$, where
$$ \Delta w = w_{rr} + \frac{1}{r} w_r + \frac{1}{r^2} w_{\theta\theta} $$
is the Laplace operator in polar coordinates, and $w = 0$ for $r = a$. We look for vibrations of a single frequency $\omega$ of the form $w = R(r) \cos(n\theta) \cos(\omega t)$ with an integer $n \ge 0$. Then the wave equation becomes
$$ R'' + \frac{1}{r} R' + \Big( \frac{\omega^2}{c^2} - \frac{n^2}{r^2} \Big) R = 0 . $$
With $x = \omega r / c$ this is Bessel's equation of order $n$. The solution must be bounded at the centre, which excludes $Y_n$, so $R(r) = J_n(\omega r/c)$ up to a factor. The rim condition $J_n(\omega a/c) = 0$ allows only the frequencies
$$ \omega_{n,k} = \frac{c}{a} \, j_{n,k} , \qquad n \ge 0 , \quad k \ge 1 . $$
On a string the frequencies are $1, 2, 3, \dots$ times the lowest one, and the tone has a definite pitch. On the drum they are $j_{n,k}/j_{0,1}$ times the lowest one, that is $1$, $1.593$, $2.136$, $2.295$, $2.653$, $2.917$, and so on, not integers. This is why a drum sounds different from a string. The nodal lines, where the membrane stays at rest, are the circles $r = a \, j_{n,l}/j_{n,k}$ with $l < k$ and the $2n$ rays where $\cos(n\theta) = 0$. @fig:frob-opening shows three of the modes.

::: check chk:frob-bessel-zeros
1. Show that consecutive zeros of $J_1$ are at least $\pi$ apart, and check it in the table.
2. Use @eq:frob-bessel-asymptotic to estimate $J_0(100)$ and the zero $j_{1,10}$.
3. A drum has the lowest frequency $100$ Hz. Find the frequencies of the modes $(1, 1)$ and $(0, 2)$.
:::
