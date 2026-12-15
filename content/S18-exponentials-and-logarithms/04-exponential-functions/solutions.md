---
title: Solutions
---

## Check yourself

::: answer chk:expf-definition
1. $y = 4^x$ and $y = 0.3^x$. The power $x^4$ has the variable in the base, the base 1 is left out, and $(-2)^x$ has no meaning for most $x$.
2. $\frac{1}{9}$, $\frac{1}{3}$, $1$, $3$ and $27$.
3. $Q(1.25) = 500 \cdot 2^{5/4} = 1000 \cdot 2^{1/4} \approx 1189$.
4. To the left of the $y$-axis the smaller base gives the higher curve. Indeed $1.5^{-2} = \frac{4}{9} \approx 0.44$ and $5^{-2} = 0.04$, so $1.5^{-2}$ is larger.
:::

::: answer chk:expf-properties
1. @prop:expf-left gives $3^{-n} < \frac{1}{2n}$, so $n = 500$ works. Since $3^7 = 2187 > 1000$, already $n = 7$ works.
2. Every value of $5^x$ is positive, so $-2$ is not a value. The value 2 is taken by @thm:expf-range, and only once, since $5^x$ is one-to-one.
3. $3^2 = 9 < 20 < 27 = 3^3$, so the solution lies in $[2, 3]$. Since $3^{2.5} \approx 15.6 < 20$, it lies in $[2.5, 3]$.
4. Decreasing, since $0.8 < 1$. The curve comes close to the $x$-axis on the right.
:::

::: answer chk:expf-moving
1. $3^h = 5$. Since $3 < 5 < 9$, $h$ lies between 1 and 2.
2. The asymptote is $y = -1$, the range is $y > -1$, and the $y$-intercept is $2^3 - 1 = 7$.
3. The mirror in the $y$-axis, since $\left(\frac{1}{4}\right)^x = 4^{-x}$. And the horizontal stretch by the factor 2, since $2^x = 4^{x/2}$.
4. The graph of $\left(\frac{1}{2}\right)^x$ mirrored in the $x$-axis and moved up by 1. The asymptote is $y = 1$ on the right, the range is $y < 1$, and it meets the $x$-axis at $(0, 0)$.
:::

::: answer chk:expf-two-points
1. $a = 5$ and $b^2 = 9$, so $y = 5 \cdot 3^x$.
2. $b^2 = \frac{1}{4}$, so $b = \frac{1}{2}$ and $a = 1 \cdot 2^2 = 4$. The curve $y = 4 \cdot \left(\frac{1}{2}\right)^x$ shows decay.
3. $P(t) = 8000 \cdot 1.025^t$, and $P(10) \approx 10\,241$.
4. The ratios are all $1.2$, while the differences grow. The model $50 \cdot 1.2^t$ fits.
:::

::: answer chk:expf-vs-powers
1. $2^3 = 8 < 9$, while $32 > 25$, $64 > 36$ and $128 > 49$.
2. The first rung is $81 > 64$. For $n \ge 4$, $\frac{(n + 1)^3}{n^3} \le \left(\frac{5}{4}\right)^3 < 2 < 3$, so $3^{n + 1} = 3 \cdot 3^n > 3n^3 > (n + 1)^3$.
3. $c = 4^{1/2} = 2$.
4. $1.01^{1000} \approx 20\,959$, so $1000^2 = 1\,000\,000$ is larger.
:::

## Exercises

::: solution exr:expf-which
(a) base 7, (c) base $\frac{1}{3}$, (d) base $\frac{1}{2}$, since $2^{-x} = \left(\frac{1}{2}\right)^x$, (e) base $\pi$. The power $x^7$ is not one, $(-3)^x$ has no meaning for most $x$, and $1^x$ is constant.
:::

::: solution exr:expf-values
$f$ gives $\frac{1}{16}$, $\frac{1}{2}$, $1$, $2$ and $8$. Since $g(x) = 4^{-x} = f(-x)$, $g$ gives $16$, $2$, $1$, $\frac{1}{2}$ and $\frac{1}{8}$.
:::

::: solution exr:expf-moves
(a) $y = 3$, range $y > 3$, intercept 4. (b) $y = 5$, range $y < 5$, intercept 4. (c) $y = 0$, range $y < 0$, intercept $-2$. (d) $y = -4$, range $y > -4$, intercept $-3$.
:::

::: solution exr:expf-through
(a) $a = 3$ and $b^2 = 4$, so $y = 3 \cdot 2^x$. (b) $b^2 = \frac{2.5}{10} = \frac{1}{4}$, so $b = \frac{1}{2}$ and $a = 20$: $y = 20 \cdot \left(\frac{1}{2}\right)^x$. (c) $b^3 = 64$, so $b = 4$ and $a = \frac{1}{2} \cdot 4 = 2$: $y = 2 \cdot 4^x$.
:::

::: solution exr:expf-percent
(a) $P(t) = 400 \cdot 1.04^t$ and $P(5) \approx 486.66$. (b) $A(t) = 50 \cdot 0.94^t$ and $A(5) \approx 36.7$ $\text{km}^2$.
:::

::: solution exr:expf-tables
In the row $P$ every ratio is $0.75$, so $P = 80 \cdot 0.75^t$. In the row $R$ every difference is $-15$, so $R = 80 - 15t$.
:::

::: solution exr:expf-shift
(a) $8 \cdot 2^x = 2^3 \cdot 2^x = 2^{x + 3}$. (b) $3^{x - 2} = 3^{-2} \cdot 3^x = \frac{1}{9} \cdot 3^x$. (c) $4 \cdot 2^x = 2^{x + 2}$. By @thm:tr-horizontal, the graph of $y = f(x + 2)$ is the graph of $f$ moved 2 units to the left.
:::

::: solution exr:expf-stretch
(a) $9^x = 3^{2x}$, so the graph is the graph of $y = f(2x)$ with $f(x) = 3^x$. By @thm:tr-horizontal-stretch, each point $(p, q)$ goes to $\left(\frac{p}{2}, q\right)$. (b) $8^x = 2^{3x}$: the squeeze by the factor 3. (c) $\sqrt{2}^{\,x} = 2^{x/2}$: the stretch by the factor 2.
:::

::: solution exr:expf-gap
(a) $2^{-n} < \frac{1}{n}$, so $n = 1000$ works. Since $2^{10} = 1024 > 1000$ and $2^9 = 512 < 1000$, the smallest $n$ is 10. (b) $0.9^x = \left(\frac{10}{9}\right)^{-x}$, and $\frac{10}{9} - 1 = \frac{1}{9}$. So for $x \ge n$, $0.9^x \le \left(\frac{10}{9}\right)^{-n} < \frac{9}{n}$, and $n = 900$ works. A calculator gives $0.9^{43} \approx 0.0108$ and $0.9^{44} \approx 0.0097$, so the smallest $n$ is 44.
:::

::: solution exr:expf-halving
$2^3 = 8 < 10 < 16$. Then $2^{3.5} \approx 11.3 > 10$ gives $[3, 3.5]$, $2^{3.25} \approx 9.51 < 10$ gives $[3.25, 3.5]$, and $2^{3.375} \approx 10.37 > 10$ gives $[3.25, 3.375]$. The solution is about $3.32$.
:::

::: solution exr:expf-colony
$b^2 = \frac{4800}{1200} = 4$, so $b = 2$ and $a = \frac{1200}{2^3} = 150$. The model is $Q(t) = 150 \cdot 2^t$, and the colony started with 150 cells. $150 \cdot 2^t = 19\,200$ gives $2^t = 128 = 2^7$, so $t = 7$ hours.
:::

::: solution exr:expf-cube
The first rung: $2^{10} = 1024 > 1000 = 10^3$. The step: let $n \ge 10$ with $2^n > n^3$. Then $\frac{(n + 1)^3}{n^3} = \left(1 + \frac{1}{n}\right)^3 \le 1.1^3 = 1.331 < 2$. So $2^{n + 1} = 2 \cdot 2^n > 2n^3 > (n + 1)^3$.
:::

::: solution exr:expf-paper
$0.1 \cdot 2^x > 1000$ means $2^x > 10^4$. Since $2^{13} = 8192$ and $2^{14} = 16\,384$, it takes 14 folds. For 100 km $= 10^8$ mm we need $2^x > 10^9$, and $2^{29} \approx 5.4 \cdot 10^8$ while $2^{30} \approx 1.07 \cdot 10^9$. So it takes 30 folds. The model forgets that each fold halves the length of the sheet. Soon the sheet is thicker than it is long, and it cannot bend.
:::

::: solution exr:expf-world
$b^{37} = 2$, so $b = 2^{1/37} \approx 1.0189$ and $P(t) = 2.5 \cdot 2^{t/37}$ billion. For 2022, $t = 72$ and $P(72) \approx 9.6$ billion. The model is about 20 % too high. The growth factor of the population did not stay fixed: it fell after the 1960s.
:::

::: hint exr:expf-three
If the curve passes through the points, both ratios $\frac{y_2}{y_1}$ and $\frac{y_3}{y_2}$ equal $b^d$. For the converse, take the curve through the first two points by @thm:expf-two-points, and compute its value at $x_3$.
:::

::: hint exr:expf-near-four
$1.6^4 = 6.5536 < 8$, so $2^{3/4} > 1.6$ and $2^{4.75} > 25.6$. On the interval, $2^x \ge 2^{4.75}$ and $x^2 \le 25$.
:::

::: hint exr:expf-slow
Try $N = 13$: $1.5^{13} \approx 194.6 > 169$, while $1.5^{12} \approx 129.7 < 144$. For the step, use $\left(\frac{14}{13}\right)^2 < 1.17 < 1.5$.
:::
