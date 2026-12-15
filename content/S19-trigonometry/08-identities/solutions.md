---
title: Solutions
---

## Check yourself

::: answer chk:idn-pythagorean
1. $\sin\frac{4\pi}{3} = -\frac{\sqrt3}{2}$ and $\cos\frac{4\pi}{3} = -\frac12$. The squares are $\frac34$ and $\frac14$, and their sum is 1.
2. $\cos^2 t = \frac{1}{1 + \tan^2 t} = \frac{1}{1 + \frac14} = \frac45$.
3. No. $0.6^2 + 0.7^2 = 0.85 \ne 1$, so the point $(0.7, 0.6)$ is not on the unit circle.
:::

::: answer chk:idn-one-value
1. In the fourth quadrant $\sin t < 0$, so $\sin t = -\sqrt{1 - \frac{64}{289}} = -\frac{15}{17}$ and $\tan t = -\frac{15}{8}$.
2. $\cos^2 t = \frac{1}{1 + \frac{9}{16}} = \frac{16}{25}$. In the second quadrant $\cos t = -\frac45$, and $\sin t = \tan t\cos t = \frac35$.
3. $\cos^2 t = 1 - 1 = 0$, so $\cos t = 0$, and $\tan t$ is not defined.
:::

::: answer chk:idn-proving
1. It is not an identity. At $x = 0$ the left side is $\cos\pi = -1$ and the right side is 2.
2. $\cos^2 x - \sin^2 x = (1 - \sin^2 x) - \sin^2 x = 1 - 2\sin^2 x$.
3. The left side needs $\tan x$ defined and not 0, that is, $\cos x \ne 0$ and $\sin x \ne 0$. The domain is all $x$ that are not multiples of $\frac{\pi}{2}$.
:::

::: answer chk:idn-simplify
1. $\dfrac{\sin^2 x}{1 - \cos x} = \dfrac{(1 - \cos x)(1 + \cos x)}{1 - \cos x} = 1 + \cos x$.
2. $\sin x \cdot \sin x - (-\cos x)\cos x = \sin^2 x + \cos^2 x = 1$.
3. $x = \cos t$ and $\frac{y}{5} = \sin t$, so $x^2 + \frac{y^2}{25} = 1$.
:::

## Exercises

::: solution exr:idn-from-sine
(a) $\cos t = -\frac{12}{13}$ and $\tan t = -\frac{5}{12}$. (b) $\sin t = -0.8$ and $\tan t = -\frac43$. (c) $\cos t = -\frac12$ and $\tan t = \sqrt3$. (d) $\sin t = \frac{24}{25}$ and $\tan t = -\frac{24}{7}$.
:::

::: solution exr:idn-from-tan
(a) $\cos^2 t = \frac{16}{25}$. In the third quadrant, $\cos t = -\frac45$ and $\sin t = -\frac35$. (b) $\cos^2 t = \frac15$. In the second quadrant, $\cos t = -\frac{\sqrt5}{5}$ and $\sin t = -2\cos t = \frac{2\sqrt5}{5}$. (c) $\cos t = \frac12$ and $\sin t = \frac{\sqrt3}{2}$.
:::

::: solution exr:idn-possible
(a) Yes: $0.64 + 0.36 = 1$, so @prop:idn-converse gives such a $t$, in the second quadrant. (b) No: $0.25 + 0.25 \ne 1$. (c) Yes, $t = \frac{\pi}{2}$. (d) No: by @eq:idn-tangent, $1 + 25 = 26$ would have to equal $\frac{1}{0.04} = 25$.
:::

::: solution exr:idn-counter
(a) At $x = 0$: $1 \ne 2$. (b) At $x = \frac{\pi}{4}$: $\sqrt2 \ne 1$. (c) At $x = -\frac{\pi}{2}$: $1 \ne -1$. (d) At $x = \frac{\pi}{4}$: $\tan\frac{5\pi}{4} = 1$, but $-\tan\frac{\pi}{4} = -1$.
:::

::: solution exr:idn-simplify
(a) $\cos^2 x\,(1 + \tan^2 x) = 1$, for $\cos x \ne 0$. (b) $\frac{-\sin^2 x}{\sin x} = -\sin x$, for $\sin x \ne 0$. (c) $1 - \cos^2 x + \cos^2 x = 1$. (d) $-\sin x \cdot \sin x + \sin^2 x = 0$. (e) $\sin x$, for $\cos x \ne 0$.
:::

::: solution exr:idn-prove
(a) $\cos^4 x - \sin^4 x = (\cos^2 x - \sin^2 x)(\cos^2 x + \sin^2 x) = \cos^2 x - \sin^2 x = 1 - 2\sin^2 x$.

(b) $(1 - \sin x)(1 + \sin x) = 1 - \sin^2 x = \cos^2 x$.

(c) $\sin^2 x - \sin^2 x\cos^2 x = \sin^2 x\,(1 - \cos^2 x) = \sin^2 x \cdot \sin^2 x = \sin^4 x$.

(d) The two squares are $1 - 2\sin x\cos x$ and $1 + 2\sin x\cos x$, by @ex:idn-square and its version with a minus sign. Their sum is 2.
:::

::: solution exr:idn-prove-fractions
(a) The domain is $\cos x \ne 0$: then $\sin^2 x < 1$, so $\sin x \ne 1$ and both denominators are not 0. For such $x$,
$$ \frac{\cos x}{1 - \sin x} = \frac{\cos^2 x}{(1 - \sin x)\cos x} = \frac{(1 - \sin x)(1 + \sin x)}{(1 - \sin x)\cos x} = \frac{1 + \sin x}{\cos x} . $$
(b) The domain is $\cos x \ne 0$. By @eq:idn-tangent, the left side is $\tan x\cos^2 x = \frac{\sin x}{\cos x}\cos^2 x = \sin x\cos x$.

(c) The domain is $\sin x \ne \pm 1$, that is, $\cos x \ne 0$. With a common denominator the left side is $\frac{(1 + \sin x) + (1 - \sin x)}{1 - \sin^2 x} = \frac{2}{\cos^2 x}$.
:::

::: solution exr:idn-wrong
From $\cos^2 x = 1 - \sin^2 x$ follows only $|\cos x| = \sqrt{1 - \sin^2 x}$, because $\sqrt{c^2} = |c|$. The sign of $\cos x$ must come from the quadrant. At $x = \pi$ the point is $(-1, 0)$, and $\cos\pi = -1$.
:::

::: solution exr:idn-sum-given
(a) Square: $1 + 2\sin t\cos t = \frac{1}{25}$, so $\sin t\cos t = -\frac{12}{25}$.

(b) The numbers $\sin t$ and $\cos t$ have the sum $\frac15$ and the product $-\frac{12}{25}$. So they are the roots of $z^2 - \frac{z}{5} - \frac{12}{25} = 0$, that is, of $(5z - 4)(5z + 3) = 0$. The roots are $\frac45$ and $-\frac35$. For $0 < t < \pi$ the sine is positive, so $\sin t = \frac45$ and $\cos t = -\frac35$.

(c) $\tan t = -\frac43$.
:::

::: solution exr:idn-param
(a) $x^2 + y^2 = 4$: the circle with the centre $O$ and the radius 2. (b) $(x - 1)^2 + (y + 2)^2 = 1$: the circle with the centre $(1, -2)$ and the radius 1. (c) $y = 1 - \sin^2 t = 1 - x^2$, with $-1 \le x \le 1$: the piece of a parabola from $(-1, 0)$ through $(0, 1)$ to $(1, 0)$. Every point of these curves is reached, by @prop:idn-converse.
:::

::: solution exr:idn-equations
(a) $2 - 2\sin^2 x = 1 + \sin x$ gives $(2\sin x - 1)(\sin x + 1) = 0$. So $\sin x = \frac12$, with $x = \frac{\pi}{6}$ or $\frac{5\pi}{6}$, or $\sin x = -1$, with $x = \frac{3\pi}{2}$.

(b) If $\cos x = 0$, then $\sin^2 x = 1 \ne 0$, so $\cos x \ne 0$ for a solution. Divide by $\cos^2 x$: $\tan^2 x = 3$ and $\tan x = \pm\sqrt3$. The solutions are $\frac{\pi}{3}$, $\frac{2\pi}{3}$, $\frac{4\pi}{3}$ and $\frac{5\pi}{3}$.

(c) $\cos^2 x + \cos x = 1 - \cos^2 x$ gives $(2\cos x - 1)(\cos x + 1) = 0$. The solutions are $\frac{\pi}{3}$, $\pi$ and $\frac{5\pi}{3}$.
:::

::: solution exr:idn-range
(a) $\sin^2 x + 2\cos^2 x = 1 + \cos^2 x$, with the smallest value 1 at $x = \frac{\pi}{2}$ and the largest value 2 at $x = 0$.

(b) With $c = \cos x$: $1 - c^2 - c = \frac54 - \left(c + \frac12\right)^2$, for $-1 \le c \le 1$. The largest value is $\frac54$, at $c = -\frac12$. The smallest is at $c = 1$, where the value is $-1$.

(c) By the proof of @prop:idn-fourth, $0 \le \sin^2 x\cos^2 x \le \frac14$. So the largest value is 3, at $x = 0$, and the smallest is 2, at $x = \frac{\pi}{4}$.
:::

::: hint exr:idn-sixth
Let $a = \sin^2 x$ and $b = \cos^2 x$, so $a + b = 1$. Then $a^3 + b^3 = (a + b)(a^2 - ab + b^2) = (a + b)^2 - 3ab = 1 - 3ab$. As $0 \le ab \le \frac14$, the range is $\left[\frac14, 1\right]$, with $\frac14$ at $x = \frac{\pi}{4}$.
:::

::: hint exr:idn-independent
Put $x = 0$, $x = \pi$ and $x = \frac{\pi}{2}$: $b = c$, $-b = c$ and $a = c$. So $b = c = 0$ and $a = 0$. For squares the statement is false: $\sin^2 x + \cos^2 x = 1$. Putting $x = 0$ and $x = \frac{\pi}{2}$ shows that $a = b = c$ in every such equation.
:::

::: hint exr:idn-tan-bound
By @ex:idn-tan-sum, the left side is $\frac{1}{|\sin x\cos x|}$. By the proof of @prop:idn-fourth, $\sin^2 x\cos^2 x \le \frac14$, so $|\sin x\cos x| \le \frac12$. Equality holds when $\sin^2 x = \frac12$, that is, at $x = \frac{\pi}{4} + \frac{k\pi}{2}$.
:::

::: hint exr:idn-rational
(a) $(1 - m^2)^2 + 4m^2 = 1 + 2m^2 + m^4 = (1 + m^2)^2$. (b) Use @prop:idn-converse. Sums, products and quotients of rational numbers are rational. (c) $m = \frac12$ gives $\left(\frac35, \frac45\right)$ and the triple 3, 4, 5. $m = \frac23$ gives $\left(\frac{5}{13}, \frac{12}{13}\right)$ and 5, 12, 13. $m = \frac14$ gives $\left(\frac{15}{17}, \frac{8}{17}\right)$ and 8, 15, 17.
:::

::: hint exr:idn-tan-symmetry
Multiply the numerator and the denominator by $\cos^2 x$. The denominator becomes $\cos^2 x + \sin^2 x = 1$.
:::

::: hint exr:idn-all-rational
$m$ is rational. Use $x^2 + y^2 = 1$: $1 + m^2 = \frac{(1 + x)^2 + y^2}{(1 + x)^2} = \frac{2 + 2x}{(1 + x)^2} = \frac{2}{1 + x}$. Then $1 - m^2 = 2 - (1 + m^2) = \frac{2x}{1 + x}$. Divide: $\frac{1 - m^2}{1 + m^2} = x$ and $\frac{2m}{1 + m^2} = \frac{2y}{1 + x} \cdot \frac{1 + x}{2} = y$.
:::

::: hint exr:idn-cauchy
(a) Expand both squares. The terms $\pm 2ab\sin x\cos x$ cancel, and the rest is $(a^2 + b^2)(\sin^2 x + \cos^2 x)$. (b) The second square is not negative, so the first is at most $a^2 + b^2$. (c) Let $R = \sqrt{a^2 + b^2}$. As $\left(\frac{b}{R}\right)^2 + \left(\frac{a}{R}\right)^2 = 1$, there is an $x$ with $\cos x = \frac{b}{R}$ and $\sin x = \frac{a}{R}$. Then $a\sin x + b\cos x = \frac{a^2 + b^2}{R} = R$.
:::
