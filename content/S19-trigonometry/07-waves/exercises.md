---
title: Exercises
---

::: exercise exr:wav-read {level=1}
Use the graphs of the sine and the cosine. Find all $x$ with $-2\pi \le x \le 2\pi$ such that

(a) $\sin x = 1$ (b) $\cos x = 0$ (c) $\sin x = -1$ (d) $\cos x = 1$ (e) $\sin x = \cos x = 0$.
:::

::: exercise exr:wav-amp-period {level=1}
Give the amplitude and the period.

(a) $y = 4\sin x$ (b) $y = \sin 5x$ (c) $y = -3\cos\frac{x}{4}$ (d) $y = \frac12\sin\frac{2\pi x}{3}$ (e) $y = 7\cos 0.5x$ (f) $y = -\sin(-2x)$
:::

::: exercise exr:wav-parts {level=1}
Give the amplitude, the period, the midline, a phase shift, the largest value and the smallest value.

(a) $y = 2\sin\left(x - \frac{\pi}{4}\right) + 3$ (b) $y = 5\sin(4x + \pi) - 1$ (c) $y = -\cos\left(\frac{x}{2} - \frac{\pi}{6}\right)$ (d) $y = 10 + 6\sin\frac{\pi(t - 2)}{12}$
:::

::: exercise exr:wav-five {level=1}
Draw one period of each graph with five points.

(a) $y = 2\sin 3x$ (b) $y = -\cos\frac{x}{2}$ (c) $y = 1 + \sin\left(x - \frac{\pi}{4}\right)$
:::

::: exercise exr:wav-compare {level=1}
Without a calculator, decide which number is larger. Give a reason with an interval where the function increases or decreases.

(a) $\sin 0.5$ or $\sin 1.2$ (b) $\sin 2$ or $\sin 2.5$ (c) $\cos 1$ or $\cos 1.2$ (d) $\tan 1.2$ or $\tan 1.4$ (e) $\cos(-0.3)$ or $\cos 0.5$
:::

::: exercise exr:wav-tan-basic {level=1}
Give the period and the vertical asymptotes of the graph.

(a) $y = \tan 2x$ (b) $y = \tan\frac{x}{2}$ (c) $y = \tan\left(x - \frac{\pi}{4}\right)$
:::

::: exercise exr:wav-match {level=2}
Which of these functions are equal to $\cos x$ for every $x$? Give a reason for each from @prop:rad-symmetry or @prop:rad-repeat.

(a) $\sin\left(x + \frac{\pi}{2}\right)$ (b) $\sin\left(x - \frac{\pi}{2}\right)$ (c) $-\sin\left(x - \frac{\pi}{2}\right)$ (d) $\cos(-x)$ (e) $\cos(x + \pi)$ (f) $\cos(x - 2\pi)$
:::

::: exercise exr:wav-from-graph {level=2}
A wave of the shape of the sine has a highest point at $(2, 7)$, and the next lowest point is $(5, 1)$. Find a formula with the sine and a formula with the cosine. Check both at $x = 5$.
:::

::: exercise exr:wav-cos-decreasing {level=2}
Prove that the cosine decreases on $[0, \pi]$: if $0 \le a < b \le \pi$, then $\cos a > \cos b$. Use $\cos x = \sin\left(\frac{\pi}{2} - x\right)$ and @prop:wav-increasing.
:::

::: exercise exr:wav-count {level=2}
Use the graph of the sine. How many numbers $x$ with $0 \le x \le 4\pi$ satisfy

(a) $\sin x = 0.3$ (b) $\sin x = -1$ (c) $\sin x = 1.2$ (d) $|\sin x| = \frac12$?
:::

::: exercise exr:wav-big-wheel {level=2}
A big wheel has the radius 60 m and its centre 67 m above the ground. It makes one turn in 30 minutes. A passenger boards at the lowest point.

(a) Write the height $h(t)$ of the passenger after $t$ minutes.

(b) Find the height after 5 minutes and after 25 minutes.

(c) For how many minutes of each turn is the passenger more than 97 m high?
:::

::: exercise exr:wav-temperature {level=2}
In a city the average temperature is highest in July, at $29^\circ$C, and lowest in January, at $17^\circ$C. Let $n$ be the number of the month, with $n = 1$ for January. Find a sinusoid for the average temperature, and use it to estimate the temperature in April and in October.
:::

::: exercise exr:wav-spring {level=2}
A weight on a spring moves up and down. Its height in centimetres is measured every 0.1 second:

| $t$ (s) | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 |
| --- | --- | --- | --- | --- | --- | --- |
| $y$ (cm) | 35 | 50 | 35 | 20 | 35 | 50 |

Find a sinusoid that fits the table, and predict the height at $t = 1.25$.
:::

::: exercise exr:wav-squares {level=3}
(a) Prove that $|\sin x|$ is periodic with the period $\pi$.

(b) Prove that $\sin^2 x$ is periodic with the period $\pi$.

(c) Is $\sin|x|$ periodic? Draw its graph and explain.
:::

::: exercise exr:wav-sum {level=3}
Let $f(x) = \sin 2x + \sin 3x$.

(a) Prove that $2\pi$ is a period of $f$.

(b) Prove that $\pi$ is not a period of $f$. Find one $x$ with $f(x + \pi) \ne f(x)$.

(c) Let $a$ and $b$ be positive whole numbers. Prove that $\sin ax + \sin bx$ is periodic.
:::

::: exercise exr:wav-not-periodic {level=3}
Prove that $f(x) = x + \sin x$ is not periodic. Then prove that $g(x) = x\sin x$ is not periodic.
:::

::: exercise exr:wav-line {level=3}
How many solutions has the equation $\sin x = \frac{x}{10}$? Explain why every solution has $|x| \le 10$, and use the graphs of $y = \sin x$ and $y = \frac{x}{10}$ to count them.
:::

::: exercise exr:wav-cot {level=3}
Let $f(x) = \frac{\cos x}{\sin x}$ for every $x$ that is not a multiple of $\pi$. Prove that the line $x = \pi$ is a vertical asymptote of the graph of $f$. Follow the proof of @thm:wav-asymptote.
:::

::: exercise exr:wav-multiples {level=4}
Let $f$ be a periodic function with the period $T$, the smallest positive period.

(a) Prove that if $p$ and $q$ are periods with $p > q$, then $p - q$ is a period.

(b) Prove that every period of $f$ is a whole multiple of $T$.

(c) Use (b) and @thm:wav-period to find all periods of the sine.
:::

::: exercise exr:wav-sin-square {level=4}
Prove that $f(x) = \sin(x^2)$ is not periodic. Use the zeros $x = \sqrt{k\pi}$ for whole numbers $k \ge 0$: show that the gap between two neighbouring positive zeros becomes as small as you like, while the zeros of a periodic function repeat with the same gaps.
:::

## Talk about it

1. Explain to a friend why the graph of the cosine is the graph of the sine moved to the left, and not to the right. Use the unit circle.
2. A sinusoid has many phase shifts. Why is it still useful to speak of "the" phase shift in an example?
3. The tangent has no amplitude. Why does the definition of the amplitude not apply to it?
4. Project. Find a table of the times of sunrise and sunset for your town for one year, or a tide table for a harbour. Compute the hours of daylight or the depths, and fit a sinusoid. Where does the model fit well, and where does it fail?
