---
title: Liu Hui and the circle
---

The first chapter of the Nine Chapters gives four rules for the area of a circle. All of them take the circumference to be 3 times the diameter [@mikami1913, p. 11]. Liu Hui, who "wrote in 263 his commentaries on the 'Arithmetic in Nine Sections'" (p. 47), tested this with polygons. Two centuries later Zu Chongzhi gave bounds and two fractions for the ratio. This section proves Liu Hui's inequality, checks his numbers, and asks how good Zu's fraction $355/113$ is.

## Liu Hui's numbers

Liu Hui starts from the hexagon in a circle of radius 10, and finds each new side from the last by right triangles (pp. 48-49). The area of the 96-gon is $313\tfrac{584}{625}$ and that of the 192-gon is $314\tfrac{64}{625}$, in square units. Their difference is $\tfrac{105}{625}$. Twice this difference, $\tfrac{210}{625}$, is the area of the 96 rectangles on the sides of the 96-gon with the sagittae as heights. Then (p. 49):

> If we add this sum to the area of the 96-gon, the result is greater than the circular area.

Liu Hui then takes the whole-number part 314 of the area of the 192-gon as the area of the circle. That makes the ratio $157/50$, and Liu Hui adds that this value is somewhat too small (p. 49).

Let $S_n$ be the area of the regular $n$-gon inscribed in a circle of area $A$. The two steps say that $S_{192} < A < S_{96} + 2(S_{192} - S_{96})$. @fig:cnin-liu-hui shows why the second inequality holds.

::: figure fig:cnin-liu-hui {fig=f12-cnin-liu-hui width=0.5}
One side $AB$ of the inscribed $n$-gon, and the midpoint $C$ of the arc $AB$. The rectangle $ABEF$ on $AB$ has its far side tangent to the circle at $C$. The circular segment over $AB$ lies inside the rectangle, and the triangle $ABC$ is half of the rectangle. Drawn for $n = 6$ from computed points; the program checks both facts.
:::

::: theorem thm:cnin-liu-hui (Liu Hui's inequality) {lean="none: the proof compares the area of a circular segment with a rectangle, and the area of a disc in Mathlib is a measure, which needs a separate argument about sets"}
For every $n \ge 3$,
$$ S_{2n} < A < S_{2n} + (S_{2n} - S_n). $$ {#eq:cnin-liu-hui}
:::

::: proof
The $2n$-gon lies inside the disc and misses the open segments between its sides and the circle, so $S_{2n} < A$.

For the upper bound, take one side $AB$ of the $n$-gon, and let $C$ be the midpoint of the arc $AB$, as in @fig:cnin-liu-hui. The $2n$-gon is the $n$-gon with the $n$ triangles like $ABC$ added. So the triangle $ABC$ has area $(S_{2n} - S_n)/n$. Let $EF$ be the side of the rectangle on $AB$ that is tangent to the circle at $C$. The triangle $ABC$ has base $AB$ and the height of the rectangle, so the rectangle has area $2(S_{2n} - S_n)/n$.

The segment between $AB$ and the arc lies in the rectangle. Place the center at the origin with $C = (0, r)$. The arc is the set of points $(r \sin \varphi, r \cos \varphi)$ with $|\varphi| \le \pi/n$. Since $\pi/n < \pi/2$, the first coordinate is at most $r \sin(\pi/n)$ in absolute value, which is half of $AB$. The second coordinate lies between that of $AB$ and $r$. Each point of the segment lies on a vertical chord between $AB$ and the arc, so the segment lies in the rectangle too. It is not all of the rectangle, so its area is less.

Add over the $n$ sides: $A - S_n < 2(S_{2n} - S_n)$. This is $A < S_{2n} + (S_{2n} - S_n)$.
:::

With $A = 100\pi$ and Liu Hui's areas, @eq:cnin-liu-hui gives
$$ 314\tfrac{64}{625} < 100\pi < 314\tfrac{169}{625}, \qquad\text{so}\qquad 3.141024 < \pi < 3.142704. $$
The exact areas are $S_{96} = 313.93502\ldots$ and $S_{192} = 314.10319\ldots$, so Liu Hui cut both down to whole 625ths. With exact areas the bounds are $3.14103 < \pi < 3.14272$. The cut keeps the lower bound true, and lowers the upper bound, which stays above $100\pi$ here by luck.

Liu Hui's doubling by right triangles does the work of Archimedes' doubling (@prop:arch-doubling). Later accounts also credit Liu Hui with $3927/1250 = 3.1416$. Mikami does not give it, and we opened no source that does, so the question stays open.

## Zu Chongzhi's values

Mikami quotes the history of the Sui dynasty, the *Suishu*, on Zu Chongzhi (Mikami's Tsu Ch'ung-chih). Zu found "upper and lower limits, 3·1415927 and 3·1415926", and two fractions, "which were called the accurate and inaccurate values. These were 355/113 and 22/7" (p. 50). Zu died in 501 at the age of 71 (p. 52). Mikami names its author, Wei Zheng (his Wei Chih), who died in 643 (p. 50). So the account is more than a century younger than Zu.

The two results are separate. Since $355/113 = 3.14159292\ldots$, the accurate value lies *above* Zu's upper limit 3.1415927. So Zu did not take $355/113$ from his bounds, and the *Suishu* does not say how he found it. @fig:cnin-pi-values sets the values of this chapter against their errors.

::: figure fig:cnin-pi-values {fig=f12-cnin-pi-values width=0.8}
The values of $\pi$ in this chapter, each placed at minus the logarithm of its distance from $\pi$. They are 3, $157/50$, $22/7$, Aryabhata's $62832/20000$, $355/113$, and Zu's two limits. The program computes each distance from a certified enclosure of $\pi$.
:::

How good is $355/113$? Its error is $2.67 \cdot 10^{-7}$. The next proposition says that no fraction with a denominator below 16604 does better. We use $3.1415926535 < \pi < 3.1415926536$, and put
$$ \varepsilon_1 = 355 - 113\pi, \qquad \varepsilon_2 = 106\pi - 333. $$
These bounds give $3.0143 \cdot 10^{-5} < \varepsilon_1 < 3.0155 \cdot 10^{-5}$ and $8.8212 \cdot 10^{-3} < \varepsilon_2 < 8.8213 \cdot 10^{-3}$, so $\varepsilon_2/\varepsilon_1 > 292.5$.

::: proposition prop:cnin-355-113 (The accurate value) {lean="none: the proof needs two decimal bounds on pi to ten places and a case split on integer coordinates, which the text does by hand"}
If $a$ and $b$ are integers with $1 \le b \le 16603$ and $a/b \ne 355/113$, then
$$ \left| \pi - \frac{a}{b} \right| > \left| \pi - \frac{355}{113} \right|. $$
The bound 16603 is sharp: $|\pi - 52163/16604| < |\pi - 355/113|$.
:::

::: proof
Since $355 \cdot 106 - 333 \cdot 113 = 1$, every pair of integers $(a, b)$ is $u(355, 113) + v(333, 106)$ for integers $u = 106a - 333b$ and $v = 355b - 113a$. Then
$$ b\pi - a = v\varepsilon_2 - u\varepsilon_1, $$
and we must show that $|b\pi - a| > b\varepsilon_1/113$. Since $b \le 16603$, we have $b\varepsilon_1/113 < 147\varepsilon_1$. There are four cases.

1. If $v = 0$, then $a/b = 355/113$, which is excluded.
2. If $u = 0$, or if $u$ and $v$ have opposite signs, then $v\varepsilon_2$ and $-u\varepsilon_1$ do not have opposite signs, and $|v| \ge 1$. So $|b\pi - a| \ge \varepsilon_2 > 292\varepsilon_1 > 147\varepsilon_1$.
3. Otherwise $u$ and $v$ have the same sign, and $b = 113u + 106v > 0$ makes both positive. Suppose that $a/b \ge \pi$, so $u\varepsilon_1 \ge v\varepsilon_2 \ge \varepsilon_2$. Then $u > 292$, and $b \ge 113 \cdot 293 + 106 > 16603$, against the hypothesis.
4. Last, let $u, v \ge 1$ and $a/b < \pi$, and suppose that $|b\pi - a| \le b\varepsilon_1/113$. This says $v\varepsilon_2 - u\varepsilon_1 \le (113u + 106v)\varepsilon_1/113$, or $2u \ge v(\varepsilon_2/\varepsilon_1 - 106/113)$. Since $\varepsilon_2/\varepsilon_1 > 292.5$, we get $u > 145.7v \ge 145.7$. So $u \ge 146$, and $b \ge 113 \cdot 146 + 106 = 16604$, against the hypothesis.

For sharpness, $u = 146$ and $v = 1$ give $52163/16604$. Its error is $v\varepsilon_2 - u\varepsilon_1$ divided by $b$, which is $2.662 \cdot 10^{-7}$, less than $\varepsilon_1/113 = 2.668 \cdot 10^{-7}$.
:::

The numbers 333/106 and 355/113 are consecutive convergents of the continued fraction $\pi = [3; 7, 15, 1, 292, \ldots]$. The large term 292 is the reason that $355/113$ is so good. Continued fractions belong to T1, and this proof uses only the one identity $355 \cdot 106 - 333 \cdot 113 = 1$ from them.

*What the restatement loses.* @prop:cnin-355-113 says how good the fraction is. It says nothing about how Zu found it, and neither does the *Suishu*. The names "accurate" and "inaccurate" are a judgment of use, not of error. Liu Hui's inequality is stated for areas, but his text works with numbers cut to 625ths. So his bounds differ a little from the bounds of the theorem. Last, Liu Hui stops at 314 and $157/50$, a value for use, and he says himself that it is too small.

::: check chk:cnin-liu-hui

1. Check that $2 \cdot 314\tfrac{64}{625} - 313\tfrac{584}{625} = 314\tfrac{169}{625}$.
2. Use @eq:cnin-liu-hui with $n = 6$ and $r = 1$ to get bounds for $\pi$. You need $S_6 = 3\sqrt{3}/2$ and $S_{12} = 3$.
3. Find $u$ and $v$ for the fraction $22/7$, and say which case of the proof it falls in.

:::
