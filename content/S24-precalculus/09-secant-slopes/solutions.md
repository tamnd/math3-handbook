---
title: Solutions
---

## Check yourself

::: answer chk:sec-average-rate
1. Between 1 and 3: $\frac{27 - 1}{2} = 13$. Between $-1$ and 1: $\frac{1 - (-1)}{2} = 1$.
2. The points are $(1, 1)$ and $\left(4, \frac14\right)$, so the slope is $\frac{1/4 - 1}{3} = -\frac14$. The line is $y = 1 - \frac14(x - 1)$, that is, $y = \frac{5 - x}{4}$.
3. $\frac{30\,000 - 24\,000}{2020 - 2005} = \frac{6000}{15} = 400$ people per year.
4. $\frac{(a + h)^2 - a^2}{h} = \frac{2ah + h^2}{h} = 2a + h$.
:::

::: answer chk:sec-shrinking
1. The secant slope is $6 + h$: the table gives $6.1$, $5.9$, $6.01$ and $5.99$, which suggest 6. For steps $h_n \to 0$, $6 + h_n \to 6$, so the slope is $6 = 2 \cdot 3$.
2. $\frac{5(2 + h)^2 - 20}{h} = \frac{20h + 5h^2}{h} = 20 + 5h$, which tends to 20. The stone falls at 20 metres per second.
3. The slope is $-4$, and the tangent is $y = 4 - 4(x + 2)$, that is, $y = -4x - 4$.
4. At $(2, 0)$ the secant slopes are $\frac{|h|}{h} = \pm 1$, as for $|x|$ at 0, so there is no slope. At $(5, 3)$, for $|h| < 3$ the number $5 + h - 2$ is positive and every secant slope is 1. The slope is 1.
:::

::: answer chk:sec-powers
1. The slope of $x^5$ is $5a^4$: 5 at $a = -1$, and 80 at $a = 2$.
2. The slope is $3a^2 - 4a$, which is 4 at $a = 2$. The point is $(2, 4)$, and the tangent is $y = 4 + 4(x - 2) = 4x - 4$.
3. $-\frac{1}{2^2} = -\frac14$, and $\frac{1}{2\sqrt9} = \frac16$.
4. The slope is $3a^2 - 12$, which is 0 for $a = \pm 2$. The tangents are level at $(2, -16)$ and $(-2, 16)$.
:::

::: answer chk:sec-exp-sin
1. $e^2 \approx 7.389$, and $e^{\ln 5} = 5$.
2. $\ln 3 \approx 1.099$. For the base $\frac12$ the slope is $\ln\frac12 = -\ln 2 \approx -0.693$: the graph falls.
3. The slope of $\sin$ at $\pi$ is $\cos\pi = -1$, so the tangent is $y = -(x - \pi) = \pi - x$. The slope of $\cos$ at $\frac{\pi}{2}$ is $-\sin\frac{\pi}{2} = -1$, so the tangent is $y = \frac{\pi}{2} - x$.
4. The slope is $-\sin a = -1$ when $\sin a = 1$, that is, only at $a = \frac{\pi}{2}$, the point $\left(\frac{\pi}{2}, 0\right)$.
:::

::: answer chk:sec-slope-function
1. $20x^4 - 2x$; $3e^x - \sin x$; $(\ln 10)\, 10^x \approx 2.303 \cdot 10^x$.
2. The slope function is positive to the left of 2, crosses 0 at $x = 2$, and is negative to the right of 2.
3. The slope function is $3x^2 - 12 = 3(x - 2)(x + 2)$. It is positive for $x < -2$, negative between $-2$ and 2, and positive for $x > 2$. So there is a peak at $(-2, 16)$ and a valley at $(2, -16)$.
4. $x^4 \ge 0 = f(0)$ for every $x$, so the origin is a valley.
:::

## Exercises

::: solution exr:sec-rates
(a) $f(0) = 0$ and $f(2) = -4$ give $\frac{-4}{2} = -2$. $f(1) = -3$ and $f(4) = 0$ give $\frac{3}{3} = 1$. (b) $\frac{3 - 1}{8} = \frac14$. (c) $\frac{1 - 0}{\pi/2} = \frac{2}{\pi} \approx 0.637$.
:::

::: solution exr:sec-units
The first stretch is 6 km in $\frac16$ hour, so 36 km/h. The second is 15 km in $\frac14$ hour, so 60 km/h. The third is 9 km in $\frac14$ hour, so 36 km/h. The whole trip is 30 km in $\frac23$ hour, so 45 km/h.
:::

::: solution exr:sec-cube-table
$(1 + h)^3 - 1 = 3h + 3h^2 + h^3$, and dividing by $h$ gives $3 + 3h + h^2$. The table gives $3.31$ and $2.71$ for $h = \pm 0.1$, and $3.0301$ and $2.9701$ for $h = \pm 0.01$. For steps $h_n \to 0$ the slopes tend to 3.
:::

::: solution exr:sec-polys
The slope is $6a^2 - 5$: $-5$ at 0, $1$ at 1, and $19$ at 2. Since $f(1) = -2$, the tangent at $x = 1$ is $y = -2 + (x - 1) = x - 3$.
:::

::: solution exr:sec-train
The first 60 km take $\frac{60}{80} = 0.75$ hours and the next 60 km take $0.5$ hours. The average speed is $\frac{120}{1.25} = 96$ km/h. The train spends more time at the lower speed, so the lower speed counts more, as in @pit:sec-average-of-rates.
:::

::: solution exr:sec-reciprocal-square
$$ \frac{1}{h}\left(\frac{1}{(a + h)^2} - \frac{1}{a^2}\right) = \frac{a^2 - (a + h)^2}{h\,a^2 (a + h)^2} = -\frac{2a + h}{a^2 (a + h)^2}. $$
For steps $h_n \to 0$ the top tends to $2a$ and the bottom to $a^4 \ne 0$, so the slope is $-\frac{2a}{a^4} = -\frac{2}{a^3}$. This is $n a^{n-1}$ with $n = -2$.
:::

::: solution exr:sec-root-tangent
The slope is $\frac{1}{2\sqrt4} = \frac14$, and the tangent is $y = 2 + \frac14(x - 4)$. At $x = 4.1$ it gives $2.025$, while $\sqrt{4.1} = 2.024\,85\ldots$ The error is less than $0.000\,2$.
:::

::: solution exr:sec-e-tangent
At $(0, 1)$ the slope is 1, and the tangent is $y = 1 + x$. At $(1, e)$ the slope is $e$, and the tangent is $y = e + e(x - 1) = ex$, which passes through $(0, 0)$.
:::

::: solution exr:sec-sin-cos
The slope function is $\cos x - \sin x$. It is 0 when $\tan x = 1$, that is, at $x = \frac{\pi}{4}$ and $x = \frac{5\pi}{4}$. It is positive on $\left[0, \frac{\pi}{4}\right)$, negative between the two zeros (at $\pi$ it is $-1$), and positive after $\frac{5\pi}{4}$. So $f$ has a peak at $\frac{\pi}{4}$, with $f = \sqrt2$, and a valley at $\frac{5\pi}{4}$, with $f = -\sqrt2$.
:::

::: solution exr:sec-sketch
(a) The slope function is $-1$ for $x < 0$ and $1$ for $x > 0$, two level rays with a gap at 0. (b) It is $\frac{1}{2\sqrt x}$: large near 0, then falling towards 0, always positive. (c) It is positive and nearly constant while the road climbs, falls to 0 at $x = 3$, and then becomes more and more negative.
:::

::: solution exr:sec-chord-midpoint
$\frac{b^2 - a^2}{b - a} = a + b$, and the slope at $\frac{a + b}{2}$ is $2 \cdot \frac{a + b}{2} = a + b$. For $px^2 + qx + r$ the secant slope is $\frac{p(b^2 - a^2) + q(b - a)}{b - a} = p(a + b) + q$, and the slope at the midpoint is $2p \cdot \frac{a + b}{2} + q$, the same number.
:::

::: solution exr:sec-ball
The slope function is $20 - 10t$. At $t = 1$ the ball rises at 10 m/s, and at $t = 3$ it falls at 10 m/s. The slope is 0 at $t = 2$, where the parabola has its vertex, so the largest height is $40 - 20 = 20$ metres. The ball lands when $20t - 5t^2 = 0$, at $t = 4$, falling at 20 m/s.
:::

::: solution exr:sec-symmetric
$\frac{f(a + h) - f(a - h)}{2h} = \frac12\left(\frac{f(a + h) - f(a)}{h} + \frac{f(a - h) - f(a)}{-h}\right)$. For $x^2$ it is $\frac{4ah}{2h} = 2a$, exact for every $h$. For $x^3$ it is $\frac{6a^2 h + 2h^3}{2h} = 3a^2 + h^2$. For $2^x$ at 0 the table gives $\frac{0.7177 + 0.6697}{2} = 0.6937$ and $\frac{0.6956 + 0.6908}{2} = 0.6932$. The exact values are $0.693\,70$ and $0.693\,153$, with errors $0.000\,6$ and $0.000\,006$, far smaller than the errors of the one-sided slopes.
:::

::: hint exr:sec-factor
Multiply out the right side: all terms but $b^n$ and $-a^n$ cancel in pairs. With $b = a + h$, the secant slope is a sum of $n$ terms.
:::

::: solution exr:sec-factor
Multiplying, $b \cdot b^{n-1-j} a^j$ and $a \cdot b^{n-j} a^{j-1}$ cancel for $j = 1, \dots, n - 1$, and $b^n - a^n$ remains. With $b = a + h$, the secant slope is $\sum_{j=0}^{n-1} (a + h)^{n-1-j} a^j$. For steps $h_k \to 0$, each of the $n$ terms tends to $a^{n-1}$ by the product rule, so the sum tends to $n a^{n-1}$. For $0 < a < b$, each term $b^{n-1-j} a^j$ lies between $a^{n-1}$ and $b^{n-1}$, and for $n \ge 2$ the first term $b^{n-1}$ is larger than $a^{n-1}$, while the last term $a^{n-1}$ is smaller than $b^{n-1}$. Adding the $n$ terms gives the two strict inequalities.
:::

::: hint exr:sec-tan
Write $\tan(a + h) - \tan a$ as one fraction, and use the subtraction formula for the sine in the top.
:::

::: solution exr:sec-tan
$$ \tan(a + h) - \tan a = \frac{\sin(a + h)\cos a - \cos(a + h)\sin a}{\cos(a + h)\cos a} = \frac{\sin h}{\cos(a + h)\cos a}. $$
So the secant slope is $\frac{\sin h}{h} \cdot \frac{1}{\cos(a + h)\cos a}$. For steps $h_n \to 0$, the first factor tends to 1 by @lem:sec-sin-zero, and $\cos(a + h_n) \to \cos a \ne 0$ by @prop:sql-inside. The slope is $\frac{1}{\cos^2 a}$, and at the origin it is 1.
:::

::: hint exr:sec-hyperbola-triangle
The tangent is $y = \frac1a - \frac{1}{a^2}(x - a)$. Find where it meets the two axes.
:::

::: solution exr:sec-hyperbola-triangle
The tangent is $y = \frac{2}{a} - \frac{x}{a^2}$. It meets the $x$-axis at $(2a, 0)$ and the $y$-axis at $\left(0, \frac2a\right)$. The triangle has the area $\frac12 \cdot 2a \cdot \frac2a = 2$. The midpoint of the two points is $\left(a, \frac1a\right)$, the point of contact.
:::

::: hint exr:sec-fermat
The quotient is $10 - 2x - e$. For the can, use @thm:sec-power, @prop:sec-reciprocal and @prop:sec-sum-rule.
:::

::: solution exr:sec-fermat
$\frac{(x + e)(10 - x - e) - x(10 - x)}{e} = \frac{10e - 2xe - e^2}{e} = 10 - 2x - e$. Putting $e = 0$ gives $10 - 2x = 0$, so $x = 5$ and the product is 25. For the can, the slope function is $4\pi r - \frac{2000}{r^2}$, which is 0 when $r^3 = \frac{500}{\pi}$, that is, $r \approx 5.42$ cm. Then the height is $\frac{1000}{\pi r^2} \approx 10.84$ cm $= 2r$, and $S \approx 553.6$ cm$^2$, as in @ex:ieq-can.
:::

::: hint exr:sec-cube-root
Put $u = \sqrt[3]{a + h}$ and $v = \sqrt[3]{a}$. Then $h = u^3 - v^3 = (u - v)(u^2 + uv + v^2)$, and $u^2 + uv + v^2 = \left(u + \frac{v}{2}\right)^2 + \frac{3v^2}{4} \ge \frac{3v^2}{4}$.
:::

::: solution exr:sec-cube-root
With the hint, the secant slope is $\frac{u - v}{h} = \frac{1}{u^2 + uv + v^2}$, and $|u - v| = \frac{|h|}{u^2 + uv + v^2} \le \frac{4|h|}{3v^2}$. For steps $h_n \to 0$ with $a \ne 0$, the squeeze gives $u_n \to v$. The denominator tends to $3v^2 > 0$, so the slope is $\frac{1}{3v^2} = \frac{1}{3\sqrt[3]{a^2}}$. This is $n a^{n-1}$ with $n = \frac13$. At the origin the secant slope is $\frac{\sqrt[3]{h}}{h} = \frac{1}{\sqrt[3]{h^2}}$, which grows without bound, so there is no slope: the tangent is the upright $y$-axis.
:::

::: hint exr:sec-product
Add and subtract $f(a + h)\,g(a)$ in the top of the secant slope of $fg$. For the first claim, write $f(a + h_n) - f(a)$ as $h_n$ times a secant slope.
:::

::: solution exr:sec-product
$f(a + h_n) - f(a) = h_n \cdot \frac{f(a + h_n) - f(a)}{h_n} \to 0 \cdot p = 0$. Then
$$ \frac{f(a + h)g(a + h) - f(a)g(a)}{h} = f(a + h)\,\frac{g(a + h) - g(a)}{h} + g(a)\,\frac{f(a + h) - f(a)}{h}, $$
and for steps $h_n \to 0$ the rules give $f(a)\,q + g(a)\,p$. The slope function of $x \sin x$ is $\sin x + x\cos x$, and that of $x e^x$ is $e^x + x e^x = (1 + x)e^x$. This is 0 only at $x = -1$, negative to the left and positive to the right, so $x e^x$ has a valley at $\left(-1, -\frac1e\right)$.
:::
