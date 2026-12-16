---
title: "Lissajous curves"
---

Hang a pendulum that can swing in every direction, pull it aside and let it go with a push. It swings back and forth in two directions at once, and its path is an ellipse. Now make the two directions swing at different rates, for example with a pendulum hung from a second pendulum. The path becomes a curve that winds back and forth inside a rectangle. Each coordinate is a wave, and the curve is a sum of two waves at right angles.

::: definition def:pmc-lissajous (Lissajous curve)
Let $a > 0$, $b > 0$ and $\varphi$ be real numbers. The **Lissajous curve** with the frequencies $a$ and $b$ and the phase $\varphi$ is
$$ x = \sin(at + \varphi), \qquad y = \sin(bt). $$
:::

Both coordinates stay between $-1$ and 1, so the curve stays inside the square $-1 \le x \le 1$, $-1 \le y \le 1$. The number $a$ says how often $x$ swings back and forth, and $b$ how often $y$ does. Other sizes and other shifts give curves of the same shape in a rectangle, by the stretches of @sec:nfo-transformations.

## Equal frequencies

When $a = b = 1$, the curve $x = \sin(t + \varphi)$, $y = \sin t$ is a segment, an ellipse or a circle, depending on $\varphi$. For $\varphi = 0$ it is $x = y$: the point moves back and forth on the diagonal of the square. For $\varphi = \frac{\pi}{2}$ it is $x = \cos t$, $y = \sin t$, the unit circle. In between we get an ellipse.

::: proposition prop:pmc-equal (Equal frequencies give an ellipse)
The curve $x = \sin(t + \varphi)$, $y = \sin t$ lies on the curve
$$ x^2 - 2xy\cos\varphi + y^2 = \sin^2\varphi. $$
:::

::: proof
By the addition formula, $x = \sin t\cos\varphi + \cos t\sin\varphi = y\cos\varphi + \cos t\sin\varphi$. So $x - y\cos\varphi = \cos t\sin\varphi$, and $y\sin\varphi = \sin t\sin\varphi$. Square both and add:
$$ (x - y\cos\varphi)^2 + y^2\sin^2\varphi = \sin^2\varphi. $$
Expand the first square and use $\cos^2\varphi + \sin^2\varphi = 1$ to get the result.
:::

For $\varphi = \frac{\pi}{4}$, this is $x^2 - \sqrt{2}\,xy + y^2 = \frac{1}{2}$. It has an $xy$ term, and $B^2 - 4AC = 2 - 4 < 0$, so by the rule at the end of @sec:con-general it is an ellipse, tilted at $45^\circ$. It is the first curve of @fig:pmc-lissajous.

::: figure fig:pmc-lissajous {fig=s24-pmc-lissajous width=0.95}
Four Lissajous curves $x = \sin(at + \varphi)$, $y = \sin(bt)$ in the square $-1 \le x, y \le 1$. (a) $a = b = 1$, $\varphi = \frac{\pi}{4}$: an ellipse. (b) $a = 1$, $b = 2$, $\varphi = 0$: a figure eight. (c) $a = 3$, $b = 2$, $\varphi = 0$. (d) $a = 3$, $b = 4$, $\varphi = \frac{\pi}{4}$. Each curve touches the left and the right side $a$ times, and the top and the bottom $b$ times.
:::

## The ratio 1 : 2

When $b = 2a$, the vertical wave is twice as fast as the horizontal one. The phase changes the shape a great deal. To use the double-angle formula easily, write the curve as $x = \cos t$, $y = \cos(2t + \varphi)$, which is the same kind of curve with the clock started at another time. @fig:pmc-phases shows three phases.

For $\varphi = 0$ the curve is $x = \cos t$, $y = \cos 2t$, the arc of the parabola $y = 2x^2 - 1$ of @ex:pmc-double, traced back and forth. For $\varphi = \frac{\pi}{2}$ it is $y = \cos\left(2t + \frac{\pi}{2}\right) = -\sin 2t = -2\sin t\cos t$. Squaring gives
$$ y^2 = 4x^2(1 - x^2), $$
a figure eight that crosses itself at the origin. For the phases in between, the curve is a closed loop that crosses itself once.

::: figure fig:pmc-phases {fig=s24-pmc-phases width=0.95}
The curve $x = \cos t$, $y = \cos(2t + \varphi)$ for three phases. (a) $\varphi = 0$: an arc of the parabola $y = 2x^2 - 1$, traced back and forth. (b) $\varphi = \frac{\pi}{4}$. (c) $\varphi = \frac{\pi}{2}$: the figure eight $y^2 = 4x^2(1 - x^2)$.
:::

## When does the curve close?

The curve $x = \sin(at + \varphi)$, $y = \sin(bt)$ closes if the point comes back to where it started, moving in the same way, so that from then on it repeats. Each coordinate is periodic: $x$ has the period $\frac{2\pi}{a}$, and $y$ has the period $\frac{2\pi}{b}$, by @thm:wav-sinusoid. The curve repeats at a time $T > 0$ when $T$ is a period of both.

::: proposition prop:pmc-closed (A rational ratio closes the curve)
Let $\frac{a}{b} = \frac{p}{q}$ with positive whole numbers $p$ and $q$ that have no common factor. Then the Lissajous curve repeats with the period
$$ T = \frac{2\pi p}{a} = \frac{2\pi q}{b}. $$
In one period, $x$ takes the value 1 exactly $p$ times and the value $-1$ exactly $p$ times, and $y$ takes each of the values 1 and $-1$ exactly $q$ times.
:::

::: proof
From $\frac{a}{b} = \frac{p}{q}$ we get $qa = pb$, so $\frac{2\pi p}{a} = \frac{2\pi q}{b}$. The time $T$ is $p$ periods of $x$ and $q$ periods of $y$, so both coordinates take the same values at $t$ and at $t + T$.

In a time interval $t_0 \le t < t_0 + T$, the angle $at + \varphi$ runs through an interval of length $aT = 2\pi p$, which contains exactly $p$ numbers of the form $\frac{\pi}{2} + 2\pi k$ and $p$ numbers of the form $-\frac{\pi}{2} + 2\pi k$. At these the sine is 1 and $-1$. In the same way $bt$ runs through an interval of length $bT = 2\pi q$.
:::

The proposition is how Lissajous curves are used. An oscilloscope draws a curve by moving a dot sideways with one electric signal and up and down with another. If the two signals are waves, the screen shows a Lissajous curve. Count where it touches a vertical side and a horizontal side of its rectangle: the ratio of the counts is the ratio $a : b$ of the frequencies.

::: example ex:pmc-oscilloscope (Comparing two frequencies)
The horizontal signal of an oscilloscope has the frequency 300 hertz. The curve on the screen touches the right side 3 times and the top 4 times. So $\frac{a}{b} = \frac{3}{4}$, and the vertical signal has the frequency $300 \cdot \frac{4}{3} = 400$ hertz. This is curve (d) of @fig:pmc-lissajous.
:::

::: pitfall pit:pmc-retraced (A curve traced back and forth touches less often)
For some phases the curve runs back and forth along an arc, as in @fig:pmc-phases (a). The ends of the arc then sit in corners of the square, where a touch of a side is also a touch of the top or the bottom. Counting touches on the picture can give the wrong ratio. Change the phase a little, and the curve opens into a loop whose touches can be counted.
:::

If $\frac{a}{b}$ is irrational, no time $T > 0$ is a period of both coordinates, and the curve never closes. It winds on forever and fills more and more of the square. @exr:pmc-never-closes proves a part of this.

::: check chk:pmc-lissajous
1. Which curve is $x = \sin\left(t + \frac{\pi}{2}\right)$, $y = \sin t$?
2. Find the period of $x = \sin 4t$, $y = \sin 6t$.
3. How many times does $x = \sin 2t$, $y = \sin 5t$ touch the right side and the top of its square in one period?
4. An oscilloscope shows a curve that touches the right side 4 times and the top 3 times. The horizontal signal has the frequency 200 hertz. What is the frequency of the vertical one?
:::
