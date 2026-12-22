---
title: Undoing an echo
---

Let $D \ge 1$ be the delay in samples and $a$ the size of the echo. The record is
$$ y[n] = x[n] + a\, x[n-D] . $$ {#eq:ztrf-echo}
We know $y$, $a$ and $D$, and we want $x$.

## One line of code

Try it with small numbers. Let $D = 2$ and $a = \frac12$, and let the sound be $x = (1, 2)$ at the times $0$ and $1$. Then $y = (1, 2, \frac12, 1)$. At the times $0$ and $1$ no echo has arrived, so $x[0] = 1$ and $x[1] = 2$. At the time $2$ the echo of $x[0]$ is there, and we know its size: $x[2] = \frac12 - \frac12 \cdot 1 = 0$. In the same way $x[3] = 1 - \frac12 \cdot 2 = 0$. The sound is back.

In general we solve @eq:ztrf-echo for $x[n]$:
$$ x[n] = y[n] - a\, x[n-D] . $$ {#eq:ztrf-echo-inverse}
The right side uses a value of $x$ that is already known. This is a recursion in the sense of @alg:ltis-filter, with $y$ as the input. At 8000 samples per second, a quarter of a second is $D = 2000$, and the program keeps the last 2000 results.

What does the recursion do to an error in $y$? Its impulse response $g$ is found by hand. The impulse gives $1$ at the time $0$. After $D$ steps it comes back with the factor $-a$, and after $2D$ steps with $(-a)^2$. So
$$ g[kD] = (-a)^k \quad (k \ge 0), \qquad g[n] = 0 \ \text{for all other } n , \qquad \lVert g \rVert_1 = \sum_{k \ge 0} \lvert a \rvert^k . $$ {#eq:ztrf-echo-taps}
For $\lvert a \rvert < 1$ the sum is $\frac{1}{1 - \lvert a \rvert}$. By @thm:ltis-stability the inverse is stable, and an error of size at most $\varepsilon$ in each $y[n]$ gives an error of at most $\frac{\varepsilon}{1 - \lvert a \rvert}$ in each $x[n]$. For $a = 0.6$ the factor is $2.5$. @fig:ztrf-echo shows the taps and the result.

## An echo that is louder than the voice

Let $a = 2$. This happens when the microphone stands near a loudspeaker that repeats the voice with a delay. The recursion @eq:ztrf-echo-inverse is still correct for exact numbers. But now $\lVert g \rVert_1 = \infty$, and an error of $10^{-6}$ in $y[0]$ gives an error of $2^{40} \cdot 10^{-6}$ after $40$ delays, which is more than a million.

There is another way. Solve the equation for the older sample:
$$ x[n] = \frac1a\, y[n+D] - \frac1a\, x[n+D] . $$ {#eq:ztrf-echo-future}
Start at the end of the record, where $x$ is $0$, and go backward in time. Each step divides an old error by $2$. The taps of this inverse are $\frac1a, -\frac{1}{a^2}, \frac{1}{a^3}, \dots$ at the times $-D, -2D, -3D, \dots$, and their absolute values have the sum $\frac{1}{\lvert a \rvert - 1}$. So the inverse is stable, but it is not causal: it needs the record of the future. For a stored record this does no harm. For a telephone call it is useless.

For $\lvert a \rvert = 1$ neither way is stable, and no other way helps. Take $a = 1$ and the tone $x[n] = e^{i\omega n}$ with $\omega = \frac{\pi}{D}$. The echo comes half a period late, so $y = 0$. The record of this tone is silent, and nobody can tell it from silence.

## Filters as polynomials

In @ex:ltis-polynomial a finite filter became a polynomial, and the convolution became the product. Write $z^{-1}$ for the variable, so that $z^{-1}$ stands for a delay by one step. The echo is the polynomial
$$ H(z) = 1 + a\, z^{-D} . $$
To undo the filter we need a series $G(z)$ with $G(z) H(z) = 1$. So we expand $\frac{1}{H(z)}$, and there are two ways to do it:
$$ \frac{1}{1 + a z^{-D}} = \sum_{k \ge 0} (-a)^k z^{-kD} , \qquad \frac{1}{1 + a z^{-D}} = \frac{a^{-1} z^D}{1 + a^{-1} z^D} = \sum_{k \ge 1} (-1)^{k-1} a^{-k} z^{kD} . $$ {#eq:ztrf-two-expansions}
The first series has the taps of @eq:ztrf-echo-inverse, and the second those of @eq:ztrf-echo-future. The formula on the left is the same. The first geometric series converges for $\lvert z \rvert^D > \lvert a \rvert$, the second for $\lvert z \rvert^D < \lvert a \rvert$. So a formula in $z$ does not fix a filter. The formula together with the place where the series converges does. And stability asks one thing of this place: it must contain the unit circle $\lvert z \rvert = 1$, because $\sum_n \lvert g[n] \rvert$ is the sum of the absolute values of the terms there.

::: example ex:ztrf-short-inverse (An echo removed with a few taps)
A finite filter can do almost the same. Stop the first series after $k = K$. Then
$$ \big( 1 + a z^{-D} \big) \sum_{k=0}^{K} (-a)^k z^{-kD} = 1 - (-a)^{K+1} z^{-(K+1)D} , $$
as you see by multiplying out. The result is the voice and one late echo of the size $\lvert a \rvert^{K+1}$. For $a = 0.6$ and $K = 9$ this size is $0.6^{10} = 0.0060$, a gain of $-44$ dB, and the echo comes $10D$ samples late. The filter has ten nonzero taps. The recursion needs one, and leaves no echo.
:::

::: check chk:ztrf-opening
1. A record has $y = (4, 0, 3, 0, \dots)$, with $y[n] = 0$ for $n \ge 3$, and the echo has $a = -\frac12$ and $D = 1$. Find $x[0], \dots, x[4]$ with @eq:ztrf-echo-inverse.
2. The two walls of a street give $y[n] = x[n] + a\, x[n-D] + b\, x[n-E]$ with $0 < D < E$. Write the recursion that removes both echoes. Show that it is stable if $\lvert a \rvert + \lvert b \rvert < 1$.
3. For which $a$ does the filter $1 + a z^{-D}$ have a stable inverse, and for which $a$ is this inverse causal?
:::
