---
title: "Shifts, stretches and folds"
---

A [[vertical-shift|shift]] or a [[vertical-stretch|stretch]] of a graph is a composition with a linear function. S17 treated these moves one at a time. This section puts them into one rule, and then composes with the absolute value.

## One rule for four moves

Let $a$, $b$, $c$ and $d$ be numbers with $a \neq 0$ and $b \neq 0$, and let
$$ g(x) = a f(b(x - c)) + d. $$
The inside $b(x - c)$ is a linear function of $x$, and the outside $a u + d$ is a linear function of the value $u = f(\cdot)$. So $g$ is a chain of three functions: linear, then $f$, then linear.

::: proposition prop:nfo-move (The point that each point moves to)
If $(u, v)$ is a point of the graph of $f$, then $\left(c + \frac{u}{b},\ a v + d\right)$ is a point of the graph of $g$. Every point of the graph of $g$ comes from one point of the graph of $f$ in this way.
:::

::: proof
Let $v = f(u)$ and $x = c + \frac{u}{b}$. Then $b(x - c) = u$, so $g(x) = a f(u) + d = a v + d$. Conversely, let $(x, y)$ be a point of the graph of $g$, and put $u = b(x - c)$. Then $x = c + \frac{u}{b}$ and $y = a f(u) + d$, so $(x, y)$ comes from the point $(u, f(u))$.
:::

Read the rule in two halves. Horizontally, $u \mapsto c + \frac{u}{b}$ first stretches by the factor $\frac{1}{b}$ and then shifts by $c$. Vertically, $v \mapsto a v + d$ first stretches by the factor $a$ and then shifts by $d$. A negative $b$ reflects the graph in the $y$-axis, and a negative $a$ reflects it in the $x$-axis.

::: example ex:nfo-population (A population with a ceiling)
A town starts a new bus line. The number of riders per day, $t$ weeks after the start, is modelled by
$$ R(t) = \frac{3000}{1 + e^{-0.5(t - 10)}}. $$
This is $a L(b(t - c))$ with the logistic function $L(x) = \frac{1}{1 + e^{-x}}$, $a = 3000$, $b = 0.5$, $c = 10$ and $d = 0$. The point $(0, \frac{1}{2})$ of $L$ moves to $(10, 1500)$: after 10 weeks the line has half of its final riders. The horizontal stretch by $\frac{1}{b} = 2$ makes the growth twice as slow, and the vertical stretch moves the ceiling from 1 to 3000. @fig:nfo-transform shows the two graphs.
:::

::: figure fig:nfo-transform {fig=s24-nfo-transform width=0.95}
Left: the logistic function $y = \frac{1}{1 + e^{-x}}$, with its middle point $(0, \frac{1}{2})$ and its ceiling $y = 1$. Right: the model $R(t) = \frac{3000}{1 + e^{-0.5(t - 10)}}$, with the middle point moved to $(10, 1500)$ and the ceiling to $R = 3000$.
:::

::: example ex:nfo-wave (A wave)
The graph of $y = 2 \sin \left(3\left(x - \frac{\pi}{6}\right)\right) + 1$ is the sine wave with $a = 2$, $b = 3$, $c = \frac{\pi}{6}$ and $d = 1$. Its [[amplitude|amplitude]] is 2, its period is $\frac{2\pi}{3}$, it is shifted to the right by $\frac{\pi}{6}$, and its [[midline|midline]] is $y = 1$. The zero $(0, 0)$ of $\sin$ moves to $(\frac{\pi}{6}, 1)$, and the top $(\frac{\pi}{2}, 1)$ moves to $(\frac{\pi}{6} + \frac{\pi}{6}, 3) = (\frac{\pi}{3}, 3)$.
:::

::: pitfall pit:nfo-factor-shift (Factor out $b$ before you read the shift)
The graph of $y = \sin (2x - \pi)$ is shifted by $\frac{\pi}{2}$, not by $\pi$. Write $2x - \pi = 2\left(x - \frac{\pi}{2}\right)$ first, and then read $c = \frac{\pi}{2}$. In the same way $f(2x - 6) = f(2(x - 3))$ is shifted by 3.
:::

## Folding with the absolute value

The [[absolute-value-function|absolute value]] can go outside or inside a function, and the two places give different graphs.

1. $y = |f(x)|$. Where $f(x) \ge 0$ nothing changes, and where $f(x) < 0$ the value changes its sign. So the parts of the graph below the $x$-axis are reflected up.
2. $y = f(|x|)$. For $x \ge 0$ this is $f(x)$. For $x < 0$ it is $f(-x)$, the value at the mirror point. So the right half of the graph of $f$ is kept, and its mirror image in the $y$-axis replaces the left half.

::: proposition prop:nfo-fold (Two folds)
For every function $f$, the function $f(|x|)$ is even, and $|f(x)| \ge 0$ for all $x$ in the domain of $f$.
:::

::: proof
$f(|-x|) = f(|x|)$, because $|-x| = |x|$. And an absolute value is never negative.
:::

::: example ex:nfo-abs-log (Two folds of the logarithm)
The logarithm is negative on $0 < x < 1$. So $|\ln x|$ reflects that part up: its graph comes down from large values to 0 at $x = 1$, and then follows $\ln x$. On the other hand, $\ln |x|$ is defined for every $x \neq 0$, and its graph is the graph of $\ln x$ together with its mirror image on the left. @fig:nfo-abs-log shows both. Note that the folds change the domain: $|\ln x|$ needs $x > 0$, but $\ln |x|$ only needs $x \neq 0$.
:::

::: figure fig:nfo-abs-log {fig=s24-nfo-abs-log width=0.95}
Left: $y = |\ln x|$ reflects the part of $y = \ln x$ (dashed) below the axis, and has a corner at $(1, 0)$. Right: $y = \ln |x|$ is defined for $x \neq 0$, and its left half is the mirror image of its right half.
:::

::: check chk:nfo-transformations
1. Describe how the graph of $y = 3 (x + 1)^2 - 4$ comes from $y = x^2$. Where does the vertex go?
2. Find the amplitude, the period, the shift and the midline of $y = -\cos (2x + \pi) + 3$.
3. Sketch $y = |x^2 - 4|$ and $y = |x|^2 - 4$. Which one is equal to $x^2 - 4$?
4. Where does the point $(1, e)$ of the graph of $e^x$ move to on the graph of $2e^{3x - 6}$?
:::
