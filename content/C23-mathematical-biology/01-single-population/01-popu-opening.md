---
title: A census and a curve
---

The United States counts its people every ten years. The table gives three of the counts that Raymond Pearl and Lowell Reed used in 1920, and four later ones. All seven come from the Census Bureau [@census2002, page A-1], and Pearl and Reed print the same first three [@pearlreed1920, page 277]. Can three numbers tell you where the growth will stop?

| Year | 1790 | 1850 | 1910 | 1920 | 1950 | 1960 | 1970 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Count, in millions | 3.929 | 23.192 | 91.972 | 105.711 | 151.326 | 179.323 | 203.302 |


The growth from 1790 to 1850 is a factor of 5.9 in sixty years, and the growth from 1850 to 1910 is a factor of 4.0. The growth slows down. Pearl and Reed took the [[logistic-equation|logistic equation]]
$$ x' = r x \Big( 1 - \frac{x}{K} \Big) , \qquad r > 0 , \ K > 0 , $$ {#eq:popu-logistic}
in which the growth per head falls in a straight line from $r$ at $x = 0$ to $0$ at $x = K$. Its solutions with $0 < x(0) < K$ are
$$ x(t) = \frac{K}{1 + c e^{-rt}} , \qquad c = \frac{K}{x(0)} - 1 > 0 . $$ {#eq:popu-logistic-solution}
The curve has three constants $K$, $r$ and $c$, so three counts can fix it. The trick is to look at $1/x$, which is $1/K + (c/K) e^{-rt}$: an exponential that tends to a constant.

::: proposition prop:popu-three-points (A logistic curve through three counts) {lean="none: an exercise in algebra with no library content; the proof is three lines of computation"}
Let $0 < p_0 < p_1 < p_2$ be counts at the times $0$, $h$ and $2h$. Put $u_i = 1/p_i$, $d_1 = u_0 - u_1$ and $d_2 = u_1 - u_2$. A curve @eq:popu-logistic-solution with $r > 0$, $K > 0$ and $c > 0$ passes through the three counts if and only if
$$ d_2 < d_1 \qquad \text{and} \qquad d_2^2 < (d_1 - d_2) u_2 . $$
Then the curve is unique, $e^{-rh} = d_2/d_1$, and
$$ K = \frac{2 p_0 p_1 p_2 - p_1^2 (p_0 + p_2)}{p_0 p_2 - p_1^2} . $$ {#eq:popu-three-points}
:::

::: proof
The curve passes through the counts if and only if $u_i = s + b \rho^i$ for $i = 0, 1, 2$, where $s = 1/K > 0$, $b = c/K > 0$ and $\rho = e^{-rh} \in (0, 1)$. Then $d_1 = b(1 - \rho)$ and $d_2 = b \rho (1 - \rho)$, so $\rho = d_2/d_1$, and $d_2 < d_1$. Also $s = u_2 - b \rho^2 = u_2 - d_2^2/(d_1 - d_2)$, and $s > 0$ is the second condition.

Conversely, if both conditions hold, put $\rho = d_2/d_1$, $b = d_1/(1 - \rho)$ and $s = u_2 - b\rho^2 > 0$. These numbers give back $u_0$, $u_1$ and $u_2$, and they are the only ones that do. For the formula, $u_1 - s$ is the geometric mean of $u_0 - s$ and $u_2 - s$:
$$ (u_1 - s)^2 = (u_0 - s)(u_2 - s) , \qquad \text{so} \qquad s = \frac{u_0 u_2 - u_1^2}{u_0 + u_2 - 2 u_1} . $$
Multiply the numerator and the denominator by $p_0 p_1^2 p_2$, and take the inverse.
:::

::: example ex:popu-census (The forecast of 1920)
With $h = 60$ years and the counts of 1790, 1850 and 1910, @eq:popu-three-points gives $K = 197.27$ million, and $e^{-60r} = 0.1525$ gives $r = 0.0313$ per year. Pearl and Reed found the same limit, "197,274,000 roughly" [@pearlreed1920, page 285]. The curve is steepest at $x = K/2$ (@sec:popu-growth-laws), which it passes in 1914.3. The table compares the curve with the later counts [@census2002, page A-1].

| Year | 1920 | 1950 | 1960 | 1970 | 1990 |
| --- | --- | --- | --- | --- | --- |
| Census, in millions | 105.71 | 151.33 | 179.32 | 203.30 | 248.72 |
| Curve, in millions | 107.39 | 148.68 | 159.23 | 167.94 | 180.44 |

The curve does well for forty years. Then the count of 1960 is 20 million above it, and the count of 1970 is above $K$ itself. The function `ThreePoint` of the examples computes these numbers.

```go file=examples/C23/growth/growth.go region=threepoint
// ThreePoint fits the logistic curve x(t) = K/(1 + c e^{-rt}) through the
// counts p0, p1, p2 at the times 0, h, 2h. It returns K and r.
func ThreePoint(p0, p1, p2, h float64) (k, r float64) {
    k = (2*p0*p1*p2 - p1*p1*(p0+p2)) / (p0*p2 - p1*p1)
    r = -math.Log((k/p1-1)/(k/p0-1)) / h
    return k, r
}
```
:::

::: pitfall pit:popu-census-digits (A limit from three numbers is fragile)
With the full counts 3,929,214, 23,191,876 and 91,972,266 the formula gives $K = 197.30$ million. Another table of the Census Bureau gives 92,228,496 for 1910 [@census2011, Table 1], and with it $K = 198.95$. A change of 0.3 percent in one count moves $K$ by 0.8 percent. Worse, the two conditions of @prop:popu-three-points can fail. The counts 10, 20 and 40 grow by a fixed factor, so $d_2^2 = (d_1 - d_2) u_2$, and no logistic curve passes through them.
:::

The logistic curve knows only the size of the population. It has no ages, no immigration, and no change in the conditions of life: $r$ and $K$ stay fixed. A count far above $K$ says that some such fixed thing changed, but the curve cannot say which. The rest of this chapter keeps one number for the size, and asks what happens when the growth per head depends on more than the size.

::: check chk:popu-opening
1. Show that the curve @eq:popu-logistic-solution solves @eq:popu-logistic.
2. Find the logistic curve through the counts 10, 20 and 30 at the times 0, 1 and 2.
3. A population is 100 at $t = 0$ and the logistic curve through three counts gives $K = 400$ and $r = \ln 3$. When does it reach 300?
:::
