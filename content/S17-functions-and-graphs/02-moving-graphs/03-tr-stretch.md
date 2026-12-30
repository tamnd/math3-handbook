---
title: "Stretching and squeezing"
---

A shift moves a graph without a change of shape. A stretch changes the shape. A photo on a screen can be pulled taller, or pulled wider. In the same way a graph can be pulled away from the $x$-axis, or away from the $y$-axis. Multiplication of the output does the first. Multiplication of the input does the second, with a reverse effect, as for the shifts.

## Multiplying the output

Let $a > 0$ and $g(x) = a f(x)$ on the domain of $f$. Every value is multiplied by $a$. Points move along vertical lines, and each point moves away from the $x$-axis or towards it. In this section we write $(p, q)$ for a point, because the letters $a$ and $b$ are the factors.

::: theorem thm:tr-vertical-stretch (Vertical stretch)
Let $f$ be a function, $a > 0$, and $g(x) = a f(x)$ on the domain of $f$. Then a point $(p, q)$ lies on the graph of $f$ exactly when the point $(p, aq)$ lies on the graph of $g$.
:::

::: proof
The domains of $f$ and $g$ are the same. Let $p$ be in it. The point $(p, q)$ is on the graph of $f$ exactly when $q = f(p)$. Because $a \ne 0$, this holds exactly when $aq = a f(p) = g(p)$, that is, when $(p, aq)$ is on the graph of $g$.
:::

This move is a **vertical stretch** by the factor $a$. The distance of each point from the $x$-axis is multiplied by $a$. For $a > 1$ the graph becomes taller. For $0 < a < 1$ it becomes flatter, and we can call the move a squeeze. Points on the $x$-axis do not move, so $f$ and $g$ have the same roots. The domain does not change, and the range is multiplied by $a$.

::: example ex:tr-shape-tall
@fig:tr-vstretch shows $y = 2f(x)$ and $y = \frac12 f(x)$ for the function $f$ of @fig:tr-shape. The point $(-1, 3)$ goes to $(-1, 6)$ and to $(-1, 1.5)$. The point $(1, 0)$ stays where it is. The range $[0, 3]$ becomes $[0, 6]$ and $\left[0, \frac32\right]$.
:::

::: figure fig:tr-vstretch {fig=s17-tr-vstretch width=0.8}
The graph of $f$ (solid), of $y = 2f(x)$ (dashed, taller) and of $y = \frac12 f(x)$ (dotted, flatter). Each point moves along a vertical line. The point $(1, 0)$ on the $x$-axis does not move.
:::

## Multiplying the input

Let $b > 0$ and $g(x) = f(bx)$. The machine $g$ multiplies the input by $b$ and then runs $f$. So $g$ accepts $x$ exactly when $f$ accepts $bx$.

::: theorem thm:tr-horizontal-stretch (Horizontal stretch)
Let $f$ be a function, $b > 0$, and $g(x) = f(bx)$ for every $x$ with $bx$ in the domain of $f$. Then a point $(p, q)$ lies on the graph of $f$ exactly when the point $\left(\frac{p}{b}, q\right)$ lies on the graph of $g$.
:::

::: proof
Let $(p, q)$ be on the graph of $f$, so $q = f(p)$. The number $x = \frac{p}{b}$ has $bx = p$ in the domain of $f$, and $g\left(\frac{p}{b}\right) = f(p) = q$. So $\left(\frac{p}{b}, q\right)$ is on the graph of $g$.

Now let $(c, q)$ be on the graph of $g$. Put $p = bc$. Then $p$ is in the domain of $f$ and $q = g(c) = f(bc) = f(p)$. So $(p, q)$ is on the graph of $f$, and $(c, q) = \left(\frac{p}{b}, q\right)$.
:::

This move is a **horizontal stretch** by the factor $\frac1b$. The distance of each point from the $y$-axis is multiplied by $\frac1b$. So $f(2x)$ squeezes the graph to half its width, and $f\left(\frac{x}{2}\right)$ pulls it to twice its width. The reason is the same as for the shifts. The function $f(2x)$ does at $x = 1$ what $f$ does at 2. It is early, and every event happens at half the input. Points on the $y$-axis do not move. The range does not change, and the domain is multiplied by $\frac1b$.

::: example ex:tr-shape-wide
@fig:tr-hstretch shows $y = f(2x)$ and $y = f\left(\frac x2\right)$. For $f(2x)$ the point $(-1, 3)$ goes to $\left(-\frac12, 3\right)$, and the domain $[-3, 3]$ becomes $\left[-\frac32, \frac32\right]$: the input $x$ is allowed when $-3 \le 2x \le 3$. For $f\left(\frac x2\right)$ the point $(-1, 3)$ goes to $(-2, 3)$ and the domain becomes $[-6, 6]$. The range stays $[0, 3]$ in both cases.
:::

::: figure fig:tr-hstretch {fig=s17-tr-hstretch width=1}
The graph of $f$ (solid), of $y = f(2x)$ (dashed, half as wide) and of $y = f\left(\frac x2\right)$ (dotted, twice as wide). Each point moves along a horizontal line. The point $(0, 1.5)$ on the $y$-axis does not move.
:::

## Two names for one move

For some functions, a horizontal stretch and a vertical stretch give the same graph. For $f(x) = x^2$ we have $f(2x) = (2x)^2 = 4x^2 = 4f(x)$. So the graph of $y = 4x^2$ is the parabola $y = x^2$ squeezed to half its width, and also the same parabola pulled to four times its height. In the same way, for $x \ge 0$,
$$ \sqrt{4x} = \sqrt4 \cdot \sqrt x = 2\sqrt x. $$
@fig:tr-squares shows both cases. The parabolas $y = ax^2$ with $a > 0$ even have the same shape. To see this, enlarge the parabola $y = x^2$ from the origin with the factor $\frac1a$ in both directions. The point $(p, p^2)$ goes to $\left(\frac pa, \frac{p^2}{a}\right)$. With $u = \frac pa$ this is the point $(u, au^2)$, since $a\left(\frac pa\right)^2 = \frac{p^2}{a}$. So each of them is the parabola $y = x^2$ seen at another scale.

::: figure fig:tr-squares {fig=s17-tr-squares width=1}
(a) $y = x^2$ (solid) and $y = (2x)^2 = 4x^2$ (dashed). The squeeze to half the width and the stretch to four times the height give the same curve. (b) $y = \sqrt x$ (solid) and $y = \sqrt{4x} = 2\sqrt x$ (dashed).
:::

::: proposition prop:tr-power-stretch (Stretches of powers)
Let $n$ be a positive integer, $f(x) = x^n$, and $b > 0$. Then $f(bx) = b^n f(x)$ for every $x$. So for the graph of $y = x^n$ the horizontal stretch by the factor $\frac1b$ is the vertical stretch by the factor $b^n$.
:::

::: proof
$f(bx) = (bx)^n = b^n x^n = b^n f(x)$, because a power of a product is the product of the powers.
:::

The function $f$ of @fig:tr-shape has no property of this kind. Its graphs $y = f(2x)$ and $y = 2f(x)$ have different domains, $\left[-\frac32, \frac32\right]$ and $[-3, 3]$, so they are different.

::: example ex:tr-replay
A sound recording gives the air pressure $P(t)$ at the microphone $t$ seconds after the start. Played at twice the speed, the sound at time $t$ is the sound of the recording at time $2t$, so it is $P(2t)$. The graph is squeezed to half its width. A recording of 60 seconds lasts 30 seconds, because $P(2t)$ needs $0 \le 2t \le 60$. Every wave is half as long, so the pitch is higher.
:::

::: pitfall pit:tr-factor-direction (The factor of a horizontal stretch)
The graph of $f(3x)$ is three times narrower than the graph of $f$, not three times wider. The point of $f$ at $x = 6$ goes to $x = 2$, because $3 \cdot 2 = 6$. As for the shifts, test with one point: where does the new function do what $f$ does at $p$? Solve $3x = p$.
:::

::: check chk:tr-stretch
1. The point $(4, -2)$ lies on the graph of $f$. Which point lies on the graph of $y = 3f(x)$, and which on the graph of $y = f(4x)$?
2. The domain of $f$ is $[-2, 6]$ and its range is $[1, 5]$. Find the domain and the range of $y = \frac12 f(x)$ and of $y = f(2x)$.
3. Show that $\left(\frac x3\right)^2 = \frac19 x^2$. Describe the graph of $y = \frac19 x^2$ in two ways.
4. Is the graph of $y = \sqrt{9x}$ a vertical stretch of the graph of $y = \sqrt x$? By which factor?
:::
