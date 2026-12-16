---
title: Solutions
---

## Check yourself

::: answer chk:fit-differences
1. The first differences are all 3, and $y = 5$ at $x = 0$. So $y = 3x + 5$.
2. The first differences are $8, 24, 40, 56$, and the second differences are all 16. With $h = 2$, $a = \frac{16}{2 \cdot 4} = 2$. Taking $2x^2$ away leaves $1, 1, 1, 1, 1$, so $y = 2x^2 + 1$.
3. By @prop:fit-degree they are all $3! \cdot 1 \cdot 2^3 = 48$.
4. The differences of $1, 2, 4, 8, 16$ are $1, 2, 4, 8$, the same sequence again. By @prop:fit-exp-differences, taking differences of $2^x$ with $h = 1$ multiplies by $2 - 1 = 1$, so the differences never become constant.
:::

::: answer chk:fit-ratios
1. The ratios are all 3, so $y = 5 \cdot 3^x$.
2. The ratios are all $\frac14$ for steps of 2, so $b = \left(\frac14\right)^{1/2} = \frac12$ and $y = 80 \cdot \left(\frac12\right)^x$.
3. $a = 10^{0.3} \approx 2.0$ and $b = 10^{0.05} \approx 1.122$, so $y \approx 2 \cdot 1.122^x$. The growth is about 12 per cent for each unit, and the doubling time is $\frac{\log 2}{0.05} \approx 6.0$ units.
4. The coffee tends to the room temperature 20, not to 0. Only the excess $T - 20$ shrinks by a constant factor.
:::

::: answer chk:fit-power-laws
1. By @thm:fit-loglog, $y = 10^{0.5}\,x^2 \approx 3.16\,x^2$.
2. By @prop:fit-scaling, doubling $x$ multiplies $y$ by $2^3 = 8$, and multiplying $x$ by 10 multiplies $y$ by $10^3 = 1000$.
3. Each doubling of $x$ multiplies $y$ by 4, which is $2^2$. So it is the power model $y = 3x^2$, and indeed $3 \cdot 8^2 = 192$.
4. By Kepler's law, $T = 4^{3/2} = 8$ years.
:::

::: answer chk:fit-laws
1. By @prop:fit-one-point, $V = 113 \cdot 2^3 = 904$ cm³.
2. (a) Linear. (b) Exponential. (c) A sine model. (d) A model $R + (T_0 - R)\,b^t$ that levels off at the room temperature.
3. $1.04^{1/12} \approx 1.0033$, about $0.33$ per cent a month.
4. $D = \frac{25 + 5}{2} = 15$ and $A = \frac{25 - 5}{2} = 10$.
:::

::: answer chk:fit-residuals
1. The model gives 3, 5 and 7, so the residuals are $0.4$, $-0.2$ and $0.3$.
2. The residuals have a pattern: positive at the ends and negative in the middle, a U. Try a quadratic model, or a semi-log plot.
3. $10^{-0.02} \approx 0.955$, so the measured value is about $4.5$ per cent below the model.
4. By @prop:fit-mean-best, $c$ is the mean $\frac{2 + 5 + 8 + 9}{4} = 6$. The smallest value is $16 + 1 + 4 + 9 = 30$.
:::

## Exercises

::: solution exr:fit-which-table
(a) The first differences are all 3: $y = 3x + 7$. (b) The ratios are all 3: $y = 2 \cdot 3^x$. (c) The first differences are $-1, 3, 7, 11$ and the second differences are all 4, so $a = 2$. Taking $2x^2$ away leaves $5, 2, -1, -4, -7$, which is $-3x + 5$. So $y = 2x^2 - 3x + 5$. (d) The ratios are all $0.75$: $y = 64 \cdot 0.75^x$.
:::

::: solution exr:fit-quadratic-table
The first differences are $58, 98, 138, 178$, and the second differences are all 40. With $h = 10$, $a = \frac{40}{2 \cdot 100} = 0.2$. Taking $0.2x^2$ away leaves $6, 4, 2, 0, -2$, which fall by 2 in each step of 10. This is the line $-0.2x + 8$. So $y = 0.2x^2 - 0.2x + 8$.
:::

::: solution exr:fit-ball
The first differences are $4.775$, $2.325$, $-0.125$ and $-2.575$, and the second differences are all $-2.45$. With $h = 0.5$, $a = \frac{-2.45}{2 \cdot 0.25} = -4.9$. Adding $4.9t^2$ to the heights gives $1.5, 7.5, 13.5, 19.5, 25.5$, which is $12t + 1.5$. So $h = 1.5 + 12t - 4.9t^2$. The vertex is at $t = \frac{12}{9.8} \approx 1.22$ seconds, and the highest point is $1.5 + \frac{12^2}{4 \cdot 4.9} \approx 8.85$ metres.
:::

::: solution exr:fit-iodine
The ratios are $0.841$, $0.841$, $0.842$ and $0.840$, all about $0.841$ for 2 days. So $b = 0.841^{1/2} \approx 0.917$ per day. The count falls from 1000 to 500 in 8 days, so the half-life is 8 days. Indeed $0.917^8 \approx 0.50$.
:::

::: solution exr:fit-semilog-read
The line is $\log y = 1.2 + 0.08x$. By @thm:fit-semilog, $a = 10^{1.2} \approx 15.8$ and $b = 10^{0.08} \approx 1.202$. So $y \approx 15.8 \cdot 1.202^x$, a growth of about 20 per cent for each step. The doubling time is $\frac{\log 2}{0.08} \approx 3.76$.
:::

::: solution exr:fit-power-table
The factors are $\frac{14.1}{5} = 2.82$, $\frac{40}{14.1} = 2.84$ and $\frac{113}{40} = 2.83$. They are all close to $2^{1.5} \approx 2.83$. By @prop:fit-scaling, $k = 1.5$, and $y = 5$ at $x = 1$ gives $y = 5x^{1.5}$.
:::

::: solution exr:fit-moons
The slope is $\frac{\log(16.689/1.769)}{\log(1882.7/421.7)} = \frac{0.9747}{0.6498} \approx 1.500$. The values of $\frac{T^2}{a^3}$ are $41.73$, $41.74$, $41.74$ and $41.74$, times $10^{-9}$. Kepler's law $T^2 = Ca^3$ holds for the moons of Jupiter as for the planets, with a different constant $C$.
:::

::: solution exr:fit-soup
The excess falls from 65 to 40 in 10 minutes, a factor $\frac{40}{65}$. The soup is at 40 degrees when the excess is 20, that is, when $\left(\frac{40}{65}\right)^{t/10} = \frac{20}{65}$. Taking logarithms, $t = 10 \cdot \frac{\log(20/65)}{\log(40/65)} \approx 24.3$ minutes.
:::

::: solution exr:fit-tide
By @prop:fit-sine, $D = \frac{5.2 + 1.0}{2} = 3.1$ and $A = \frac{5.2 - 1.0}{2} = 2.1$. The cosine is largest when its input is 0, so $t_0 = 3$ and
$$ h = 3.1 + 2.1\cos\left(\frac{2\pi}{12.4}(t - 3)\right). $$
At noon, $t = 12$, the height is $3.1 + 2.1\cos(4.560) \approx 2.78$ m. The next high tide comes at $t = 15.4$, at 15:24.
:::

::: solution exr:fit-six-points
The left group has the point of the means $(2, 5.033)$, and the right group $(5, 10.967)$. The line through them is $y \approx 1.978x + 1.078$. The residuals are $0.044$, $-0.233$, $0.189$, $-0.089$, $0.133$ and $-0.044$. They are small, they add up to 0, and their signs alternate. The residual plot shows no pattern, so a line is a good model.
:::

::: solution exr:fit-salary
After $n$ years job A pays $30\,000 + 1500n$ and job B pays $30\,000 \cdot 1.04^n$. After 11 years they pay 46 500 and about 46 184, and after 12 years 48 000 and about 48 031. So job B first pays more in year 12. The rise in job A is always 1500, while the rise in job B is 4 per cent of a growing pay. From 37 500 on, that rise is larger than 1500, and it keeps growing, so B must overtake A.
:::

::: hint exr:fit-room
The excesses $T_0 - R$, $T_1 - R$ and $T_2 - R$ form a geometric sequence, so the middle one squared equals the product of the other two.
:::

::: solution exr:fit-room
By @prop:fit-newton the excesses have equal ratios, so $(50 - R)^2 = (80 - R)(35 - R)$. This gives $2500 - 100R = 2800 - 115R$, so $15R = 300$ and $R = 20$. In general $(T_1 - R)^2 = (T_0 - R)(T_2 - R)$ gives $T_1^2 - 2T_1R = T_0T_2 - (T_0 + T_2)R$, so $R(T_0 + T_2 - 2T_1) = T_0T_2 - T_1^2$. The factor $T_0 + T_2 - 2T_1$ is the second difference of the temperatures. It is not 0, since the excesses form a geometric sequence with a ratio other than 1.
:::

::: hint exr:fit-wrong-plot
The log-log points are $(\log x, \log y)$. With $\log 2 \approx 0.301$, all the logarithms are multiples of $0.301$.
:::

::: solution exr:fit-wrong-plot
The points $(\log x, \log 2^x)$ are $(0, 0.301)$, $(0.301, 0.602)$, $(0.602, 1.204)$ and $(0.903, 2.408)$. The slopes of the three pieces are 1, 2 and 4, so the points lie on a curve that bends upwards. For $y = x^2$ the semi-log points $(x, \log x^2)$ are $(1, 0)$, $(2, 0.602)$, $(3, 0.954)$ and $(4, 1.204)$. The slopes are $0.602$, $0.352$ and $0.250$, so these points lie on a curve that bends downwards.
:::

::: hint exr:fit-hooke
Expand each square $(y_i - mx_i)^2$. The result is a quadratic function of $m$, and its smallest value is at its vertex.
:::

::: solution exr:fit-hooke
$(y_i - mx_i)^2 = y_i^2 - 2mx_iy_i + m^2x_i^2$. Adding over $i$ gives the formula for $S(m)$. It is a quadratic function of $m$ with the positive leading coefficient $\sum x_i^2$, so its smallest value is at the vertex $m = \frac{2\sum x_iy_i}{2\sum x_i^2} = \frac{\sum x_iy_i}{\sum x_i^2}$. For the spring, $\sum x_iy_i = 2.0 + 8.2 + 17.7 + 32.4 = 60.3$ and $\sum x_i^2 = 30$, so $m = 2.01$ cm per newton.
:::

::: hint exr:fit-converse
Use induction on $k$. Take away $ax^k$ with $a = \frac{s}{k!\,h^k}$, and look at the $k$-th differences of what is left.
:::

::: solution exr:fit-converse
We prove by induction on $k \ge 0$: if all the $k$-th differences equal $s$, the points lie on a polynomial of degree at most $k$, of degree exactly $k$ when $s \ne 0$. For $k = 0$ the values are all $s$, a constant polynomial.

Let $k \ge 1$, and let $a = \frac{s}{k!\,h^k}$. Put $z_i = y_i - ax_i^k$. Differences of a difference of two tables are the differences of the tables, subtracted. By @prop:fit-degree all $k$-th differences of $ax_i^k$ are $k!\,a\,h^k = s$, so all $k$-th differences of the $z_i$ are 0. Then the $(k-1)$-th differences of the $z_i$ are all the same number. By induction the $z_i$ are the values of a polynomial $q$ of degree at most $k - 1$. So $y_i = ax_i^k + q(x_i)$, a polynomial of degree $k$ when $a \ne 0$, that is, when $s \ne 0$.
:::
