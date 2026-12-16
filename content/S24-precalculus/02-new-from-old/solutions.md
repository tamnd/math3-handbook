---
title: Solutions
---

## Check yourself

::: answer chk:nfo-sums-products
1. The root needs $x \ge -2$, and the fraction needs $x \neq 0$. The domain is $x \ge -2$ with $x \neq 0$.
2. Since $-1 \le \cos x \le 1$, the graph lies between $y = 2x - 1$ and $y = 2x + 1$. It touches the upper line where $\cos x = 1$, at $x = 2k\pi$, and the lower line where $\cos x = -1$, at $x = (2k + 1)\pi$, for whole numbers $k$.
3. $x^3$ is odd and $\cos x$ is even, so $x^3 \cos x$ is odd by @prop:nfo-parity. The sum $x + \cos x$ is neither: its value at 0 is $1 \neq 0$, so it is not odd, and its values at 1 and $-1$ are about $1.54$ and $-0.46$, so it is not even.
4. $e^x > 0$ for all $x$, so $(x - 2) e^x$ has the sign of $x - 2$. It is positive for $x > 2$.
:::

::: answer chk:nfo-quotients
1. The bottom $x^2 - 9 = (x - 3)(x + 3)$ is 0 at $\pm 3$, so the domain is $x \neq \pm 3$. For $x \neq -3$ the quotient is $\frac{1}{x - 3}$. The graph has a hole at $(-3, -\frac{1}{6})$ and a vertical asymptote $x = 3$.
2. The zeros are 0 and 3, and the bottom is 0 at $-1$. A sign chart gives: negative for $x < -1$, positive for $-1 < x < 0$, negative for $0 < x < 3$, positive for $x > 3$. So the quotient is negative for $x < -1$ and for $0 < x < 3$.
3. The values are about $0.49958$ and $0.4999958$. The quotient seems to come close to $\frac{1}{2}$. @exr:nfo-cos-ratio explains why.
4. $\frac{\sin (-x)}{-x} = \frac{-\sin x}{-x} = \frac{\sin x}{x}$. It is a quotient of two odd functions.
:::

::: answer chk:nfo-compositions
1. $\sqrt{\cos x}$: cosine, then the square root. $e^{\sin x}$: sine, then $e$ to the power. The second is defined for every $x$; the first only where $\cos x \ge 0$.
2. $f(g(x)) = 2x^2 + 1$ and $g(f(x)) = (2x + 1)^2 = 4x^2 + 4x + 1$. They are equal when $2x^2 + 4x = 0$, that is, at $x = 0$ and $x = -2$.
3. On $x \ge 0$ the inner function $-x^2$ decreases and $e^u$ increases. By @prop:nfo-monotone, $e^{-x^2}$ decreases.
4. $1 - e^x > 0$ means $e^x < 1$, that is, $x < 0$.
:::

::: answer chk:nfo-transformations
1. Here $a = 3$, $b = 1$, $c = -1$ and $d = -4$. Shift left by 1, stretch vertically by 3, and shift down by 4. The vertex $(0, 0)$ goes to $(-1, -4)$.
2. Write $-\cos (2x + \pi) + 3 = -\cos \left(2\left(x + \frac{\pi}{2}\right)\right) + 3$. The amplitude is 1, the period is $\pi$, the shift is $\frac{\pi}{2}$ to the left, and the midline is $y = 3$. In fact $\cos (2x + \pi) = -\cos 2x$, so the function is $\cos 2x + 3$.
3. $|x^2 - 4|$ reflects the arc of the parabola between $-2$ and 2 up, so it has corners at $(\pm 2, 0)$ and the value 4 at 0. $|x|^2 - 4 = x^2 - 4$, because $|x|^2 = x^2$.
4. $2e^{3x - 6} = 2e^{3(x - 2)}$, so $a = 2$, $b = 3$, $c = 2$ and $d = 0$. By @prop:nfo-move the point $(1, e)$ goes to $\left(2 + \frac{1}{3}, 2e\right) = \left(\frac{7}{3}, 2e\right)$.
:::

::: answer chk:nfo-domain-hunt
1. The root needs $-3 \le x \le 3$, and the logarithm needs $x > 0$. The domain is $0 < x \le 3$.
2. The root must be positive, because it is in the bottom: $x^2 - x - 6 = (x - 3)(x + 2) > 0$. The domain is $x < -2$ or $x > 3$.
3. $\sin x > 0$ on $0 < x < \pi$ and on $2\pi < x < 3\pi$. These two intervals are the domain within $0 < x < 4\pi$.
4. No. The first needs $\frac{x}{x - 1} > 0$, that is, $x < 0$ or $x > 1$. The second needs $x > 0$ and $x > 1$, that is, $x > 1$. They agree for $x > 1$, but only the first is defined for $x < 0$.
:::

## Exercises

::: solution exr:nfo-domain-sum
(a) $x \ge 1$ and $x < 5$: the domain is $1 \le x < 5$. (b) $x \neq 0$ and $x \ge -4$. (c) $x > 0$, because $e^x$ is defined everywhere.
:::

::: solution exr:nfo-parity
(a) Odd: an even function times an odd one. (b) Odd: a sum of two odd functions. (c) Even: replacing $x$ by $-x$ swaps the two terms. (d) Neither: $x \cos x$ is odd, but the 1 spoils it, since the value at 1 is about $1.54$ and at $-1$ about $0.46$. (e) Even: a quotient of two odd functions.
:::

::: solution exr:nfo-cancel
$x^2 + x - 6 = (x + 3)(x - 2)$, so for $x \neq 2$ the quotient is $x + 3$. The graph is the line $y = x + 3$ with a hole at $(2, 5)$.
:::

::: solution exr:nfo-chains
(a) Multiply by 3 and add 1, then the fifth power. (b) Cosine, then $e$ to the power. (c) Square, add 1, then the logarithm. (d) Subtract 2, take the square root, then the reciprocal.
:::

::: solution exr:nfo-compose-pair
$f(g(x)) = \sqrt{x} + 3$, with the domain $x \ge 0$. $g(f(x)) = \sqrt{x + 3}$, with the domain $x \ge -3$.
:::

::: solution exr:nfo-shift-read
Here $a = -2$, $b = 1$, $c = 1$ and $d = 4$. Reflect in the $x$-axis and stretch vertically by 2, then shift right by 1 and up by 4. The point $(0, 0)$ goes to $(1, 4)$, and $(1, 1)$ goes to $(2, -2 + 4) = (2, 2)$.
:::

::: solution exr:nfo-damped-cos
The envelope is $y = \pm e^{-x}$. The graph touches the upper envelope where $\cos 2x = 1$, at $x = 0$, $\pi$ and $2\pi$, and the lower one where $\cos 2x = -1$, at $x = \frac{\pi}{2}$ and $\frac{3\pi}{2}$. Its zeros are at $x = \frac{\pi}{4} + \frac{k\pi}{2}$. The swings shrink by the factor $e^{-\pi} \approx 0.043$ in each period, so after the first swing the wave is hard to see.
:::

::: solution exr:nfo-sign-chart
$\frac{x^2 - 1}{x^2 - 4x} = \frac{(x - 1)(x + 1)}{x(x - 4)}$. The zeros are $\pm 1$, and the vertical asymptotes are $x = 0$ and $x = 4$. Counting the negative factors: positive for $x < -1$, negative for $-1 < x < 0$, positive for $0 < x < 1$, negative for $1 < x < 4$, positive for $x > 4$.
:::

::: solution exr:nfo-hole-asymptote
$\frac{(x - 1)(x - 2)}{(x - 1)(x + 1)} = \frac{x - 2}{x + 1}$ for $x \neq 1$. At $x = 1$ the simplified quotient is $-\frac{1}{2}$, so there is a hole at $(1, -\frac{1}{2})$. At $x = -1$ the top is $-3 \neq 0$, so $x = -1$ is a vertical asymptote.
:::

::: solution exr:nfo-tan-ratio
Let $0 < x < \frac{\pi}{2}$. Then $\cos x > 0$, and $\frac{\tan x}{x} = \frac{\sin x}{x} \cdot \frac{1}{\cos x} > \cos x \cdot \frac{1}{\cos x} = 1$ by @thm:nfo-sinc. The function is even, so the same holds for $-\frac{\pi}{2} < x < 0$. The table gives $1.0926$, $1.00335$ and $1.0000333$. As $x$ comes close to 0, both $\frac{\sin x}{x}$ and $\cos x$ come close to 1, so $\frac{\tan x}{x}$ comes close to 1.
:::

::: solution exr:nfo-domain-hard
(a) The root needs $-2 \le x \le 2$, the logarithm needs $x > -1$, and the bottom needs $\ln (x + 1) \neq 0$, that is, $x \neq 0$. The domain is $-1 < x \le 2$ with $x \neq 0$. (b) $e^x > 2$ means $x > \ln 2$. (c) $x - \lfloor x \rfloor \ge 0$ for every $x$, so the domain is the whole line.
:::

::: solution exr:nfo-riders
The ceiling is 500 thousand players. Half of it is reached at $t = 20$, when the exponent is 0. On the launch day, $N(0) = \frac{500}{1 + e^{6}} \approx \frac{500}{404.4} \approx 1.24$, about 1240 players.
:::

::: solution exr:nfo-abs-sin
$|\sin x|$ is a row of equal arches above the axis, and it is periodic with the period $\pi$. $\sin |x|$ is $\sin x$ for $x \ge 0$ and its mirror image for $x < 0$. It has a corner at $x = 0$ and nowhere else, so it is not periodic: a shift of a periodic graph would repeat the corner.
:::

::: solution exr:nfo-compose-parity
If $g$ is even, then $f(g(-x)) = f(g(x))$. If $f$ and $g$ are odd, then $f(g(-x)) = f(-g(x)) = -f(g(x))$. So $e^{-x^2}$ is even, because $-x^2$ is even, and $\sin (x^3)$ is odd, because $\sin$ and $x^3$ are odd.
:::

::: hint exr:nfo-wave-fit
The midline is halfway between 1 and 5, and the amplitude is half the distance. The sine has its top at $\frac{\pi}{2}$.
:::

::: solution exr:nfo-wave-fit
The amplitude is $a = \frac{5 - 1}{2} = 2$ and the midline is $d = 3$. The period $\frac{2\pi}{b} = 4$ gives $b = \frac{\pi}{2}$. The top of the sine is at $b(x - c) = \frac{\pi}{2}$, and we want it at $x = 1$: $\frac{\pi}{2}(1 - c) = \frac{\pi}{2}$, so $c = 0$. One answer is $y = 2 \sin \frac{\pi x}{2} + 3$. Any $c = 4k$ with a whole number $k$ works too.
:::

::: hint exr:nfo-cos-ratio
Write the quotient as $\frac{1}{2} \left(\frac{\sin (x/2)}{x/2}\right)^2$.
:::

::: solution exr:nfo-cos-ratio
$\frac{1 - \cos x}{x^2} = \frac{2 \sin^2 (x/2)}{x^2} = \frac{1}{2} \left(\frac{\sin (x/2)}{x/2}\right)^2$. As $x$ comes close to 0, so does $\frac{x}{2}$. By @thm:nfo-sinc, $\frac{\sin (x/2)}{x/2}$ then comes close to 1, so the quotient comes close to $\frac{1}{2}$.
:::

::: hint exr:nfo-two-roots
Both roots need a condition on $\sin x$. Which numbers meet both?
:::

::: solution exr:nfo-two-roots
The first root needs $\sin x \ge 0$ and the second needs $\sin x \le 0$. Both hold only where $\sin x = 0$, at $x = k\pi$ for whole numbers $k$. There the value is 0. So the graph is a row of single points $(k\pi, 0)$, with nothing between them.
:::

::: hint exr:nfo-x-plus-sin
Take $a > b$ and $t = \frac{a - b}{2}$. Show that $|\sin t| < t$ for every $t > 0$.
:::

::: solution exr:nfo-x-plus-sin
Let $a > b$ and $t = \frac{a - b}{2} > 0$. Then
$$ (a + \sin a) - (b + \sin b) = 2t + 2 \cos \frac{a + b}{2} \sin t. $$
First, $|\sin t| < t$: for $0 < t < \frac{\pi}{2}$ this is @thm:nfo-sinc, and for $t \ge \frac{\pi}{2}$ we have $|\sin t| \le 1 < \frac{\pi}{2} \le t$. So the second term has the size at most $2|\sin t| < 2t$, and the difference is positive. So $a + \sin a > b + \sin b$ whenever $a > b$.
:::
