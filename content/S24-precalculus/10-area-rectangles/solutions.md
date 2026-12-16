---
title: Solutions
---

## Check yourself

::: answer chk:are-rectangles
1. $\Delta x = \frac12$, so $L_4 = \frac12(0 + \frac12 + 1 + \frac32) = 1.5$ and $R_4 = \frac12(\frac12 + 1 + \frac32 + 2) = 2.5$. The triangle has area 2, the mean of the two sums.
2. $\Delta x = 1$, so $L_2 = f(0) + f(1) = 1 + 2 = 3$ and $R_2 = f(1) + f(2) = 2 + 9 = 11$. The function increases, so $R_2$ is larger than the area.
3. The gap is $\frac{(8 - 0) \cdot 2}{n} = \frac{16}{n}$, which is at most $0.01$ for $n \ge 1600$.
4. $\frac1x$ decreases, so the left sum is larger: $L_2 = 1 + \frac12 = 1.5$ and $R_2 = \frac12 + \frac13 = 0.833$.
:::

::: answer chk:are-sums
1. $\frac{27}{3} = 9$, and $\frac{27 - 8}{3} = \frac{19}{3}$.
2. $\frac{16 - 1}{4} = \frac{15}{4}$.
3. $x^2 = 2x + 3$ gives $x = -1$ and $x = 3$. The width is 4, so the area is $\frac{4^3}{6} = \frac{32}{3}$.
4. Take $c = 3$ and $t = 2$ in @prop:are-stretch: the area from 3 to 6 equals the area from 1 to 2.
:::

::: answer chk:are-midpoint-trapezoid
1. $\Delta x = 1$ and the middles are $\frac12$ and $\frac32$, so $M_2 = \frac18 + \frac{27}{8} = 3.5$. $T_2 = \frac02 + 1 + \frac82 = 5$. The area 4 lies between them: $M_2$ is $0.5$ too small and $T_2$ is $1$ too large.
2. $T_4 = 1 \cdot \left(\frac32 + 5 + 6 + 6 + \frac42\right) = 20.5$.
3. $\frac{1}{12n^2} < 10^{-6}$ when $n^2 > 83\,333.3$, so $n \ge 289$.
4. The graph is a straight line, so @prop:are-lines applies. $M_1 = 5 \cdot f(2.5) = 5 \cdot 6 = 30$, the area of the trapezoid $\frac{1 + 11}{2} \cdot 5$.
:::

::: answer chk:are-distance
1. $20 \cdot 30 + 25 \cdot 40 = 1600$ metres. The graph has two flat pieces, at heights 20 and 25.
2. With $\Delta t = 5$, $L_3 = 5(2 + 3 + 5) = 50$ and $R_3 = 5(3 + 5 + 6) = 70$. The distance lies between 50 m and 70 m.
3. The velocity is negative until $t = 2$, with a triangle of area $\frac12 \cdot 2 \cdot 2 = 2$ below the axis, and positive after it, with a triangle of area $\frac12 \cdot 4 \cdot 4 = 8$ above. The change in position is $8 - 2 = 6$ m, and the distance travelled is $8 + 2 = 10$ m.
4. The velocity is 0 at $t = 2$, so the ball rises $\frac12 \cdot 2 \cdot 20 = 20$ m. From $t = 2$ to $4$ the velocity is negative, with area $\frac12 \cdot 2 \cdot 20 = 20$. At $t = 4$ the ball is back at its starting height.
:::

::: answer chk:are-area-function
1. $A(x) = 3(x - 1)$ for $x \ge 1$, a rectangle. $A(x) = x^2$, a triangle with base $x$ and height $2x$.
2. $\frac{81}{4} - \frac{16}{4} = \frac{65}{4}$.
3. $\frac{(x + h)^2 - x^2}{2h} = \frac{2xh + h^2}{2h} = x + \frac{h}{2}$, which tends to $x$.
4. $A(2) = 12 - 8 = 4$, so the object is 4 units ahead of its start. The slope of the chord from 2 to $2 + h$ is $\frac{A(2 + h) - 4}{h} = -3h - h^2$, which tends to 0. So the velocity at $x = 2$ is 0: the object stops for a moment, and then $A$ decreases, so it moves back.
:::

## Exercises

::: solution exr:are-four-sums
$\Delta x = \frac12$ and the values at $0, \frac12, 1, \frac32, 2$ are $1, 1.25, 2, 3.25, 5$. So $L_4 = \frac12(1 + 1.25 + 2 + 3.25) = 3.75$ and $R_4 = \frac12(1.25 + 2 + 3.25 + 5) = 5.75$. $T_4 = 4.75$, and with the middles $\frac14, \frac34, \frac54, \frac74$, $M_4 = \frac12(1.0625 + 1.5625 + 2.5625 + 4.0625) = 4.625$. The area is $\frac83 + 2 = \frac{14}{3} = 4.667$. The function increases and its graph bends upwards, so $L_4$ and $M_4$ are below the area, and $R_4$ and $T_4$ above it.
:::

::: solution exr:are-line
$R_n = \frac{b}{n} \sum_{k=1}^{n} \frac{kb}{n} = \frac{b^2}{n^2} \cdot \frac{n(n + 1)}{2} = \frac{b^2}{2}\left(1 + \frac1n\right)$ by @prop:gau-first-n. The left sum is the right sum without the last term $\frac{b}{n} \cdot b$, so $L_n = \frac{b^2}{2}\left(1 + \frac1n\right) - \frac{b^2}{n} = \frac{b^2}{2}\left(1 - \frac1n\right)$. Both tend to $\frac{b^2}{2}$, the area of the triangle with base $b$ and height $b$.
:::

::: solution exr:are-how-many
(a) The gap is $\frac{e - 1}{n} \le 0.001$ for $n \ge 1719$. (b) The function decreases, and the gap is $\frac{(1 - 0.1) \cdot 9}{n} = \frac{8.1}{n}$, so $n \ge 8100$. (c) The gap is $\frac{(8 - 1) \cdot 1}{n} = \frac7n$, so $n \ge 7000$.
:::

::: solution exr:are-areas
(a) $\frac{6^3}{3} = 72$. (b) $\frac{2^4}{4} = 4$. (c) The triangle under $y = x$ minus the region under $x^2$: $\frac12 - \frac13 = \frac16$. (d) Each sum of $3x^2 + 2$ is 3 times the same sum of $x^2$ plus $2 \cdot 1$, since the terms $2\,\Delta x$ add up to 2. By @thm:sql-rules the sums tend to $3 \cdot \frac13 + 2 = 3$, and the squeeze gives the area 3.
:::

::: solution exr:are-segment
(a) $x^2 = x + 2$ gives $x = -1$ and $x = 2$, so the width is 3 and the area is $\frac{27}{6} = \frac92$. (b) $x^2 = 4$ gives $x = \pm 2$, so the area is $\frac{4^3}{6} = \frac{32}{3}$.
:::

::: solution exr:are-braking
The speed decreases, so on each interval of 2 seconds it lies between the readings at the two ends. So the distance lies between $R_4 = 2(26 + 20 + 12 + 0) = 116$ m and $L_4 = 2(30 + 26 + 20 + 12) = 176$ m. The trapezoid sum gives $T_4 = 146$ m. The bounds hold only if the speed decreases all the time between the readings.
:::

::: solution exr:are-negative
Let $a < 0 < b$. The reflection in the $y$-axis maps the region under $x^2$ from $a$ to 0 onto the region from 0 to $-a$, so its area is $\frac{(-a)^3}{3} = -\frac{a^3}{3}$. Adding the area from 0 to $b$ gives $\frac{b^3}{3} - \frac{a^3}{3}$. Let $a < b \le 0$. The reflection maps the region from $a$ to $b$ onto the region from $-b$ to $-a$, with $0 \le -b < -a$. Its area is $\frac{(-a)^3 - (-b)^3}{3} = \frac{b^3 - a^3}{3}$.
:::

::: solution exr:are-sqrt-exact
The rectangle $[0, 4] \times [0, 2]$ has area 8. The graph of $y = \sqrt x$ cuts it into the region under the graph and the region of the points with $0 \le y \le 2$ and $0 \le x \le y^2$. With the roles of $x$ and $y$ exchanged, the second region is the region under $y^2$ from 0 to 2, of area $\frac83$. So the area under $\sqrt x$ is $8 - \frac83 = \frac{16}{3}$.
:::

::: solution exr:are-signed-cube
The graph is below the axis from $-1$ to 0 and above it from 0 to 2. The part below is the reflection of the region under $x^3$ from 0 to 1 in the origin, so it has area $\frac14$. The part above has area $\frac{16}{4} = 4$. The signed area is $4 - \frac14 = \frac{15}{4}$, which equals $\frac{16 - 1}{4}$. The total area is $4 + \frac14 = \frac{17}{4}$.
:::

::: solution exr:are-sketch
For $0 \le x \le 2$ the region is a trapezoid with parallel sides 2 and $2 - x$ and width $x$, so $A(x) = \frac{(2 + 2 - x)\,x}{2} = 2x - \frac{x^2}{2}$. For $2 < x \le 4$ a triangle of area $\frac{(x - 2)^2}{2}$ lies below the axis, so $A(x) = 2 - \frac{(x - 2)^2}{2} = 2x - \frac{x^2}{2}$ again. The graph is an arch of a parabola. $A$ increases on $[0, 2]$, where $f > 0$ adds area, and decreases on $[2, 4]$, where $f < 0$ subtracts it. It is largest at $x = 2$, with $A(2) = 2$, and $A(4) = 0$.
:::

::: hint exr:are-simpson
Compute both sides for each of the four powers. For the last part, note that the area, the sums and the rule all respect multiples and sums of functions.
:::

::: solution exr:are-simpson
For $f = 1$: $\frac b6(1 + 4 + 1) = b$. For $f = x$: $\frac b6\left(0 + 2b + b\right) = \frac{b^2}{2}$. For $f = x^2$: $\frac b6\left(0 + b^2 + b^2\right) = \frac{b^3}{3}$. For $f = x^3$: $\frac b6\left(0 + \frac{b^3}{2} + b^3\right) = \frac{b^4}{4}$. All four agree with @thm:are-powers. For $f = px^3 + qx^2 + rx + s$, every left or right sum of $f$ is $p$ times the sum of $x^3$ plus $q$ times the sum of $x^2$, and so on. By @thm:sql-rules the area of $f$ is $p\frac{b^4}{4} + q\frac{b^3}{3} + r\frac{b^2}{2} + sb$. The rule $\frac b6\left(f(0) + 4f\left(\frac b2\right) + f(b)\right)$ splits in the same way, so it gives the same number.
:::

::: hint exr:are-fourth
Write the right sum as $\frac{b^5}{n^5}$ times the sum of fourth powers, and divide each factor of the formula by $n$.
:::

::: solution exr:are-fourth
$R_n = \frac{b}{n} \sum_{k=1}^{n} \frac{k^4 b^4}{n^4} = \frac{b^5}{30}\left(1 + \frac1n\right)\left(2 + \frac1n\right)\left(3 + \frac3n - \frac{1}{n^2}\right)$, which tends to $\frac{b^5}{30} \cdot 1 \cdot 2 \cdot 3 = \frac{b^5}{5}$. The left sum is $L_n = R_n - \frac{b^5}{n}$, with the same limit. By @prop:are-between and the squeeze, the area is $\frac{b^5}{5}$. With $b = 2$ and $b = 1$ this gives the area $\frac{31}{5}$ of @ex:are-fourth-power.
:::

::: hint exr:are-log3
The graph of $\frac1x$ bends upwards, so @sec:are-midpoint-trapezoid tells you which sum is too small.
:::

::: solution exr:are-log3
$\Delta x = \frac12$. The middles are $1.25, 1.75, 2.25, 2.75$, so $M_4 = \frac12(0.8 + 0.5714 + 0.4444 + 0.3636) = 1.0898$. The ends give $T_4 = \frac12\left(\frac12 + \frac23 + \frac12 + \frac25 + \frac16\right) = 1.1167$. The graph bends upwards, so $M_4 \le \ln 3 \le T_4$, and indeed $\ln 3 = 1.0986$. The region from 1 to 9 is made of the region from 1 to 3 and the region from 3 to 9. By @prop:are-stretch with $c = 3$ and $t = 3$, the second one has the same area as the first.
:::

::: hint exr:are-harmonic
$H_n$ is the left sum of $\frac1x$ on $[1, n + 1]$ with strips of width 1, and $H_n - 1$ is the right sum on $[1, n]$.
:::

::: solution exr:are-harmonic
The function $\frac1x$ decreases, so by @prop:are-between the left sum on $[1, n + 1]$ is at least the area: $H_n \ge \ln(n + 1)$. It is strictly larger, since the first rectangle sticks out above the curve. The right sum on $[1, n]$ is at most the area: $\frac12 + \dots + \frac1n \le \ln n$, so $H_n \le 1 + \ln n$. Given a level $M$, $\ln(n + 1) > M$ for $n + 1 > e^M$, so $H_n \to \infty$. For $n = 1000$: $6.909 < H_{1000} \le 7.908$. In fact $H_{1000} = 7.485$.
:::

::: hint exr:are-circle
The function decreases on $[0, 1]$ from 1 to 0, so the gap of the sums is $\frac1n$, and for $\pi$ it is $\frac4n$.
:::

::: solution exr:are-circle
The values at $\frac14, \frac12, \frac34, 1$ are $0.9682, 0.8660, 0.6614, 0$. So $R_4 = \frac14 \cdot 2.4956 = 0.6239$ and $L_4 = R_4 + \frac14 = 0.8739$. Multiplying by 4 gives $2.496 < \pi < 3.496$. The gap for $\pi$ is $\frac4n \le 0.01$ for $n \ge 400$. The graph bends downwards, so the midpoint sum is too large but much closer: $4M_4 = 3.184$ and $4M_{20} = 3.1454$. Its error shrinks more slowly than $\frac{1}{n^2}$ here, because the circle has a vertical tangent at $x = 1$.
:::

::: hint exr:are-exp
The right sum is $h\left(e^h + e^{2h} + \dots + e^{nh}\right)$, a geometric series with ratio $e^h$. For the limit, @prop:enum-chord squeezes $e^h$ and $\frac{e^h - 1}{h}$.
:::

::: solution exr:are-exp
With $h = \frac1n$, $R_n = h \sum_{k=1}^{n} e^{kh} = h\,e^h \cdot \frac{e^{nh} - 1}{e^h - 1} = (e - 1) \cdot \frac{h\,e^h}{e^h - 1}$, since $e^{nh} = e$. By @prop:enum-chord, for $n \ge 2$, $1 + h < e^h < \frac{1}{1 - h}$, so $e^h \to 1$ by the squeeze. Also $1 < \frac{e^h - 1}{h} < \frac{1}{1 - h}$, so $\frac{e^h - 1}{h} \to 1$. By @thm:sql-rules, $R_n \to (e - 1) \cdot \frac{1}{1} = e - 1$. The left sum is $R_n - (e - 1)h$, with the same limit, so the area is $e - 1$. The area function from 0 is $e^x - 1$, and by @thm:are-slope-height its slope at $x$ is $e^x$, the height of the curve.
:::
