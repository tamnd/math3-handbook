---
title: Exercises
---

::: exercise exr:nfo-domain-sum {level=1}
Find the domain of (a) $\sqrt{x - 1} + \ln (5 - x)$, (b) $\frac{1}{x} \cdot \sqrt{x + 4}$, (c) $e^x \ln x$.
:::

::: exercise exr:nfo-parity {level=1}
Is each function even, odd or neither? (a) $x^2 \sin x$, (b) $x + x^3$, (c) $e^x + e^{-x}$, (d) $x \cos x + 1$, (e) $\frac{\sin x}{x}$.
:::

::: exercise exr:nfo-cancel {level=1}
Simplify $\frac{x^2 + x - 6}{x - 2}$, and sketch its graph. Where is the hole?
:::

::: exercise exr:nfo-chains {level=1}
Write each function as a chain of simple functions: (a) $(3x + 1)^5$, (b) $e^{\cos x}$, (c) $\ln (1 + x^2)$, (d) $\frac{1}{\sqrt{x - 2}}$.
:::

::: exercise exr:nfo-compose-pair {level=1}
Let $f(x) = x + 3$ and $g(x) = \sqrt{x}$. Find $f(g(x))$ and $g(f(x))$ with their domains.
:::

::: exercise exr:nfo-shift-read {level=1}
Describe how the graph of $y = -2(x - 1)^3 + 4$ comes from the graph of $y = x^3$. Where does the point $(0, 0)$ go? And the point $(1, 1)$?
:::

::: exercise exr:nfo-damped-cos {level=2}
Sketch $y = e^{-x} \cos 2x$ for $0 \le x \le 2\pi$ inside its envelope. Where does it touch the upper envelope, and where the lower one?
:::

::: exercise exr:nfo-sign-chart {level=2}
Find where $\frac{x^2 - 1}{x^2 - 4x}$ is positive, negative and zero, and give its vertical asymptotes.
:::

::: exercise exr:nfo-hole-asymptote {level=2}
Find the holes and the vertical asymptotes of $\frac{x^2 - 3x + 2}{x^2 - 1}$.
:::

::: exercise exr:nfo-tan-ratio {level=2}
Show with @thm:nfo-sinc that $\frac{\tan x}{x} > 1$ for $0 < |x| < \frac{\pi}{2}$. Make a table for $x = 0.5$, $0.1$ and $0.01$. What does $\frac{\tan x}{x}$ come close to near 0?
:::

::: exercise exr:nfo-domain-hard {level=2}
Find the domain of (a) $\frac{\sqrt{4 - x^2}}{\ln (x + 1)}$, (b) $\ln (e^x - 2)$, (c) $\sqrt{x - \lfloor x \rfloor}$.
:::

::: exercise exr:nfo-riders {level=2}
A new game has $N(t) = \dfrac{500}{1 + e^{-0.3(t - 20)}}$ thousand players $t$ days after its launch. Find the ceiling, the day when it has half of the ceiling, and the number of players on the launch day.
:::

::: exercise exr:nfo-abs-sin {level=2}
Sketch $|\sin x|$ and $\sin |x|$ for $-2\pi \le x \le 2\pi$. Which one is periodic, and with which period?
:::

::: exercise exr:nfo-compose-parity {level=2}
Prove: if $g$ is even, then $f \circ g$ is even for every $f$. If $f$ and $g$ are both odd, then $f \circ g$ is odd. Use this to decide the parity of $e^{-x^2}$ and $\sin (x^3)$.
:::

::: exercise exr:nfo-wave-fit {level=3}
Find numbers $a > 0$, $b > 0$, $c$ and $d$ such that $y = a \sin (b(x - c)) + d$ has the largest value 5, the smallest value 1, the period 4, and a largest value at $x = 1$.
:::

::: exercise exr:nfo-cos-ratio {level=3}
Use $1 - \cos x = 2 \sin^2 \frac{x}{2}$ and @thm:nfo-sinc to explain why $\frac{1 - \cos x}{x^2}$ comes close to $\frac{1}{2}$ as $x$ comes close to 0.
:::

::: exercise exr:nfo-two-roots {level=3}
Find the domain of $\sqrt{\sin x} + \sqrt{-\sin x}$. What does the graph of this function look like?
:::

::: exercise exr:nfo-x-plus-sin {level=4}
Prove that $x + \sin x$ is increasing on the whole line. Use $\sin a - \sin b = 2 \cos \frac{a + b}{2} \sin \frac{a - b}{2}$ and @thm:nfo-sinc.
:::

## Talk about it

1. A friend says: "The graph of $f + g$ is the two graphs drawn together." What is wrong with this, and how would you explain the sum of two functions with a picture?
2. The table of $\frac{\sin x}{x}$ near 0 suggests the value 1, and @thm:nfo-sinc proves it. Can a table ever mislead? Try $\sin \left(\frac{\pi}{x}\right)$ at $x = 0.1$, $0.01$ and $0.001$.
3. Which is easier to sketch from the graphs of $f$ and $g$: the sum, the product, the quotient or the composition? Explain with an example.

Project: Choose a quantity that grows and then levels off, such as the height of a sunflower over a summer or the number of people who have heard a piece of news. Collect or find about ten values. Plot them, and choose $a$, $b$ and $c$ in $\frac{a}{1 + e^{-b(t - c)}}$ so that the curve passes close to your points. Explain how you chose each number.
