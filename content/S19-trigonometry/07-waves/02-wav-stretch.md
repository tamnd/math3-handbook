---
title: "Amplitude and period"
---

The wave of the wheel swings 10 m above and below its centre line, and it repeats every 8 minutes. The wave $y = \sin x$ swings 1 unit and repeats every $2\pi$. In this section we change these two numbers with the stretches of S17.

## The amplitude

::: definition def:wav-amplitude (Amplitude)
Let $f$ be a periodic function with the largest value $M$ and the smallest value $m$. The **amplitude** of $f$ is the number $\frac{M - m}{2}$.
:::

The amplitude is half the height from the lowest point of the wave to the highest point. For the sine and the cosine, $M = 1$ and $m = -1$, so the amplitude is 1. For the wheel, $M = 22$ and $m = 2$, so the amplitude is 10, the radius of the wheel.

Let $A > 0$. The graph of $y = A\sin x$ is the graph of $y = \sin x$ stretched by the factor $A$ in the direction of the $y$-axis (@thm:tr-vertical-stretch). Every height is multiplied by $A$, so the wave goes from $-A$ to $A$, and its amplitude is $A$. The zeros stay where they are. @fig:wav-stretch (a) shows $y = 2\sin x$. For $A < 0$ the graph of $y = A\sin x$ is the graph of $y = |A|\sin x$ reflected in the $x$-axis (@thm:tr-mirror-x). It goes from $-|A|$ to $|A|$ too, so the amplitude is $|A|$.

## The period

Let $B > 0$. The graph of $y = \sin Bx$ is the graph of $y = \sin x$ with every point $(p, q)$ moved to $\left(\frac{p}{B}, q\right)$, by @thm:tr-horizontal-stretch. For $B > 1$ the graph is pressed towards the $y$-axis, and for $B < 1$ it is pulled away from it. A full wave of the sine runs from 0 to $2\pi$. So a full wave of $y = \sin Bx$ runs from 0 to $\frac{2\pi}{B}$. @fig:wav-stretch (b) shows $y = \sin 2x$, with two waves where the sine has one.

::: figure fig:wav-stretch {fig=s19-wav-stretch width=0.95}
(a) The graph of $y = 2\sin x$: the amplitude is 2 and the period is still $2\pi$. (b) The graph of $y = \sin 2x$: the amplitude is still 1 and the period is $\pi$. The dashed graph is $y = \sin x$.
:::

::: theorem thm:wav-stretch (Amplitude and period of $A\sin Bx$)
Let $A \ne 0$ and $B > 0$. The functions $f(x) = A\sin Bx$ and $g(x) = A\cos Bx$ are periodic, with the period $\frac{2\pi}{B}$ and the amplitude $|A|$.
:::

::: proof
We give the proof for $f$; the proof for $g$ is the same with the cosine. First, $\frac{2\pi}{B}$ is a period:
$$ f\left(x + \frac{2\pi}{B}\right) = A\sin(Bx + 2\pi) = A\sin Bx = f(x) . $$
Now let $p > 0$ be any period of $f$. Then $A\sin(Bx + Bp) = A\sin Bx$ for every $x$. Divide by $A$ and write $u = Bx$. As $x$ runs over all real numbers, so does $u$. So $\sin(u + Bp) = \sin u$ for every $u$, and $Bp$ is a period of the sine. By @thm:wav-period, $Bp \ge 2\pi$, so $p \ge \frac{2\pi}{B}$. Thus $\frac{2\pi}{B}$ is the smallest period.

For the amplitude, $Bx$ runs over all real numbers. So by @prop:wav-range, $\sin Bx$ takes every value from $-1$ to 1 and no other. Then $A\sin Bx$ takes every value from $-|A|$ to $|A|$. So $M = |A|$, $m = -|A|$ and the amplitude is $\frac{M - m}{2} = |A|$.
:::

The number $B$ is the number of full waves in an interval of the length $2\pi$. The number of waves in one unit of $x$ is $\frac{B}{2\pi}$, the reciprocal of the period. In physics this number is the frequency. Large $B$ gives short waves and a high frequency.

If $B < 0$, write $\sin Bx = -\sin(|B| x)$, as the sine is odd. So $y = A\sin Bx$ is $y = -A\sin|B|x$, with the period $\frac{2\pi}{|B|}$. For the cosine, $\cos Bx = \cos|B|x$, as the cosine is even.

::: example ex:wav-stretch (Reading $A$ and $B$)
(a) $y = 3\sin\frac{x}{2}$ has the amplitude 3 and the period $\frac{2\pi}{1/2} = 4\pi$. It rises from 0 to 3 at $x = \pi$, falls to 0 at $x = 2\pi$, reaches $-3$ at $x = 3\pi$ and comes back to 0 at $x = 4\pi$.

(b) $y = -2\cos 3x$ has the amplitude 2 and the period $\frac{2\pi}{3}$. At $x = 0$ it is $-2$, its smallest value. It reaches its largest value 2 at $x = \frac{\pi}{3}$, half a period later.

(c) The height of the wheel, $h(t) = 12 + 10\sin\frac{\pi t}{4}$, has $A = 10$ and $B = \frac{\pi}{4}$. Its period is $\frac{2\pi}{\pi/4} = 8$ minutes, as it should be.
:::

::: example ex:wav-tone (A tone)
A tuning fork for the note A makes the air pressure near the ear swing 440 times per second. A model of the change of pressure is $y = a\sin(880\pi t)$, with $t$ in seconds. The period is $\frac{2\pi}{880\pi} = \frac{1}{440}$ s. A louder tone has a larger amplitude $a$, and a higher tone has a shorter period.
:::

## Drawing one period

To draw $y = A\sin Bx$ with $A > 0$ and $B > 0$, find the period $T = \frac{2\pi}{B}$. Divide the interval $[0, T]$ into four equal parts. At the five points $0$, $\frac{T}{4}$, $\frac{T}{2}$, $\frac{3T}{4}$ and $T$ the function takes the values $0$, $A$, $0$, $-A$, $0$. Join these points with the shape of the sine, and repeat the piece. For $y = A\cos Bx$ the five values are $A$, $0$, $-A$, $0$, $A$.

::: example ex:wav-five (Five points)
For $y = 4\cos\frac{\pi x}{3}$, the period is $T = \frac{2\pi}{\pi/3} = 6$. The five points are $(0, 4)$, $(1.5, 0)$, $(3, -4)$, $(4.5, 0)$ and $(6, 4)$.
:::

::: check chk:wav-stretch
1. Give the amplitude and the period of $y = 5\sin 4x$, of $y = -\frac12\cos\frac{x}{3}$ and of $y = 2\sin \pi x$.
2. Find $B > 0$ such that $y = \sin Bx$ has the period 10.
3. A function has the largest value 7 and the smallest value $-3$. What is its amplitude?
:::
