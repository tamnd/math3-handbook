---
title: "Moving the graph"
---

S17 moved graphs: up and down, left and right, stretched and mirrored. In this section we move the graph of $y = b^x$. One surprise comes first: for an exponential function, a shift to the left is the same as a stretch upward.

## A shift is a stretch

::: proposition prop:expf-shift-stretch (A shift is a stretch)
Let $b > 0$ with $b \ne 1$, and let $h$ be a real number. Then
$$ b^{x + h} = b^h \cdot b^x \qquad \text{for every real } x. $$
So the graph of $y = b^x$ moved $h$ units to the left is the graph of $y = b^x$ stretched upright by the factor $b^h$.
:::

::: proof
The equation is the law of the product for real exponents, @thm:rexp-laws. By S17, the graph of $y = f(x + h)$ is the graph of $y = f(x)$ moved $h$ units to the left (@thm:tr-horizontal). The graph of $y = k \cdot f(x)$ is the graph of $y = f(x)$ with the [[vertical-stretch|vertical stretch]] by the factor $k$ (@thm:tr-vertical-stretch). Here both give the same function.
:::

::: example ex:expf-shift
The graph of $y = 2^{x + 1}$ is the graph of $y = 2^x$ moved 1 to the left. It is also the graph of $y = 2 \cdot 2^x$: every height doubled. In the same way $y = 3 \cdot 2^x$ is a shift of $y = 2^x$ to the left, by the number $h$ with $2^h = 3$. That number lies between 1 and 2, since $2 < 3 < 4$, and Chapter 7 calls it $\log_2 3 \approx 1.585$. @fig:expf-same-curve shows both shifts.
:::

::: figure fig:expf-same-curve {fig=s18-expf-same-curve width=0.9}
(a) Moving the graph of $y = 2^x$ one unit to the left gives the same curve as doubling every height: the curve $y = 2^{x + 1} = 2 \cdot 2^x$. (b) The curve $y = 3 \cdot 2^x$ is the graph of $y = 2^x$ moved to the left by about 1.585.
:::

So all the curves $y = a \cdot b^x$ with $a > 0$ and one base $b$ have the same shape: each one is a horizontal shift of $y = b^x$. This is not true for parabolas: $y = 2x^2$ is narrower than $y = x^2$, and no shift turns one into the other.

## Mirrors

::: proposition prop:expf-mirrors (The two mirrors)
Let $b > 0$ with $b \ne 1$.

1. The graph of $y = b^{-x}$ is the mirror image of the graph of $y = b^x$ in the $y$-axis, and $b^{-x} = \left(\frac{1}{b}\right)^x$.
2. The graph of $y = -b^x$ is the mirror image of the graph of $y = b^x$ in the $x$-axis. Its range is the set of all negative numbers.
:::

::: proof
For part 1, the [[reflection-y-axis|reflection in the y-axis]] turns the graph of $f$ into the graph of $y = f(-x)$ (@thm:tr-mirror-y). By the law of the power, $b^{-x} = \left(b^{-1}\right)^x = \left(\frac{1}{b}\right)^x$. For part 2, the [[reflection-x-axis|reflection in the x-axis]] turns the graph of $f$ into the graph of $y = -f(x)$ (@thm:tr-mirror-x). The values $-b^x$ are the negatives of the positive numbers, so they fill the negative numbers.
:::

So the functions with a base between 0 and 1 are not a new family: $0.5^x$ is $2^x$ seen in a mirror. A function such as $y = -2^x$ is not an exponential function by our definition, but it is a moved exponential function.

## Up and down: a new asymptote

The graph of $y = b^x + k$ is the graph of $y = b^x$ moved $k$ units up. Every point moves, and the asymptote moves with them: it becomes the line $y = k$. The range becomes the set of all $y > k$.

::: example ex:expf-sketch
Sketch the graph of $y = 3 - 2^{x - 1}$, and find its asymptote, its range and its intercepts.

Build it in three moves from $y = 2^x$. Move it 1 to the right to get $y = 2^{x - 1}$. Mirror it in the $x$-axis to get $y = -2^{x - 1}$. Move it 3 up to get $y = 3 - 2^{x - 1}$.

The first two moves keep the asymptote $y = 0$, because a shift sideways and a mirror in the $x$-axis leave this line in place. The last move takes it to $y = 3$, at the left end. The range is all $y < 3$. At $x = 0$ we get $y = 3 - \frac{1}{2} = \frac{5}{2}$. The graph meets the $x$-axis where $2^{x - 1} = 3$; by @thm:expf-range there is exactly one such $x$. Since $2^1 = 2 < 3 < 4 = 2^2$, we get $1 < x - 1 < 2$, so $2 < x < 3$. A calculator gives $x \approx 2.585$. @fig:expf-sketch shows the three moves.
:::

::: figure fig:expf-sketch {fig=s18-expf-sketch width=0.92}
The three moves of @ex:expf-sketch. (a) $y = 2^x$ and $y = 2^{x - 1}$, one unit to the right. (b) The mirror image $y = -2^{x - 1}$. (c) The final graph $y = 3 - 2^{x - 1}$, with its asymptote $y = 3$, the intercept $\left(0, \frac{5}{2}\right)$ and the zero near $2.585$.
:::

::: pitfall pit:expf-asymptote (The asymptote stays at 0)
Lan draws $y = 2^x - 4$ and lets the curve come close to the $x$-axis on the left, as for $2^x$. But every point has moved 4 units down, and so has the asymptote: it is the line $y = -4$. The curve crosses the $x$-axis at $x = 2$, where $2^x = 4$. Always move the asymptote with the graph.
:::

## Horizontal stretches change the base

A [[horizontal-stretch|horizontal stretch]] gives nothing new either. By the law of the power, $b^{cx} = \left(b^c\right)^x$. So the graph of $y = 2^{x/2}$ is the graph of $y = 2^x$ stretched sideways by the factor 2, and it is also the exponential function with the base $2^{1/2} = \sqrt{2}$. In @fig:expf-family, the curve for the base 5 is not a new shape: it is the curve for the base 2 squeezed sideways.

::: proposition prop:expf-all-bases (One shape for all bases)
Let $b > 1$. There is exactly one number $c > 0$ with $2^c = b$, and then $b^x = 2^{cx}$ for every $x$. So the graph of $y = b^x$ is the graph of $y = 2^x$ with a horizontal stretch by the factor $\frac{1}{c}$.
:::

::: proof
By @thm:expf-range there is exactly one real $c$ with $2^c = b$. Since $b > 1 = 2^0$ and $2^x$ is increasing, $c > 0$. By the law of the power, $b^x = \left(2^c\right)^x = 2^{cx}$. By S17, $y = f(cx)$ is the graph of $y = f(x)$ stretched sideways by the factor $\frac{1}{c}$ (@thm:tr-horizontal-stretch).
:::

::: check chk:expf-moving
1. Write $y = 5 \cdot 3^x$ as $y = 3^{x + h}$. Between which two whole numbers lies $h$?
2. Give the asymptote and the range of $y = 2^{x + 3} - 1$, and its $y$-intercept.
3. Which move turns the graph of $y = 4^x$ into the graph of $y = \left(\frac{1}{4}\right)^x$? And into the graph of $y = 2^x$?
4. Describe the graph of $y = 1 - \left(\frac{1}{2}\right)^x$: its asymptote, its range and the point where it meets the $x$-axis.
:::
