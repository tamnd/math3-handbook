---
title: Solutions
---

## Check yourself

::: answer chk:rfc-sketch
1. The domain is the whole line, the only zero is 0, and $f$ has the sign of $x$. By @prop:rfc-ends, $f(x) \to 0$ as $x$ grows. For $x \le -1$, $f(x) \le -e^{|x|}$, so $f$ falls below every level.
2. $g(-x) = g(x)$, so $g$ is even: sketch $x \ge 0$ and reflect.
3. $30^5 = 24\,300\,000$, while $e^{30} = 1.07 \cdot 10^{13}$. So $e^x$ is larger, and it wins by @prop:rfc-ends.
4. The box is $|x| \le 4$, $|y| \le 1$, the vertices are $(\pm 4, 0)$ and $(0, \pm 1)$, and the foci are $(\pm\sqrt{15}, 0)$.
:::

::: answer chk:rfc-equations
1. $f(x) = x^3 + x - 1$ has $f(0) = -1$ and $f(1) = 1$. Then $f(0.5) = -0.375$ and $f(0.75) = 0.172$, so the solution lies in $[0.5, 0.75]$. It is $0.6823$.
2. We need $\frac{1}{2^{n+1}} < 0.001$, that is, $2^{n+1} > 1000$. Since $2^{10} = 1024$, $n = 9$ steps.
3. Yes. The gaps of $\tan x$ at $\frac{\pi}{2}$ and $\frac{3\pi}{2}$ lie outside $[2, 4]$, so the sign change proves a zero, $x = \pi$.
4. Two. With $k(x) = \ln x - x + 2$, $k(0.1) < 0 < k(1)$ and $k(3) > 0 > k(4)$, giving $0.159$ and $3.146$. By @lem:rfc-log-bounds, $k$ increases on $(0, 1]$ and decreases after, so there are no others.
:::

::: answer chk:rfc-slope-area
1. $\frac{3^{0.01} - 1}{0.01} = 1.1047$, a little above $\ln 3 = 1.0986$.
2. $L_2 = \frac12\left(1 + \sqrt2\right) = 1.2071$ and $R_2 = \frac12\left(\sqrt2 + 2\right) = 1.7071$.
3. The calculator stores $2^h$ with about 16 digits. For $h = 10^{-15}$, $2^h - 1$ is about $7 \cdot 10^{-16}$, and only one or two of its digits survive.
4. The secant slope is $6 + h$, which tends to 6, the height of $y = 2x$ at 3.
:::

::: answer chk:rfc-approximation
1. $\sqrt{25 + h} \approx 5 + \frac{h}{10}$, so $\sqrt{26} \approx 5.1$, with error at most $5 \cdot \frac18 \cdot \frac{1}{25^2} = 0.001$ (true $5.0990$).
2. $0.99^{20} \approx 0.8$ (true $0.8179$) and $e^{-0.03} \approx 0.97$ (true $0.97045$).
3. The sine: its error is below $\frac{0.2^3}{2} = 0.004$, against the bound $\frac{0.04}{0.8} = 0.05$ for $e^x$.
4. $\ln x \approx x - 1$, so $\ln 0.98 \approx -0.02$ (true $-0.0202$).
:::

::: answer chk:rfc-review
1. $x = 2\cos t$, $y = 2\sin t$ for $0 \le t \le 2\pi$, and $r = 2$ in polar coordinates.
2. $\pi \cdot 5 \cdot 4 = 20\pi = 62.83$.
3. Chapters 1 and 2 for the graphs, Chapter 8 for the cosine button, and this chapter for bisection.
:::

## Exercises

::: solution exr:rfc-sketch-xex
The domain is the whole line, the zero is $x = 0$, and $y$ has the sign of $x$. By @prop:rfc-ends the graph tends to the $x$-axis on the right, and on the left it falls below every level. The table:

| $x$ | $-1$ | 0 | 0.5 | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|---|---|
| $y$ | $-2.718$ | 0 | 0.303 | 0.368 | 0.271 | 0.149 | 0.034 |

The highest point is $(1, \frac1e)$, by @exr:rfc-hump-general with $k = 1$.
:::

::: solution exr:rfc-sketch-rational
$f(-x) = \frac{-x}{x^2 + 1} = -f(x)$, so $f$ is odd. For $x \ne 0$, $f(x) = \frac{1}{x + 1/x}$, and $x + \frac1x$ grows without bound at both ends, so $f$ tends to 0. Finally $\frac12 - \frac{x}{x^2 + 1} = \frac{(x - 1)^2}{2(x^2 + 1)} \ge 0$, with equality only at $x = 1$, and the oddness gives $f \ge -\frac12$, with equality only at $x = -1$. The graph comes from close below the axis on the left, falls to $(-1, -\frac12)$, rises through the origin to $(1, \frac12)$ and falls back towards the axis.
:::

::: solution exr:rfc-domain-hunt
The domain is $-2 < x < 2$ with $x \ne 1$. The numerator is 0 when $4 - x^2 = 1$, that is, $x = \pm\sqrt3 = \pm 1.732$. It is positive for $|x| < \sqrt3$ and negative for $\sqrt3 < |x| < 2$. With the sign of $x - 1$, the sign chart gives $f > 0$ on $(-2, -\sqrt3)$ and $(1, \sqrt3)$, and $f < 0$ on $(-\sqrt3, 1)$ and $(\sqrt3, 2)$. Near $x = -2$ the numerator falls below every level and the denominator is near $-3$, so $f$ grows without bound. Near $x = 2$, $f$ falls below every level. Near $x = 1$ the numerator is near $\ln 3$, so $f$ falls without bound on the left and grows on the right: a vertical asymptote.
:::

::: solution exr:rfc-ellipse-hyperbola
Since $\frac{x^2}{9} = 1 + \frac{y^2}{4} \ge 1$, the curve lives where $|x| \ge 3$, and $y$ can be any number. The vertices are $(\pm 3, 0)$, and there is no point on the $y$-axis. The curve is symmetric in both axes. With $y = \frac23\sqrt{x^2 - 9}$, the table at $x = 3, 4, 5, 6$ gives $y = 0, 1.764, 2.667, 3.464$. The ellipse stays in a box, but the hyperbola has two branches that leave every box, close to the lines $y = \pm\frac23 x$.
:::

::: solution exr:rfc-bisect-cubic
With $f(x) = x^3 - x - 1$, $f(1) = -1$ and $f(2) = 5$. The midpoints $1.5$, $1.25$, $1.375$, $1.3125$, $1.34375$ give $f = 0.875$, $-0.297$, $0.225$, $-0.052$, $0.083$. The solution lies in $[1.3125, 1.34375]$. It is $1.3247$.
:::

::: solution exr:rfc-steps
We need $\frac{4}{2^{n+1}} < 10^{-4}$, that is, $2^{n+1} > 40\,000$. Since $2^{16} = 65\,536$ and $2^{15} = 32\,768$, $n = 15$. For $10^{-8}$ we need $2^{n+1} > 4 \cdot 10^8$, and $2^{29} = 536\,870\,912$, so $n = 28$.
:::

::: solution exr:rfc-count-roots
Put $h(x) = e^x - 3x$. For $x \le 0$, $h(x) > 0$. For $s < t$, @lem:rfc-exp-line gives $e^t - e^s = e^s\left(e^{t-s} - 1\right) \ge e^s(t - s)$ and $e^t - e^s = e^t\left(1 - e^{-(t-s)}\right) \le e^t(t - s)$. So $h(t) - h(s) \le (e^t - 3)(t - s) < 0$ when $t < \ln 3$, and $h(t) - h(s) \ge (e^s - 3)(t - s) > 0$ when $s > \ln 3$. So $h$ decreases on $(-\infty, \ln 3]$ and increases after, with $h(\ln 3) = 3 - 3\ln 3 = -0.30$. There are exactly two solutions. Since $h(0.6) = 0.022$, $h(0.7) = -0.086$, $h(1.5) = -0.018$ and $h(1.6) = 0.153$, they lie in $[0.6, 0.7]$ and $[1.5, 1.6]$. They are $0.619$ and $1.512$.
:::

::: solution exr:rfc-iterate
The terms are $0.6065$, $0.5452$, $0.5797$, $0.5601$, $0.5712$, $0.5649$. They lie alternately above and below $0.567$. The graph of $e^{-x}$ falls where it crosses the line $y = x$, so the cobweb winds around the crossing in a square spiral, as for the cosine button.
:::

::: solution exr:rfc-secant-3x
$s(0.1) = 1.1612$, $s(-0.1) = 1.0404$, $s(0.01) = 1.1047$ and $s(-0.01) = 1.0926$. The first part of the proof of @prop:rfc-secant works with 3 in place of 2, so the slope lies between $1.0926$ and $1.1047$. It is $\ln 3 = 1.0986$.
:::

::: solution exr:rfc-secant-sym
$\frac12\left(s(h) + s(-h)\right) = \frac{(2^h - 1) + (1 - 2^{-h})}{2h} = \frac{2^h - 2^{-h}}{2h}$. For $h = 0.1$ it is $0.69370$, within $0.0006$ of $\ln 2 = 0.69315$, while $s(0.1)$ and $s(-0.1)$ are off by $0.025$ and $0.023$. The two errors have opposite signs, by @prop:rfc-secant, and nearly the same size, so they almost cancel in the average.
:::

::: solution exr:rfc-area-x2
$R_n = \frac1n \sum_{k=1}^{n} \left(\frac{k}{n}\right)^2 = \frac{n(n + 1)(2n + 1)}{6n^3} = \frac13\left(1 + \frac1n\right)\left(1 + \frac{1}{2n}\right)$, which tends to $\frac13$. The secant slope of $A$ at $x$ is $\frac{(x + h)^3 - x^3}{3h} = x^2 + xh + \frac{h^2}{3}$, which tends to $x^2$. The area under $x^2$ over $[0, 1]$ is $A(1) - A(0) = \frac13$, in agreement.
:::

::: hint exr:rfc-area-ex
The terms $e^{k/n}$ form a geometric sequence with ratio $e^{1/n}$. For the limit, bound $n\left(e^{1/n} - 1\right)$ with part 4.
:::

::: solution exr:rfc-area-ex
$L_n = \frac1n \sum_{k=0}^{n-1} e^{k/n} = \frac1n \cdot \frac{e - 1}{e^{1/n} - 1}$. Part 4 of @thm:rfc-five with $x = \frac1n$ gives $\frac1n \le e^{1/n} - 1 \le \frac1n + \frac{1}{n(n - 1)}$ for $n \ge 2$, so $1 \le n\left(e^{1/n} - 1\right) \le 1 + \frac{1}{n - 1}$. The middle tends to 1, and $L_n$ tends to $e - 1 = 1.718$.
:::

::: solution exr:rfc-approx-mental
$\sqrt{4.2} = 2\sqrt{1.05} \approx 2.05$ (true $2.04939$). $\sqrt{8.9} = 3\sqrt{1 - \frac{1}{90}} \approx 3 - \frac{1}{60} = 2.98333$ (true $2.98329$). $1.003^{10} \approx 1.03$ (true $1.03041$). $e^{-0.02} \approx 0.98$ (true $0.98020$). $\ln 0.97 \approx -0.03$ (true $-0.03046$). $\sin 0.05 \approx 0.05$ (true $0.049979$).
:::

::: solution exr:rfc-cube-root
$\left(1 + \frac{x}{3}\right)^3 = 1 + x + \frac{x^2}{3} + \frac{x^3}{27}$, which differs from $1 + x$ by a term of size $x^2$. So $1 + \frac{x}{3}$ is a little above the cube root of $1 + x$ for small $x > 0$. Then $\sqrt[3]{28} = 3\sqrt[3]{1 + \frac{1}{27}} \approx 3\left(1 + \frac{1}{81}\right) = 3.0370$ (true $3.0366$), and $\sqrt[3]{1.06} \approx 1.02$ (true $1.0196$).
:::

::: solution exr:rfc-tangent-at-4
$\sqrt{4 + h} = 2\sqrt{1 + \frac{h}{4}} \approx 2 + \frac{h}{4}$, so the line is $L(x) = 2 + \frac{x - 4}{4}$. Part 1 of @thm:rfc-five bounds the error by $2 \cdot \frac18\left(\frac{h}{4}\right)^2 = \frac{h^2}{64}$. For $h = 0.41$ the estimate is $2.1025$, and the true value is $2.1$: the error $0.0025$ is below $\frac{0.41^2}{64} = 0.0026$.
:::

::: hint exr:rfc-rule-70
Put $x = \frac{r}{100}$ in $\frac{x}{1 + x} \le \ln(1 + x) \le x$, and take reciprocals.
:::

::: solution exr:rfc-rule-70
With $x = \frac{r}{100}$, @lem:rfc-log-bounds gives $\frac{1}{x} \le \frac{1}{\ln(1 + x)} \le \frac{1 + x}{x} = \frac1x + 1$. Multiply by $\ln 2$: $\frac{100\ln 2}{r} \le n \le \frac{100\ln 2}{r} + \ln 2$, and $100\ln 2 = 69.3$, $\ln 2 = 0.693 < 0.7$. For $r = 2, 5, 10$, the true values are $35.0$, $14.2$ and $7.27$, against $\frac{70}{r} = 35$, $14$ and $7$.
:::

::: hint exr:rfc-hump-general
Follow the proof of @prop:rfc-hump with $k$ in place of 2: compare $k\ln\frac{t}{s}$ with $t - s$.
:::

::: solution exr:rfc-hump-general
For $0 < s < t$, $\ln\frac{f(t)}{f(s)} = k\ln\frac{t}{s} - (t - s)$. As in @prop:rfc-hump, $\frac{t - s}{t} < \ln\frac{t}{s} < \frac{t - s}{s}$. If $t \le k$, then $k\ln\frac{t}{s} > \frac{k}{t}(t - s) \ge t - s$, so $f$ increases. If $s \ge k$, then $k\ln\frac{t}{s} < \frac{k}{s}(t - s) \le t - s$, so $f$ decreases. The peak values are $\frac1e = 0.368$, $\frac{4}{e^2} = 0.541$ and $\frac{27}{e^3} = 1.344$, at $x = 1, 2, 3$. All three curves start at the origin and sink towards the axis on the right; the higher $k$, the later and higher the peak.
:::

::: hint exr:rfc-log-area
The strip from $q^k$ to $q^{k+1}$ has width $q^k(q - 1)$. Multiply by the heights $q^{-k}$ and $q^{-k-1}$.
:::

::: solution exr:rfc-log-area
On the strip from $q^k$ to $q^{k+1}$, the curve $\frac1x$ falls from $q^{-k}$ to $q^{-k-1}$. The rectangle with the right height has area $q^k(q - 1) \cdot q^{-k-1} = 1 - \frac1q$, and the one with the left height has area $q - 1$. Each is the same for all $n$ strips, so the sums are $n\left(1 - 2^{-1/n}\right) = s\left(-\frac1n\right)$ and $n\left(2^{1/n} - 1\right) = s\left(\frac1n\right)$. Since $\frac1x$ falls, the area lies between them, and by @prop:rfc-secant both tend to $\ln 2$. So the area under $\frac1x$ from 1 to 2 is $\ln 2$. This is the start of a second definition of the logarithm, which N1 uses.
:::
