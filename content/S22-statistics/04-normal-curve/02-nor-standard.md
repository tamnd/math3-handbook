---
title: "The standard normal curve"
---

The bell of @fig:nor-opening sits over the point 50, and its width depends on the standard deviation 5. In this section we take the simplest bell, over the point 0 and with the width 1. All other bells come from it in @sec:nor-any.

## The formula

::: definition def:nor-standard (Standard normal curve)
The **standard normal curve** is the graph of the function
$$ \varphi(z) = \frac{1}{\sqrt{2\pi}} \, e^{-z^2/2} $$ {#eq:nor-phi}
for all real numbers $z$. The letter $\varphi$ is the Greek letter phi.
:::

The variable is $z$, not $x$, because in Chapter 5 the variable of this curve is a z-score. To compute $\varphi(z)$, square $z$, halve it, take the [[natural-exponential|natural exponential]] of the negative of this number, and divide by $\sqrt{2\pi} \approx 2.5066$. For example,
$$ \varphi(1) = \frac{e^{-1/2}}{\sqrt{2\pi}} \approx \frac{0.6065}{2.5066} \approx 0.2420 . $$

::: remark rem:nor-area-one
Two facts about this curve need calculus and the probability of P1, and this book uses them without proof. First, the total area under the curve is exactly 1, so it is a density curve. Second, it is the curve that the bars of @fig:nor-opening and of many other binomial distributions follow. The number $\sqrt{2\pi}$ in the formula is there to make the area 1. You can check the first fact with rectangles: the 80 rectangles of width 0.1 over $[-4, 4]$, each with the height of the curve at its midpoint, have the total area 0.99994.
:::

## The shape

| $z$ | 0 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\varphi(z)$ | 0.3989 | 0.3521 | 0.2420 | 0.1295 | 0.0540 | 0.0175 | 0.0044 | 0.0001 |

The table shows that the curve falls fast. At $z = 3$ its height is about 1% of its height at 0. @fig:nor-standard shows the curve from $-4$ to 4. We now prove the shape that the picture shows.

::: figure fig:nor-standard {fig=s22-nor-standard width=0.95}
The standard normal curve. Its top is at $z = 0$, at the height 0.399. It falls on both sides in the same way, and beyond $z = \pm 3$ it is almost on the axis. The dots mark the heights at $z = \pm 1$ and $z = \pm 2$.
:::

::: theorem thm:nor-shape (The shape of the standard normal curve)
1. $\varphi(z) > 0$ for every $z$.
2. $\varphi(-z) = \varphi(z)$ for every $z$: the curve is symmetric about the $y$-axis.
3. $\varphi$ decreases for $z \ge 0$: if $0 \le a < b$, then $\varphi(a) > \varphi(b)$. It increases for $z \le 0$.
4. The largest value of $\varphi$ is $\varphi(0) = \frac{1}{\sqrt{2\pi}} \approx 0.3989$, and $\varphi(z) < \varphi(0)$ for every $z \ne 0$.
:::

::: proof
The number $e$ is larger than 1, since $2 < e < 3$. So @thm:expf-shape applies to the base $b = e$: the function $x \mapsto e^x$ takes only positive values, and it is increasing.

1. $e^{-z^2/2} > 0$, and $\sqrt{2\pi} > 0$, so their quotient is positive.

2. $(-z)^2 = z^2$, so the exponents $-\frac{(-z)^2}{2}$ and $-\frac{z^2}{2}$ are equal, and so are the values.

3. Let $0 \le a < b$. Multiply $a < b$ by $a \ge 0$ and by $b > 0$: $a^2 \le ab < b^2$. So $-\frac{a^2}{2} > -\frac{b^2}{2}$. As $e^x$ is increasing, $e^{-a^2/2} > e^{-b^2/2}$, and division by $\sqrt{2\pi} > 0$ keeps the order. Now let $a < b \le 0$. Then $0 \le -b < -a$, so $\varphi(-b) > \varphi(-a)$ by what we proved. By part 2 this says $\varphi(b) > \varphi(a)$, so $\varphi$ increases for $z \le 0$.

4. Let $z \ne 0$. If $z > 0$, part 3 with $a = 0$ and $b = z$ gives $\varphi(0) > \varphi(z)$. If $z < 0$, then $\varphi(z) = \varphi(-z) < \varphi(0)$ by part 2 and the case $-z > 0$. Finally $e^0 = 1$, so $\varphi(0) = \frac{1}{\sqrt{2\pi}}$.
:::

By @prop:nor-symmetric-median and part 2, the median of the standard normal curve is 0. Its mean is 0 too, as for every symmetric curve that has a mean (@rem:nor-mean).

The curve never touches the axis, by part 1. But far from 0 it is so close to the axis that the area out there is tiny. In @sec:nor-areas we see that less than 0.3% of the area lies outside $[-3, 3]$.

::: example ex:nor-compare (Comparing heights of the curve)
Without a calculator, put $\varphi(-1.5)$, $\varphi(0.4)$ and $\varphi(1.2)$ in order. By part 2, $\varphi(-1.5) = \varphi(1.5)$. By part 3, $\varphi$ decreases on $z \ge 0$, and $0.4 < 1.2 < 1.5$. So $\varphi(0.4) > \varphi(1.2) > \varphi(-1.5)$. The table and a calculator agree: $0.3683 > 0.1942 > 0.1295$.
:::

::: pitfall pit:nor-not-every-bell (Not every bell is normal)
Many curves have the shape of a bell. The curve $y = \frac{1}{\pi(1 + z^2)}$ is symmetric, highest at 0 and falls on both sides. But it falls much more slowly: at $z = 4$ it has the height 0.0187, about 140 times the height of the normal curve there. So "bell-shaped" is not enough. A normal curve is the curve of the formula @eq:nor-phi, moved and stretched.
:::

::: check chk:nor-standard
1. Compute $\varphi(2)$ with a calculator, to four decimal places.
2. Without a calculator, which is larger, $\varphi(-0.7)$ or $\varphi(0.9)$? Give the reason.
3. Is there a number $z$ with $\varphi(z) = 0.5$? Use part 4 of @thm:nor-shape.
:::
