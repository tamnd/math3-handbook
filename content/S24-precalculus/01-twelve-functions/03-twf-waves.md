---
title: "Sine and cosine"
---

The sine and the cosine describe many things that repeat. Examples are the swing of a pendulum, the height of a seat on a Ferris wheel, the voltage in a wall socket, the length of the day over a year. This section recalls their graphs from S19 and proves the link between the two.

## From the circle to the wave

In this book, angles are measured in radians, as in S19, and $x$ is a real number, not a count of degrees. Walk the distance $t$ along the unit circle, counterclockwise from the point $(1, 0)$. You arrive at a point, and its coordinates are $(\cos t, \sin t)$. When $t$ is negative, walk clockwise. So $\sin t$ is the height of the point and $\cos t$ is its distance to the right of the $y$-axis, with a sign.

@fig:twf-circle-wave carries the height across from the circle to a graph. As $t$ grows from 0 to $2\pi$, the point goes around once. Its height traces one wave of the graph of $\sin x$: up from 0 to 1, down through 0 to $-1$, and back to 0.

::: figure fig:twf-circle-wave {fig=s24-twf-circle-wave width=0.95}
The height $\sin t$ of the point $(\cos t, \sin t)$ on the unit circle is the height of the graph of $y = \sin x$ at $x = t$. Here $t = 2$, an angle of about $115°$.
:::

The point $(\cos t, \sin t)$ lies on the unit circle, so $\cos^2 t + \sin^2 t = 1$. Each coordinate of a point of the circle lies between $-1$ and 1. So the sine and the cosine are defined for every real number, and their values lie between $-1$ and 1. Each value between $-1$ and 1 is the height of some point of the circle. So the range of each function is the closed interval $-1 \le y \le 1$.

## Period and zeros

After one more turn, the walk of length $t + 2\pi$ ends at the same point as the walk of length $t$. So
$$ \sin(x + 2\pi) = \sin x \quad \text{and} \quad \cos(x + 2\pi) = \cos x \quad \text{for all } x. $$
In the words of S19, the two functions are periodic, and their period is $2\pi$: no smaller positive number has this property. The graph of each function repeats after each interval of length $2\pi$.

The point of the circle has the height 0 when it lies on the $x$-axis, at $(1, 0)$ or $(-1, 0)$. This happens after $0$, $1$, $2$, ... half turns, in either direction, that is, at the angles $0$, $\pm\pi$, $\pm 2\pi$, ... So $\sin x = 0$ exactly when $x = k\pi$ for an integer $k$. In the same way, $\cos x = 0$ when the point lies on the $y$-axis, that is, exactly when $x = \frac{\pi}{2} + k\pi$ for an integer $k$.

## Symmetry

::: proposition prop:twf-sin-odd (Sine is odd and cosine is even)
For every real $x$, $\sin(-x) = -\sin x$ and $\cos(-x) = \cos x$.
:::

::: proof
The walk of length $-x$ goes the same distance as the walk of length $x$, but clockwise. So it ends at the mirror image of the end point of the walk of length $x$ in the $x$-axis. The reflection in the $x$-axis maps $(a, b)$ to $(a, -b)$. So $(\cos(-x), \sin(-x)) = (\cos x, -\sin x)$.
:::

## The cosine is a shifted sine

The graphs of $\sin x$ and $\cos x$ in @fig:twf-waves have the same shape. The cosine reaches its top at $x = 0$, a quarter period earlier than the sine, which reaches its top at $x = \frac{\pi}{2}$.

::: proposition prop:twf-shift (Cosine as a shifted sine)
For every real $x$, $\cos x = \sin\left(x + \frac{\pi}{2}\right)$. So the graph of $\cos x$ is the graph of $\sin x$ shifted to the left by $\frac{\pi}{2}$.
:::

::: proof
By the addition formula of S19,
$$ \sin\left(x + \frac{\pi}{2}\right) = \sin x \cos \frac{\pi}{2} + \cos x \sin \frac{\pi}{2} = \sin x \cdot 0 + \cos x \cdot 1 = \cos x. $$
By S17, the graph of $y = f(x + c)$ with $c > 0$ is the graph of $y = f(x)$ shifted to the left by $c$.
:::

::: figure fig:twf-waves {fig=s24-twf-waves width=1.0}
The graphs of $y = \sin x$ and $y = \cos x$ from $-2\pi$ to $2\pi$. The arrow shows the shift by $\frac{\pi}{2}$ that carries the top of the sine to the top of the cosine. The brace marks one period.
:::

## Stretched waves

S19 stretched the sine wave in two directions. The graph of $y = A \sin(Bx)$ with $A > 0$ and $B > 0$ has the amplitude $A$: its values run from $-A$ to $A$. Its period is $\frac{2\pi}{B}$, because $B x$ runs through an interval of length $2\pi$ when $x$ runs through an interval of length $\frac{2\pi}{B}$.

::: example ex:twf-stretch (A stretched wave)
The function $3 \sin 2x$ has the amplitude 3 and the period $\frac{2\pi}{2} = \pi$. Its zeros are where $2x = k\pi$, that is, at $x = \frac{k\pi}{2}$. It reaches its top value 3 where $2x = \frac{\pi}{2} + 2k\pi$, that is, at $x = \frac{\pi}{4} + k\pi$.
:::

Every function of the form $A \sin(Bx + C) + D$ is a sinusoid, in the word of S19. Chapter 2 builds such waves from $\sin x$ step by step, with the moves of S17.

::: pitfall pit:twf-degrees (Radians, not degrees)
A calculator in the degree mode gives $\sin 30 = 0.5$. In this book $\sin 30$ is the sine of 30 radians, and $\sin 30 \approx -0.988$. The formulas of this chapter, such as the period $2\pi$, hold only in radians. Before you compute, check the mode of the calculator.
:::

::: check chk:twf-waves
1. Find all $x$ with $\cos x = 0$ between $-2\pi$ and $2\pi$, and mark them on @fig:twf-waves.
2. Give the amplitude, the period and the zeros of $2 \cos 3x$.
3. Use @prop:twf-shift to show that $\sin x = \cos\left(x - \frac{\pi}{2}\right)$. Then use @prop:twf-sin-odd to show that $\sin x = \cos\left(\frac{\pi}{2} - x\right)$.
:::
